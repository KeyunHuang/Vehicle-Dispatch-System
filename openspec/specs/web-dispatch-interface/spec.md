## ADDED Requirements

### 需求：在網頁介面開始派遣 (Start dispatch via web interface)
系統應允許使用者在網頁介面上為選定的可用車輛發起派遣。

#### 場景：在網頁發起派遣 (Start dispatch successfully from web UI)
- **當 (WHEN)** 使用者在「可用車輛」清單中點選車輛並點選「開始派遣」時
- **則 (THEN)** 系統應在後端建立派遣記錄，並將該車輛在網頁上的狀態更新為「已租用」

### 需求：在網頁介面結束派遣 (End dispatch via web interface)
系統應允許使用者在網頁介面上結束進行中的車輛派遣。

#### 場景：在網頁結束派遣 (End active dispatch from web UI)
- **當 (WHEN)** 使用者在「進行中派遣」清單中點選派遣記錄並點選「結束派遣」時
- **則 (THEN)** 系統應在後端標記派遣結束，並將該車輛在網頁上的狀態更新回「可用」
