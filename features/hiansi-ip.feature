Feature: 顯示使用者ê IP

Scenario: 顯示 nginx-proxy 看著ê IP
  Given nginx-proxy 傳來ê X-Forwarded-For 是 "168.95.1.1"
  When 使用者開頭頁
  Then 標題是 "意傳科技 IP 查詢服務"
  And 內容是 "你ê IP是168.95.1.1，請kā IP傳hōo意傳科技ê人員。"

Scenario: 使用者家己寫假 IP，猶原顯示 nginx-proxy 看著ê IP
  Given nginx-proxy 傳來ê X-Forwarded-For 是 "198.51.100.7, 168.95.1.1"
  When 使用者開頭頁
  Then 內容是 "你ê IP是168.95.1.1，請kā IP傳hōo意傳科技ê人員。"

Scenario: 瀏覽器袂使快取，無會看著舊ê IP
  When 使用者開頭頁
  Then Cache-Control 是 "no-store"

Scenario: 搜尋引擎袂使收錄
  When 使用者開頭頁
  Then robots 設定是 "noindex, nofollow"

Scenario: 複製 button kan-na 複製 IP
  Given nginx-proxy 傳來ê X-Forwarded-For 是 "168.95.1.1"
  When 使用者開頭頁
  Then 有 "Kā IP khok--lo̍h-lâi" button
  And button 欲複製ê內容是 "168.95.1.1"

Scenario: 無其他網頁
  When 使用者開 "/admin/"
  Then HTTP 狀態碼是 404

Scenario Outline: 色水對比合 WCAG AA
  When 使用者開頭頁
  Then <模式>模式 "<字>" khǹg tī "<底>" 頂懸，對比上少 4.5

Examples:
  | 模式 | 字        | 底     |
  | 淺色 | text      | card   |
  | 淺色 | on-accent | accent |
  | 深色 | text      | card   |
  | 深色 | on-accent | accent |
