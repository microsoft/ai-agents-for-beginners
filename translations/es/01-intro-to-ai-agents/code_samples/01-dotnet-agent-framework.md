# 🌍 Agente de Viajes con IA usando Microsoft Agent Framework (.NET)

## 📋 Descripción del Escenario

Este ejemplo demuestra cómo construir un agente inteligente de planificación de viajes usando Microsoft Agent Framework para .NET. El agente puede generar automáticamente itinerarios personalizados de excursiones de un día a destinos aleatorios alrededor del mundo.

### Capacidades Clave:

- 🎲 **Selección Aleatoria de Destinos**: Usa una herramienta personalizada para elegir lugares de vacaciones
- 🗺️ **Planificación Inteligente de Viajes**: Crea itinerarios detallados día a día
- 🔄 **Transmisión en Tiempo Real**: Soporta respuestas inmediatas y por streaming
- 🛠️ **Integración de Herramientas Personalizadas**: Demuestra cómo extender las capacidades del agente

## 🔧 Arquitectura Técnica

### Tecnologías Principales

- **Microsoft Agent Framework**: Última implementación de .NET para el desarrollo de agentes de IA
- **Microsoft Foundry (Responses API)**: Utiliza la API Responses de Microsoft Foundry para la inferencia de modelos
- **Azure Identity**: Inicio de sesión seguro mediante `AzureCliCredential` (`az login`)
- **Configuración segura**: Administración de puntos de conexión basada en el entorno

### Componentes Clave

1. **AIAgent**: El orquestador principal de agentes que gestiona el flujo de la conversación
2. **Herramientas personalizadas**: función `GetRandomDestination()` disponible para el agente
3. **Cliente de Responses**: Interfaz de conversación basada en Microsoft Foundry Responses
4. **Compatibilidad con streaming**: Capacidades de generación de respuestas en tiempo real

### Patrón de Integración

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Cómo Empezar

Los agentes de este ejemplo se ejecutan en proceso. Llaman a la API Responses del proyecto para la inferencia del modelo; no son versiones de agentes registradas en Foundry. Los paquetes del SDK fijados marcan algunos tipos de Responses y herramientas como experimentales; los ejemplos habilitan explícitamente esos diagnósticos.

### Requisitos Previos

- [SDK de .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o superior
- Una [suscripción de Azure](https://azure.microsoft.com/free/) con un proyecto de Microsoft Foundry y una implementación de modelo compatible con Responses
- La [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — inicie sesión con `az login`

### Variables de Entorno Requeridas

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

### Código de Ejemplo

Para ejecutar el ejemplo de código,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

O usando la CLI de dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Ver [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) para el código completo.

## 🎓 Puntos Clave

1. **Arquitectura del agente**: Microsoft Agent Framework proporciona un enfoque limpio y seguro en cuanto a tipos para crear agentes de IA en .NET
2. **Integración de herramientas**: Las funciones decoradas con atributos `[Description]` se convierten en herramientas disponibles para el agente
3. **Administración de la configuración**: Las variables de entorno y el manejo seguro de credenciales siguen las prácticas recomendadas de .NET
4. **API de respuestas de Microsoft Foundry**: El agente usa la API de respuestas de Microsoft Foundry a través del SDK Azure.AI.Projects

## 🔗 Recursos Adicionales

- [Documentación de Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK de Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicaciones de archivo único de .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->