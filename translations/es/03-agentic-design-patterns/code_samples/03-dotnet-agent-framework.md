# 🎨 Patrones de diseño agéntico con Microsoft Foundry (API de Responses) (.NET)

## 📋 Objetivos de Aprendizaje

Este ejemplo demuestra patrones de diseño de nivel empresarial para crear agentes inteligentes con Microsoft Agent Framework en .NET e integración con Microsoft Foundry (Responses API). Aprenderás patrones profesionales y enfoques arquitectónicos que preparan los agentes para producción y hacen que sean fáciles de mantener y escalables.

### Patrones de Diseño Empresarial

- 🏭 **Patrón Factory**: Creación de agentes estandarizada con inyección de dependencias
- 🔧 **Patrón Builder**: Configuración y preparación fluida del agente
- 🧵 **Patrones Thread-Safe**: Gestión concurrente de conversaciones
- 📋 **Patrón Repository**: Gestión organizada de herramientas y capacidades

## 🎯 Beneficios Arquitectónicos Específicos de .NET

### Características Empresariales

- **Tipado Fuerte**: Validación en tiempo de compilación y soporte de IntelliSense
- **Inyección de Dependencias**: Integración con contenedor DI incorporado
- **Gestión de Configuración**: Patrones IConfiguration y Options
- **Async/Await**: Soporte de programación asíncrona de primera clase

### Patrones Listos para Producción

- **Integración de Registro**: ILogger y soporte para registros estructurados
- **Health Checks**: Monitoreo y diagnósticos incorporados
- **Validación de Configuración**: Tipado fuerte con anotaciones de datos
- **Manejo de Errores**: Gestión estructurada de excepciones

## 🔧 Arquitectura Técnica

### Componentes Centrales de .NET

- **Microsoft.Extensions.AI**: Abstracciones unificadas de servicios de IA
- **Microsoft.Agents.AI**: Marco de orquestación de agentes empresariales
- **Microsoft Foundry (Responses API)**: Patrones de cliente de API de alto rendimiento
- **Configuration System**: Integración de appsettings.json y del entorno

### Implementación de Patrones de Diseño

```mermaid
graph LR
    A[IServiceCollection] --> B[Constructor de Agentes]
    B --> C[Configuración]
    C --> D[Registro de Herramientas]
    D --> E[Agente de IA]
```

## 🏗️ Patrones Empresariales Demostrados

### 1. **Patrones Creacionales**

- **Fábrica de Agentes**: Creación centralizada de agentes con configuración consistente
- **Patrón Builder**: API fluida para configuración compleja del agente
- **Patrón Singleton**: Gestión compartida de recursos y configuración
- **Inyección de Dependencias**: Acoplamiento débil y testabilidad

### 2. **Patrones de Comportamiento**

- **Patrón Strategy**: Estrategias intercambiables para ejecución de herramientas
- **Patrón Command**: Operaciones encapsuladas del agente con deshacer/rehacer
- **Patrón Observer**: Gestión del ciclo de vida del agente basada en eventos
- **Método Plantilla**: Flujos de trabajo estandarizados para ejecución del agente

### 3. **Patrones Estructurales**

- **Patrón Adaptador**: capa de integración de Microsoft Foundry (Responses API)
- **Patrón Decorador**: mejora de las capacidades del agente
- **Patrón Fachada**: interfaces simplificadas de interacción con el agente
- **Patrón Proxy**: carga diferida y almacenamiento en caché para mejorar el rendimiento

## 📚 Principios de Diseño .NET

### Principios SOLID

- **Responsabilidad Única**: Cada componente tiene un propósito claro
- **Abierto/Cerrado**: Extensible sin modificaciones
- **Sustitución de Liskov**: Implementaciones basadas en interfaces
- **Segregación de Interfaces**: Interfaces enfocadas y cohesionadas
- **Inversión de Dependencias**: Depender de abstracciones, no de concreciones

### Arquitectura Limpia

- **Capa de dominio**: Abstracciones principales de agentes y herramientas
- **Capa de aplicación**: Orquestación de agentes y flujos de trabajo
- **Capa de infraestructura**: Integración con Microsoft Foundry (Responses API) y servicios externos
- **Capa de presentación**: Interacción con el usuario y formato de respuestas

## 🔒 Consideraciones Empresariales

### Seguridad

- **Gestión de Credenciales**: Manejo seguro de claves API con IConfiguration
- **Validación de Entradas**: Tipado fuerte y validación con anotaciones de datos
- **Saneamiento de Salidas**: Procesamiento y filtrado seguro de respuestas
- **Registro de Auditoría**: Seguimiento completo de operaciones

### Rendimiento

- **Patrones Asíncronos**: Operaciones de I/O no bloqueantes
- **Pooling de Conexiones**: Gestión eficiente del cliente HTTP
- **Caching**: Caching de respuestas para mejorar rendimiento
- **Gestión de Recursos**: Patrones adecuados de disposición y limpieza

### Escalabilidad

- **Seguridad en Concurrencia**: Soporte para ejecución concurrente de agentes
- **Pooling de Recursos**: Utilización eficiente de recursos
- **Gestión de Carga**: Limitación de tasa y manejo de presión
- **Monitoreo**: Métricas de rendimiento y verificaciones de salud

## 🚀 Despliegue en Producción

- **Gestión de Configuración**: Configuraciones específicas por entorno
- **Estrategia de Registro**: Registro estructurado con IDs de correlación
- **Manejo de Errores**: Manejo global de excepciones con recuperación adecuada
- **Monitoreo**: Application Insights y contadores de rendimiento
- **Pruebas**: Patrones de pruebas unitarias, de integración y de carga

¿Listo para construir agentes inteligentes de nivel empresarial con .NET? ¡Architectemos algo robusto! 🏢✨

## 🚀 Comenzando

Los agentes de esta muestra se ejecutan en proceso. Llaman a la API Responses del proyecto para la inferencia del modelo; no son versiones de agentes registradas en Foundry. Los paquetes del SDK fijados marcan algunos tipos de Responses y herramientas como experimentales; los ejemplos habilitan explícitamente esos diagnósticos.

### Requisitos Previos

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

Para ejecutar el código de ejemplo,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

O usando la CLI de dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Consulta [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) para el código completo.



---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->