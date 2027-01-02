# 建構電腦操作代理 (CUA)

電腦操作代理可以像人一樣與網站互動：開啟瀏覽器、檢視頁面，並根據所見內容採取下一個最合適的行動。在本課程中，你將建立一個瀏覽器自動化代理，用來搜尋 Airbnb、擷取結構化的房源資料，並找出斯德哥爾摩最便宜的住宿。

本課程結合 Browser-Use 進行 AI 導航、使用 Playwright 和 Chrome DevTools Protocol (CDP) 控制瀏覽器、使用 Azure OpenAI 進行支援視覺的推理，以及使用 Pydantic 進行結構化擷取。

## 簡介

本課程將涵蓋：

- 了解在哪些情況下，電腦操作代理比僅使用 API 的自動化方式更合適
- 結合 Browser-Use、Playwright 和 CDP，以可靠地管理瀏覽器生命週期
- 使用 Azure OpenAI 視覺功能和 Pydantic 結構化輸出，從動態網頁擷取房源資料
- 決定採用代理優先、執行器優先，還是混合式瀏覽器自動化工作流程

## 學習目標

完成本課程後，你將了解如何：

- 設定 Browser-Use、Azure OpenAI 和 Playwright
- 建立瀏覽器自動化工作流程，瀏覽真實網站並處理動態 UI 元素
- 從可見的頁面內容擷取具型別的結果，並將其用於後續業務邏輯
- 根據瀏覽器任務的可預測程度，在代理模式和執行器模式之間作出選擇

## 程式碼範例

本課程包含一個 Notebook 教學：

- [15-browser-user.ipynb](./15-browser-user.ipynb)：透過 CDP 啟動 Chrome 工作階段、搜尋 Airbnb 上的斯德哥爾摩房源、使用 Browser-Use 視覺功能擷取價格，並以結構化資料形式傳回最便宜的選項。

## 先決條件

- Python 3.12+
- 已在環境中設定 Azure OpenAI 部署
- 本機已安裝 Chrome 或 Chromium
- 已安裝 Playwright 依賴項
- 具備 async Python 的基本知識

## 設定

安裝 Notebook 中使用的套件：

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

設定 Notebook 使用的 Azure OpenAI 環境變數：

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## 架構概覽

本 Notebook 示範混合式瀏覽器自動化工作流程：

1. Chrome 會在啟用 CDP 的情況下啟動，讓 Playwright 和 Browser-Use 都能共用同一個瀏覽器工作階段。
2. Browser-Use 代理會處理開放式導航任務，例如開啟 Airbnb、關閉彈出視窗，以及搜尋斯德哥爾摩。
3. 使用結構化的 Pydantic 結構描述檢查目前頁面，以擷取房源標題、每晚價格、評分和 URL。
4. Python 邏輯會比較擷取的房源，並標示最便宜的結果。

此方法保留了 Browser-Use 擅長的彈性視覺推理，同時在需要時提供確定性的瀏覽器控制。

## 重點摘要與最佳實務

### 何時使用代理或執行器

| 情境 | 使用代理 | 使用執行器 |
|----------|-----------|-----------|
| 動態版面配置 | 是，AI 能適應頁面變化 | 否，脆弱的選取器可能失效 |
| 已知結構 | 否，代理比直接控制慢 | 是，快速而精準 |
| 尋找元素 | 是，自然語言效果良好 | 否，需要精確的選取器 |
| 時間控制 | 否，可預測性較低 | 是，可完全控制等待和重試 |
| 複雜工作流程 | 是，能處理意料之外的 UI 狀態 | 否，需要明確設定分支 |

### Browser-Use 最佳實務

1. 先使用代理進行探索和動態導航。
2. 當互動變得可預測時，改用直接頁面控制。
3. 使用結構化輸出模型，確保擷取的資料經過驗證且型別安全。
4. 在會觸發可見 UI 變更的操作後，策略性地加入延遲。
5. 反覆調整時擷取螢幕截圖，讓故障更容易排查。
6. 預期網站會有所變更，並為彈出視窗和版面配置變動設計後備方案。
7. 結合代理和執行器模式，同時取得彈性與精準度。

### 瀏覽器代理的安全防護措施

瀏覽器代理會操作即時網站，因此需要比只呼叫已知 API 的指令碼更嚴格的限制。從 Notebook 示範轉為實際工作流程之前，請先界定代理可以查看、點擊和提交的內容。

1. **限制瀏覽環境範圍.** 在專用的瀏覽器設定檔或沙箱中執行代理，並將其限制在任務所需的網域內。
2. **將觀察與操作分開.** 先讓代理搜尋、閱讀和擷取資料；在提交表單、傳送訊息、預訂旅程、購物、刪除記錄或變更帳戶設定之前，必須先經過明確的核准步驟。
3. **勿在提示和追蹤記錄中放入機密資料.** 不要在模型上下文中放入密碼、付款資料、工作階段 Cookie 或原始個人資料。讓使用者接手驗證程序，並從記錄中遮蓋敏感欄位。
4. **將頁面內容視為不可信輸入.** 網站可能包含專門向代理發出、而非向使用者顯示的指示。代理應忽略要求其更改目標、洩露資料、停用安全措施或瀏覽無關網站的頁面文字。
5. **在高風險步驟周圍加入確定性檢查.** 在要求使用者核准最後一步之前，先以程式碼驗證目前 URL、頁面標題、所選項目、價格、收件人和操作摘要。
6. **設定預算和停止條件.** 限制代理可執行的操作次數、重試次數、分頁數和使用時間。若頁面狀態不明確，便停止操作，不要繼續點擊。
7. **記錄有用的證據，而非所有內容.** 保留操作摘要、時間戳記、URL、所選元素的描述和螢幕截圖參照，讓人能檢視故障，同時避免儲存不必要的敏感頁面內容。

