# LINE 群組排程提醒工具

在 Raspberry Pi 上執行的提醒工具。使用者在瀏覽器選擇日期、輸入提醒內容，系統到期後會透過 LINE Notify 將訊息發送到班級 LINE 群組。

> **專案狀態**：LINE Notify 已停止服務。此 repo 保留原始實作與部署紀錄，原版目前無法發送 LINE 通知。

## 開發動機

上學時，我和同學偶爾會忘記隔天的考試範圍，或忘了帶游泳課要用的裝備。我想讓同學在平常就會看的 LINE 群組收到提醒，因此做了一個能從網頁預先排程的工具。根據當時的使用紀錄，截至高三上學期，共發送 **88 次班級提醒**。

## 主要功能

- **新增提醒**：在網頁選擇日期並輸入訊息。
- **管理排程**：查看待發送的提醒，並刪除不再需要的項目。
- **發送通知**：APScheduler 每分鐘檢查日期與時間，符合條件時，透過 LINE Notify API 發送群組訊息。

## 技術與架構

| 用途 | 技術 |
| --- | --- |
| 後端與網頁介面 | Python、Flask、HTML、CSS |
| 背景排程 | APScheduler |
| 通知整合 | Requests、LINE Notify API |
| 執行環境與對外連線 | Raspberry Pi、Cloudflare Tunnel |

瀏覽器透過 Cloudflare Tunnel 存取 Raspberry Pi 上的 Flask 網頁。Flask 處理表單與排程清單，APScheduler 在背景檢查待發送的提醒。

## 部署經驗

最初嘗試用 Nginx 搭配 Gunicorn 部署 Flask，但在測試時未能穩定發出排程通知，當時也未確認根因。後來改成在 Raspberry Pi 上直接執行 Flask 應用程式，並透過 Cloudflare Tunnel 提供網頁存取。這個配置成功用於班級提醒。

## 目前限制與後續方向

- **通知服務**：原版依賴已停用的 LINE Notify，後續可評估改用 LINE Messaging API。
- **資料儲存**：排程目前存在記憶體，程式重啟後會清空。後續可用 SQLite 保存提醒。
