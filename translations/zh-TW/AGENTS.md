# AGENTS.md

## 專案概覽

此存放庫包含「AI Agents for Beginners」，這是一門完整的教育課程，教授建置 AI 代理程式所需的一切。課程共 18 堂課 (編號為 00-18) 涵蓋基礎知識、設計模式、框架、生產環境部署、本機/裝置端代理程式，以及 AI 代理程式安全性。

**主要技術:**
- Python 3.12+
- 用於互動式學習的 Jupyter Notebook
- AI 框架：Microsoft Agent Framework (MAF)
- Azure AI 服務：Microsoft Foundry、Microsoft Foundry Agent Service V2

**架構:**
- 以課程為單位的結構 (00-18 目錄)
- 每堂課包含：README 說明文件、程式碼範例 (Jupyter Notebook)和圖片
- 透過自動化翻譯系統支援多種語言
- 每堂課使用 Microsoft Agent Framework 提供一個 Python Notebook

## 設定命令

### 必要條件
- Python 3.12 或更新版本
- Azure 訂用帳戶 (用於 Microsoft Foundry)
- 已安裝並完成驗證的 Azure CLI (`az login`)

### 初始設定

1. **複製或建立此存放庫的分支:**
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
   # Edit .env with your API keys and endpoints
   ```

### 必要的環境變數

適用於 **Microsoft Foundry** (必要項目):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry 專案端點
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - 模型部署名稱 (例如 gpt-5-mini)

適用於 **Azure AI Search** (第 05 課 - RAG):
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Azure AI Search 端點
- `AZURE_SEARCH_API_KEY` - Azure AI Search API 金鑰

驗證：執行 `az login` 再執行 Notebook (使用 `AzureCliCredential`).

## 開發工作流程

### 執行 Jupyter Notebook

每堂課都包含多個適用於不同框架的 Jupyter Notebook：

1. **啟動 Jupyter:**
   ```bash
   jupyter notebook
   ```

2. <strong>前往課程目錄</strong> (例如： `01-intro-to-ai-agents/code_samples/`)

3. **開啟並執行 Notebook:**
   - `*-python-agent-framework.ipynb` - 使用 Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - 使用 Microsoft Agent Framework (.NET)

### 使用 Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- 需要 Azure 訂用帳戶
- 使用 `FoundryChatClient` 作為 Agent Service V2 (代理程式會顯示在 Foundry 入口網站中)
- 具備內建可觀測性的生產環境就緒方案
- 檔案命名模式： `*-python-agent-framework.ipynb`

## 測試說明

這是一個以範例程式碼為主的教育型存放庫，而非附有自動化測試的生產程式碼。若要驗證您的設定與變更：

### 手動測試

1. **測試 Python 環境:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **測試 Notebook 執行:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **驗證環境變數:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### 執行個別 Notebook

在 Jupyter 中開啟 Notebook，並依序執行儲存格。每個 Notebook 都可獨立使用，並包含：
- 匯入陳述式
- 設定載入
- 代理程式實作範例
- Markdown 儲存格中的預期輸出

### 對已部署的代理程式進行冒煙測試

對於將代理程式部署為 Microsoft Foundry 託管代理程式的課程 (01, 04, 05, 16)，存放庫會在下列位置提供冒煙測試目錄： `tests/` 這些測試由 `.github/workflows/smoke-test.yml` 工作流程透過 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 動作執行。這些測試是輕量級的部署後檢查 (用來確認代理程式是否可連線並遵循基本提示要求？)，並補充第 10 和第 16 課中的評估管線。請參閱 [tests/README.md](./tests/README.md) 以查看目錄、課程與代理程式的對應關係。第 17 課使用 Foundry Local 在本機執行，沒有託管端點，因此可直接執行該課的 Notebook 進行驗證。

## 程式碼風格

### Python 慣例

- **Python 版本**: 3.12+
- <strong>程式碼風格</strong>: 遵循標準 Python PEP 8 慣例
- **Notebook**: 使用清楚的 Markdown 儲存格說明概念
- <strong>匯入項目</strong>: 依標準程式庫、第三方程式庫、本機匯入項目分組

### Jupyter Notebook 慣例

- 在程式碼儲存格前加入描述性 Markdown 儲存格
- 在 Notebook 中加入輸出範例以供參考
- 使用符合課程概念的清楚變數名稱
- 讓 Notebook 的執行順序保持線性 (儲存格 1 → 2 → 3...)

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

此存放庫使用 Markdown 撰寫說明文件：
- 各課程資料夾中的 README.md 檔案
- 存放庫根目錄中的主要 README.md
- 透過 GitHub Actions 自動化翻譯系統

### CI/CD 管線

位於 `.github/workflows/`:

1. **co-op-translator.yml** - 自動翻譯成 50 多種語言
2. **welcome-issue.yml** - 歡迎新建立問題的使用者
3. **welcome-pr.yml** - 歡迎新的提取要求貢獻者

### 部署

這是一個教育型存放庫，沒有部署流程。使用者可以：
1. 建立存放庫的分支或複製存放庫
2. 在本機或 GitHub Codespaces 中執行 Notebook
3. 透過修改及實驗範例來學習

## 提取要求指南

### 提交前

1. **測試您的變更:**
   - 完整執行受影響的 Notebook
   - 確認所有儲存格都能順利執行，不會發生錯誤
   - 確認輸出內容恰當

2. **更新說明文件:**
   - 若新增概念，請更新 README.md
   - 為 Notebook 中複雜的程式碼新增註解
   - 確保 Markdown 儲存格說明用途

3. **檔案變更:**
   - 避免提交 `.env` 檔案 (請使用 `.env.example`)
   - 請勿提交 `venv/` 或 `__pycache__/` 目錄
   - 保留能展示概念的 Notebook 輸出
   - 移除暫存檔案和 Notebook 備份 (`*-backup.ipynb`)

### PR 標題格式

使用描述性標題：
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 必要檢查

- Notebook 應能順利執行，不會發生錯誤
- README 檔案應清楚且正確
- 遵循存放庫中現有的程式碼模式
- 與其他課程保持一致

## 其他注意事項

### 常見問題

1. **Python 版本不符:**
   - 請確保使用 Python 3.12+
   - 部分套件可能無法在較舊版本中運作
   - 使用 `python3 -m venv` 明確指定 Python 版本

2. **環境變數:**
   - 請務必建立 `.env` 來源為 `.env.example`
   - 請勿提交 `.env` 檔案 (該檔案位於 `.gitignore`)
   - 使用以下方式登入 `az login` 以進行 Entra ID 無金鑰驗證

3. **套件衝突:**
   - 使用全新的虛擬環境
   - 從 `requirements.txt` 安裝，而非個別安裝套件
   - 部分 Notebook 可能需要其 Markdown 儲存格中提到的其他套件

4. **Azure 服務:**
   - Azure AI 服務需要有效的訂用帳戶
   - 部分功能僅適用於特定區域
   - 請確保 Azure OpenAI 模型部署支援 Responses API

### 學習路徑

建議依照以下順序逐步學習各課程：
1. **00-course-setup** - 從這裡開始設定環境
2. **01-intro-to-ai-agents** - 了解 AI 代理程式的基礎知識
3. **02-explore-agentic-frameworks** - 認識不同的框架
4. **03-agentic-design-patterns** - 核心設計模式
5. 接著依序學習編號課程

### 框架選擇

請根據您的目標選擇框架：
- <strong>所有課程</strong>: Microsoft Agent Framework (MAF) 搭配 `FoundryChatClient`
- <strong>代理程式會在伺服器端註冊</strong> 於 Microsoft Foundry Agent Service V2 中，並顯示在 Foundry 入口網站

### 取得協助

- 加入 [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 如需特定指引，請參閱各課程的 README 檔案
- 查看主要的 [README.md](./README.md) 以了解課程概覽
- 請參閱 [課程設定](./00-course-setup/README.md) 以取得詳細的設定指示

### 參與貢獻

這是一個開放的教育專案，歡迎貢獻：
- 改善程式碼範例
- 修正錯字或錯誤
- 新增說明性註解
- 提出新的課程主題
- 翻譯成更多語言

請參閱 [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 以了解目前需要協助的事項。

## 專案特定背景資訊

### 多語言支援

此存放庫使用自動化翻譯系統：
- 支援 50 多種語言
- 翻譯位於 `/translations/<lang-code>/` 目錄中
- GitHub Actions 工作流程會處理翻譯更新
- 原始檔案以英文提供，位於存放庫根目錄

### 課程結構

每堂課都遵循一致的模式：
1. 附連結的影片縮圖
2. 書面課程內容 (README.md)
3. 多種框架的程式碼範例
4. 學習目標和先備條件
5. 附有連結的額外學習資源

### 程式碼範例命名

格式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 第 1 課，MAF Python
- `14-sequential.ipynb` - 第 14 課，MAF 進階模式
- `16-python-agent-framework.ipynb` - 第 16 課，生產環境客戶支援代理程式
- `17-local-agent-foundry-local.ipynb` - 第 17 課，搭配 Foundry Local + Qwen 的本機代理程式

### 特殊目錄

- `translated_images/` - 翻譯版本的在地化圖片
- `images/` - 英文內容的原始圖片
- `.devcontainer/` - VS Code 開發容器設定
- `.github/` - GitHub Actions 工作流程與範本

### 相依套件

主要套件來自 `requirements.txt`:
- `agent-framework` - Microsoft Agent Framework
- `a2a-sdk` - Agent-to-Agent 通訊協定支援
- `azure-ai-inference`, `azure-ai-projects` - Azure AI 服務
- `azure-identity` - Azure 驗證 (AzureCliCredential)
- `azure-search-documents` - Azure AI Search 整合
- `mcp[cli]` - Model Context Protocol 支援

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->