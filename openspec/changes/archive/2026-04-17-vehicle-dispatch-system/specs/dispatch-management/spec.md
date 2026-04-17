## 新增需求 (ADDED Requirements)

### 需求：開始車輛派遣 (Start a vehicle dispatch)
系統應允許使用者為一輛可用的車輛開始派遣。

#### 場景：為可用車輛開始派遣 (Start dispatch for an available vehicle)
- **當 (WHEN)** 使用者提供狀態為 "available" 的車輛 ID 時
- **則 (THEN)** 系統應建立一個新的派遣記錄，並將車輛狀態更新為 "rented"

#### 場景：無法派遣不可用的車輛 (Fail to dispatch an unavailable vehicle)
- **當 (WHEN)** 使用者嘗試派遣一輛已經是 "rented" 的車輛時
- **則 (THEN)** 系統應拒絕請求並提示錯誤

### 需求：結束車輛派遣 (End a vehicle dispatch)
系統應允許使用者結束目前進行中的車輛派遣。

#### 場景：結束進行中的派遣 (End an active dispatch)
- **當 (WHEN)** 使用者提供目前正處於活動狀態的派遣 ID 時
- **則 (THEN)** 系統應將該派遣標記為 "ended"，並將車輛狀態更新回 "available"

### 需求：檢查車輛可用性 (Check vehicle availability)
系統應允許使用者檢查特定車輛是否可供租用。

#### 場景：檢查已租用車輛的可用性 (Check availability of a rented vehicle)
- **當 (WHEN)** 使用者檢查目前狀態為 "rented" 的車輛可用性時
- **則 (THEN)** 系統應返回 "unavailable"
