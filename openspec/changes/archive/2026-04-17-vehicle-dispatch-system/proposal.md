## 為什麼 (Why)

提供一個本地車輛派遣系統，可以實現租賃車隊的高效管理，追蹤車輛可用性並記錄使用歷史。這解決了手動追蹤的問題，並為處理車輛租賃提供了結構化的方式。

## 變更內容 (What Changes)

- **車輛管理 (Vehicle Management)**：能夠建立和管理本地的租賃車輛資料庫。
- **派遣生命週期 (Dispatch Lifecycle)**：實施開始和結束車輛派遣的工作流程。
- **可用性追蹤 (Availability Tracking)**：根據活動的派遣情況自動更新車輛狀態。

## 功能能力 (Capabilities)

### 新功能 (New Capabilities)
- `vehicle-management`: 建立、列出、更新和移除可租賃車輛。
- `dispatch-management`: 為特定車輛開始派遣，並在歸還時結束派遣。

### 修改的功能 (Modified Capabilities)
- 無

## 影響 (Impact)

- **資料模型 (Data Models)**：車輛和派遣記錄的新結構。
- **邏輯 (Logic)**：用於驗證車輛可用性和計算使用時長的新業務邏輯。
- **介面 (Interface)**：用於與系統互動的新命令列或 API 端點。
