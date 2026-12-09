# 🔍 使用 Microsoft Foundry 构建企业级 RAG (.NET)

## 📋 学习目标

使用 Microsoft Agent Framework 和一个版本化的 Microsoft Foundry 代理，根据提供的 `document.md`.

- 上传文档，并等待其在向量存储中完成索引。
- 为代理配置一个限定于该存储的 File Search 工具。
- 请求一个附带引用的回答。再尝试一个无关的问题，看看代理是否会遵循指令拒绝回答。
- 练习结束后，删除已上传的文件、存储和代理版本。

## 🎯 企业级 RAG 架构

### 核心企业组件
- **Microsoft Foundry**: 具备安全性与合规性的托管企业 AI 平台
- <strong>版本化代理</strong>: 声明式 Foundry 代理定义将 File Search 绑定到本次运行的向量存储
- <strong>向量存储管理</strong>: 企业级文档索引与检索
- <strong>身份集成</strong>: Microsoft Entra ID 身份验证和基于角色的访问控制

### .NET 企业级优势
- <strong>类型安全</strong>: 对 RAG 操作和数据结构进行编译时验证
- <strong>异步性能</strong>: 非阻塞式文档处理和搜索操作
- <strong>内存管理</strong>: 高效利用资源来处理大型文档集合
- <strong>集成模式</strong>: 通过依赖注入原生集成 Azure 服务

## 🏗️ 技术架构

### 企业级 RAG 流程
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### 核心 .NET 组件
- **Azure.AI.Projects**: 创建版本化代理，并获取项目范围内的文件、向量存储和 Responses 客户端。
- **Azure.Identity**: 使用 `AzureCliCredential` 之后 `az login`.
- **Microsoft Agent Framework**: 将绑定到版本的 Responses 客户端适配为 `AIAgent` 并在其中提出问题 `AgentSession`.

## 🔧 企业级功能与优势

安全性、扩展和部署部分介绍的是扩展示例时需要考虑的事项，并非此演示实际实现的控制措施。

### 安全与合规
- **Microsoft Entra ID 集成**: 企业身份管理与身份验证
- <strong>基于角色的访问</strong>: 对文档访问和操作进行精细化权限控制
- <strong>数据保护</strong>: 对敏感文档进行静态和传输加密
- <strong>审计日志记录</strong>: 全面跟踪活动，以满足合规要求

### 性能与可扩展性
- <strong>连接池</strong>: 高效管理 Azure 服务连接
- <strong>异步处理</strong>: 适用于高吞吐量场景的非阻塞操作
- <strong>缓存策略</strong>: 对频繁访问的文档进行智能缓存
- <strong>负载均衡</strong>: 用于大规模部署的分布式处理

### 管理与监控
- <strong>运行状况检查</strong>: 内置 RAG 系统组件监控
- <strong>性能指标</strong>: 关于搜索质量和响应时间的详细分析
- <strong>错误处理</strong>: 全面的异常管理与重试策略
- <strong>配置管理</strong>: 经过验证的环境专属设置

## ⚙️ 先决条件与设置

从 `05-agentic-rag/code_samples` 以便 `document.md` 能够解析。使用 C# (.NET Interactive) 内核运行笔记本。固定版本的 SDK 包将某些 Responses 和工具类型标记为实验性；示例会明确选择启用这些诊断。

**开发环境:**
- .NET 10 SDK 或更高版本
- 支持 .NET 10 的 Visual Studio，或搭配 C# 扩展的 VS Code
- 拥有 Microsoft Foundry 访问权限的 Azure 订阅

