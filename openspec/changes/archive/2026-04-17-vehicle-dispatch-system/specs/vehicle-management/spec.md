## 新增需求 (ADDED Requirements)

### 需求：建立可租賃車輛 (Create a rentable vehicle)
系統應允許使用者使用唯一 ID、品牌、型號和車牌號碼建立新的車輛記錄。

#### 場景：成功建立車輛 (Successful vehicle creation)
- **當 (WHEN)** 使用者提供品牌、型號和車牌時
- **則 (THEN)** 系統應建立一個新的車輛記錄並返回其唯一 ID

### 需求：列出所有可租賃車輛 (List all rentable vehicles)
系統應允許使用者檢索系統中目前所有車輛的列表，包括其品牌、型號、車牌和目前狀態。

#### 場景：列出所有車輛 (List all vehicles)
- **當 (WHEN)** 使用者請求所有車輛的列表時
- **則 (THEN)** 系統應返回一個包含所有現有車輛記錄的列表

### 需求：更新車輛狀態 (Update vehicle status)
系統應允許更新車輛的狀態（例如，從 "available" 更新為 "rented"）。

#### 場景：將狀態更新為已租用 (Update status to rented)
- **當 (WHEN)** 車輛被派遣時
- **則 (THEN)** 系統應將車輛狀態設置為 "rented"
