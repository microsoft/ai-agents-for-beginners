# AGENTS.md

## 專案概覽

此儲存庫包含「AI Agents for Beginners」，是一套全面的教育課程，教授建立 AI 代理所需的各項知識。課程共包含 18 課 (編號為 00-18) 涵蓋基礎知識、設計模式、框架、生產環境部署、本機/裝置端代理及 AI 代理的安全性。

**主要技術:**
- Python 3.12+
- 用於互動學習的 Jupyter Notebooks
- AI 框架：Microsoft Agent Framework (MAF)
- 雲端平台：Microsoft Foundry 和 Microsoft Foundry Agent Service

**架構:**
- 按課堂劃分的結構 (00-18 目錄)
- 每課包含：README 文件、程式碼範例 (Jupyter notebooks)及圖片
- 透過自動翻譯系統支援多種語言
- 各課均提供 Python notebooks，雲端範例主要使用 Microsoft Agent Framework，但亦有針對特定供應商和本機執行環境的例外

## 設定命令

### 先決條件
- Python 3.12 或以上版本
- Azure 訂閱 (供 Microsoft Foundry 使用)
- 已安裝 Azure CLI 並完成驗證 (`az login`)

### 初始設定

1. **複製或分叉儲存庫:**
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

3. **安裝依賴套件:**
   ```bash
   pip install -r requirements.txt
   ```

4. **設定環境變數:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### 必要的環境變數

適用於 **Microsoft Foundry** (必需):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry 專案端點
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - 模型部署名稱 (例如 gpt-5-mini)

適用於 **第 16 課的可選搜尋整合**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) 服務端點
- `AZURE_SEARCH_API_KEY` - 現有索引的查詢金鑰。第 05 課的 Python notebook 使用記憶體內資料。

驗證：執行 `az login` 然後再執行 notebooks (使用 `AzureCliCredential`).

## 開發工作流程

### 執行 Jupyter Notebooks

每課均包含多個適用於不同框架的 Jupyter notebooks：

1. **啟動 Jupyter:**
   ```bash
   jupyter notebook
   ```

2. <strong>前往課堂目錄</strong> (例如 `01-intro-to-ai-agents/code_samples/`)

3. **開啟並執行 notebooks:**
   - `*-python-agent-framework.ipynb` - 使用 Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - 使用 Microsoft Agent Framework (.NET)

### 使用 Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- 需要 Azure 訂閱
- 使用 `FoundryChatClient` 存取專案的 Responses API； `as_agent()` 會建立同一程序內的代理，而非入口網站資源。
- 內建可觀測性，可用於生產環境
- 檔案命名模式： `*-python-agent-framework.ipynb`

## 測試指引

這是一個包含範例程式碼的教育儲存庫，而非附有自動化測試的生產程式碼儲存庫。要驗證設定和變更：

### 手動測試

1. **測試 Python 環境:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **測試 notebook 的執行:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **驗證環境變數:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### 執行個別 notebooks

在 Jupyter 中開啟 notebooks，並依次執行儲存格。每個 notebook 均可獨立使用，並包含：
- 匯入陳述式
- 設定載入
- 代理實作範例
- Markdown 儲存格中的預期輸出

### 對已部署的代理進行冒煙測試

對於將代理部署為 Microsoft Foundry 託管代理的課堂 (01, 04, 05, 16)，儲存庫提供冒煙測試目錄，位於 `tests/` ，並由 `.github/workflows/smoke-test.yml` 工作流程透過 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 動作執行。這些測試是部署後的輕量級關卡 (能否連接代理，以及代理是否符合基本提示預期？)，用以補充第 10 課和第 16 課的評估管線。請參閱 [tests/README.md](./tests/README.md) 以了解目錄、課堂和代理之間的對應關係。第 17 課使用 Foundry Local 在本機執行，沒有託管端點，因此直接執行其 notebook 進行驗證。

## 程式碼風格

### Python 慣例

- **Python 版本**: 3.12+
- <strong>程式碼風格</strong>: 遵循標準 Python PEP 8 慣例
- **Notebooks**: 使用清晰的 Markdown 儲存格解釋概念
- <strong>匯入</strong>: 按標準函式庫、第三方套件和本機匯入分組

### Jupyter Notebook 慣例

- 在程式碼儲存格前加入說明性的 Markdown 儲存格
- 在 notebooks 中加入輸出範例以供參考
- 使用與課堂概念相符的清晰變數名稱
- 保持 notebook 執行順序由前至後 (儲存格 1 → 2 → 3...)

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

### 建置文件

此儲存庫使用 Markdown 編寫文件：
- 每個課堂資料夾中的 README.md 檔案
- 儲存庫根目錄中的主要 README.md
- 透過 GitHub Actions 運作的自動翻譯系統

### CI/CD 管線

位於 `.github/workflows/`:

1. **co-op-translator.yml** - 自動翻譯為超過 50 種語言
2. **welcome-issue.yml** - 歡迎新 issue 建立者
3. **welcome-pr.yml** - 歡迎新的 pull request 貢獻者

### 部署

