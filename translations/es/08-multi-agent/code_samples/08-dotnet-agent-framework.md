# 🤝 Sistemas de Flujo de Trabajo Multiagente Empresariales (.NET)

## 📋 Objetivos de Aprendizaje

Este cuaderno muestra cómo crear sistemas multiagente sofisticados de nivel empresarial usando Microsoft Agent Framework en .NET con Microsoft Foundry (API Responses). Aprenderás a orquestar varios agentes especializados que colaboran mediante flujos de trabajo estructurados, aprovechando las funciones empresariales de .NET para obtener soluciones listas para producción.

**Capacidades Multiagente Empresariales que Construirás:**
- 👥 **Colaboración de Agentes**: Coordinación de agentes con tipado seguro y validación en tiempo de compilación
- 🔄 **Orquestación de Flujos de Trabajo**: Definición declarativa de flujos de trabajo con patrones async de .NET
- 🎭 **Especialización de Roles**: Personalidades de agentes fuertemente tipadas y dominios de experiencia
- 🏢 **Integración Empresarial**: Patrones listos para producción con monitoreo y manejo de errores

## ⚙️ Requisitos y Configuración

Los agentes de esta ejecución de ejemplo se ejecutan en el mismo proceso. Llaman a la API Responses del proyecto para la inferencia del modelo; no son versiones de agentes registradas en Foundry. Los paquetes del SDK fijados marcan algunos tipos de Responses y herramientas como experimentales; los ejemplos optan explícitamente por habilitar esos diagnósticos.

**Entorno de Desarrollo:**
- SDK de .NET 10 o superior
- Visual Studio compatible con .NET 10 o VS Code con la extensión de C#
- Proyecto de Microsoft Foundry con una implementación de modelo compatible con Responses; inicia sesión con `az login`

**Paquetes NuGet Requeridos:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuración del entorno** (variables de shell o un `.env` sin seguimiento):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ejemplo de Código

El código completo y funcional para esta lección está disponible en el archivo C# adjunto: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Para ejecutar el ejemplo:

```bash
# Hacer el archivo ejecutable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Ejecutar el ejemplo
./08-dotnet-agent-framework.cs
```

O usando la CLI de .NET:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Qué Demuestra Este Ejemplo

Este sistema de flujo de trabajo multiagente crea un servicio de recomendación de viajes para hoteles con dos agentes especializados:

1. **Agente de Recepción**: Un agente de viajes que proporciona recomendaciones de actividades y ubicaciones
2. **Agente Concierge**: Revisa las recomendaciones para asegurar experiencias auténticas y no turísticas

Los agentes trabajan juntos en un flujo de trabajo donde:
- El agente de Recepción recibe la solicitud de viaje inicial
- El agente Concierge revisa y refina la recomendación
- El flujo de trabajo transmite respuestas en tiempo real

## Conceptos Clave

### Coordinación de Agentes
El ejemplo demuestra la coordinación de agentes con tipado seguro usando el Microsoft Agent Framework con validación en tiempo de compilación.

### Orquestación de Flujos de Trabajo
Usa definición declarativa de flujos de trabajo con patrones async de .NET para conectar múltiples agentes en un pipeline.

### Transmisión de Respuestas
Implementa transmisión en tiempo real de respuestas de agentes usando enumerables async y arquitectura orientada a eventos.

### Integración Empresarial
Muestra patrones listos para producción incluyendo:
- Configuración mediante variables de entorno
- Gestión segura de credenciales
- Manejo de errores
- Procesamiento asíncrono de eventos

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->