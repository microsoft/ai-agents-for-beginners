# 🛠️ Utilização avançada de ferramentas com o Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizagem

Este notebook demonstra padrões de integração de ferramentas de nível empresarial com o Microsoft Agent Framework em .NET e o Microsoft Foundry (Responses API). Aprenderá a criar agentes sofisticados com várias ferramentas especializadas, tirando partido da tipagem forte de C## e das funcionalidades empresariais do .NET.

### Funcionalidades avançadas de ferramentas que irá dominar

- 🔧 **Arquitetura com várias ferramentas**: Criar agentes com várias capacidades especializadas
- 🎯 **Execução de ferramentas com segurança de tipos**: Tirar partido da validação em tempo de compilação de C##
- 📊 **Padrões de ferramentas empresariais**: Conceção de ferramentas e tratamento de erros prontos para produção
- 🔗 **Composição de ferramentas**: Combinar ferramentas para fluxos de trabalho empresariais complexos

## 🎯 Vantagens da arquitetura de ferramentas do .NET

### Funcionalidades empresariais das ferramentas

- **Validação em tempo de compilação**: A tipagem forte garante a correção dos parâmetros das ferramentas
- **Injeção de dependências**: Integração com o contentor IoC para gestão de ferramentas
- **Padrões/async/await**: Execução de ferramentas sem bloqueios, com gestão adequada de recursos
- **Registo estruturado**: Integração de registo incorporada para monitorizar a execução das ferramentas

### Padrões prontos para produção

- **Tratamento de exceções**: Gestão abrangente de erros com exceções tipadas
- **Gestão de recursos**: Padrões adequados de libertação de recursos e gestão de memória
- **Monitorização do desempenho**: Métricas e contadores de desempenho incorporados
- **Gestão da configuração**: Configuração segura em termos de tipos, com validação

## 🔧 Arquitetura técnica

### Componentes principais de ferramentas do .NET

- **Microsoft.Extensions.AI**: Camada unificada de abstração de ferramentas
- **Microsoft.Agents.AI**: Orquestração de ferramentas de nível empresarial
- **Microsoft Foundry (Responses API)**: Cliente de API de elevado desempenho com agrupamento de ligações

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

- **Validação de entradas**: Tipagem forte com anotações de dados
- **Operações de transformação**: Conversão e formatação de dados com segurança de tipos
- **Lógica empresarial**: Ferramentas de cálculo e análise específicas do domínio
- **Formatação de resultados**: Geração de respostas estruturadas

### 2. **Ferramentas de integração** 

- **Conectores de API**: Integração de serviços RESTful com HttpClient
- **Ferramentas de bases de dados**: Integração com Entity Framework para acesso a dados
- **Operações com ficheiros**: Operações seguras no sistema de ficheiros, com validação
- **Serviços externos**: Padrões de integração de serviços de terceiros

### 3. **Ferramentas utilitárias**

- **Processamento de texto**: Utilitários de manipulação e formatação de cadeias de caracteres
- **Operações de data/e hora**: Cálculos de data sensíveis à cultura/e hora
- **Ferramentas matemáticas**: Cálculos de precisão e operações estatísticas
- **Ferramentas de validação**: Validação de regras empresariais e verificação de dados

Pronto para criar agentes de nível empresarial com capacidades de ferramentas poderosas e seguras em termos de tipos no .NET? Vamos conceber algumas soluções de nível profissional! 🏢⚡

## 🚀 Introdução

Os agentes deste exemplo são executados no processo. Chamam o projeto para utilizar a Responses API na inferência do modelo; não são versões de agentes registadas no Foundry. Os pacotes SDK fixados assinalam alguns tipos de Responses e de ferramentas como experimentais; os exemplos optam explicitamente por ativar esses diagnósticos.

### Pré-requisitos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [subscrição do Azure](https://azure.microsoft.com/free/) com um projeto do Microsoft Foundry e uma implementação de modelo compatível com Responses
- A [CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — inicie sessão com `az login`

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

Ou através da CLI do dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Consulte [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) para ver o código completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->