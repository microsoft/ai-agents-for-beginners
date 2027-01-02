# 🔍 Explorando Microsoft Agent Framework: agente básico (.NET)

## 📋 Objetivos de aprendizaje

En este ejemplo se exploran los conceptos fundamentales de Microsoft Agent Framework mediante la implementación de un agente básico en .NET. Aprenderás patrones fundamentales de agentes y comprenderás cómo funcionan internamente los agentes inteligentes usando C# y el ecosistema .NET.

### Qué descubrirás

- 🏗️ **Arquitectura de agentes**: Comprender la estructura básica de los agentes de IA en .NET
- 🛠️ **Integración de herramientas**: Cómo usan los agentes funciones externas para ampliar sus capacidades  
- 💬 **Flujo de conversación**: Gestionar conversaciones de varios turnos y el contexto mediante la administración de sesiones
- 🔧 **Patrones de configuración**: Prácticas recomendadas para configurar y administrar agentes en .NET

## 🎯 Conceptos clave incluidos

### Principios de los marcos de agentes

- **Autonomía**: Cómo toman decisiones independientes los agentes mediante las abstracciones de IA de .NET
- **Reactividad**: Responder a los cambios del entorno y a las entradas del usuario
- **Proactividad**: Tomar la iniciativa según los objetivos y el contexto
- **Capacidad social**: Interactuar mediante lenguaje natural con sesiones de agente

### Componentes técnicos

- **AIAgent**: Orquestación básica del agente y administración de conversaciones (.NET)
- **Funciones de herramientas**: Ampliación de las capacidades del agente con métodos# y atributos
- **Integración con Microsoft Foundry**: Aprovechar los modelos de lenguaje mediante la API Responses de Microsoft Foundry
- **Configuración segura**: Administración de puntos de conexión basada en el entorno

## 🔧 Pila tecnológica

### Tecnologías principales

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (API Responses) integración
- Patrones del cliente Azure.AI.Projects
- Configuración basada en variables de entorno del proceso

### Capacidades del agente

- Comprensión y generación de lenguaje natural
- Llamadas a funciones y uso de herramientas con# atributos
- Respuestas sensibles al contexto con sesiones de conversación
- Arquitectura extensible con patrones de inyección de dependencias

## 📚 Comparación de marcos

Este ejemplo muestra el enfoque de Microsoft Agent Framework en comparación con otros marcos de agentes:

| Característica | Microsoft Agent Framework | Otros marcos |
|---------|-------------------------|------------------|
| **Integración** | Ecosistema nativo de Microsoft | Compatibilidad variable |
| **Simplicidad** | API clara e intuitiva | Configuración a menudo compleja |
| **Extensibilidad** | Fácil integración de herramientas | Depende del marco |
| **Preparado para empresas** | Diseñado para producción | Varía según el marco |

## 🚀 Primeros pasos

Los agentes de este ejemplo se ejecutan en el proceso. Llaman a la API Responses del proyecto para inferir con el modelo; no son versiones de agentes registradas en Foundry. Los paquetes del SDK fijados marcan algunos tipos de Responses y de herramientas como experimentales; los ejemplos habilitan explícitamente esos diagnósticos.

### Requisitos previos

- [SDK de .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o superior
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

O con la CLI de dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consulta [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) para ver el código completo.

## 🎓 Conclusiones clave

1. **Arquitectura de agentes**: Microsoft Agent Framework ofrece un enfoque claro y seguro en cuanto a tipos para crear agentes de IA en .NET
2. **Integración de herramientas**: Las funciones decoradas con `[Description]` atributos quedan disponibles como herramientas para el agente
3. **Contexto de conversación**: La administración de sesiones permite mantener conversaciones de varios turnos con plena conciencia del contexto
4. **Administración de la configuración**: Las variables de entorno y la gestión segura de credenciales siguen las prácticas recomendadas de .NET
5. **API Responses de Microsoft Foundry**: El agente usa la API Responses de Microsoft Foundry a través del SDK Azure.AI.Projects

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