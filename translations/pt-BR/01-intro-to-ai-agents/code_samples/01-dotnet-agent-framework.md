# 🌍 Agente de viagens com IA e Microsoft Agent Framework (.NET)

## 📋 Visão geral do cenário

Este exemplo demonstra como criar um agente inteligente de planejamento de viagens usando o Microsoft Agent Framework para .NET. O agente pode gerar automaticamente itinerários personalizados de passeios de um dia para destinos aleatórios ao redor do mundo.

### Principais recursos:

- 🎲 **Seleção aleatória de destinos**: Usa uma ferramenta personalizada para escolher destinos de férias
- 🗺️ **Planejamento inteligente de viagens**: Cria itinerários detalhados para cada dia
- 🔄 **Streaming em tempo real**: Dá suporte a respostas imediatas e por streaming
- 🛠️ **Integração de ferramentas personalizadas**: Demonstra como ampliar os recursos do agente

## 🔧 Arquitetura técnica

### Tecnologias principais

- **Microsoft Agent Framework**: Implementação mais recente para .NET para o desenvolvimento de agentes de IA
- **Microsoft Foundry (Responses API)**: Usa a API Responses do Microsoft Foundry para inferência de modelos
- **Azure Identity**: Autenticação segura via `AzureCliCredential` (`az login`)
- **Configuração segura**: Gerenciamento de endpoints baseado em ambiente

### Componentes principais

1. **AIAgent**: O orquestrador principal do agente, que gerencia o fluxo da conversa
2. **Ferramentas personalizadas**: Função `GetRandomDestination()` disponível para o agente
3. **Cliente Responses**: Interface de conversa baseada no Microsoft Foundry Responses
4. **Suporte a streaming**: Recursos de geração de respostas em tempo real

### Padrão de integração

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Primeiros passos

Os agentes deste exemplo são executados no processo. Eles chamam a API Responses do projeto para inferência de modelos; não são versões de agente registradas no Foundry. Os pacotes do SDK fixados marcam alguns tipos de Responses e de ferramentas como experimentais; os exemplos habilitam explicitamente o uso desses tipos para evitar diagnósticos.

### Pré-requisitos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
- Uma [assinatura do Azure](https://azure.microsoft.com/free/) com um projeto do Microsoft Foundry e uma implantação de modelo compatível com Responses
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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Ou usando a CLI do dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Consulte [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) para ver o código completo.

## 🎓 Principais conclusões

1. **Arquitetura de agentes**: O Microsoft Agent Framework oferece uma abordagem clara e com segurança de tipos para criar agentes de IA em .NET
2. **Integração de ferramentas**: Funções decoradas com atributos `[Description]` ficam disponíveis como ferramentas para o agente
3. **Gerenciamento de configuração**: Variáveis de ambiente e tratamento seguro de credenciais seguem as práticas recomendadas do .NET
4. **API Responses do Microsoft Foundry**: O agente usa a API Responses do Microsoft Foundry por meio do SDK Azure.AI.Projects

## 🔗 Recursos adicionais

- [Documentação do Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDKs do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicativos de arquivo único do .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->