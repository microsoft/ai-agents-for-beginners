# 🎯 Padrões de Planejamento e Design com Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de Aprendizagem

Este notebook demonstra padrões de planejamento e design de nível empresarial para criar agentes inteligentes usando o Microsoft Agent Framework em .NET com Microsoft Foundry (Responses API). Você aprenderá a criar agentes capazes de decompor problemas complexos, planejar soluções com várias etapas e executar fluxos de trabalho sofisticados com os recursos empresariais do .NET.

## ⚙️ Pré-requisitos e Configuração

Os agentes deste exemplo são executados no processo. Eles chamam a Responses API do projeto para inferência de modelo; não são versões de agentes registradas no Foundry. Os pacotes do SDK fixados marcam alguns tipos de Responses e de ferramentas como experimentais; os exemplos habilitam explicitamente o uso desses diagnósticos.

**Ambiente de Desenvolvimento:**
- SDK do .NET 10 ou superior
- Visual Studio com suporte ao .NET 10 ou VS Code com a extensão C#
- Uma assinatura do Azure com um projeto Microsoft Foundry e uma implantação de modelo compatível com Responses
- A CLI do Azure — entre com `az login`

**Dependências Necessárias:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuração do Ambiente (arquivo .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Executando o Código

Esta lição inclui uma implementação de aplicativo de arquivo único do .NET. Para executá-la:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Ou use o comando dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementação do Código

A implementação completa está disponível em `07-dotnet-agent-framework.cs`, que demonstra:

- Carregar a configuração do ambiente com DotNetEnv
- Configurar o cliente do Microsoft Foundry e criar um agente de IA usando `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definir modelos de dados estruturados (Plan e TravelPlan) com serialização JSON
- Criar um agente de IA com saída estruturada usando o esquema JSON
- Executar solicitações de planejamento com respostas seguras quanto a tipos

## Conceitos Principais

### Planejamento Estruturado com Modelos Seguros quanto a Tipos

O agente usa classes C# para definir a estrutura das saídas de planejamento:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### Esquema JSON para Saídas Estruturadas

O agente é configurado para retornar respostas que correspondam ao esquema TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Instruções do Agente de Planejamento

O planejador recebe suas instruções de roteamento por meio de `ChatOptions.Instructions` e as usa para atribuir subtarefas aos agentes listados abaixo.

- FlightBooking: Para reservar voos e fornecer informações sobre voos
- HotelBooking: Para reservar hotéis e fornecer informações sobre hotéis
- CarRental: Para reservar carros e fornecer informações sobre aluguel de carros
- ActivitiesBooking: Para reservar atividades e fornecer informações sobre atividades
- DestinationInfo: Para fornecer informações sobre destinos
- DefaultAgent: Para lidar com solicitações gerais

## Saída Esperada

Quando você executar o agente com uma solicitação de planejamento de viagem, ele analisará a solicitação e gerará um plano estruturado com atribuições de tarefas adequadas a agentes especializados, formatado como JSON em conformidade com o esquema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->