# 🎯 Patrones de planificación y diseño con Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizaje

Este cuaderno demuestra patrones de planificación y diseño de nivel empresarial para crear agentes inteligentes con Microsoft Agent Framework en .NET y Microsoft Foundry (Responses API). Aprenderás a crear agentes capaces de descomponer problemas complejos, planificar soluciones de varios pasos y ejecutar flujos de trabajo sofisticados con las funciones empresariales de .NET.

## ⚙️ Requisitos previos y configuración

Los agentes de este ejemplo se ejecutan en el proceso. Llaman a la Responses API del proyecto para inferir con el modelo; no son versiones de agentes registradas en Foundry. Algunos tipos de Responses y herramientas de los paquetes de SDK fijados están marcados como experimentales; los ejemplos aceptan explícitamente esos diagnósticos.

**Entorno de desarrollo:**
- SDK de .NET 10 o superior
- Visual Studio compatible con .NET 10 o VS Code con C# extensión
- Una suscripción de Azure con un proyecto de Microsoft Foundry y una implementación de modelo compatible con Responses
- La CLI de Azure: inicia sesión con `az login`

**Dependencias necesarias:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuración del entorno (archivo .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ejecutar el código

Esta lección incluye una implementación de aplicación de archivo único de .NET. Para ejecutarla:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

O usa el comando dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementación del código

La implementación completa está disponible en `07-dotnet-agent-framework.cs`, donde se muestra cómo:

- Cargar la configuración del entorno con DotNetEnv
- Configurar el cliente de Microsoft Foundry y crear un agente de IA usando `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definir modelos de datos estructurados (Plan y TravelPlan) con serialización JSON
- Crear un agente de IA con salida estructurada mediante un esquema JSON
- Ejecutar solicitudes de planificación con respuestas seguras en cuanto a tipos

## Conceptos clave

### Planificación estructurada con modelos seguros en cuanto a tipos

El agente usa C# para definir la estructura de los resultados de planificación:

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

### Esquema JSON para resultados estructurados

El agente está configurado para devolver respuestas que coincidan con el esquema TravelPlan:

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

### Instrucciones del agente de planificación

El planificador recibe sus instrucciones de enrutamiento a través de `ChatOptions.Instructions` y las usa para asignar subtareas a los agentes que se indican a continuación.

- FlightBooking: para reservar vuelos y proporcionar información sobre vuelos
- HotelBooking: para reservar hoteles y proporcionar información sobre hoteles
- CarRental: para reservar autos y proporcionar información sobre alquiler de autos
- ActivitiesBooking: para reservar actividades y proporcionar información sobre actividades
- DestinationInfo: para proporcionar información sobre destinos
- DefaultAgent: para gestionar solicitudes generales

## Resultado esperado

Cuando ejecutes el agente con una solicitud de planificación de viajes, analizará la solicitud y generará un plan estructurado con asignaciones de tareas adecuadas para agentes especializados, con formato JSON conforme al esquema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->