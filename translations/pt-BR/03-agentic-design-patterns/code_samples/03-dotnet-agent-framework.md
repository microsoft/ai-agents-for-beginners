# 🎨 Padrões de design agêntico com Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizagem

Este exemplo demonstra padrões de design de nível empresarial para criar agentes inteligentes usando o Microsoft Agent Framework no .NET com a integração do Microsoft Foundry (Responses API) . Você aprenderá padrões profissionais e abordagens arquiteturais que tornam os agentes prontos para produção, fáceis de manter e escaláveis.

### Padrões de design empresariais

- 🏭 **Padrão Factory**: Criação padronizada de agentes com injeção de dependência
- 🔧 **Padrão Builder**: Configuração e preparação fluentes de agentes
- 🧵 **Padrões thread-safe**: Gerenciamento simultâneo de conversas
- 📋 **Padrão Repository**: Gerenciamento organizado de ferramentas e recursos

## 🎯 Benefícios arquiteturais específicos do .NET

### Recursos empresariais

- **Tipagem forte**: Validação em tempo de compilação e suporte ao IntelliSense
- **Injeção de dependência**: Integração com contêiner de DI integrado
- **Gerenciamento de configuração**: Padrões IConfiguration e Options
- **Async/Await**: Suporte de primeira classe à programação assíncrona

### Padrões prontos para produção

- **Integração de logs**: Suporte a ILogger e logs estruturados
- **Verificações de integridade**: Monitoramento e diagnóstico integrados
- **Validação de configuração**: Tipagem forte com anotações de dados
- **Tratamento de erros**: Gerenciamento estruturado de exceções

## 🔧 Arquitetura técnica

### Componentes principais do .NET

- **Microsoft.Extensions.AI**: Abstrações unificadas de serviços de IA
- **Microsoft.Agents.AI**: Framework empresarial de orquestração de agentes
- **Microsoft Foundry (Responses API)**: Padrões de cliente de API de alto desempenho
- **Sistema de configuração**: Integração com appsettings.json e o ambiente

### Implementação de padrões de design

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Padrões empresariais demonstrados

### 1. **Padrões de criação**

- **Factory de agentes**: Criação centralizada de agentes com configuração consistente
- **Padrão Builder**: API fluente para configuração complexa de agentes
- **Padrão Singleton**: Recursos compartilhados e gerenciamento de configuração
- **Injeção de dependência**: Baixo acoplamento e testabilidade

### 2. **Padrões comportamentais**

- **Padrão Strategy**: Estratégias intercambiáveis de execução de ferramentas
- **Padrão Command**: Operações de agente encapsuladas com desfazer/refazer
- **Padrão Observer**: Gerenciamento do ciclo de vida do agente orientado a eventos
- **Template Method**: Fluxos de execução de agentes padronizados

### 3. **Padrões estruturais**

- **Padrão Adapter**: Microsoft Foundry (Responses API) camada de integração
- **Padrão Decorator**: Aprimoramento dos recursos do agente
- **Padrão Facade**: Interfaces simplificadas de interação com agentes
- **Padrão Proxy**: Carregamento lento e cache para melhorar o desempenho

## 📚 Princípios de design do .NET

### Princípios SOLID

- **Responsabilidade única**: Cada componente tem uma finalidade clara
- **Aberto/Fechado**: Extensível sem modificações
- **Substituição de Liskov**: Implementações de ferramentas baseadas em interfaces
- **Segregação de interfaces**: Interfaces específicas e coesas
- **Inversão de dependência**: Dependa de abstrações, não de implementações concretas

### Arquitetura limpa

- **Camada de domínio**: Abstrações principais de agentes e ferramentas
- **Camada de aplicação**: Orquestração de agentes e fluxos de trabalho
- **Camada de infraestrutura**: Microsoft Foundry (Responses API) integração e serviços externos
- **Camada de apresentação**: Interação com o usuário e formatação de respostas

## 🔒 Considerações empresariais

### Segurança

- **Gerenciamento de credenciais**: Tratamento seguro de chaves de API com IConfiguration
- **Validação de entrada**: Tipagem forte e validação de anotações de dados
- **Sanitização de saída**: Processamento e filtragem seguros de respostas
- **Logs de auditoria**: Rastreamento abrangente de operações

### Desempenho

- **Padrões assíncronos**: Operações de E/S sem bloqueio
- **Pool de conexões**: Gerenciamento eficiente de clientes HTTP
- **Cache**: Cache de respostas para melhorar o desempenho
- **Gerenciamento de recursos**: Padrões adequados de descarte e limpeza

### Escalabilidade

- **Segurança de threads**: Suporte à execução simultânea de agentes
- **Pool de recursos**: Utilização eficiente de recursos
- **Gerenciamento de carga**: Limitação de taxa e gerenciamento de contrapressão
- **Monitoramento**: Métricas de desempenho e verificações de integridade

## 🚀 Implantação em produção

- **Gerenciamento de configuração**: Configurações específicas do ambiente
- **Estratégia de logs**: Logs estruturados com IDs de correlação
- **Tratamento de erros**: Tratamento global de exceções com recuperação adequada
- **Monitoramento**: Application Insights e contadores de desempenho
- **Testes**: Padrões de testes unitários, testes de integração e testes de carga

Pronto para criar agentes inteligentes de nível empresarial com .NET? Vamos projetar uma solução robusta! 🏢✨

## 🚀 Introdução

Os agentes deste exemplo são executados no processo. Eles chamam a Responses API do projeto para inferência de modelos; não são versões de agentes registradas no Foundry. Os pacotes do SDK fixados marcam alguns tipos de Responses e de ferramentas como experimentais; os exemplos optam explicitamente por esses diagnósticos.

### Pré-requisitos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [assinatura do Azure](https://azure.microsoft.com/free/) com um projeto do Microsoft Foundry e uma implantação de modelo compatível com Responses
- A [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — entre com `az login`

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Ou usando a CLI do dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Consulte [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) para ver o código completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->