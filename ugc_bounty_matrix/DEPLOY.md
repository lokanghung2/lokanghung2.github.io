# Web Server 部署指南 (ugc_bounty_matrix)

本目錄是由 `core/skills/build-docs-portal` 自動打包產生之完整獨立靜態 Web 站點。
全目錄無外部建置依賴，可直接整包複製至任何 HTTP Web Server。

## 網站入口結構
* **`index.html`**：首頁入口（若專案提供 `executive_brief.html`，則為一頁式戰略總覽簡報；否則為全案知識庫）。
* **`docs.html`**：全案商業戰略定位知識庫附錄（含全文即時搜尋、商業邏輯排序目錄、Mermaid 雙層向量縮放檢視）。
* **`store.html`**：面向真實消費者的品牌高轉化電商落地頁（0% 定位理論黑話，含購物車與互動檢驗台）。

## 一鍵複製到伺服器範例

### 1. Nginx 伺服器
```nginx
server {
    listen 80;
    server_name ugc_bounty_matrix.example.com;
    root /var/www/ugc_bounty_matrix;
    index index.html store.html;

    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

### 2. SCP / RSYNC 遠端部署指令
```bash
rsync -avz --delete ./ user@your-server-ip:/var/www/ugc_bounty_matrix/
```

### 3. GitHub Pages
直接將此目錄內容推播至儲存庫之 `gh-pages` 分支或主分支的 `/docs` 目錄即可開箱即用！
