# 雪地敲敲樂 · Whackamole Polarbear

![極光下的冰湖：北極熊拉著小雪橇，海豹和魚在冰洞相遇，白鼬與雪地旅鼠探頭。](./docs/images/polar-life-banner.webp)

[![Verify game](https://github.com/xdxd-lab/whackamole_polarbear/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/xdxd-lab/whackamole_polarbear/actions/workflows/verify.yml)

**[開始遊戲（GitHub Pages）](https://xdxd-lab.github.io/whackamole_polarbear/)**

使用瀏覽器即可遊玩，不需要下載或安裝。手機可觸控操作，電腦可使用滑鼠。

## 目前版本

- **V25（25.0.1，2026-11-16）**：下一隻出現的時間點加入小幅隨機（最多早或晚 12%），比較不會抓到固定節奏；每隻可以敲的時間不變，三個難度的最高分都保留。高手每三波有一波同時出現兩隻（第二隻晚 0.2 秒、不在相鄰的洞），一局的動物多約兩成；悠閒、普通不變。三個難度可以敲的時間都比 V22 多兩成，最高分都保留。三個難度的速度明顯不同：悠閒最慢、高手最快（敲中之後下一隻也來得更快）。點擊效果改為半透明的「魔法小鎚」光圈與星點。每個難度各有自己的最高分；遊戲中改難度立即生效，該局變成不計入紀錄的練習局。切換分頁時遊戲暫停，回來按「繼續」接著玩；計分與每局 30 秒不變，原有的最高分保留為「普通」的紀錄。背景音樂四首每局輪流（Happy、Snowfall、Clappy、Snow Theme）；不支援 AVIF 的舊裝置也能顯示角色。
- 各版變更：[CHANGELOG.md](./CHANGELOG.md)　版號規則：[docs/VERSIONING.md](./docs/VERSIONING.md)
- 遊戲入口：[index.html](./index.html)
- 正式角色素材（沿用 V16，未更動圖片）：[assets/v16-20260909/](./assets/v16-20260909/)
- 背景音樂（CC0）：[assets/music-20261110/](./assets/music-20261110/)、[assets/music-20261111/](./assets/music-20261111/)、[assets/music-20261112/](./assets/music-20261112/)，來源與作者見[音樂來源](#音樂來源)與 [CREDITS.md](./CREDITS.md)
- 原始碼 Repository：[xdxd-lab/whackamole_polarbear](https://github.com/xdxd-lab/whackamole_polarbear)

## 遊戲規則

每局 30 秒，可選擇「悠閒」、「普通」或「高手」難度；高手每三波會有一波同時出現兩隻；下一隻出現的時間點會有一點隨機。敲到企鵝得 1 分，北極狐得 3 分；誤敲北極熊扣 2 分並中斷連擊，漏掉企鵝或北極狐也會中斷連擊；每連擊 5 次多得 1 分。最高分儲存在遊玩裝置的瀏覽器中。

> **注意：** GitHub Pages 是線上遊玩網址。單獨下載 `index.html` 並非完整離線版，因為遊戲還需要同一 Repository 中的角色圖片素材。

## 音樂來源

四首背景音樂都以 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.zh_TW) 釋出，取自 OpenGameArt.org，謝謝四位作者：

| 曲目 | 作者 | 授權 |
|---|---|---|
| [Happy synths loop with slight christmas feeling](https://opengameart.org/content/happy-synths-loop-with-slight-christmas-feeling) | 3xBlast | CC0 |
| [Snowfall](https://opengameart.org/content/snowfall) | Kistol | CC0 |
| [Happy Clappy Loop](https://opengameart.org/content/happy-clappy-loop) | OwlishMedia | CC0 |
| [Snow Theme](https://opengameart.org/content/snow-theme) | Cleyton Kauffman | CC0 |

每局輪流播放一首。各首在遊戲中的用途與處理方式見 [CREDITS.md](./CREDITS.md)；檔案清單與雜湊在 [deployment/music.json](./deployment/music.json)，處理用的程式在 [scripts/music/](./scripts/music/)。

## 自動化驗證

每次推送至 `main`、提出 Pull Request 或手動執行時，GitHub Actions 會在 Chromium、Firefox、WebKit 三種瀏覽器各跑一次下列檢查（突變檢查只在 Chromium，分 5 組平行執行）。8 個工作全部通過才能合併到 `main`。測試只觀察玩家看得到的結果（畫面、音效、震動、儲存的最高分），所以整理或搬動程式碼不會誤判。

| 檢查 | 內容 |
|---|---|
| 素材核對 | 三張正式 AVIF 的路徑、大小、SHA-256、尺寸與 15 個角色狀態的解碼；音樂檔的路徑、大小與 SHA-256；真實計時下的啟動冒煙測試 |
| 音樂 | 按開始才播放、每局換一首、跟著音效開關、隨回合結束、切走分頁時暫停（包括聲音還在啟動時），以及音樂載不到時遊戲照常 |
| 規則測試 | 分數、連擊、機率、三種難度的毫秒時序、30 秒、BEST_KEY、音效與輸入 |
| 整局重播 | 固定時鐘與亂數重播五局，逐行比對 V18 的錄製結果 |
| 畫面狀態 | 三種角色 × 五種狀態 × 三種視窗的計算後樣式與顯示影格 |
| 版面 | 16 種螢幕尺寸下，每個控制項都在畫面內且點得到；頁面不需捲動 |
| 舊裝置 | 不支援 AVIF 時改用 WebP 或 PNG；圖片損毀或無法解碼時停下並顯示訊息 |
| 突變檢查 | 故意改壞規則確認測試會失敗，並確認等價重構不會誤判 |
| 版號一致 | 頁面、README 與 CHANGELOG 寫的版號與日期必須相同 |

每次執行還會為各螢幕尺寸拍下截圖，連同檢查報告存成該次執行的產出，供審查版面改動時查看。

本機執行（`node` 需為 22 以上；完整說明見 [CONTRIBUTING.md](./CONTRIBUTING.md)）：

```sh
npm install --no-package-lock
npx playwright install chromium
npm test                # 等同 node scripts/verify-assets.mjs
node scripts/mutation-check.mjs --strict --only "penguin +1 becomes +5"   # 突變檢查很重，本機一次只跑一項
```

確定要變更行為時，才用 `UPDATE_GOLDEN=1 node --test "tests/**/*.test.mjs"` 更新錄製檔。

## 文件

| 文件 | 內容 |
|---|---|
| [CHANGELOG.md](./CHANGELOG.md) | 每一版玩家感受得到的變更 |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | 怎麼在本機執行檢查、怎麼送出改動 |
| [docs/ENGINEERING.md](./docs/ENGINEERING.md) | 工程筆記：測試策略、突變檢查、三種瀏覽器、CI、發布流程、素材授權，以及踩過的坑 |
| [docs/VERSIONING.md](./docs/VERSIONING.md) | 版號規則與發版步驟 |
| [CREDITS.md](./CREDITS.md) | 素材來源、作者與授權，以及對原作做的處理 |
| [scripts/music/README.md](./scripts/music/README.md) | 背景音樂的處理方式與音量校正 |

## 授權

這個 repository 沒有附授權條款（沒有 LICENSE 檔）。

- **程式碼與角色圖：保留所有權利，不開放重用。** 可以在 GitHub 上瀏覽，也可以玩線上的遊戲；複製、修改、再散布或用在其他專案之前，請先開 issue 取得同意。
- **背景音樂：CC0。** 音樂是各作者以 CC0 釋出的作品，不受上面的限制；曲名、作者與來源見 [CREDITS.md](./CREDITS.md)。

## 相關連結

- [驗證工作流程](./.github/workflows/verify.yml)
- [素材核對程式](./scripts/verify-assets.mjs)
- [測試](./tests/)
- [GitHub Actions](https://github.com/xdxd-lab/whackamole_polarbear/actions/workflows/verify.yml)
