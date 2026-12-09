# 🎨 使用 Microsoft Foundry (Responses API) 的智能体设计模式 (.NET)

## 📋 学习目标

本示例演示如何使用 .NET 中的 Microsoft Agent Framework 并集成 Microsoft Foundry (Responses API)，构建智能体时采用企业级设计模式。你将了解专业模式和架构方法，让智能体具备生产就绪、易于维护和可扩展的特性。

### 企业级设计模式

- 🏭 <strong>工厂模式</strong>：通过依赖注入标准化创建智能体
- 🔧 <strong>构建器模式</strong>：以流畅的方式配置和设置智能体
- 🧵 <strong>线程安全模式</strong>：并发管理对话
- 📋 <strong>存储库模式</strong>：有序管理工具和功能

## 🎯 .NET 专属架构优势

### 企业级功能

- <strong>强类型</strong>：编译时验证和 IntelliSense 支持
- <strong>依赖注入</strong>：内置 DI 容器集成
- <strong>配置管理</strong>：IConfiguration 和 Options 模式
- **Async/Await**：一流的异步编程支持

### 适用于生产环境的模式

- <strong>日志集成</strong>：ILogger 和结构化日志支持
- <strong>运行状况检查</strong>：内置监视和诊断
- <strong>配置验证</strong>：通过数据注释实现强类型
- <strong>错误处理</strong>：结构化异常管理

## 🔧 技术架构

### .NET 核心组件

- **Microsoft.Extensions.AI**：统一的 AI 服务抽象
- **Microsoft.Agents.AI**：企业级智能体编排框架
- **Microsoft Foundry (Responses API)**：高性能 API 客户端模式
- <strong>配置系统</strong>：appsettings.json 和环境集成

### 设计模式实现

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ 展示的企业级模式

### 1. <strong>创建型模式</strong>

- <strong>智能体工厂</strong>：集中创建智能体并采用一致的配置
- <strong>构建器模式</strong>：用于复杂智能体配置的流畅 API
- <strong>单例模式</strong>：共享资源和配置管理
- <strong>依赖注入</strong>：松耦合和可测试性

### 2. <strong>行为型模式</strong>

- <strong>策略模式</strong>：可互换的工具执行策略
- <strong>命令模式</strong>：封装智能体操作并支持撤销/重做
- <strong>观察者模式</strong>：基于事件的智能体生命周期管理
- <strong>模板方法</strong>：标准化智能体执行工作流

### 3. <strong>结构型模式</strong>

- <strong>适配器模式</strong>：Microsoft Foundry (Responses API) 集成层
- <strong>装饰器模式</strong>：增强智能体功能
- <strong>外观模式</strong>：简化智能体交互接口
- <strong>代理模式</strong>：通过延迟加载和缓存提升性能

## 📚 .NET 设计原则

### SOLID 原则

- <strong>单一职责</strong>：每个组件都有一个明确的用途
- <strong>开闭原则</strong>：无需修改即可扩展
- <strong>里氏替换</strong>：基于接口实现工具
- <strong>接口隔离</strong>：专注且内聚的接口
- <strong>依赖倒置</strong>：依赖抽象，而非具体实现

### 整洁架构

- <strong>领域层</strong>：核心智能体和工具抽象
- <strong>应用层</strong>：智能体编排和工作流
- <strong>基础设施层</strong>：Microsoft Foundry (Responses API) 集成和外部服务
- <strong>表示层</strong>：用户交互和响应格式化

## 🔒 企业级注意事项

### 安全性

- <strong>凭据管理</strong>：通过 IConfiguration 安全处理 API 密钥
- <strong>输入验证</strong>：强类型和数据注释验证
- <strong>输出清理</strong>：安全的响应处理和筛选
- <strong>审计日志</strong>：全面跟踪操作

### 性能

- <strong>异步模式</strong>：非阻塞 I/O 操作
- <strong>连接池</strong>：高效管理 HTTP 客户端
- <strong>缓存</strong>：通过响应缓存提升性能
- <strong>资源管理</strong>：正确的释放和清理模式

### 可伸缩性

- <strong>线程安全</strong>：支持并发执行智能体
- <strong>资源池化</strong>：高效利用资源
- <strong>负载管理</strong>：速率限制和反压处理
- <strong>监视</strong>：性能指标和运行状况检查

## 🚀 生产部署

- <strong>配置管理</strong>：特定于环境的设置
- <strong>日志记录策略</strong>：使用关联 ID 的结构化日志
- <strong>错误处理</strong>：全局异常处理和适当的恢复机制
- <strong>监视</strong>：Application Insights 和性能计数器
- <strong>测试</strong>：单元测试、集成测试和负载测试模式

准备好使用 .NET 构建企业级智能体了吗？让我们设计一个稳健的解决方案！🏢✨

## 🚀 开始使用

此示例中的智能体在进程内运行。它们调用项目 Responses API 进行模型推理；它们不是在 Foundry 中注册的智能体版本。固定版本的 SDK 包将某些 Responses 和工具类型标记为实验性；示例会显式选择启用这些诊断。

### 先决条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更高版本
- 一个包含 Microsoft Foundry 项目和支持 Responses 的模型部署的 [Azure 订阅](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用 `az login` 登录

### 必需的环境变量

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### 示例代码

若要运行代码示例，

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

或者使用 dotnet CLI：

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

完整代码请参阅 [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->