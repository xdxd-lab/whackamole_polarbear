import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import { Game, holeRoll, SPECIES_ROLL, startHarness } from './support/game.mjs';

let harness;
before(async () => { harness = await startHarness(); });
after(() => harness?.close());

for (const [width, height, hasTouch] of [[1280, 720, false], [390, 844, true], [568, 320, true]]) {
  test(`the 18-second scenery cycle stays behind the game at ${width}x${height}`, async () => {
    const game = await Game.open(harness, { viewport: { width, height }, hasTouch });
    try {
      await game.startWith('penguin', 4);
      const frames = await game.page.evaluate(() => {
        const scene = document.querySelector('.ice-scene');
        const animations = scene.getAnimations({subtree: true});
        animations.forEach(animation => animation.pause());
        return [0, 6800, 11100, 16000, 18000].map(time => {
          animations.forEach(animation => { animation.currentTime = time; });
          const opacity = selector => Number(getComputedStyle(document.querySelector(selector)).opacity);
          const hole = document.querySelectorAll('.hole')[4];
          const r = hole.getBoundingClientRect();
          return {
            night: opacity('.ice-sky-night'), twilight: opacity('.ice-twilight'), aurora: opacity('.ice-aurora'),
            width: r.width, height: r.height, playable: hole.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)),
          };
        });
      });
      const [day, evening, night, dawn, loop] = frames;
      assert.equal(day.night, 0);
      assert.ok(evening.twilight > .9);
      assert.ok(night.night > .95 && night.aurora > .95);
      assert.ok(dawn.twilight > .7 && dawn.night < .5);
      assert.deepEqual(loop, day);
      for (const f of frames) {
        assert.equal(f.playable, true);
        assert.deepEqual([f.width, f.height], [day.width, day.height]);
      }
      if (hasTouch) await game.page.locator('.hole').nth(4).tap();
      else await game.page.locator('.hole').nth(4).click();
      assert.equal(await game.number('#score'), 1);
      assert.deepEqual(game.errors, []);
    } finally { await game.close(); }
  });
}

test('reducing motion shows the still daytime lake and stops the snow', async () => {
  const game = await Game.open(harness, { reducedMotion: 'reduce' });
  try {
    const appearance = await game.page.evaluate(() => {
      const css = selector => getComputedStyle(document.querySelector(selector));
      return {
        scenery: document.querySelector('.ice-scene').getAnimations({subtree:true}).length,
        snow: css('.snow-front').animationName,
        sky: css('.ice-sky-night').opacity,
        ice: css('.ice-floes').opacity,
      };
    });
    assert.deepEqual(appearance, { scenery: 0, snow: 'none', sky: '0', ice: '1' });
  } finally { await game.close(); }
});

test('the lake banks away from the fixed game UI and uses the portrait-specific sky', async () => {
  const game = await Game.open(harness, { viewport: { width: 390, height: 844 }, hasTouch: true });
  try {
    const frames = await game.page.evaluate(() => {
      const terrain = document.querySelector('.ice-terrain');
      const turn = terrain.getAnimations().find(a => a.animationName === 'ice-course');
      turn.pause();
      return [0, 9000, 27000, 36000].map(ms => {
        turn.currentTime = ms;
        const bounds = document.querySelector('#board').getBoundingClientRect();
        return {
          transform: getComputedStyle(terrain).transform,
          left: bounds.left, width: bounds.width,
          sky: getComputedStyle(document.querySelector('.ice-aurora')).backgroundImage,
        };
      });
    });
    assert.notEqual(frames[1].transform, frames[2].transform);
    assert.equal(frames[0].transform, frames[3].transform);
    for (const f of frames) {
      assert.equal(f.left, frames[0].left);
      assert.equal(f.width, frames[0].width);
      assert.match(f.sky, /aurora-portrait\.webp/);
    }
  } finally { await game.close(); }
});

