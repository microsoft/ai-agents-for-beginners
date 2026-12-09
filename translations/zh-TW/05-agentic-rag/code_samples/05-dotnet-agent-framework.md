# 🔍 使用 Microsoft Foundry 建置企業級 RAG (.NET)

## 📋 學習目標

使用 Microsoft Agent Framework 和具版本控管的 Microsoft Foundry 代理程式，根據提供的 `document.md`.

- 上傳文件，並等待文件完成向量儲存區索引。
- 為代理程式提供限定於該儲存區的 File Search 工具。
- 要求代理程式提供附有引用來源的答案。再嘗試提出無關問題，看看代理程式是否遵循指示婉拒回答。
- 練習結束後，移除上傳的檔案、儲存區和代理程式版本。

## 🎯 企業級 RAG 架構

### 企業核心元件
- **Microsoft Foundry**: 具備安全性與合規性的受控企業級 AI 平台
- <strong>具版本控管的代理程式</strong>: 宣告式 Foundry 代理程式定義會將 File Search 綁定至本次執行使用的向量儲存區
- <strong>向量儲存區管理</strong>: 企業級文件索引與擷取
- <strong>身分識別整合</strong>: Microsoft Entra ID 驗證與角色型存取控制

### .NET 企業級優勢
- <strong>型別安全</strong>: 在編譯時期驗證 RAG 作業與資料結構
- <strong>非同步效能</strong>: 非封鎖式文件處理與搜尋作業
- <strong>記憶體管理</strong>: 有效運用大型文件集合的資源
- <strong>整合模式</strong>: 透過相依性插入原生整合 Azure 服務

## 🏗️ 技術架構

### 企業級 RAG 管線
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### .NET 核心元件
- **Azure.AI.Projects**: 建立具版本控管的代理程式，並取得專案範圍的檔案、向量儲存區和 Responses 用戶端。
- **Azure.Identity**: 使用 `AzureCliCredential` 之後 `az login`.
- **Microsoft Agent Framework**: 將與版本綁定的 Responses 用戶端轉接為 `AIAgent` 並在其中提出問題 `AgentSession`.

## 🔧 企業功能與優勢

安全性、擴充性和部署等章節說明的是擴充此範例時應考量的事項，並非此示範實際實作的控制措施。

### 安全性與合規性
- **Microsoft Entra ID 整合**: 企業身分識別管理與驗證
- <strong>角色型存取</strong>: 文件存取與作業的精細權限
- <strong>資料保護</strong>: 保護敏感文件的靜態與傳輸中加密
- <strong>稽核記錄</strong>: 符合合規要求的完整活動追蹤

### 效能與擴充性
- <strong>連線集區</strong>: 有效管理 Azure 服務連線
- <strong>非同步處理</strong>: 適用於高輸送量情境的非封鎖作業
- <strong>快取策略</strong>: 為常用文件進行智慧型快取
- <strong>負載平衡</strong>: 適用於大規模部署的分散式處理

### 管理與監控
- <strong>健康狀態檢查</strong>: 內建 RAG 系統元件監控
- <strong>效能指標</strong>: 搜尋品質與回應時間的詳細分析
- <strong>錯誤處理</strong>: 搭配重試原則的完整例外狀況管理
- <strong>組態管理</strong>: 具驗證功能的環境專屬設定

## ⚙️ 先決條件與設定

請從 `05-agentic-rag/code_samples` 讓 `document.md` 能夠解析。筆記本請使用 C# (.NET Interactive) 核心。固定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性功能；範例會明確選擇啟用這些診斷。

**開發環境:**
- .NET 10 SDK 或更新版本
- 支援 .NET 10 的 Visual Studio，或搭配 C# 擴充功能的 VS Code
- 具備 Microsoft Foundry 存取權的 Azure 訂用帳戶

