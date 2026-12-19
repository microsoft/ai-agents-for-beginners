# 🛠️ Uso avançado de ferramentas com o Microsoft Foundry (API Responses) (.NET)

## 📋 Objetivos de aprendizagem

Este notebook demonstra padrões de integração de ferramentas de nível empresarial usando o Microsoft Agent Framework em .NET com o Microsoft Foundry (API Responses). Você aprenderá a criar agentes sofisticados com várias ferramentas especializadas, aproveitando C#com tipagem forte e os recursos empresariais do .NET.

### Recursos avançados de ferramentas que você dominará

- 🔧 **Arquitetura de múltiplas ferramentas**: Criação de agentes com várias capacidades especializadas
- 🎯 **Execução de ferramentas com segurança de tipos**: Aproveitamento de C#para validação em tempo de compilação
- 📊 **Padrões empresariais de ferramentas**: Design de ferramentas e tratamento de erros prontos para produção
- 🔗 **Composição de ferramentas**: Combinação de ferramentas para fluxos de trabalho empresariais complexos

## 🎯 Benefícios da arquitetura de ferramentas do .NET

### Recursos de ferramentas empresariais

- **Validação em tempo de compilação**: A tipagem forte garante a correção dos parâmetros das ferramentas
- **Injeção de dependência**: Integração com contêiner IoC para gerenciamento de ferramentas
- **Padrões assíncronos/Await**: Execução de ferramentas sem bloqueio, com gerenciamento adequado de recursos
- **Registro estruturado em log**: Integração de registro em log incorporada para monitorar a execução de ferramentas

### Padrões prontos para produção

- **Tratamento de exceções**: Gerenciamento abrangente de erros com exceções tipadas
- **Gerenciamento de recursos**: Padrões adequados de descarte e gerenciamento de memória
- **Monitoramento de desempenho**: Métricas e contadores de desempenho incorporados
- **Gerenciamento de configuração**: Configuração com segurança de tipos e validação

## 🔧 Arquitetura técnica

### Componentes principais de ferramentas do .NET

- **Microsoft.Extensions.AI**: Camada unificada de abstração de ferramentas
- **Microsoft.Agents.AI**: Orquestração de ferramentas de nível empresarial
- **Microsoft Foundry (API Responses)**: Cliente de API de alto desempenho com pool de conexões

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

- **Validação de entrada**: Tipagem forte com anotações de dados
- **Operações de transformação**: Conversão e formatação de dados com segurança de tipos
- **Lógica de negócios**: Ferramentas de cálculo e análise específicas do domínio
- **Formatação de saída**: Geração de respostas estruturadas

### 2. **Ferramentas de integração** 

- **Conectores de API**: Integração com serviços RESTful usando HttpClient
- **Ferramentas de banco de dados**: Integração com Entity Framework para acesso a dados
- **Operações com arquivos**: Operações seguras no sistema de arquivos com validação
- **Serviços externos**: Padrões de integração com serviços de terceiros

### 3. **Ferramentas utilitárias**

- **Processamento de texto**: Utilitários de manipulação e formatação de strings
- **Data/Operações de hora**: Cálculos de data com reconhecimento de cultura/e hora
- **Ferramentas matemáticas**: Cálculos de precisão e operações estatísticas
- **Ferramentas de validação**: Validação de regras de negócios e verificação de dados

Pronto para criar agentes de nível empresarial com recursos poderosos de ferramentas com segurança de tipos em .NET? Vamos projetar soluções profissionais! 🏢⚡

## 🚀 Primeiros passos

Os agentes deste exemplo são executados no processo. Eles chamam a API Responses do projeto para inferência do modelo; não são versões de agente registradas no Foundry. Os pacotes do SDK fixados em versões específicas marcam alguns tipos de Responses e de ferramentas como experimentais; os exemplos habilitam explicitamente os diagnósticos correspondentes.

### Pré-requisitos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [assinatura do Azure](https://azure.microsoft.com/free/) com um projeto do Microsoft Foundry e uma implantação de modelo compatível com Responses
- A [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — entre com sua conta `az login`

### Variáveis de ambiente obrigatórias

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