## 為什麼 (Why)

目前的車輛派遣系統僅限於本地命令列介面使用。為了提高易用性並觸及更多使用者，我們需要建立一個基於網頁的圖形介面。

## 變更內容 (What Changes)

- **前端框架轉換**: 使用 Vue 3 和 JavaScript 建立全新的網頁介面。
- **專案結構重組**: 將專案配置為支援 npm 管理，並可透過 `npm run` 指令執行。
- **Web 功能實施**: 在瀏覽器中實現車輛管理與派遣的核心功能。

## 功能能力 (Capabilities)

### 新功能 (New Capabilities)
- `web-vehicle-interface`: 在瀏覽器中展示並操作車輛資料。
- `web-dispatch-interface`: 在瀏覽器中開始與結束車輛派遣。

### 修改的功能 (Modified Capabilities)
- 無 (現有的 `vehicle-management` 與 `dispatch-management` 規格將作為後端邏輯的基礎，不涉及行為變更)。

## 影響 (Impact)

- **前端依賴**: 新增 Vue 3、Vite 或 Webpack 等開發依賴。
- **API 整合**: 需要在 Python 後端與前端 Vue 應用程式之間建立連接。
- **執行方式**: 專案將改為由 `npm` 管理並透過 `npm run` 啟動。
