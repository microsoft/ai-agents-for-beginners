# AGENTS.md

## 專案概覽

此存放庫包含「AI Agents for Beginners」——一個全面的教育課程，教授建置 AI Agents 所需的一切知識。課程共分為 18 節課 (編號為 00-18) 涵蓋基礎知識、設計模式、框架、生產環境部署、本機/裝置上的代理程式，以及 AI 代理程式的安全性。

**主要技術:**
- Python 3.12+
- 用於互動式學習的 Jupyter Notebooks
- AI 框架：Microsoft Agent Framework (MAF)
- 雲端平台：Microsoft Foundry 和 Microsoft Foundry Agent Service

**架構:**
- 以課程為基礎的結構 (00-18 目錄)
- 每節課包含：README 說明文件、程式碼範例 (Jupyter notebooks)，以及圖片
- 透過自動化翻譯系統支援多種語言
- 各課程均提供 Python notebooks，主要使用 Microsoft Agent Framework 展示雲端範例，另有因應特定供應商及本機執行環境的例外

## 設定指令

### 先決條件
- Python 3.12 或以上版本
- Azure 訂閱 (供 Microsoft Foundry 使用)
- 已安裝並完成驗證的 Azure CLI (`az login`)

### 初始設定

1. **複製或 fork 此存放庫:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **建立並啟用 Python 虛擬環境:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **安裝相依套件:**
   ```bash
   pip install -r requirements.txt
   ```

4. **設定環境變數:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### 所需環境變數

適用於 **Microsoft Foundry** (必要項目):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry 專案端點
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - 模型部署名稱 (例如 gpt-5-mini)

適用於 **第 16 課的選用搜尋整合**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) 服務端點
- `AZURE_SEARCH_API_KEY` - 現有索引的查詢金鑰。第 05 課的 Python notebook 使用記憶體內資料。

驗證：執行 `az login` 再執行 notebooks (使用 `AzureCliCredential`).

## 開發工作流程

### 執行 Jupyter Notebooks

每節課均包含多個 Jupyter notebooks，供不同框架使用：

1. **啟動 Jupyter:**
   ```bash
   jupyter notebook
   ```

2. <strong>前往課程目錄</strong> (例如， `01-intro-to-ai-agents/code_samples/`)

3. **開啟並執行 notebooks:**
   - `*-python-agent-framework.ipynb` - 使用 Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - 使用 Microsoft Agent Framework (.NET)

### 使用 Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- 需要 Azure 訂閱
- 使用 `FoundryChatClient` 作為專案 Responses API； `as_agent()` 建立程序內代理程式，而非入口網站資源。
- 具備內建可觀測性的生產環境就緒方案
- 檔案模式： `*-python-agent-framework.ipynb`

## 測試指引

這是以範例程式碼為主的教育用途存放庫，並非附有自動化測試的生產環境程式碼。若要驗證設定及變更：

### 手動測試

1. **測試 Python 環境:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **測試 notebook 執行:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **驗證環境變數:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### 執行個別 Notebooks

在 Jupyter 中開啟 notebooks，並依序執行各個儲存格。每個 notebook 均可獨立使用，並包含：
- 匯入陳述式
- 載入設定
- 代理程式實作範例
- Markdown 儲存格中的預期輸出

### 對已部署的代理程式進行 Smoke Test

若某課程的代理程式部署為 Microsoft Foundry 託管代理程式 (01, 04, 05, 16)，存放庫會在以下位置提供 smoke-test 目錄 `tests/` 這些測試由 `.github/workflows/smoke-test.yml` 工作流程透過 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 動作執行。這些測試是輕量級的部署後檢查 (用來確認代理程式是否可連線，以及是否遵循基本提示要求？)，並補充第 10 課和第 16 課中的評估流程。請參閱 [tests/README.md](./tests/README.md) 以了解目錄、課程與代理程式的對應關係。第 17 課使用 Foundry Local 在本機執行，沒有託管端點，因此可直接執行其 notebook 進行驗證。

## 程式碼風格

### Python 慣例

- **Python 版本**: 3.12+
- <strong>程式碼風格</strong>: 遵循標準 Python PEP 8 慣例
- **Notebooks**: 使用清晰的 Markdown 儲存格解說概念
- <strong>匯入項目</strong>: 按標準程式庫、第三方程式庫、本機匯入項目分組

### Jupyter Notebook 慣例

- 在程式碼儲存格前加入具描述性的 Markdown 儲存格
- 在 notebooks 中加入輸出範例以供參考
- 使用清晰且符合課程概念的變數名稱
- 保持 notebook 執行順序為線性 (儲存格 1 → 2 → 3...)

### 檔案組織

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## 建置與部署

### 建置說明文件

此存放庫使用 Markdown 編寫說明文件：
- 各課程資料夾中的 README.md 檔案
- 存放庫根目錄中的主要 README.md
- 透過 GitHub Actions 自動化翻譯系統

### CI/CD 流程

位於 `.github/workflows/`:

1. **co-op-translator.yml** - 自動翻譯成 50 多種語言
2. **welcome-issue.yml** - 歡迎新問題的提出者
3. **welcome-pr.yml** - 歡迎新的拉取要求貢獻者

### 部署

