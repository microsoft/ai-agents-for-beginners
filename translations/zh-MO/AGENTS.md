# AGENTS.md

## 專案概覽

此儲存庫包含「AI Agents for Beginners」——一套全面的教育課程，教授建構 AI 代理所需的一切。課程共有 18 節課 (編號為 00-18) 涵蓋基礎知識、設計模式、框架、生產環境部署、本機/裝置端代理，以及 AI 代理的安全性。

**主要技術:**
- Python 3.12+
- 用於互動式學習的 Jupyter Notebooks
- AI 框架：Microsoft Agent Framework (MAF)
- Azure AI 服務：Microsoft Foundry、Microsoft Foundry Agent Service V2

**架構:**
- 以課程為單位的結構 (00-18 目錄)
- 每節課包含：README 文件、程式碼範例 (Jupyter notebooks)及圖片
- 透過自動翻譯系統支援多種語言
- 每節課使用 Microsoft Agent Framework 提供一個 Python notebook

## 設定指令

### 先決條件
- Python 3.12 或以上版本
- Azure 訂用帳戶 (用於 Microsoft Foundry)
- 已安裝並完成驗證的 Azure CLI (`az login`)

### 初始設定

1. **複製或建立儲存庫分支:**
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

3. **安裝相依項目:**
   ```bash
   pip install -r requirements.txt
   ```

