# 🎯 Planeamento e padrões de conceção com o Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizagem

Este bloco de notas demonstra padrões de planeamento e conceção de nível empresarial para criar agentes inteligentes com o Microsoft Agent Framework em .NET e o Microsoft Foundry (Responses API). Irá aprender a criar agentes capazes de decompor problemas complexos, planear soluções com várias etapas e executar fluxos de trabalho sofisticados com as funcionalidades empresariais do .NET.

## ⚙️ Pré-requisitos e configuração

Os agentes deste exemplo são executados no processo. Chamam a Responses API do projeto para inferência do modelo; não são versões de agentes registadas no Foundry. Alguns tipos de Responses e de ferramentas dos pacotes SDK fixados são experimentais; os exemplos ativam explicitamente os diagnósticos correspondentes.

**Ambiente de desenvolvimento:**
- SDK do .NET 10 ou superior
- Visual Studio com suporte para .NET 10 ou VS Code com C# extensão
- Uma subscrição do Azure com um projeto Microsoft Foundry e uma implementação de modelo compatível com Responses
- CLI do Azure — inicie sessão com `az login`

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

Esta lição inclui uma implementação de aplicação .NET de ficheiro único. Para a executar:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Em alternativa, utilize o comando dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementação do código

A implementação completa está disponível em `07-dotnet-agent-framework.cs`, onde são demonstrados:

- Carregar a configuração do ambiente com DotNetEnv
- Configurar o cliente do Microsoft Foundry e criar um agente de IA com `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definir modelos de dados estruturados (Plan e TravelPlan) com serialização JSON
- Criar um agente de IA com saída estruturada utilizando um esquema JSON
- Executar pedidos de planeamento com respostas seguras em termos de tipos

## Conceitos-chave

### Planeamento estruturado com modelos seguros em termos de tipos

O agente utiliza classes C# para definir a estrutura das saídas de planeamento:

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

### Esquema JSON para saídas estruturadas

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

- FlightBooking: para reservar voos e fornecer informações sobre voos
- HotelBooking: para reservar hotéis e fornecer informações sobre hotéis
- CarRental: para reservar automóveis e fornecer informações sobre aluguer de automóveis
- ActivitiesBooking: para reservar atividades e fornecer informações sobre atividades
- DestinationInfo: para fornecer informações sobre destinos
- DefaultAgent: para tratar pedidos gerais

## Resultado esperado

Quando executar o agente com um pedido de planeamento de viagem, este analisará o pedido e gerará um plano estruturado com atribuições de tarefas adequadas a agentes especializados, formatado como JSON em conformidade com o esquema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->