這是教育用途的存放庫——沒有部署流程。使用者可以：
1. Fork 或複製此存放庫
2. 在本機或 GitHub Codespaces 中執行 notebooks
3. 透過修改及試驗範例來學習

## 拉取要求指引

### 提交前

1. **測試你的變更:**
   - 完整執行受影響的 notebooks
   - 確認所有儲存格均能正常執行，不會發生錯誤
   - 檢查輸出是否恰當

2. **更新說明文件:**
   - 若新增概念，請更新 README.md
   - 為複雜程式碼在 notebooks 中加入註解
   - 確保 Markdown 儲存格說明其用途

3. **檔案變更:**
   - 避免提交 `.env` 檔案 (請使用 `.env.example`)
   - 請勿提交 `venv/` 或 `__pycache__/` 目錄
   - 保留能展示概念的 notebook 輸出
   - 移除暫存檔案及備份 notebooks (`*-backup.ipynb`)

### PR 標題格式

使用具描述性的標題：
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 必要檢查

- Notebooks 應能正常執行，不會發生錯誤
- README 檔案應清晰且準確
- 遵循存放庫中現有的程式碼模式
- 與其他課程保持一致

## 補充說明

### 常見注意事項

1. **Python 版本不符:**
   - 確保使用 Python 3.12+
   - 部分套件可能無法在較舊版本中正常運作
   - 使用 `python3 -m venv` 明確指定 Python 版本

2. **環境變數:**
   - 務必建立 `.env` 自 `.env.example`
   - 請勿提交 `.env` 檔案 (它位於 `.gitignore`)
   - 使用以下方式登入 `az login` 以進行無金鑰的 Entra ID 驗證

3. **套件衝突:**
   - 使用全新的虛擬環境
   - 從 `requirements.txt` 安裝，而非逐一安裝套件
   - 部分 notebooks 可能需要其 Markdown 儲存格中提及的額外套件

4. **Azure 服務:**
   - Azure AI 服務需要有效的訂閱
   - 部分功能僅適用於特定區域
   - 確保 Azure OpenAI 模型部署支援 Responses API

### 學習路徑

建議按以下順序學習各課程：
1. **00-course-setup** - 從這裡開始設定環境
2. **01-intro-to-ai-agents** - 了解 AI 代理程式的基礎知識
3. **02-explore-agentic-frameworks** - 認識不同框架
4. **03-agentic-design-patterns** - 核心設計模式
5. 接著按編號順序逐課學習

### 框架選擇

根據你的目標選擇框架和執行環境：
- **大部分雲端 Python 範例**: Microsoft Agent Framework (MAF) 搭配 `FoundryChatClient`; `as_agent()` 會建立程序內代理程式。
- <strong>例外情況</strong>: 部分範例會直接呼叫 Azure OpenAI，而第 17 課則使用 Foundry Local。請查看該課程的 README，了解其先決條件。
- <strong>伺服器端提示代理程式</strong> 需要明確呼叫建立代理程式版本的操作。託管框架程式碼是獨立的部署步驟；請參閱第 02 課和第 16 課。

### 取得協助

- 加入 [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 查看各課程的 README，以取得特定指引
- 查看主要 [README.md](./README.md) 以了解課程概覽
- 參閱 [課程設定](./00-course-setup/README.md) 以查看詳細設定指引

### 貢獻

這是一個開放的教育專案，歡迎貢獻：
- 改善程式碼範例
- 修正錯字或錯誤
- 新增說明性註解
- 建議新的課程主題
- 翻譯成更多語言

請參閱 [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 以了解目前需要協助的事項。

## 專案特定背景

### 多語言支援

此存放庫使用自動化翻譯系統：
- 支援 50 多種語言
- 翻譯版本位於 `/translations/<lang-code>/` 目錄
- GitHub Actions 工作流程會處理翻譯更新
- 原始檔案以英文撰寫，並位於存放庫根目錄

### 課程結構

每節課均遵循一致的模式：
1. 附有連結的影片縮圖
2. 書面課程內容 (README.md)
3. 以多種框架編寫的程式碼範例
4. 學習目標及先決條件
5. 附有連結的額外學習資源

### 程式碼範例命名

格式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 第 1 課，MAF Python
- `14-sequential.ipynb` - 第 14 課，MAF 進階模式
- `16-python-agent-framework.ipynb` - 第 16 課，生產環境客戶支援代理程式
- `17-local-agent-foundry-local.ipynb` - 第 17 課，使用 Foundry Local + Qwen 的本機代理程式

### 特殊目錄

- `translated_images/` - 翻譯版本的在地化圖片
- `images/` - 英文內容的原始圖片
- `.devcontainer/` - VS Code 開發容器設定
- `.github/` - GitHub Actions 工作流程及範本

### 相依套件

來自 `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` 的主要套件，以及課程整合項目
- `azure-ai-projects` - Microsoft Foundry 專案及代理程式版本
- `azure-identity` - Azure 驗證 (AzureCliCredential)
- `azure-search-documents` - Azure AI Search 整合
- `mcp[cli]` - Model Context Protocol 支援

選用的遠端 A2A 用戶端使用 `agent-framework-a2a` 及 `a2a-sdk`，並分別固定版本於 `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->