# ASE Strategic Map V2
解壓後將本目錄內容（含 .github）上傳至獨立 GitHub repository 的 main 分支。Settings → Pages → Source 選 GitHub Actions；Actions → Daily ASE intelligence → Run workflow。每天台灣時間 08:30 收集 Google News RSS 公開搜尋線索，GitHub 排程可能延遲。無需 OpenAI API。RSS 非全網爬取，不保證涵蓋全部官網公告；新聞標題明確出現廠名才列入廠區詳情，其他仍留首頁。人工新增廠區僅存本機，不會自動加入伺服器搜尋清單；要加入每日搜尋可編輯 data/plants.json。人工資料可匯出與匯入，不上傳 GitHub、不跨裝置同步。公開網站不得放客戶機密。使用者提供 K61 路竹、K71 台南南科，其他歷史清冊未必反映現況。遠端部署與 RSS 連線尚未測試。
本機預覽：python -m http.server 8000。