**所需的 NuGet 包:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**环境与权限:** 使用 `az login`登录。你的身份需要在项目中拥有 **Foundry User** 角色，才能创建代理版本并使用 File Search。请按照 [课程设置](../../00-course-setup/README.md) 验证项目访问权限。设置这些 shell 变量，或将其放入未跟踪的 `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

部署必须支持 Responses 和 File Search。应用只会上传提供的 `document.md`，等待索引完成，然后查询其创建的版本。应用会尝试删除该版本、向量存储和已上传的文件，删除操作在 `finally`中执行。如果运行中断，请检查项目中是否有遗留资源。

## 📊 企业级 RAG 模式

### 文档管理模式
- <strong>批量上传</strong>: 高效处理大型文档集合
- <strong>增量更新</strong>: 实时添加和修改文档
- <strong>版本控制</strong>: 文档版本管理与变更跟踪
- <strong>元数据管理</strong>: 丰富的文档属性和分类体系

### 搜索与检索模式
- <strong>混合搜索</strong>: 结合语义搜索与关键词搜索，以获得最佳结果
- <strong>分面搜索</strong>: 多维筛选与分类
- <strong>相关性调优</strong>: 针对特定领域需求的自定义评分算法
- <strong>结果排序</strong>: 集成业务逻辑的高级排序

### 安全模式
- <strong>文档级安全</strong>: 针对每份文档的精细化访问控制
- <strong>数据分类</strong>: 自动敏感度标记与保护
- <strong>审计跟踪</strong>: 全面记录所有 RAG 操作
- <strong>隐私保护</strong>: PII 检测与脱敏功能

## 🔒 企业级安全功能

### 身份验证与授权
`AIProjectClient` 使用你的 Azure CLI 身份。谁可以创建代理或读取已上传的文件，由项目角色分配决定，而非提示中的指令。

### 数据保护
- <strong>加密</strong>: 对文档和搜索索引进行端到端加密
- <strong>访问控制</strong>: 与 Microsoft Entra ID 集成，以管理用户和组权限
- <strong>数据驻留</strong>: 用于满足合规要求的地理位置数据控制
- <strong>备份与恢复</strong>: 自动备份与灾难恢复功能

## 📈 性能优化

### 异步处理模式
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### 内存管理
- <strong>流式处理</strong>: 处理大型文档，避免内存问题
- <strong>资源池化</strong>: 高效复用开销较大的资源
- <strong>垃圾回收</strong>: 优化内存分配模式
- <strong>连接管理</strong>: 妥善管理 Azure 服务连接的生命周期

### 缓存策略
- <strong>查询缓存</strong>: 缓存频繁执行的搜索
- <strong>文档缓存</strong>: 对热点文档进行内存缓存
- <strong>索引缓存</strong>: 优化向量索引缓存
- <strong>结果缓存</strong>: 智能缓存生成的响应

## 📊 企业级应用场景

### 知识管理
- **企业 Wiki**: 在公司知识库中进行智能搜索
- <strong>政策与流程</strong>: 自动提供合规与流程指导
- <strong>培训材料</strong>: 智能学习与发展辅助
- <strong>研究数据库</strong>: 学术与研究论文分析系统

### 客户支持
- <strong>支持知识库</strong>: 自动生成客户服务答复
- <strong>产品文档</strong>: 智能检索产品信息
- <strong>故障排除指南</strong>: 情境化问题解决辅助
- <strong>常见问题系统</strong>: 从文档集合动态生成常见问题

### 法规合规
- <strong>法律文档分析</strong>: 合同与法律文档智能分析
- <strong>合规监控</strong>: 自动检查法规合规情况
- <strong>风险评估</strong>: 基于文档的风险分析与报告
- <strong>审计支持</strong>: 用于审计的智能文档发现

## 🚀 生产环境部署

### 监控与可观测性
- **Application Insights**: 详细的遥测数据与性能监控
- <strong>自定义指标</strong>: 针对业务的关键绩效指标跟踪与警报
- <strong>分布式跟踪</strong>: 跨服务端到端跟踪请求
- <strong>运行状况仪表板</strong>: 实时可视化系统运行状况与性能

### 可扩展性与可靠性
- <strong>自动缩放</strong>: 根据负载和性能指标自动缩放
- <strong>高可用性</strong>: 具备故障转移能力的多区域部署
- <strong>负载测试</strong>: 在企业级负载条件下验证性能
- <strong>灾难恢复</strong>: 自动备份与恢复流程

准备好构建能够大规模处理敏感文档的企业级 RAG 系统了吗？让我们为企业设计智能知识系统! 🏢📖✨

## 代码实现

[笔记本版本](./05-dotnet-agent-framework.ipynb) · [基于文件的应用](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

运行示例：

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

代码演示了以下内容：

1. <strong>安装包</strong>: 安装 Azure AI Agents 所需的 NuGet 包
2. <strong>环境配置</strong>: 加载 Microsoft Foundry 终结点和模型设置
3. <strong>文档上传</strong>: 上传文档以进行 RAG 处理
4. <strong>创建向量存储</strong>: 创建用于语义搜索的向量存储
5. <strong>代理配置</strong>: 设置具备文件搜索功能的 AI 代理
6. <strong>查询执行</strong>: 针对已上传的文档运行查询

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->