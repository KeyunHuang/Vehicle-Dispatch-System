# 車輛派遣系統 (Vehicle Dispatch System) 專案歷程

本專案是一個從零開始構建的車輛管理與派遣系統，旨在提供本地化的租賃車隊追蹤與統計功能。透過三次主要的 OpenSpec 迭代，系統從基礎的命令列工具進化為具備現代化網頁介面與統計儀表板的完整應用程式。

---

## 專案架構演進

### 初始架構：本地命令列工具 (CLI Based)
**版本：v1.0 (Iteration: vehicle-dispatch-system)**

一開始的系統設計為純本地 Python 應用程式，專注於核心業務邏輯的實施。

*   **技術棧**：Python 3, JSON 檔案存儲, `unittest`。
*   **系統架構**：
    *   **Data Layer**: 使用 `storage.py` 直接操作 `vehicles.json` 與 `dispatches.json`。
    *   **Logic Layer**: `VehicleManager` 負責車輛增刪，`DispatchManager` 負責派遣流程與可用性檢查。
    *   **Interface**: `cli.py` 提供終端機互動指令。
*   **新增功能**：
    *   建立與列出可租賃車輛。
    *   開始與結束車輛派遣任務。
    *   檢查特定車輛的即時可用性。
*   **改善點**：解決了手動記錄車隊狀況的不便，初步建立資料結構化的管理方式。

---

### 第二次迭代：網頁介面轉型 (Web-UI Transformation)
**版本：v2.0 (Iteration: web-ui-vue3)**

為了提升易用性，系統從終端機介面轉移至瀏覽器，並引入了現代化的前端開發流程。

*   **技術變化**：
    *   **前端**: Vue 3 (Composition API) + Vite。
    *   **後端**: 引入 Flask 作為 Python 邏輯與網頁前端之間的 API 橋樑。
    *   **管理**: 使用 `npm` 管理依賴，並配置 `concurrently` 同時啟動前後端。
*   **系統架構**：
    ```
    Browser (Vue 3) <--> REST API (Flask) <--> Business Logic (Python) <--> JSON Storage
    ```
*   **新增功能**：
    *   具備圖形介面的車輛清單與狀態展示。
    *   透過網頁表單新增車輛。
    *   點擊式開始/結束派遣按鈕，並即時反應在介面上。
*   **改善點**：大幅降低操作門檻，透過 Vite 代理與 Flask 整合，實現了「一鍵啟動 (`npm run dev`)」的開發環境。

---

### 第三次迭代：統計分析儀表板 (Stats Dashboard)
**版本：v3.0 (Iteration: stats-dashboard)**

在具備基礎操作功能後，系統進一步強化了資料彙整與視覺化分析能力。

*   **技術變化**：
    *   **API**: 在 Flask 中新增了專屬的彙整介面 `/api/stats`。
    *   **前端**: 在 Vue 中使用 CSS Flexbox 實施回應式統計卡片。
*   **系統架構**：
    *   後端新增了一個「資料彙整層 (Aggregation Layer)」，用於在返回 API 前遍歷 JSON 資料庫進行數值計算。
*   **新增功能**：
    *   **即時統計卡片**：展示總車輛數、可用車輛數、已租用車輛數。
    *   **派遣次數統計**：追蹤系統自運作以來的總派遣次數。
    *   **自動同步**：任何派遣操作（新增、開始、結束）均會觸發統計數據的自動刷新。
*   **改善點**：讓管理者能在一秒鐘內掌握整個車隊的稼動率，從單純的「記錄工具」轉向「決策支援工具」。

---

## 快速啟動

1. **安裝環境**：
   ```bash
   npm install
   python3 -m venv venv
   source venv/bin/activate
   pip install flask flask-cors
   ```

2. **啟動專案**：
   ```bash
   npm run dev
   ```
   *   前端介面：`http://localhost:5173`
   *   後端 API：`http://localhost:5000`

---

## 未來展望 (Next Steps)
- [ ] 實施使用者登入系統與權限管理。
- [ ] 增加歷史派遣趨勢圖表（如長條圖或折線圖）。
- [ ] 支援車輛保養提醒功能。
