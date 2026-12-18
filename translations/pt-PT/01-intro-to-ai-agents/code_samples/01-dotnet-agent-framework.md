# 🌍 Agente de viagens com IA com o Microsoft Agent Framework (.NET)

## 📋 Descrição do cenário

Este exemplo demonstra como criar um agente inteligente de planeamento de viagens com o Microsoft Agent Framework para .NET. O agente pode gerar automaticamente itinerários personalizados para excursões de um dia a destinos aleatórios em todo o mundo.

### Principais capacidades:

- 🎲 **Seleção aleatória de destinos**: Utiliza uma ferramenta personalizada para escolher destinos de férias
- 🗺️ **Planeamento inteligente de viagens**: Cria itinerários detalhados, dia a dia
- 🔄 **Transmissão em fluxo em tempo real**: Suporta respostas imediatas e em fluxo
- 🛠️ **Integração de ferramentas personalizadas**: Demonstra como expandir as capacidades do agente

## 🔧 Arquitetura técnica

### Tecnologias principais

- **Microsoft Agent Framework**: Implementação .NET mais recente para o desenvolvimento de agentes de IA
- **Microsoft Foundry (API Responses)**: Utiliza a API Responses do Microsoft Foundry para a inferência do modelo
- **Azure Identity**: Início de sessão seguro através de `AzureCliCredential` (`az login`)
- **Configuração segura**: Gestão de pontos finais baseada no ambiente

### Componentes principais

1. **AIAgent**: O orquestrador principal do agente, que gere o fluxo da conversa
2. **Ferramentas personalizadas**: `GetRandomDestination()` função disponível para o agente
3. **Cliente Responses**: Interface de conversação baseada no Microsoft Foundry Responses
4. **Suporte de transmissão em fluxo**: Capacidades de geração de respostas em tempo real

### Padrão de integração

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Como começar

Os agentes deste exemplo são executados no processo. Chamam a API Responses do projeto para a inferência do modelo; não são versões de agentes registadas no Foundry. Os pacotes SDK fixados assinalam alguns tipos de Responses e de ferramentas como experimentais; os exemplos optam explicitamente por esses diagnósticos.

### Pré-requisitos

- [SDK do .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou superior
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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Ou utilizando a CLI do dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Consulte [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) para ver o código completo.

## 🎓 Principais conclusões

1. **Arquitetura do agente**: O Microsoft Agent Framework proporciona uma abordagem clara e segura em termos de tipos para criar agentes de IA em .NET
2. **Integração de ferramentas**: As funções decoradas com atributos `[Description]` ficam disponíveis como ferramentas para o agente
3. **Gestão da configuração**: As variáveis de ambiente e a gestão segura das credenciais seguem as melhores práticas do .NET
4. **API Responses do Microsoft Foundry**: O agente utiliza a API Responses do Microsoft Foundry através do SDK Azure.AI.Projects

## 🔗 Recursos adicionais

- [Documentação do Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDKs do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicações .NET de ficheiro único](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->