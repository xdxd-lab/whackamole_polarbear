import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import { BROWSER_NAME } from './support/browser.mjs';
import { startHarness } from './support/game.mjs';

let harness;
before(async () => { harness = await startHarness(); });
after(() => harness?.close());

test('viewport gesture lock lasts only while a round is running', async () => {
  const page = await harness.browser.newPage({ viewport: { width: 390, height: 844 }, hasTouch: true });
  try {
    await page.goto(harness.server.origin);
    await page.clock.install();
    await page.locator('#modalBtn').waitFor();
    const actionOfBody = () => page.evaluate(() => getComputedStyle(document.body).touchAction);
    assert.equal(await actionOfBody(), 'auto', 'The opening menu allows zoom');
    await page.locator('#modalBtn').click();
    const result = await page.evaluate(() => {
      const card = document.querySelector('.card'), board = document.querySelector('.board');
      const a = board.children[0].getBoundingClientRect(), b = board.children[1].getBoundingClientRect();
      const seam = document.elementFromPoint((a.right + b.left) / 2, a.top + a.height / 2);
      const action = node => getComputedStyle(node).touchAction;
      return { card: action(card), seamIsBoard: seam === board, body: action(document.body),
        header: action(document.querySelector('.top')), background:action(document.querySelector('.ice-scene')), viewport: document.querySelector('meta[name=viewport]').content };
    });
    assert.equal(result.card, 'none');
    assert.equal(result.seamIsBoard, true);
    assert.equal(result.body, 'none');
    assert.equal(result.header, 'auto');
    assert.equal(result.background, 'none');
    assert.doesNotMatch(result.viewport, /user-scalable|maximum-scale/i);
    await page.clock.fastForward(31000);
    await page.locator('#overlay').waitFor({state:'visible'});
    assert.equal(await actionOfBody(), 'auto', 'The result screen restores zoom');
  } finally { await page.close(); }
});

test('trusted pinches never magnify the live game and can still magnify the menu',
  {skip: BROWSER_NAME !== 'chromium' && 'Real multi-touch injection requires Chromium CDP'}, async () => {
    const viewport = { width: 390, height: 844 };
    for (const isMobile of [true, false]) {
      for (const area of ['hole', 'seam', 'backdrop', 'mixed', 'header', 'menu']) {
        const context = await harness.browser.newContext({ viewport, isMobile, hasTouch: true, deviceScaleFactor: 3 });
        try {
          const page = await context.newPage();
          await page.goto(harness.server.origin);
          if (area !== 'menu') {
            await page.locator('#modalBtn').click();
            await page.locator('#overlay').waitFor({state:'hidden'});
          }
          const { x, y } = await page.evaluate(area => {
            const box = selector => document.querySelector(selector).getBoundingClientRect();
            if (['header','menu'].includes(area)) return {x: 190, y: box('.top').top + 35};
            const a = box('.hole:first-child'), b = box('.hole:nth-child(2)'), c = box('.hole:nth-child(4)');
            return area === 'backdrop' ? {x: 190, y: innerHeight - 44} :
              area === 'mixed' ? {x: a.left, y: a.y + a.height / 2} :
              area === 'hole' ? {x: a.x + a.width / 2, y: a.y + a.height / 2} :
              {x: (a.right + b.left) / 2, y: (a.bottom + c.top) / 2};
          }, area);
          const session = await context.newCDPSession(page);
          const send = (type, touchPoints) => session.send('Input.dispatchTouchEvent', { type, touchPoints });
          const points = step => area === 'mixed' ? [
            {x: 5, y: y + step * 2, id: 0, radiusX: 6, radiusY: 7},
            {x: x+21 + step * 4, y: y - step * 2, id: 1, radiusX: 6, radiusY: 7},
          ] : [
            {x: x - 11 - step * 4, y: y + step * 2, id: 0, radiusX: 13, radiusY: 12},
            {x: x + 11 + step * 4, y: y - step * 2, id: 1, radiusX: 13, radiusY: 12},
          ];
          const scale = () => page.evaluate(() => visualViewport.scale);
          assert.equal(await scale(), 1);
          await send('touchStart', points(0));
          for (let i = 1; i <= 14; i++) {
            await send('touchMove', points(i));
            await page.waitForTimeout(18);
          }
          await send('touchEnd', []);
          if (area === 'menu') {
            await page.waitForFunction(() => visualViewport.scale > 1.05, null, {timeout: 3000});
          } else {
            await page.waitForTimeout(350);
            assert.equal(await scale(), 1, `${area} should not zoom in ${isMobile ? 'mobile' : 'desktop'} emulation`);
          }
        } finally { await context.close(); }
      }
    }
  });