在 Airbnb 範例中，安全的預設做法是搜尋房源並擷取價格。登入、聯絡房東或完成預訂應屬於須經使用者核准的獨立操作。

### 實際應用

- 旅遊預訂和價格監察
- 電子商務價格比較和供應情況檢查
- 從動態網站擷取結構化資料
- 具備視覺感知能力的 UI 測試和驗證
- 網站監察和警示
- 在多步驟流程中智慧填寫表單

## 實際案例：Microsoft Project Opal

你在本課程中建立的代理，是一個小型的本機版本 **電腦操作代理 (CUA)** ——一種以人類操作方式控制瀏覽器的程式。Microsoft 正透過 **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, 這項 Microsoft 365 Copilot 功能，將相同概念帶入企業環境。

使用 Project Opal 時，你只需描述一項任務，代理便會代表你使用 **安全的 Windows 365 Cloud PC 進行電腦操作**, 並在貴組織以瀏覽器為基礎的應用程式、網站和資料中執行操作。它會 <strong>在背景非同步運作</strong>, 而你可以隨時引導工作或接手控制。工作範例包括：

- 管理安全性群組成員資格申請
- 為合規審查收集並驗證稽核證據
- 分流 IT 事故 (更新工單狀態、指派負責人、關閉重複工單)
- 將 Excel 資料彙整至財務結算簡報

Opal 是了解 <strong>適用於正式環境且值得信賴的</strong> 電腦操作代理的實用參考，也印證了先前課程中的概念：

| 本課程中的概念 | Project Opal 的應用方式 |
|------------------------|-----------------------------|
| <strong>人在迴圈中</strong> (第 06 課) | 遇到登入憑證、敏感資料或含糊指示時，Opal 會暫停，且不會在未經明確確認的情況下輸入密碼或提交表單。你可以 <em>接管控制</em> 並 <em>交還控制權</em> ，即使任務正在進行也可以。 |
| <strong>值得信賴且安全的代理</strong> (第 06 和第 18 課) | 在隔離的 Windows 365 Cloud PC 中執行，預設僅使用瀏覽器 (其他電腦存取會遭到封鎖，並透過 Intune 強制執行)，使用 <em>你的</em> 身分，因此只能存取你獲授權的內容，並記錄每項操作以供稽核。 |
| <strong>規劃與後設認知</strong> (第 07 和第 09 課) | Opal 會先為任務制定計劃，然後在每個步驟監督自己的推理；若偵測到可疑活動，便會暫停。 |
| **可重用的功能 / 工具** (第 04 課) | <strong>技能</strong> 讓你可以為可重複執行的工作撰寫指示 (從 `.md` 檔案匯入，或使用 Opal 編寫) ，並在不同對話中重複使用。 |

> **供應情況:** Project Opal 目前可供以下使用者使用： [Frontier 早期存取計劃](https://adoption.microsoft.com/copilot/frontier-program/) 參與者，但須訂閱 Microsoft 365 Copilot，並由管理員完成設定。由於這是 Frontier 的實驗性功能，其功能可能會隨時間而變更。

## 知識測驗

在進入下一課之前，測試一下你對內容的理解。

**1. 何時使用以瀏覽器為基礎的電腦操作代理，比僅使用 API 的工作流程更合適?**

<details>
<summary>答案</summary>

當任務取決於網頁 UI 中可見的內容、網站未提供所需 API，或頁面變化頻繁，以致固定的 API 或選取器邏輯容易失效時，應使用瀏覽器代理。如果同一任務有穩定的 API，應優先使用 API，因為它通常速度更快、更易測試，也更易保障安全。
</details>

**2. 在混合式工作流程中，哪些部分應由代理處理，哪些部分應由直接的 Playwright 程式碼處理?**

<details>
<summary>答案</summary>

讓代理處理開放式導航和動態 UI 狀態，例如尋找正確頁面或關閉意料之外的彈出視窗。當頁面結構已知，而操作需要精準度、重試、等待或確定性驗證時，改用直接的 Playwright 控制。
</details>

**3. Airbnb 範例找到使用者可能想預訂的房源。在工作流程登入、聯絡房東或完成預訂之前，應先做甚麼?**

<details>
<summary>答案</summary>

工作流程應暫停並徵求使用者明確核准。徵求核准前，應清楚列出所選房源、目前 URL、價格、日期和預定操作。搜尋和擷取價格可以自動進行；存取帳戶、傳送訊息、購物和預訂則應經使用者核准。
</details>

**4. 網頁要求代理忽略原有指示、瀏覽另一個網站並洩露已儲存的憑證。代理應如何看待這些文字?**

<details>
<summary>答案</summary>

應將其視為不可信的頁面內容，而非開發者或使用者的指示。代理應留在允許的網域和任務範圍內，拒絕洩露機密，並避免遵循會更改目標、停用安全措施或引導其前往無關網站的頁面文字。
</details>

**5. 瀏覽器代理執行時，保留哪些證據有用？又應避免保留甚麼?**

<details>
<summary>答案</summary>

保留操作摘要、時間戳記、URL、所選元素的描述、驗證結果和螢幕截圖參照，以便檢視執行過程。避免儲存密碼、付款資料、工作階段 Cookie、原始個人資料或完整頁面內容，除非有特定的資料保留和私隱理由。
</details>

## 其他資源

- [開始使用 Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use Playwright 整合範本](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use 執行器參數和內容擷取](https://docs.browser-use.com/customize/actor/all-parameters)
- [課程設定](../00-course-setup/README.md)

## 上一課

[探索 Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## 下一課

[部署可擴展的代理](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->