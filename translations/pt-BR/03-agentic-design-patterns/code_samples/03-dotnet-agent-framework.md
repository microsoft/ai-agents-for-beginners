# 🎨 Padrões de Design Agentic com Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de Aprendizagem

Este exemplo demonstra padrões de design de nível empresarial para criar agentes inteligentes usando o Microsoft Agent Framework em .NET com integração ao Microsoft Foundry (Responses API). Você aprenderá padrões profissionais e abordagens arquitetônicas que tornam os agentes prontos para produção, fáceis de manter e escaláveis.

### Padrões de Design Empresarial

- 🏭 **Padrão Factory**: Criação padronizada de agentes com injeção de dependência
- 🔧 **Padrão Builder**: Configuração e preparação de agentes com API fluente
- 🧵 **Padrões thread-safe**: Gerenciamento de conversas simultâneas
- 📋 **Padrão Repository**: Gerenciamento organizado de ferramentas e recursos

## 🎯 Benefícios Arquitetônicos Específicos do .NET

### Recursos Empresariais

- **Tipagem Forte**: Validação em tempo de compilação e suporte ao IntelliSense
- **Injeção de Dependência**: Integração com contêiner de DI integrado
- **Gerenciamento de Configuração**: Padrões IConfiguration e Options
- **Async/Await**: Suporte de primeira classe à programação assíncrona

### Padrões Prontos para Produção

- **Integração de Logs**: Suporte a ILogger e logs estruturados
- **Verificações de Integridade**: Monitoramento e diagnóstico integrados
- **Validação de Configuração**: Tipagem forte com anotações de dados
- **Tratamento de Erros**: Gerenciamento estruturado de exceções

## 🔧 Arquitetura Técnica

### Componentes Principais do .NET

- **Microsoft.Extensions.AI**: Abstrações unificadas de serviços de IA
- **Microsoft.Agents.AI**: Framework empresarial de orquestração de agentes
- **Microsoft Foundry (Responses API)**: Padrões de cliente de API de alto desempenho
- **Sistema de Configuração**: Integração com appsettings.json e o ambiente

### Implementação de Padrões de Design

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Padrões Empresariais Demonstrados

### 1. **Padrões Criacionais**

- **Fábrica de Agentes**: Criação centralizada de agentes com configuração consistente
- **Padrão Builder**: API fluente para configuração complexa de agentes
- **Padrão Singleton**: Recursos compartilhados e gerenciamento de configuração
- **Injeção de Dependência**: Baixo acoplamento e testabilidade

### 2. **Padrões Comportamentais**

- **Padrão Strategy**: Estratégias intercambiáveis de execução de ferramentas
- **Padrão Command**: Operações de agente encapsuladas com desfazer/refazer
- **Padrão Observer**: Gerenciamento do ciclo de vida do agente orientado a eventos
- **Template Method**: Fluxos de execução padronizados para agentes

### 3. **Padrões Estruturais**

- **Padrão Adapter**: Camada de integração do Microsoft Foundry (Responses API)
- **Padrão Decorator**: Aprimoramento dos recursos do agente
- **Padrão Facade**: Interfaces simplificadas de interação com agentes
- **Padrão Proxy**: Carregamento tardio e cache para melhorar o desempenho

## 📚 Princípios de Design do .NET

### Princípios SOLID

- **Responsabilidade Única**: Cada componente tem um propósito claro
- **Aberto/Fechado**: Extensível sem modificações
- **Substituição de Liskov**: Implementações de ferramentas baseadas em interfaces
- **Segregação de Interfaces**: Interfaces focadas e coesas
- **Inversão de Dependência**: Dependa de abstrações, não de implementações concretas

### Arquitetura Limpa

- **Camada de Domínio**: Abstrações centrais de agentes e ferramentas
- **Camada de Aplicação**: Orquestração de agentes e fluxos de trabalho
- **Camada de Infraestrutura**: Integração com o Microsoft Foundry (Responses API) e serviços externos
- **Camada de Apresentação**: Interação com o usuário e formatação de respostas

## 🔒 Considerações Empresariais

### Segurança

- **Gerenciamento de Credenciais**: Tratamento seguro de chaves de API com IConfiguration
- **Validação de Entrada**: Tipagem forte e validação com anotações de dados
- **Sanitização de Saída**: Processamento e filtragem seguros de respostas
- **Logs de Auditoria**: Rastreamento abrangente de operações

### Desempenho

- **Padrões Assíncronos**: Operações de E/S não bloqueantes
- **Pool de Conexões**: Gerenciamento eficiente de clientes HTTP
- **Cache**: Cache de respostas para melhorar o desempenho
- **Gerenciamento de Recursos**: Padrões adequados de liberação e limpeza

### Escalabilidade

- **Segurança de Threads**: Suporte à execução simultânea de agentes
- **Pool de Recursos**: Utilização eficiente de recursos
- **Gerenciamento de Carga**: Limitação de taxa e tratamento de contrapressão
- **Monitoramento**: Métricas de desempenho e verificações de integridade

## 🚀 Implantação em Produção

- **Gerenciamento de Configuração**: Configurações específicas para cada ambiente
- **Estratégia de Logs**: Logs estruturados com IDs de correlação
- **Tratamento de Erros**: Tratamento global de exceções com recuperação adequada
- **Monitoramento**: Application Insights e contadores de desempenho
- **Testes**: Testes unitários, testes de integração e padrões de teste de carga

Pronto para criar agentes inteligentes de nível empresarial com .NET? Vamos projetar algo robusto! 🏢✨

## 🚀 Introdução

Os agentes deste exemplo são executados no processo. Eles chamam a API Responses do projeto para inferência de modelos; não são versões de agentes registradas no Foundry. Os pacotes do SDK fixados marcam alguns tipos de Responses e ferramentas como experimentais; os exemplos habilitam explicitamente esses diagnósticos.

### Pré-requisitos

- [SDK do .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [assinatura do Azure](https://azure.microsoft.com/free/) com um projeto do Microsoft Foundry e uma implantação de modelo compatível com Responses
- A [CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — entre com `az login`

### Variáveis de Ambiente Obrigatórias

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

### Código de Exemplo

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