這是教育儲存庫，沒有部署程序。使用者可：
1. 分叉或複製儲存庫
2. 在本機或 GitHub Codespaces 中執行 notebooks
3. 透過修改範例和進行實驗來學習

## Pull Request 指引

### 提交前

1. **測試變更:**
   - 完整執行受影響的 notebooks
   - 確認所有儲存格均可執行且沒有錯誤
   - 檢查輸出是否恰當

2. **文件更新:**
   - 如新增概念，請更新 README.md
   - 為 notebooks 中的複雜程式碼加入註解
   - 確保 Markdown 儲存格說明其用途

3. **檔案變更:**
   - 避免提交 `.env` 檔案 (使用 `.env.example`)
   - 不要提交 `venv/` 或 `__pycache__/` 目錄
   - 當 notebook 輸出能展示概念時，請保留輸出
   - 移除暫存檔和備份 notebooks (`*-backup.ipynb`)

### PR 標題格式

使用描述性的標題：
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 必要檢查

- Notebooks 應可執行且沒有錯誤
- README 檔案應清晰準確
- 遵循儲存庫現有的程式碼模式
- 與其他課堂保持一致

## 其他備註

### 常見注意事項

1. **Python 版本不符:**
   - 確保使用 Python 3.12+
   - 部分套件可能無法在舊版本上運作
   - 使用 `python3 -m venv` 明確指定 Python 版本

2. **環境變數:**
   - 務必建立 `.env` ，以此為範本： `.env.example`
   - 不要提交 `.env` 檔案 (它已列於 `.gitignore`)
   - 使用以下命令登入： `az login` 以進行無金鑰 Entra ID 驗證

3. **套件衝突:**
   - 使用全新的虛擬環境
   - 從以下檔案安裝： `requirements.txt` 而非逐一安裝套件
   - 部分 notebooks 可能需要額外套件，相關資料會在其 Markdown 儲存格中列明

4. **Azure 服務:**
   - Azure AI 服務需要有效的訂閱
   - 部分功能只適用於特定地區
   - 確保 Azure OpenAI 模型部署支援 Responses API

### 學習路徑

建議按以下次序學習：
1. **00-course-setup** - 從這裏開始設定環境
2. **01-intro-to-ai-agents** - 了解 AI 代理基礎知識
3. **02-explore-agentic-frameworks** - 認識不同框架
4. **03-agentic-design-patterns** - 核心設計模式
5. 按編號順序繼續學習各課

### 框架選擇

根據目標選擇框架和執行環境：
- **大部分雲端 Python 範例**: Microsoft Agent Framework (MAF) 配合 `FoundryChatClient`; `as_agent()` 會建立同一程序內的代理。
- <strong>例外情況</strong>: 部分範例直接呼叫 Azure OpenAI，而第 17 課使用 Foundry Local。請查看課堂 README，了解其先決條件。
- <strong>伺服器端提示代理</strong> 需要明確呼叫以建立代理版本。託管框架程式碼是獨立的部署步驟；請參閱第 02 課和第 16 課。

### 取得協助

- 加入 [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 查看各課的 README 檔案以取得具體指引
- 查看主要 [README.md](./README.md) 以了解課程概覽
- 參閱 [課程設定](./00-course-setup/README.md) 以取得詳細設定指引

### 貢獻

這是一個開放的教育專案，歡迎以下貢獻：
- 改善程式碼範例
- 修正錯字或錯誤
- 加入說明性註解
- 建議新課堂主題
- 翻譯成更多語言

請查看 [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 了解目前的需求。

## 專案專屬資訊

### 多語言支援

此儲存庫使用自動翻譯系統：
- 支援超過 50 種語言
- 翻譯內容位於 `/translations/<lang-code>/` 目錄
- GitHub Actions 工作流程處理翻譯更新
- 英文來源檔案位於儲存庫根目錄

### 課堂結構

每課均遵循一致的結構：
1. 附有連結的影片縮圖
2. 書面課堂內容 (README.md)
3. 多個框架的程式碼範例
4. 學習目標和先決條件
5. 額外學習資源連結

### 程式碼範例命名

格式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 第 1 課，MAF Python
- `14-sequential.ipynb` - 第 14 課，MAF 進階模式
- `16-python-agent-framework.ipynb` - 第 16 課，生產環境客戶支援代理
- `17-local-agent-foundry-local.ipynb` - 第 17 課，使用 Foundry Local + Qwen 的本機代理

### 特殊目錄

- `translated_images/` - 翻譯用的本地化圖片
- `images/` - 英文內容的原始圖片
- `.devcontainer/` - VS Code 開發容器設定
- `.github/` - GitHub Actions 工作流程和範本

### 依賴套件

主要套件來自 `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework 和課程整合
- `azure-ai-projects` - Microsoft Foundry 專案和代理版本
- `azure-identity` - Azure 驗證 (AzureCliCredential)
- `azure-search-documents` - Azure AI Search 整合
- `mcp[cli]` - Model Context Protocol 支援

可選的遠端 A2A 用戶端使用 `agent-framework-a2a` 及 `a2a-sdk`，其版本另行固定於 `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->