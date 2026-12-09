# 🛠️ Uso avançado de ferramentas com Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizagem

Este notebook demonstra padrões de integração de ferramentas de nível empresarial usando o Microsoft Agent Framework no .NET com Microsoft Foundry (Responses API). Você aprenderá a criar agentes sofisticados com várias ferramentas especializadas, aproveitando a tipagem forte do C# e os recursos empresariais do .NET.

### Recursos avançados de ferramentas que você dominará

- 🔧 **Arquitetura de várias ferramentas**: criação de agentes com vários recursos especializados
- 🎯 **Execução de ferramentas com segurança de tipos**: aproveitamento da validação em tempo de compilação do C#
- 📊 **Padrões empresariais de ferramentas**: design de ferramentas pronto para produção e tratamento de erros
- 🔗 **Composição de ferramentas**: combinação de ferramentas para fluxos de trabalho empresariais complexos

## 🎯 Benefícios da arquitetura de ferramentas do .NET

### Recursos empresariais de ferramentas

- **Validação em tempo de compilação**: a tipagem forte garante a correção dos parâmetros das ferramentas
- **Injeção de dependência**: integração com contêiner de IoC para gerenciamento de ferramentas
- **Padrões Async/Await**: execução de ferramentas sem bloqueio com gerenciamento adequado de recursos
- **Registro em log estruturado**: integração de registro em log incorporada para monitorar a execução das ferramentas

### Padrões prontos para produção

- **Tratamento de exceções**: gerenciamento abrangente de erros com exceções tipadas
- **Gerenciamento de recursos**: padrões adequados de descarte e gerenciamento de memória
- **Monitoramento de desempenho**: métricas e contadores de desempenho incorporados
- **Gerenciamento de configuração**: configuração com segurança de tipos e validação

## 🔧 Arquitetura técnica

### Componentes principais das ferramentas do .NET

- **Microsoft.Extensions.AI**: camada unificada de abstração de ferramentas
- **Microsoft.Agents.AI**: orquestração de ferramentas de nível empresarial
- **Microsoft Foundry (Responses API)**: cliente de API de alto desempenho com agrupamento de conexões

### Pipeline de execução de ferramentas

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Categorias e padrões de ferramentas

### 1. **Ferramentas de processamento de dados**

- **Validação de entrada**: tipagem forte com anotações de dados
- **Operações de transformação**: conversão e formatação de dados com segurança de tipos
- **Lógica de negócios**: ferramentas de cálculo e análise específicas do domínio
- **Formatação de saída**: geração de respostas estruturadas

### 2. **Ferramentas de integração** 

- **Conectores de API**: integração com serviços RESTful usando HttpClient
- **Ferramentas de banco de dados**: integração com Entity Framework para acesso a dados
- **Operações com arquivos**: operações seguras no sistema de arquivos com validação
- **Serviços externos**: padrões de integração com serviços de terceiros

### 3. **Ferramentas utilitárias**

- **Processamento de texto**: utilitários de manipulação e formatação de strings
- **Operações de data/hora**: cálculos de data/hora que respeitam a cultura
- **Ferramentas matemáticas**: cálculos de precisão e operações estatísticas
- **Ferramentas de validação**: validação de regras de negócios e verificação de dados

Pronto para criar agentes de nível empresarial com recursos poderosos de ferramentas e segurança de tipos no .NET? Vamos arquitetar algumas soluções de nível profissional! 🏢⚡

## 🚀 Primeiros passos

Os agentes deste exemplo são executados no processo. Eles chamam a API Responses do projeto para inferência do modelo; não são versões de agentes registradas no Foundry. Os pacotes do SDK fixados marcam alguns tipos de Responses e de ferramentas como experimentais; os exemplos optam explicitamente por esses diagnósticos.

### Pré-requisitos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [assinatura do Azure](https://azure.microsoft.com/free/) com um projeto Microsoft Foundry e uma implantação de modelo compatível com Responses
- A [CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — entre com `az login`

### Variáveis de ambiente necessárias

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

### Código de exemplo

Para executar o exemplo de código,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Ou usando a CLI do dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Consulte [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) para ver o código completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->