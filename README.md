[README.md](https://github.com/user-attachments/files/35913581/README.md)
# ASE Strategic Map V1
獨立 GitHub Pages 網站。解壓縮後將所有檔案（包括 .github 隱藏目錄）上傳到新的 repository；Settings → Pages → Deploy from a branch → main / root；Actions → Weekly ASE intelligence → Run workflow。每週一台灣時間 08:30 排程，GitHub 可能延遲。若 Pages 未隨 bot commit 更新，可改用 Pages 官方 Actions 部署流程或手動重新部署。
本機預覽：在目錄執行 python -m http.server 8000，瀏覽 localhost:8000。
資料：data/plants.json 為人工核對的初始資料，新增廠區直接加入 JSON。歷史清冊不代表現行營運。collect.py 抓取公開 RSS 線索，不自動將新聞改寫成事實；不需 API key。私人追蹤只存瀏覽器 localStorage，匯出備份；不提供跨裝置同步或登入。不要將內部機密寫入公開 repository。尚未測試 GitHub 遠端部署或 RSS 實際連線。
