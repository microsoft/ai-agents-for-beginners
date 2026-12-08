# 🎨 Padrões de conceção de agentes com Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizagem

Este exemplo demonstra padrões de conceção de nível empresarial para criar agentes inteligentes com o Microsoft Agent Framework em .NET, integrado com o Microsoft Foundry (Responses API). Vai aprender padrões profissionais e abordagens arquiteturais que tornam os agentes prontos para produção, fáceis de manter e escaláveis.

### Padrões de conceção empresariais

- 🏭 **Padrão de Fábrica**: Criação padronizada de agentes com injeção de dependências
- 🔧 **Padrão Builder**: Configuração e preparação fluentes de agentes
- 🧵 **Padrões seguros para threads**: Gestão de conversações concorrentes
- 📋 **Padrão de Repositório**: Gestão organizada de ferramentas e capacidades

## 🎯 Vantagens arquiteturais específicas do .NET

### Funcionalidades empresariais

- **Tipagem forte**: Validação em tempo de compilação e suporte do IntelliSense
- **Injeção de dependências**: Integração com o contentor de DI incorporado
- **Gestão da configuração**: Padrões IConfiguration e Options
- **Async/Await**: Suporte de primeira classe para programação assíncrona

### Padrões prontos para produção

- **Integração de registos**: Suporte de ILogger e registos estruturados
- **Verificações de estado**: Monitorização e diagnóstico incorporados
- **Validação da configuração**: Tipagem forte com anotações de dados
- **Tratamento de erros**: Gestão estruturada de exceções

## 🔧 Arquitetura técnica

### Componentes centrais do .NET

- **Microsoft.Extensions.AI**: Abstrações unificadas para serviços de IA
- **Microsoft.Agents.AI**: Framework empresarial de orquestração de agentes
- **Microsoft Foundry (Responses API)**: Padrões de cliente API de alto desempenho
- **Sistema de configuração**: Integração com appsettings.json e variáveis de ambiente

### Implementação de padrões de conceção

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Padrões empresariais demonstrados

### 1. **Padrões de criação**

- **Fábrica de agentes**: Criação centralizada de agentes com configuração consistente
- **Padrão Builder**: API fluente para configuração complexa de agentes
- **Padrão Singleton**: Recursos partilhados e gestão da configuração
- **Injeção de dependências**: Baixo acoplamento e facilidade de teste

### 2. **Padrões comportamentais**

- **Padrão Strategy**: Estratégias de execução de ferramentas intercambiáveis
- **Padrão Command**: Operações de agentes encapsuladas com anular/refazer
- **Padrão Observer**: Gestão do ciclo de vida dos agentes orientada por eventos
- **Método Template**: Fluxos de execução de agentes padronizados

### 3. **Padrões estruturais**

- **Padrão Adapter**: Camada de integração do Microsoft Foundry (Responses API)
- **Padrão Decorator**: Melhoria das capacidades dos agentes
- **Padrão Facade**: Interfaces simplificadas para interação com agentes
- **Padrão Proxy**: Carregamento diferido e colocação em cache para melhorar o desempenho

## 📚 Princípios de conceção do .NET

### Princípios SOLID

- **Responsabilidade única**: Cada componente tem uma finalidade clara
- **Aberto/Fechado**: Extensível sem modificações
- **Substituição de Liskov**: Implementações de ferramentas baseadas em interfaces
- **Segregação de interfaces**: Interfaces focadas e coesas
- **Inversão de dependências**: Dependência de abstrações, não de implementações concretas

### Arquitetura limpa

- **Camada de domínio**: Abstrações centrais de agentes e ferramentas
- **Camada de aplicação**: Orquestração e fluxos de trabalho dos agentes
- **Camada de infraestrutura**: Integração do Microsoft Foundry (Responses API) e serviços externos
- **Camada de apresentação**: Interação com o utilizador e formatação das respostas

## 🔒 Considerações empresariais

### Segurança

- **Gestão de credenciais**: Gestão segura de chaves de API com IConfiguration
- **Validação de entradas**: Tipagem forte e validação com anotações de dados
- **Saneamento de saídas**: Processamento e filtragem seguros das respostas
- **Registo de auditoria**: Acompanhamento abrangente das operações

### Desempenho

- **Padrões assíncronos**: Operações de E/S não bloqueantes
- **Agrupamento de ligações**: Gestão eficiente de clientes HTTP
- **Colocação em cache**: Colocação de respostas em cache para melhorar o desempenho
- **Gestão de recursos**: Padrões adequados de libertação e limpeza

### Escalabilidade

- **Segurança de threads**: Suporte para execução concorrente de agentes
- **Agrupamento de recursos**: Utilização eficiente dos recursos
- **Gestão de carga**: Limitação de taxa e gestão de contrapressão
- **Monitorização**: Métricas de desempenho e verificações de estado

## 🚀 Implementação em produção

- **Gestão da configuração**: Definições específicas do ambiente
- **Estratégia de registo**: Registos estruturados com IDs de correlação
- **Tratamento de erros**: Tratamento global de exceções com recuperação adequada
- **Monitorização**: Application Insights e contadores de desempenho
- **Testes**: Testes unitários, testes de integração e padrões de testes de carga

Pronto para criar agentes inteligentes de nível empresarial com .NET? Vamos conceber uma solução robusta! 🏢✨

## 🚀 Introdução

Os agentes deste exemplo são executados no processo. Chamam a API Responses do projeto para inferência de modelos; não são versões de agentes registadas no Foundry. Os pacotes SDK fixados assinalam alguns tipos de Responses e de ferramentas como experimentais; os exemplos optam explicitamente por estes diagnósticos.

### Pré-requisitos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [subscrição do Azure](https://azure.microsoft.com/free/) com um projeto Microsoft Foundry e uma implementação de modelo compatível com Responses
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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Ou utilizando a CLI do dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Consulte [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) para ver o código completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->