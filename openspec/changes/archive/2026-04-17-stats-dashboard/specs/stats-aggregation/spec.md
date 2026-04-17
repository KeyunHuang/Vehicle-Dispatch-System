## ADDED Requirements

### 需求：統計數據獲取 (Statistics retrieval)
系統應計算並提供車隊整體狀態的統計摘要，包含車輛總數、可用車輛數、已租用車輛數與總派遣次數。

#### 場景：獲取最新統計數據 (Get current statistics)
- **當 (WHEN)** 使用者或前端請求統計摘要時
- **則 (THEN)** 系統應遍歷車輛與派遣記錄，並返回包含 `{total_vehicles, available_vehicles, rented_vehicles, total_dispatches}` 的 JSON 物件
