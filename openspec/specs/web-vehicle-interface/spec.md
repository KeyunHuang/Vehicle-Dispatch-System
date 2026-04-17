## ADDED Requirements

### 需求：車輛清單顯示 (Vehicle list display)
系統應提供一個網頁介面，列出所有可租用車輛及其目前狀態。

#### 場景：車輛清單獲取 (Successful vehicle list retrieval)
- **當 (WHEN)** 使用者開啟車輛管理網頁時
- **則 (THEN)** 系統應向後端請求車輛資料，並在頁面中列出每輛車的品牌、型號、車牌與狀態

### 需求：在網頁介面新增車輛 (Add vehicle via web interface)
系統應允許使用者透過網頁表單輸入車輛資訊並新增至資料庫。

#### 場景：成功透過網頁新增車輛 (Successful vehicle addition via form)
- **當 (WHEN)** 使用者在表單中輸入有效的品牌、型號、車牌並點選「新增」時
- **則 (THEN)** 系統應將資料傳送至後端，並在新增成功後重新整理車輛清單
