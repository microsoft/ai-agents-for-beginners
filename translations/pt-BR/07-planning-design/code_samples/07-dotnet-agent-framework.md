# 🎯 Padrões de Planejamento e Design com Azure OpenAI (API de Respostas) (.NET)

## 📋 Objetivos de Aprendizagem

Este notebook demonstra padrões de planejamento e design de nível empresarial para construir agentes inteligentes usando o Microsoft Agent Framework em .NET com Azure OpenAI (API de Respostas). Você aprenderá a criar agentes que podem decompor problemas complexos, planejar soluções em múltiplas etapas e executar fluxos de trabalho sofisticados com os recursos empresariais do .NET.

## ⚙️ Pré-requisitos e Configuração

**Ambiente de Desenvolvimento:**
- SDK .NET 9.0 ou superior
- Visual Studio 2022 ou VS Code com extensão C#
- Uma assinatura Azure com um recurso Azure OpenAI e um deployment de modelo
- A CLI do Azure — faça login com `az login`

**Dependências Necessárias:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Configuração do Ambiente (arquivo .env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Executando o Código

Esta lição inclui uma implementação de Aplicativo de Arquivo Único .NET. Para executá-lo:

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

- Carregamento da configuração do ambiente com DotNetEnv
- Configuração do cliente Azure OpenAI e criação de um agente de IA usando `GetChatClient().AsAIAgent()`
- Definição de modelos de dados estruturados (Plan e TravelPlan) com serialização JSON
- Criação de um agente de IA com saída estruturada usando schema JSON
- Execução de requisições de planejamento com respostas tipadas

## Conceitos Chave

### Planejamento Estruturado com Modelos Tipados

O agente usa classes C# para definir a estrutura das saídas do planejamento:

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

### Schema JSON para Saídas Estruturadas

O agente está configurado para retornar respostas que correspondem ao schema TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Instruções do Agente de Planejamento

O planejador recebe suas instruções de roteamento por meio de `ChatOptions.Instructions` e as utiliza para atribuir subtarefas aos agentes listados abaixo.

- FlightBooking: Para reservar voos e fornecer informações de voo
- HotelBooking: Para reservar hotéis e fornecer informações sobre hotéis
- CarRental: Para reservar carros e fornecer informações sobre aluguel de carros
- ActivitiesBooking: Para reservar atividades e fornecer informações sobre atividades
- DestinationInfo: Para fornecer informações sobre destinos
- DefaultAgent: Para lidar com solicitações gerais

## Resultado Esperado

Ao executar o agente com uma solicitação de planejamento de viagem, ele analisará a solicitação e gerará um plano estruturado com atribuições de tarefas apropriadas para agentes especializados, formatado como JSON conforme o schema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->