# 🎯 Padrões de planeamento e conceção com Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizagem

Este bloco de notas demonstra padrões de planeamento e conceção de nível empresarial para criar agentes inteligentes com o Microsoft Agent Framework em .NET e o Microsoft Foundry (Responses API). Vai aprender a criar agentes capazes de decompor problemas complexos, planear soluções com várias etapas e executar fluxos de trabalho sofisticados com as funcionalidades empresariais do .NET.

## ⚙️ Pré-requisitos e configuração

Os agentes deste exemplo são executados no processo. Chamam a API Responses do projeto para inferência do modelo; não são versões de agentes registadas no Foundry. Os pacotes SDK fixados assinalam alguns tipos de Responses e ferramentas como experimentais; os exemplos ativam explicitamente esses diagnósticos.

**Ambiente de desenvolvimento:**
- SDK .NET 10 ou superior
- Visual Studio com suporte para .NET 10 ou VS Code com a extensão C#
- Uma subscrição do Azure com um projeto Microsoft Foundry e uma implementação de modelo compatível com Responses
- O Azure CLI — inicie sessão com `az login`

**Dependências necessárias:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuração do ambiente (ficheiro .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Executar o código

Esta lição inclui uma implementação de aplicação .NET num único ficheiro. Para a executar:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Ou utilize o comando dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementação do código

A implementação completa está disponível em `07-dotnet-agent-framework.cs` e demonstra:

- Carregamento da configuração do ambiente com DotNetEnv
- Configuração do cliente Microsoft Foundry e criação de um agente de IA com `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definição de modelos de dados estruturados (Plan e TravelPlan) com serialização JSON
- Criação de um agente de IA com saída estruturada utilizando o esquema JSON
- Execução de pedidos de planeamento com respostas seguras em termos de tipos

## Conceitos principais

### Planeamento estruturado com modelos seguros em termos de tipos

O agente utiliza classes C# para definir a estrutura dos resultados de planeamento:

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

### Esquema JSON para resultados estruturados

O agente está configurado para devolver respostas que correspondam ao esquema TravelPlan:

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

### Instruções do agente de planeamento

O planeador recebe as instruções de encaminhamento através de `ChatOptions.Instructions` e utiliza-as para atribuir subtarefas aos agentes listados abaixo.

- FlightBooking: Para reservar voos e fornecer informações sobre voos
- HotelBooking: Para reservar hotéis e fornecer informações sobre hotéis
- CarRental: Para reservar automóveis e fornecer informações sobre aluguer de automóveis
- ActivitiesBooking: Para reservar atividades e fornecer informações sobre atividades
- DestinationInfo: Para fornecer informações sobre destinos
- DefaultAgent: Para tratar pedidos gerais

## Resultado esperado

Quando executar o agente com um pedido de planeamento de viagem, este analisará o pedido e gerará um plano estruturado com atribuições de tarefas adequadas a agentes especializados, formatado como JSON em conformidade com o esquema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->