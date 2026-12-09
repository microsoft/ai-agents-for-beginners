# 🔍 Explorando Microsoft Agent Framework - Agente Básico (.NET)

## 📋 Objetivos de Aprendizaje

Este ejemplo explora los conceptos fundamentales del Microsoft Agent Framework a través de una implementación básica de agente en .NET. Aprenderás patrones básicos de agentes y comprenderás cómo funcionan los agentes inteligentes internamente usando C# y el ecosistema .NET.

### Lo que descubrirás

- 🏗️ **Arquitectura de agentes**: Comprender la estructura básica de los agentes de IA en .NET
- 🛠️ **Integración de herramientas**: Cómo los agentes usan funciones externas para ampliar sus capacidades  
- 💬 **Flujo de conversación**: Gestionar conversaciones de varios turnos y el contexto con la administración de sesiones
- 🔧 **Patrones de configuración**: Prácticas recomendadas para configurar y administrar agentes en .NET

## 🎯 Conceptos Clave Cubiertos

### Principios del Marco Agente

- **Autonomía**: Cómo los agentes toman decisiones independientes mediante abstracciones de IA de .NET
- **Reactividad**: Responder a los cambios del entorno y a las entradas del usuario
- **Proactividad**: Tomar la iniciativa según los objetivos y el contexto
- **Capacidad social**: Interactuar en lenguaje natural con sesiones de agentes

### Componentes Técnicos

- **AIAgent**: Orquestación central del agente y gestión de conversaciones (.NET)
- **Tool Functions**: Ampliación de las capacidades del agente con métodos y atributos de C#
- **Microsoft Foundry Integration**: Aprovechamiento de modelos de lenguaje mediante la API Responses de Microsoft Foundry
- **Secure Configuration**: Gestión de endpoints basada en el entorno

## 🔧 Pila Técnica

### Tecnologías Básicas

- Microsoft Agent Framework (.NET)
- Integración con Microsoft Foundry (Responses API)
- Patrones de cliente de Azure.AI.Projects
- Configuración basada en el entorno a partir del entorno del proceso

### Capacidades del Agente

- Comprensión y generación de lenguaje natural
- Llamado de funciones y uso de herramientas con atributos en C#
- Respuestas conscientes del contexto con sesiones de conversación
- Arquitectura extensible con patrones de inyección de dependencias

## 📚 Comparación del Marco

Este ejemplo demuestra el enfoque del Microsoft Agent Framework comparado con otros frameworks agentes:

| Característica | Microsoft Agent Framework | Otros Frameworks |
|---------|-------------------------|------------------|
| **Integración** | Ecosistema nativo Microsoft | Compatibilidad variada |
| **Simplicidad** | API limpia e intuitiva | Configuración a menudo compleja |
| **Extensibilidad** | Integración fácil de herramientas | Dependiente del framework |
| **Listo para Empresa** | Construido para producción | Varía según el framework |

## 🚀 Comenzando

Los agentes de este ejemplo se ejecutan en proceso. Llaman a la API Responses del proyecto para inferir con el modelo; no son versiones de agente registradas en Foundry. Los paquetes SDK fijados marcan algunos tipos de Responses y herramientas como experimentales; los ejemplos optan explícitamente por recibir esos diagnósticos.

### Prerrequisitos

- [SDK de .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o superior
- Una [suscripción de Azure](https://azure.microsoft.com/free/) con un proyecto de Microsoft Foundry y una implementación de modelo compatible con Responses
- La [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — inicia sesión con `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

O usando la CLI dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consulta [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) para el código completo.

## 🎓 Principales Conclusiones

1. **Arquitectura del agente**: Microsoft Agent Framework ofrece un enfoque limpio y con seguridad de tipos para crear agentes de IA en .NET
2. **Integración de herramientas**: Las funciones decoradas con atributos `[Description]` se convierten en herramientas disponibles para el agente
3. **Contexto de conversación**: La gestión de sesiones permite mantener conversaciones de varios turnos con plena conciencia del contexto
4. **Gestión de la configuración**: Las variables de entorno y la gestión segura de credenciales siguen las prácticas recomendadas de .NET
5. **API de respuestas de Microsoft Foundry**: El agente utiliza la API de respuestas de Microsoft Foundry a través del SDK Azure.AI.Projects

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