**必要的 NuGet 套件:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**環境與權限:** 使用 `az login`登入。您的身分識別需要在專案中具備 **Foundry 使用者** 角色，才能建立代理程式版本並使用 File Search。請依照 [課程設定](../../00-course-setup/README.md) 確認專案存取權。設定這些 Shell 變數，或將其放入未追蹤的 `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

部署環境必須支援 Responses 和 File Search。應用程式只會上傳提供的 `document.md`，等待索引完成，再查詢所建立的版本。應用程式會嘗試刪除該版本、向量儲存區和上傳的檔案，並在 `finally`中執行。如果執行中斷，請檢查專案是否有殘留項目。

## 📊 企業級 RAG 模式

### 文件管理模式
- <strong>大量上傳</strong>: 有效處理大型文件集合
- <strong>增量更新</strong>: 即時新增與修改文件
- <strong>版本控制</strong>: 文件版本管理與變更追蹤
- <strong>中繼資料管理</strong>: 豐富的文件屬性與分類法

### 搜尋與擷取模式
- <strong>混合式搜尋</strong>: 結合語意與關鍵字搜尋，以獲得最佳結果
- <strong>分面搜尋</strong>: 多維度篩選與分類
- <strong>相關性調校</strong>: 符合領域需求的自訂評分演算法
- <strong>結果排序</strong>: 整合商業邏輯的進階排序

### 安全性模式
- <strong>文件層級安全性</strong>: 針對每份文件進行精細存取控制
- <strong>資料分類</strong>: 自動套用敏感度標籤與保護
- <strong>稽核軌跡</strong>: 完整記錄所有 RAG 作業
- <strong>隱私權保護</strong>: PII 偵測與遮蔽功能

## 🔒 企業級安全性功能

### 驗證與授權
`AIProjectClient` 使用您的 Azure CLI 身分識別。誰能建立代理程式或讀取上傳檔案，取決於專案角色指派，而非提示中的指示。

### 資料保護
- <strong>加密</strong>: 文件與搜尋索引的端對端加密
- <strong>存取控制</strong>: 與 Microsoft Entra ID 整合，以管理使用者和群組權限
- <strong>資料落地位置</strong>: 符合合規要求的地理資料位置控制
- <strong>備份與復原</strong>: 自動備份與災難復原功能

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
- <strong>串流處理</strong>: 處理大型文件而不造成記憶體問題
- <strong>資源集區</strong>: 有效重複使用昂貴資源
- <strong>記憶體回收</strong>: 最佳化記憶體配置模式
- <strong>連線管理</strong>: 妥善管理 Azure 服務連線的生命週期

### 快取策略
- <strong>查詢快取</strong>: 快取經常執行的搜尋
- <strong>文件快取</strong>: 對熱門文件進行記憶體內快取
- <strong>索引快取</strong>: 最佳化向量索引快取
- <strong>結果快取</strong>: 智慧型快取產生的回應

## 📊 企業使用案例

### 知識管理
- **企業 Wiki**: 智慧搜尋公司知識庫
- <strong>政策與程序</strong>: 自動提供合規與程序指引
- <strong>訓練教材</strong>: 智慧學習與發展協助
- <strong>研究資料庫</strong>: 學術與研究論文分析系統

### 客戶支援
- <strong>支援知識庫</strong>: 自動回覆客戶服務問題
- <strong>產品文件</strong>: 智慧擷取產品資訊
- <strong>疑難排解指南</strong>: 提供情境式問題解決協助
- <strong>常見問題系統</strong>: 從文件集合動態產生常見問題

### 法規遵循
- <strong>法律文件分析</strong>: 合約與法律文件智慧分析
- <strong>合規監控</strong>: 自動檢查法規遵循情況
- <strong>風險評估</strong>: 以文件為基礎的風險分析與報告
- <strong>稽核支援</strong>: 智慧探索稽核所需文件

## 🚀 生產環境部署

### 監控與可觀測性
- **Application Insights**: 詳細遙測與效能監控
- <strong>自訂指標</strong>: 追蹤業務專屬 KPI 並設定警示
- <strong>分散式追蹤</strong>: 跨服務端對端追蹤要求
- <strong>健康狀態儀表板</strong>: 即時呈現系統健康狀態與效能

### 擴充性與可靠性
- <strong>自動調整規模</strong>: 根據負載與效能指標自動調整規模
- <strong>高可用性</strong>: 具備容錯移轉功能的多區域部署
- <strong>負載測試</strong>: 在企業級負載條件下驗證效能
- <strong>災難復原</strong>: 自動備份與復原程序

準備好建置能大規模處理敏感文件的企業級 RAG 系統了嗎？讓我們為企業打造智慧知識系統! 🏢📖✨

## 程式碼實作

[筆記本版本](./05-dotnet-agent-framework.ipynb) · [檔案應用程式](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

執行範例：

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

程式碼示範了：

1. <strong>安裝套件</strong>: 安裝 Azure AI Agents 所需的 NuGet 套件
2. <strong>環境設定</strong>: 載入 Microsoft Foundry 端點和模型設定
3. <strong>文件上傳</strong>: 上傳文件以進行 RAG 處理
4. <strong>建立向量儲存區</strong>: 建立用於語意搜尋的向量儲存區
5. <strong>代理程式設定</strong>: 設定具備檔案搜尋功能的 AI 代理程式
6. <strong>執行查詢</strong>: 針對已上傳的文件執行查詢

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->