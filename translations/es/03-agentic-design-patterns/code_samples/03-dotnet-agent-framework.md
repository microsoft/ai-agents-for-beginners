# 🎨 Patrones de diseño agéntico con Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizaje

Este ejemplo demuestra patrones de diseño de nivel empresarial para crear agentes inteligentes con Microsoft Agent Framework en .NET y (Responses API) de Microsoft Foundry. Aprenderás patrones profesionales y enfoques arquitectónicos que permiten que los agentes estén listos para producción, sean fáciles de mantener y escalables.

### Patrones de diseño empresarial

- 🏭 **Patrón de fábrica**: Creación estandarizada de agentes con inyección de dependencias
- 🔧 **Patrón Builder**: Configuración y preparación fluida de agentes
- 🧵 **Patrones seguros para subprocesos**: Administración simultánea de conversaciones
- 📋 **Patrón Repository**: Administración organizada de herramientas y capacidades

## 🎯 Ventajas arquitectónicas específicas de .NET

### Características empresariales

- **Tipado fuerte**: Validación en tiempo de compilación y compatibilidad con IntelliSense
- **Inyección de dependencias**: Integración con el contenedor de DI integrado
- **Administración de la configuración**: Patrones IConfiguration y Options
- **Asíncrono/Await**: Compatibilidad de primera clase con la programación asíncrona

### Patrones listos para producción

- **Integración del registro**: Compatibilidad con ILogger y el registro estructurado
- **Comprobaciones de estado**: Supervisión y diagnóstico integrados
- **Validación de la configuración**: Tipado fuerte con anotaciones de datos
- **Manejo de errores**: Administración estructurada de excepciones

## 🔧 Arquitectura técnica

### Componentes principales de .NET

- **Microsoft.Extensions.AI**: Abstracciones unificadas para servicios de IA
- **Microsoft.Agents.AI**: Marco de orquestación de agentes empresariales
- **Microsoft Foundry (Responses API)**: Patrones de cliente de API de alto rendimiento
- **Sistema de configuración**: Integración con appsettings.json y el entorno

### Implementación de patrones de diseño

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Patrones empresariales demostrados

### 1. **Patrones creacionales**

- **Fábrica de agentes**: Creación centralizada de agentes con una configuración coherente
- **Patrón Builder**: API fluida para configurar agentes complejos
- **Patrón Singleton**: Administración de recursos compartidos y configuración
- **Inyección de dependencias**: Acoplamiento flexible y facilidad para realizar pruebas

### 2. **Patrones de comportamiento**

- **Patrón Strategy**: Estrategias intercambiables de ejecución de herramientas
- **Patrón Command**: Operaciones de agente encapsuladas con deshacer/rehacer
- **Patrón Observer**: Administración del ciclo de vida de los agentes basada en eventos
- **Método Template**: Flujos de trabajo estandarizados para la ejecución de agentes

### 3. **Patrones estructurales**

- **Patrón Adapter**: Microsoft Foundry (Responses API) capa de integración
- **Patrón Decorator**: Mejora de las capacidades de los agentes
- **Patrón Facade**: Interfaces simplificadas para interactuar con agentes
- **Patrón Proxy**: Carga diferida y almacenamiento en caché para mejorar el rendimiento

## 📚 Principios de diseño de .NET

### Principios SOLID

- **Responsabilidad única**: Cada componente tiene un propósito claro
- **Abierto/Cerrado**: Ampliable sin modificaciones
- **Sustitución de Liskov**: Implementaciones de herramientas basadas en interfaces
- **Segregación de interfaces**: Interfaces específicas y cohesivas
- **Inversión de dependencias**: Depender de abstracciones, no de implementaciones concretas

### Arquitectura limpia

- **Capa de dominio**: Abstracciones principales de agentes y herramientas
- **Capa de aplicación**: Orquestación y flujos de trabajo de agentes
- **Capa de infraestructura**: Microsoft Foundry (Responses API) integración y servicios externos
- **Capa de presentación**: Interacción con el usuario y formato de las respuestas

## 🔒 Consideraciones empresariales

### Seguridad

- **Administración de credenciales**: Administración segura de claves de API con IConfiguration
- **Validación de entradas**: Tipado fuerte y validación de anotaciones de datos
- **Desinfección de salidas**: Procesamiento y filtrado seguros de respuestas
- **Registro de auditoría**: Seguimiento exhaustivo de las operaciones

### Rendimiento

- **Patrones asíncronos**: No bloqueantes I/O operaciones
- **Agrupación de conexiones**: Administración eficiente del cliente HTTP
- **Almacenamiento en caché**: Almacenamiento en caché de respuestas para mejorar el rendimiento
- **Administración de recursos**: Patrones adecuados de liberación y limpieza

### Escalabilidad

- **Seguridad de subprocesos**: Compatibilidad con la ejecución simultánea de agentes
- **Agrupación de recursos**: Uso eficiente de los recursos
- **Administración de carga**: Limitación de velocidad y administración de la contrapresión
- **Supervisión**: Métricas de rendimiento y comprobaciones de estado

## 🚀 Implementación en producción

- **Administración de la configuración**: Configuración específica del entorno
- **Estrategia de registro**: Registro estructurado con ID de correlación
- **Manejo de errores**: Manejo global de excepciones con recuperación adecuada
- **Supervisión**: Application Insights y contadores de rendimiento
- **Pruebas**: Pruebas unitarias, pruebas de integración y patrones de pruebas de carga

¿Todo listo para crear agentes inteligentes de nivel empresarial con .NET? Diseñemos una arquitectura sólida! 🏢✨

## 🚀 Primeros pasos

Los agentes de este ejemplo se ejecutan en el proceso. Llaman a la Responses API del proyecto para inferir con el modelo; no son versiones de agentes registradas en Foundry. Los paquetes del SDK fijados a versiones específicas marcan como experimentales algunos tipos de Responses y herramientas; los ejemplos habilitan explícitamente esos diagnósticos.

### Requisitos previos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o posterior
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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

O mediante la CLI de dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Consulta [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) para ver el código completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->