for (const [width,height] of [[390,844],[568,320],[1440,810]]) {
  test(`wildlife appears one at a time in the visible side lanes at ${width}x${height}`, async () => {
    const game = await Game.open(harness, { viewport: {width,height}, hasTouch:width<1000 });
    try {
      const states = await game.page.evaluate(async () => {
        const scene = document.querySelector('.ice-wildlife');
        const visitors = [...scene.querySelectorAll('.iw-visit')];
        const animations = scene.getAnimations({subtree:true});
        await Promise.all(visitors.map(async v => {
          const rule = getComputedStyle(v.querySelector('i')).backgroundImage;
          const img = new Image();
          img.src = rule.match(/url\(["']?([^"')]+)/)[1];
          await img.decode();
        }));
        animations.forEach(a => a.pause());
        return [1600,9700,16700,23700].map(ms => {
          animations.forEach(a => {a.currentTime = ms;});
          const panels = [...document.querySelectorAll('.brand,.scoreboard,.card,.controls,.foot > span')].map(e => e.getBoundingClientRect());
          const card = document.querySelector('.card').getBoundingClientRect();
          const shown = visitors.filter(v => Number(getComputedStyle(v).opacity) > .8);
          return shown.map(v => {
            const p = v.getBoundingClientRect();
            const atEdge = p.right <= card.left+1 || p.left >= card.right-1 || p.right <= innerWidth*.15 || p.left >= innerWidth*.85;
            const visible = p.left >= 0 && p.right <= innerWidth && p.top >= 0 && p.bottom <= innerHeight &&
              panels.every(b=>p.right<=b.left+1||p.left>=b.right-1||p.bottom<=b.top+1||p.top>=b.bottom-1);
            return { visitor:v.classList[1], atEdge, visible, pointer:getComputedStyle(v).pointerEvents };
          });
        });
      });
      assert.deepEqual(states, ['iw-fish','iw-seal','iw-stoat','iw-lemming'].map(visitor =>
        [{ visitor, atEdge:true, visible:true, pointer:'none' }]));
    } finally { await game.close(); }
  });
}


test('the live board does not blend its gaps with the animated background', async () => {
  const game = await Game.open(harness, { viewport: {width:390,height:844}, hasTouch:true });
  try {
    await game.startWith('penguin', 4);
    const running = await game.page.evaluate(() => {
      const scene = document.querySelector('.ice-scene');
      const cardStyle = getComputedStyle(document.querySelector('.card'));
      return {
        containment: getComputedStyle(scene).contain,
        card: cardStyle.backgroundColor, isolation: cardStyle.isolation,
        survivingSnow: [...scene.querySelectorAll('.snow-layer')].filter(item => getComputedStyle(item).display !== 'none').length,
        skyAnimated: document.querySelector('.ice-sky-night').getAnimations().length > 0,
        terrainAnimated: document.querySelector('.ice-terrain').getAnimations().length > 0,
      };
    });
    assert.deepEqual(running, { containment: 'strict', card: 'rgb(249, 252, 255)',
      isolation: 'isolate', survivingSnow: 1, skyAnimated: true, terrainAnimated: true });
  } finally { await game.close(); }
});


test('a rising animal does not leave a blank cell before its artwork arrives', async () => {
  const game = await Game.open(harness, { viewport: {width:390,height:844}, hasTouch:true });
  try {
    await game.queueRandom([holeRoll(4), SPECIES_ROLL.penguin]);
    const result = await game.page.evaluate(() => {
      const hole = document.querySelectorAll('.hole')[4];
      const floor = () => Number(getComputedStyle(hole,'::before').opacity);
      const idle = floor();
      document.querySelector('#modalBtn').click();
      const transitions = hole.getAnimations({subtree:true});
      transitions.forEach(a => a.pause());
      const samples = [0,24,60,150].map(time => {
        transitions.forEach(a => { a.currentTime = time; });
        return floor();
      });
      return { idle, samples };
    });
    assert.equal(result.idle, 1);
    assert.deepEqual(result.samples.slice(0,2), [1,1]);
    assert.ok(result.samples[2] > 0 && result.samples[2] < 1);
    assert.equal(result.samples[3], 0);
  } finally { await game.close(); }
});

test('the portrait inlet and window light share the existing camera, including when still', async () => {
  const harness = await startHarness();
  try {
    const portrait = await Game.open(harness, {
      viewport: {width: 390, height: 844}, hasTouch: true, reducedMotion: 'reduce',
    });
    const css = () => {
      const terrain = document.querySelector('.ice-terrain');
      const lake = terrain.querySelector('.ice-lake');
      const light = terrain.querySelector('.ice-reflection');
      return {
        terrain: getComputedStyle(lake).backgroundImage,
        illumination: getComputedStyle(light).backgroundImage,
        nightLight: getComputedStyle(light).opacity,
        lightMotion: getComputedStyle(light).transform,
        animations: terrain.getAnimations({subtree: true}).length,
      };
    };
    try {
      const state = await portrait.page.evaluate(css);
      assert.match(state.terrain, /terrain-portrait\.svg/);
      assert.match(state.illumination, /reflection-portrait\.svg/);
      assert.equal(state.nightLight, '0');
      assert.equal(state.lightMotion, 'none');
      assert.equal(state.animations, 0);
      const fetched = harness.server.requests.map(r => r.pathname);
      assert.ok(fetched.includes('/assets/ice-lake/terrain-portrait.svg'));
      assert.ok(!fetched.some(p => /\/ice-lake\/(mountains|lake|reflection)\.svg$/.test(p)));
    } finally {
      await portrait.close();
    }
    const landscape = await Game.open(harness, { viewport: {width: 844, height: 390}, hasTouch: true });
    try {
      const state = await landscape.page.evaluate(css);
      assert.match(state.terrain, /\/lake\.svg/);
      assert.match(state.illumination, /\/reflection\.svg/);
      assert.equal(state.lightMotion, 'none');
    } finally {
      await landscape.close();
    }
  } finally {
    await harness.close();
  }
});

test('the daytime disc is occluded throughout the visible moon and aurora interval', async () => {
  const game = await Game.open(harness, { viewport: {width:1440, height:810} });
  try {
    const visible = await game.page.evaluate(() => {
      const night = document.querySelector('.ice-sky-night');
      const aurora = document.querySelector('.ice-aurora');
      const clocks = [...night.getAnimations(), ...aurora.getAnimations()];
      clocks.forEach(a => a.pause());
      const state = time => {
        clocks.forEach(a => { a.currentTime = time; });
        return {
          occlusion: Number(getComputedStyle(night).opacity),
          moon: Number(getComputedStyle(aurora).opacity),
        };
      };
      const sky = [0, 6800, 11100, 16000, 18000].map(state);
      const mixedDiscs = Array.from({length:361}, (_,i) => state(i*50))
        .filter(({occlusion, moon}) => moon > .001 && occlusion < .999).length;
      return {sky, mixedDiscs};
    });
    assert.equal(visible.mixedDiscs, 0);
    assert.equal(visible.sky[1].moon, 0); // sunset is still warm, not a second moon
    assert.deepEqual(visible.sky[2], {occlusion:1, moon:1});
    assert.deepEqual(visible.sky[0], visible.sky[4]);
  } finally { await game.close(); }
});

test('near ice follows the bank faster than distant ice and wraps without a visible jump', async () => {
  const game = await Game.open(harness, { viewport: {width:1440, height:810} });
  try {
    const [a,b,left,right,end18,start18,end36,start36] = await game.page.evaluate(() => {
      const far = document.querySelector('.ice-floes');
      const near = document.querySelector('.ice-floes.second');
      const terrain = document.querySelector('.ice-terrain');
      const clocks = terrain.getAnimations({subtree:true});
      clocks.forEach(a => a.pause());
      const sample = e => {
        const style = getComputedStyle(e);
        const matrix = new DOMMatrixReadOnly(style.transform);
        const lateral = (style.translate || 'none').split(' ')[0];
        const bank = lateral === 'none' ? 0 : parseFloat(lateral) *
          (lateral.endsWith('%') ? e.offsetWidth / 100 : 1);
        return { y:matrix.m42, x:matrix.m41, scale:matrix.m11, opacity:Number(style.opacity), bank };
      };
      return [5200,6800,9000,27000,17970,18030,35970,36030].map(time => {
        clocks.forEach(a => { a.currentTime = time; });
        return { far:sample(far), near:sample(near), terrain:sample(terrain) };
      });
    });
    assert.equal(a.far.scale, 1);
    assert.equal(b.far.scale, 1);
    assert.ok(b.near.scale < 1.03 && b.near.scale > .985);
    assert.ok(b.near.y - a.near.y > 4 * (b.far.y - a.far.y));
    assert.ok(left.near.bank < left.far.bank && left.far.bank < 0 && left.terrain.x < 0);
    assert.ok(right.near.bank > right.far.bank && right.far.bank > 0 && right.terrain.x > 0);
    for (const [end,start] of [[end18,start18],[end36,start36]]) {
      assert.ok(end.far.opacity < .02 && start.far.opacity < .02);
      assert.ok(Math.abs(end.near.y-start.near.y) < 1);
      assert.ok(Math.abs(end.near.bank-start.near.bank) < 1);
      assert.ok(Math.abs(end.terrain.x-start.terrain.x) < 1);
    }
  } finally { await game.close(); }
});
for (const [width,height,hasTouch] of [[1440,810,false], [390,844,true]]) {
  test(`an immediate hit keeps the opening visible while its art is still below the tile at ${width}×${height}`, async () => {
    const game = await Game.open(harness, { viewport: {width,height}, hasTouch });
    try {
      await game.queueRandom([holeRoll(4), SPECIES_ROLL.penguin]);
      const immediate = await game.page.evaluate(() => {
        const hole = document.querySelectorAll('.hole')[4], mole = hole.querySelector('.mole');
        // Establish the resting style, start a real round, and set its rise to frame zero.
        const before = getComputedStyle(mole).bottom;
        document.querySelector('#modalBtn').click();
        for (const a of hole.getAnimations({subtree:true})) {
          a.pause(); a.currentTime=0;
        }
        const sprite = mole.querySelector('.sprite').getBoundingClientRect();
        const fraction = (hole.getBoundingClientRect().bottom - sprite.top) / sprite.height;
        hole.dispatchEvent(new PointerEvent('pointerdown', {bubbles:true, cancelable:true}));
        return { before, fraction, state: hole.dataset.state, bottom:getComputedStyle(mole).bottom };
      });
      assert.ok(immediate.fraction < .16, 'The fixture must hit before the artwork is on screen');
      assert.equal(immediate.state, 'pain');
      assert.equal(immediate.bottom, immediate.before, 'An early hit still locks the original sprite anchor');
      assert.equal(await game.number('#score'), 1, 'Early hits still count');
      const shade = () => game.page.evaluate(() => Number(getComputedStyle(document.querySelectorAll('.hole')[4],'::before').opacity));
      await game.settle();
      assert.equal(await shade(), 1, 'The opening remains while the hit sprite is hidden');
      await game.advance(220);
      assert.equal(await game.state(), 'sad');
      assert.equal(await shade(), 1, 'The same opening persists during its retreat');
      await game.advance(340);
      assert.equal(await shade(), 1, 'The reset slot retains its normal opening');
      game.assertNoErrors();
    } finally { await game.close(); }
  });
}

test('touch play uses one flake tile that advances exactly one repeat per loop', async () => {
  const game = await Game.open(harness, { viewport: {width:390,height:844}, hasTouch: true });
  try {
    await game.startWith('penguin', 4);
    const snow = await game.page.evaluate(() => {
      const visible = [...document.querySelectorAll('.ice-scene > .snow-layer')]
        .filter(s => getComputedStyle(s).display !== 'none');
      const layer = visible[0];
      const motion = layer.getAnimations()[0];
      motion.pause();
      const duration = motion.effect.getTiming().duration;
      const size = parseFloat(getComputedStyle(layer).backgroundSize);
      const translation = t => {
        motion.currentTime = t;
        return new DOMMatrixReadOnly(getComputedStyle(layer).transform).m42;
      };
      return {
        layers: visible.length, size, translationBeforeWrap: translation(duration -.01),
        translationAfterWrap: translation(duration+.01),
        tile: getComputedStyle(layer).backgroundImage,
      };
    });
    assert.equal(snow.layers, 1);
    assert.match(snow.tile, /snow-tile\.svg/);
    assert.ok(Math.abs(snow.translationBeforeWrap - snow.size) < .1);
    assert.ok(Math.abs(snow.translationAfterWrap) < .1);
  } finally { await game.close(); }
});

test('dawn and dusk swap palette only offscreen and leave the live board opaque', async () => {
  const game = await Game.open(harness, { viewport:{width:320,height:568}, hasTouch:true });
  try {
    await game.startWith('penguin', 4);
    const cards = await game.page.evaluate(() => {
      const twilight = document.querySelector('.ice-twilight');
      const motions = twilight.getAnimations();
      const card = document.querySelector('.card');
      motions.forEach(motion => motion.pause());
      return [6800,11519,11520,11521,15840,17970,18030].map(time => {
        motions.forEach(motion => { motion.currentTime = time; });
        // Exercise the same resync path the page takes when a tab returns.
        document.dispatchEvent(new Event('visibilitychange'));
        const style = getComputedStyle(twilight);
        return {
          wash:style.backgroundImage,
          level:Number(style.opacity),
          gameBackground:getComputedStyle(card).backgroundColor,
          zoom:visualViewport.scale,
          width:card.getBoundingClientRect().width,
        };
      });
    });
    const [dusk,beforeSwitch,switchAt,afterSwitch,dawn,end,loop] = cards;
    assert.notEqual(dusk.wash,dawn.wash);
    assert.equal(beforeSwitch.wash,dusk.wash);
    assert.equal(switchAt.wash,dawn.wash);
    assert.equal(afterSwitch.wash,dawn.wash);
    assert.equal(loop.wash,dusk.wash);
    assert.ok(dusk.level > .90 && dawn.level > .90);
    assert.ok([beforeSwitch,switchAt,afterSwitch,end,loop].every(frame => frame.level < .001));
    for (const frame of cards) {
      assert.equal(frame.gameBackground,'rgb(249, 252, 255)');
      assert.equal(frame.zoom,1);
      assert.equal(frame.width,dusk.width);
    }
  } finally { await game.close(); }
});

test('scenery visibility resync and reduced motion do not wake an outdated twilight palette', async () => {
  const game = await Game.open(harness, { viewport:{width:390,height:844}, hasTouch:true });
  try {
    const lifecycle = await game.page.evaluate(() => {
      const twilight = document.querySelector('.ice-twilight');
      const fade = twilight.getAnimations()[0];
      const snapshot = () => ({ dawn:twilight.hasAttribute('data-dawn'),
        css:getComputedStyle(twilight).animationPlayState });
      const show = hidden => {
        Object.defineProperty(document,'hidden',{value:hidden,configurable:true});
        document.dispatchEvent(new Event('visibilitychange'));
      };
      try {
        fade.currentTime = 11450;
        show(true);
        const hidden = snapshot();
        fade.currentTime = 11750;
        const stillHidden = snapshot();
        show(false);
        return {hidden, stillHidden, shown:snapshot()};
      } finally {
        delete document.hidden;
      }
    });
    assert.deepEqual(lifecycle.hidden,{dawn:false,css:'paused'});
    assert.deepEqual(lifecycle.stillHidden,lifecycle.hidden);
    assert.deepEqual(lifecycle.shown,{dawn:true,css:'running'});
    await game.page.emulateMedia({reducedMotion:'reduce'});
    await game.page.waitForFunction(() => {
      const layer = document.querySelector('.ice-twilight');
      return !layer.hasAttribute('data-dawn') && layer.getAnimations().length === 0;
    });
  } finally { await game.close(); }
});

test('only the water visitors use open ice while the shore visitors use snow', async () => {
  const game = await Game.open(harness, { viewport:{width:390,height:844}, hasTouch:true });
  try {
    const visitor = await game.page.evaluate(() => ['fish','seal','stoat','lemming'].map(type => {
      const item = document.querySelector(`.iw-${type}`);
      return { ice: new URL(getComputedStyle(item,'::before').backgroundImage.split('"')[1]).pathname,
        lip: getComputedStyle(item,'::after').pointerEvents };
    }));
    assert.deepEqual(visitor, ['ice','ice','snowbank','snowbank'].map(material => ({
      ice:`/assets/ice-lake/visitor-${material}.svg`,
      lip:'none',
    })));
  } finally { await game.close(); }
});