4. **設定環境變數:**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and endpoints
   ```

### 必要環境變數

適用於 **Microsoft Foundry** (必要項目):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry 專案端點
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - 模型部署名稱 (例如 gpt-5-mini)

適用於 **Azure AI Search** (第 05 課 - RAG):
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Azure AI Search 端點
- `AZURE_SEARCH_API_KEY` - Azure AI Search API 金鑰

驗證：執行 `az login` 然後再執行 notebooks (使用 `AzureCliCredential`).

## 開發工作流程

### 執行 Jupyter Notebooks

每節課都包含多個適用於不同框架的 Jupyter notebooks：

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
- 需要 Azure 訂用帳戶
- 使用 `FoundryChatClient` 作為 Agent Service V2 (可在 Foundry 入口網站查看的代理)
- 具備內置可觀測性，適用於生產環境
- 檔案模式： `*-python-agent-framework.ipynb`

## 測試指引

這是一個包含範例程式碼的教育用途儲存庫，而非附有自動化測試的生產程式碼。若要驗證設定及變更：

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

在 Jupyter 中開啟 notebooks，並依序執行儲存格。每個 notebook 都可獨立使用，並包含：
- 匯入陳述式
- 載入設定
- 代理實作範例
- Markdown 儲存格中的預期輸出

### 已部署代理的冒煙測試

對於將代理部署為 Microsoft Foundry 託管代理的課程 (01, 04, 05, 16)，儲存庫會在以下位置提供冒煙測試目錄 `tests/` ，並由 `.github/workflows/smoke-test.yml` 工作流程透過 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 動作執行。這是部署後的輕量檢查關卡，用來確認 (代理是否可連線，以及是否遵循基本的提示預期？)，並補充第 10 和第 16 課中的評估流程。請參閱 [tests/README.md](./tests/README.md) ，了解目錄、課程及代理之間的對應關係。第 17 課使用 Foundry Local 在本機執行，沒有託管端點，因此透過直接執行其 notebook 進行驗證。

## 程式碼風格

### Python 慣例

- **Python 版本**: 3.12+
- <strong>程式碼風格</strong>: 遵循標準 Python PEP 8 慣例
- **Notebooks**: 使用清晰的 Markdown 儲存格解釋概念
- <strong>匯入</strong>: 按標準程式庫、第三方及本機匯入分組

### Jupyter Notebook 慣例

- 在程式碼儲存格前加入描述清晰的 Markdown 儲存格
- 在 notebooks 中加入輸出範例以供參考
- 使用能反映課程概念的清晰變數名稱
- 保持 notebook 的執行順序為線性 (儲存格 1 → 2 → 3...)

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

此儲存庫使用 Markdown 撰寫文件：
- 每個課程資料夾中的 README.md 檔案
- 儲存庫根目錄中的主要 README.md
- 透過 GitHub Actions 執行的自動翻譯系統

### CI/CD 流程

位於 `.github/workflows/`:

1. **co-op-translator.yml** - 自動翻譯成 50 多種語言
2. **welcome-issue.yml** - 歡迎新 issue 建立者
3. **welcome-pr.yml** - 歡迎新的 pull request 貢獻者

### 部署

這是一個教育用途儲存庫——沒有部署流程。使用者可以：
1. 建立儲存庫分支或複製儲存庫
2. 在本機或 GitHub Codespaces 中執行 notebooks
3. 透過修改及試驗範例來學習

## Pull Request 指引

### 提交前

1. **測試你的變更:**
   - 完整執行受影響的 notebooks
   - 確認所有儲存格均能正常執行，沒有錯誤
   - 檢查輸出是否恰當

2. **更新文件:**
   - 若加入新概念，請更新 README.md
   - 為複雜程式碼在 notebooks 中加入註解
   - 確保 Markdown 儲存格說明其用途

3. **檔案變更:**
   - 避免提交 `.env` 檔案 (請使用 `.env.example`)
   - 不要提交 `venv/` 或 `__pycache__/` 目錄
   - 若 notebook 輸出有助於展示概念，請予以保留
   - 移除暫存檔案及 notebook 備份 (`*-backup.ipynb`)

### PR 標題格式

使用描述清晰的標題：
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 必要檢查

- Notebooks 應能正常執行，沒有錯誤
- README 檔案應清晰且準確
- 遵循儲存庫中現有的程式碼模式
- 與其他課程保持一致

## 其他備註

### 常見問題

1. **Python 版本不符:**
   - 確保使用 Python 3.12+
   - 某些套件可能無法在較舊版本中運作
   - 使用 `python3 -m venv` 明確指定 Python 版本

2. **環境變數:**
   - 務必建立 `.env` ，並以 `.env.example`
   - 不要提交 `.env` 檔案 (它位於 `.gitignore`)
   - 使用以下方式登入 `az login` 以進行無金鑰 Entra ID 驗證

3. **套件衝突:**
   - 使用全新的虛擬環境
   - 從 `requirements.txt` 安裝，而非逐一安裝套件
   - 某些 notebooks 可能需要其 Markdown 儲存格中提及的額外套件

4. **Azure 服務:**
   - Azure AI 服務需要有效的訂用帳戶
   - 某些功能只適用於特定區域
   - 確保你的 Azure OpenAI 模型部署支援 Responses API

### 學習路徑

建議按以下順序學習各課程：
1. **00-course-setup** - 由此開始設定環境
2. **01-intro-to-ai-agents** - 了解 AI 代理的基礎知識
3. **02-explore-agentic-frameworks** - 了解不同框架
4. **03-agentic-design-patterns** - 核心設計模式
5. 按編號順序繼續學習後續課程

### 框架選擇

根據你的目標選擇框架：
- <strong>所有課程</strong>: Microsoft Agent Framework (MAF) 搭配 `FoundryChatClient`
- <strong>代理會在伺服器端註冊</strong> 至 Microsoft Foundry Agent Service V2，並可在 Foundry 入口網站查看

### 取得協助

- 加入 [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 查閱各課程的 README 檔案以取得特定指引
- 查看主要的 [README.md](./README.md) 以了解課程概覽
- 參閱 [課程設定](./00-course-setup/README.md) 以取得詳細設定指引

### 參與貢獻

這是一個開放的教育專案，歡迎作出貢獻：
- 改進程式碼範例
- 修正錯別字或錯誤
- 加入說明性註解
- 建議新的課程主題
- 翻譯成其他語言

請參閱 [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 以了解目前需要協助的事項。

## 專案特定背景

### 多語言支援

此儲存庫使用自動翻譯系統：
- 支援 50 多種語言
- 翻譯位於 `/translations/<lang-code>/` 目錄中
- GitHub Actions 工作流程會處理翻譯更新
- 原始檔案以英文存放於儲存庫根目錄

### 課程結構

每節課都遵循一致的模式：
1. 附有連結的影片縮圖
2. 課程書面內容 (README.md)
3. 多種框架的程式碼範例
4. 學習目標及先決條件
5. 附有連結的額外學習資源

### 程式碼範例命名

格式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 第 1 課，MAF Python
- `14-sequential.ipynb` - 第 14 課，MAF 進階模式
- `16-python-agent-framework.ipynb` - 第 16 課，生產環境客戶支援代理
- `17-local-agent-foundry-local.ipynb` - 第 17 課，使用 Foundry Local + Qwen 的本機代理

### 特殊目錄

- `translated_images/` - 翻譯版本的本地化圖片
- `images/` - 英文內容的原始圖片
- `.devcontainer/` - VS Code 開發容器設定
- `.github/` - GitHub Actions 工作流程及範本

### 相依項目

主要套件來自 `requirements.txt`:
- `agent-framework` - Microsoft Agent Framework
- `a2a-sdk` - Agent-to-Agent 協定支援
- `azure-ai-inference`, `azure-ai-projects` - Azure AI 服務
- `azure-identity` - Azure 驗證 (AzureCliCredential)
- `azure-search-documents` - Azure AI Search 整合
- `mcp[cli]` - Model Context Protocol 支援

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->