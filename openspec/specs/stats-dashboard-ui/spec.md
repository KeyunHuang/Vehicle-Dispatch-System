## ADDED Requirements

### 需求：統計卡片顯示 (Statistics cards display)
系統應在網頁介面以數值卡片形式展示核心統計資訊。

#### 場景：開啟儀表板 (Open dashboard)
- **當 (WHEN)** 使用者開啟儀表板頁面時
- **則 (THEN)** 系統應請求統計 API 並在網頁頂部顯示「總車輛數」、「可用數」、「已租用數」的卡片，且數值與 API 一致

### 需求：統計數據更新 (Statistics update)
統計數據應在新增車輛或變更派遣狀態後反映最新數值。

#### 場景：執行派遣後更新數據 (Update stats after dispatch)
- **當 (WHEN)** 使用者完成一項派遣操作（開始或結束）並回到儀表板時
- **則 (THEN)** 系統應重新整理統計數據卡片以反映最新狀態
