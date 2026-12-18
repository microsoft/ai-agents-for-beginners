# 🔍 使用 Microsoft Foundry 建立企業級 RAG (.NET)

## 📋 學習目標

使用 Microsoft Agent Framework 和具版本控制的 Microsoft Foundry 代理程式，根據提供的 `document.md`.

- 上載文件，並等待文件完成在向量儲存區中建立索引。
- 為代理程式提供限定於該儲存區的 File Search 工具。
- 要求代理程式提供附有引文的答案。再提出一個無關問題，看看代理程式會否遵循指示而拒絕回答。
- 練習完成後，移除已上載的檔案、儲存區和代理程式版本。

## 🎯 企業級 RAG 架構

### 企業級核心元件
- **Microsoft Foundry**: 具備安全性和合規性管理功能的 AI 平台
- <strong>具版本控制的代理程式</strong>: 宣告式 Foundry 代理程式定義會將 File Search 綁定至本次執行所用的向量儲存區
- <strong>向量儲存區管理</strong>: 企業級文件索引和擷取功能
- <strong>身分識別整合</strong>: Microsoft Entra ID 驗證和角色型存取控制

### .NET 企業級優勢
- <strong>類型安全</strong>: 在編譯時驗證 RAG 作業和資料結構
- <strong>非同步效能</strong>: 以非阻塞方式處理文件和執行搜尋
- <strong>記憶體管理</strong>: 有效運用大型文件集合的資源
- <strong>整合模式</strong>: 透過相依性插入整合 Azure 原生服務

## 🏗️ 技術架構

### 企業級 RAG 管線
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### .NET 核心元件
- **Azure.AI.Projects**: 建立具版本控制的代理程式，並取得專案範圍的檔案、向量儲存區和 Responses 用戶端。
- **Azure.Identity**: 使用 `AzureCliCredential` 之後 `az login`.
- **Microsoft Agent Framework**: 將已綁定版本的 Responses 用戶端轉接至 `AIAgent` ，並在其中提出問題 `AgentSession`.

## 🔧 企業級功能與優勢

安全性、擴展和部署各節說明的是擴充此範例時的注意事項，而非示範程式已實作的控制措施。

### 安全性與合規性
- **Microsoft Entra ID 整合**: 企業身分識別管理和驗證
- <strong>角色型存取</strong>: 精細控制文件存取和作業的權限
- <strong>資料保護</strong>: 為敏感文件提供靜態和傳輸中加密
- <strong>稽核記錄</strong>: 全面追蹤活動以符合合規要求

### 效能與擴展性
- <strong>連線集區</strong>: 有效管理 Azure 服務連線
- <strong>非同步處理</strong>: 在高流量情境下以非阻塞方式執行作業
- <strong>快取策略</strong>: 為經常存取的文件提供智能快取
- <strong>負載平衡</strong>: 支援大規模部署的分散式處理

### 管理與監控
- <strong>健康狀態檢查</strong>: 內置監控 RAG 系統元件的功能
- <strong>效能指標</strong>: 搜尋質素和回應時間的詳細分析
- <strong>錯誤處理</strong>: 配合重試原則的全面例外狀況管理
- <strong>組態管理</strong>: 經驗證的環境專屬設定

## ⚙️ 先決條件與設定

請從 `05-agentic-rag/code_samples` 以便 `document.md` 能夠解析。使用 C# (.NET Interactive) 核心來執行筆記本。已固定版本的 SDK 套件將部分 Responses 和工具類型標記為實驗性；範例會明確啟用這些診斷。

**開發環境:**
- .NET 10 SDK 或更新版本
- 支援 .NET 10 的 Visual Studio，或配備 C# 擴充功能的 VS Code
- 具備 Microsoft Foundry 存取權的 Azure 訂用帳戶

