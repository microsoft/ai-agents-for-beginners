# 🌍 Agente de viajes con IA con Microsoft Agent Framework (.NET)

## 📋 Descripción del escenario

Este ejemplo muestra cómo crear un agente inteligente para planificar viajes con Microsoft Agent Framework para .NET. El agente puede generar automáticamente itinerarios personalizados de excursiones de un día para destinos aleatorios de todo el mundo.

### Funciones principales:

- 🎲 **Selección aleatoria de destinos**: Usa una herramienta personalizada para elegir lugares de vacaciones
- 🗺️ **Planificación inteligente de viajes**: Crea itinerarios detallados día a día
- 🔄 **Transmisión en tiempo real**: Admite respuestas inmediatas y en streaming
- 🛠️ **Integración de herramientas personalizadas**: Muestra cómo ampliar las capacidades del agente

## 🔧 Arquitectura técnica

### Tecnologías principales

- **Microsoft Agent Framework**: La implementación más reciente de .NET para desarrollar agentes de IA
- **Microsoft Foundry (Responses API)**: Usa Responses API de Microsoft Foundry para la inferencia del modelo
- **Azure Identity**: Inicio de sesión seguro mediante `AzureCliCredential` (`az login`)
- **Configuración segura**: Administración de puntos de conexión basada en el entorno

### Componentes principales

1. **AIAgent**: El orquestador principal del agente, que gestiona el flujo de conversación
2. **Herramientas personalizadas**: `GetRandomDestination()` función disponible para el agente
3. **Cliente de Responses**: Interfaz de conversación basada en Microsoft Foundry Responses
4. **Compatibilidad con streaming**: Capacidades de generación de respuestas en tiempo real

### Patrón de integración

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Primeros pasos

Los agentes de este ejemplo se ejecutan dentro del proceso. Llaman a la API de Responses del proyecto para la inferencia del modelo; no son versiones de agentes registradas en Foundry. Los paquetes del SDK fijados a versiones específicas marcan como experimentales algunos tipos de Responses y de herramientas; los ejemplos habilitan explícitamente esos diagnósticos.

### Requisitos previos

- [SDK de .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o posterior
- Una [suscripción de Azure](https://azure.microsoft.com/free/) con un proyecto de Microsoft Foundry y una implementación de modelo compatible con Responses
- La [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) : inicia sesión con `az login`

### Variables de entorno necesarias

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

### Código de ejemplo

Para ejecutar el ejemplo de código,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

O bien, con la CLI de dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Consulta [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) para ver el código completo.

## 🎓 Conclusiones principales

1. **Arquitectura de agentes**: Microsoft Agent Framework ofrece un enfoque claro y seguro en cuanto a tipos para crear agentes de IA en .NET
2. **Integración de herramientas**: Las funciones decoradas con `[Description]` atributos están disponibles como herramientas para el agente
3. **Administración de la configuración**: Las variables de entorno y la gestión segura de credenciales siguen las prácticas recomendadas de .NET
4. **Microsoft Foundry Responses API**: El agente usa Microsoft Foundry Responses API mediante el SDK Azure.AI.Projects

## 🔗 Recursos adicionales

- [Documentación de Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK de Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicaciones de archivo único de .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->