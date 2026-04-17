## 背景 (Context)

目前的專案是一個基於 Python 的車輛派遣 CLI。我們現在需要新增一個網頁前端介面。這將涉及專案結構的重新配置，以支援現代網頁開發工具鏈。

## 目標 / 非目標 (Goals / Non-Goals)

**目標:**
- 使用 Vue 3 和 JavaScript 建立回應式網頁介面。
- 透過 `npm` 管理前端依賴。
- 建立簡易的後端 API 端點以供前端呼叫。
- 讓專案可以使用 `npm run` 指令啟動。

**非目標:**
- 實施複雜的使用者權限控管或單一登入。
- 使用 TypeScript (目前指定使用 JavaScript)。
- 建立完全獨立的分離式微服務架構。

## 決策 (Decisions)

- **前端框架**: 選擇 Vue 3 (Composition API)。理由：輕量且易於與現有邏輯整合。
- **建構工具**: 使用 Vite。理由：極速的熱重載與簡單的配置。
- **後端整合**: 引入 Flask 或 FastAPI 作為 Python 後端 API。理由：易於將現有的 `VehicleManager` 邏輯封裝為 RESTful API。
- **執行入口**: 在 `package.json` 中配置 `dev` 指令同時啟動前端與後端。

## 風險 / 權衡 (Risks / Trade-offs)

- **[風險]** 跨來源資源共用 (CORS) 議題。 → **[緩解]** 在後端實施 CORS 中間件。
- **[風險]** 環境配置複雜化。 → **[緩解]** 在 `tasks.md` 中詳細規劃步驟並提供一鍵啟動腳本。