**所需的 NuGet 套件:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**環境與權限:** 使用 `az login`登入。你的身分識別需要具備專案上的 **Foundry User** 角色，才能建立代理程式版本並使用 File Search。請按照 [課程設定](../../00-course-setup/README.md) 指示確認專案存取權。設定以下 Shell 變數，或將它們放在未納入版本控制的 `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

部署必須支援 Responses 和 File Search。應用程式只會上載提供的 `document.md`，等待建立索引，然後查詢它所建立的版本。應用程式會嘗試刪除該版本、向量儲存區和已上載的檔案，並在 `finally`。如果執行中斷，請檢查專案是否有遺留項目。

## 📊 企業級 RAG 模式

### 文件管理模式
- <strong>批次上載</strong>: 有效處理大量文件集合
- <strong>增量更新</strong>: 即時新增和修改文件
- <strong>版本控制</strong>: 文件版本管理和變更追蹤
- <strong>中繼資料管理</strong>: 豐富的文件屬性和分類架構

### 搜尋與擷取模式
- <strong>混合式搜尋</strong>: 結合語意和關鍵字搜尋，以取得最佳結果
- <strong>分面搜尋</strong>: 多維度篩選和分類
- <strong>相關性調整</strong>: 針對特定領域需求的自訂評分演算法
- <strong>結果排序</strong>: 結合業務邏輯的進階排序

### 安全性模式
- <strong>文件層級安全性</strong>: 為每份文件提供精細的存取控制
- <strong>資料分類</strong>: 自動套用敏感度標籤和保護
- <strong>稽核記錄</strong>: 全面記錄所有 RAG 作業
- <strong>私隱保護</strong>: 偵測和遮蔽個人識別資料（PII）的功能

## 🔒 企業級安全性功能

### 驗證與授權
`AIProjectClient` 會使用你的 Azure CLI 身分識別。誰可以建立代理程式或讀取已上載檔案，取決於專案角色指派，而非提示中的指示。

### 資料保護
- <strong>加密</strong>: 為文件和搜尋索引提供端對端加密
- <strong>存取控制</strong>: 整合 Microsoft Entra ID，以管理使用者和群組權限
- <strong>資料駐留</strong>: 用於合規的地理位置資料控制
- <strong>備份與復原</strong>: 自動備份和災難復原功能

## 📈 效能最佳化

### 非同步處理模式
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### 記憶體管理
- <strong>串流處理</strong>: 處理大型文件而不會出現記憶體問題
- <strong>資源集區</strong>: 有效重用昂貴的資源
- <strong>垃圾回收</strong>: 最佳化記憶體配置模式
- <strong>連線管理</strong>: 妥善管理 Azure 服務連線的生命週期

### 快取策略
- <strong>查詢快取</strong>: 快取經常執行的搜尋
- <strong>文件快取</strong>: 為熱門文件提供記憶體內快取
- <strong>索引快取</strong>: 最佳化向量索引快取
- <strong>結果快取</strong>: 智能快取產生的回應

## 📊 企業級應用案例

### 知識管理
- **企業 Wiki**: 智能搜尋公司知識庫
- <strong>政策與程序</strong>: 自動提供合規和程序指引
- <strong>培訓材料</strong>: 提供智能學習與發展協助
- <strong>研究資料庫</strong>: 學術和研究論文分析系統

### 客戶支援
- <strong>支援知識庫</strong>: 自動產生客戶服務回覆
- <strong>產品說明文件</strong>: 智能擷取產品資訊
- <strong>疑難排解指南</strong>: 提供情境式問題解決協助
- <strong>常見問題系統</strong>: 根據文件集合動態產生常見問題

### 監管合規
- <strong>法律文件分析</strong>: 合約和法律文件智能分析
- <strong>合規監察</strong>: 自動檢查監管合規情況
- <strong>風險評估</strong>: 根據文件進行風險分析和報告
- <strong>稽核支援</strong>: 為稽核智能搜尋文件

## 🚀 生產環境部署

### 監控與可觀測性
- **Application Insights**: 詳細遙測和效能監控
- <strong>自訂指標</strong>: 追蹤和發出警示，監察業務專屬 KPI
- <strong>分散式追蹤</strong>: 端對端追蹤跨服務的要求
- <strong>健康狀態儀表板</strong>: 即時顯示系統健康狀態和效能

### 擴展性與可靠性
- <strong>自動調整規模</strong>: 根據負載和效能指標自動調整規模
- <strong>高可用性</strong>: 支援容錯移轉的多區域部署
- <strong>負載測試</strong>: 在企業級負載條件下驗證效能
- <strong>災難復原</strong>: 自動備份和復原程序

準備好建立可大規模處理敏感文件的企業級 RAG 系統了嗎？讓我們為企業設計智能知識系統! 🏢📖✨

## 程式碼實作

[筆記本版本](./05-dotnet-agent-framework.ipynb) · [檔案式應用程式](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

執行範例的方法：

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

或者直接使用 `dotnet run` ：

```bash
dotnet run 05-dotnet-agent-framework.cs
```

程式碼示範以下內容：

1. <strong>安裝套件</strong>: 安裝 Azure AI Agents 所需的 NuGet 套件
2. <strong>環境設定</strong>: 載入 Microsoft Foundry 端點和模型設定
3. <strong>上載文件</strong>: 上載文件以進行 RAG 處理
4. <strong>建立向量儲存區</strong>: 建立用於語意搜尋的向量儲存區
5. <strong>設定代理程式</strong>: 設定具備檔案搜尋功能的 AI 代理程式
6. <strong>執行查詢</strong>: 對已上載的文件執行查詢

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->