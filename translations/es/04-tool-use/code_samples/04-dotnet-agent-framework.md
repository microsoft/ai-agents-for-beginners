# 🛠️ Uso avanzado de herramientas con Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizaje

Este cuaderno demuestra patrones de integración de herramientas de nivel empresarial mediante Microsoft Agent Framework en .NET con Microsoft Foundry (API Responses). Aprenderás a crear agentes sofisticados con múltiples herramientas especializadas, aprovechando el tipado fuerte de C# y las funcionalidades empresariales de .NET.

### Capacidades avanzadas de herramientas que dominarás

- 🔧 **Arquitectura multi-herramienta**: Construcción de agentes con múltiples capacidades especializadas
- 🎯 **Ejecución de herramientas con seguridad de tipo**: Aprovechando la validación en tiempo de compilación de C#
- 📊 **Patrones empresariales de herramientas**: Diseño de herramientas listas para producción y manejo de errores
- 🔗 **Composición de herramientas**: Combinando herramientas para flujos de trabajo empresariales complejos

## 🎯 Beneficios de la arquitectura de herramientas en .NET

### Características empresariales de herramientas

- **Validación en tiempo de compilación**: La tipificación fuerte asegura la corrección de los parámetros de las herramientas
- **Inyección de dependencias**: Integración de contenedores IoC para la gestión de herramientas
- **Patrones Async/Await**: Ejecución no bloqueante de herramientas con una correcta gestión de recursos
- **Registro estructurado**: Integración incorporada de logging para monitoreo de la ejecución de herramientas

### Patrones listos para producción

- **Manejo de excepciones**: Gestión exhaustiva de errores con excepciones tipadas
- **Gestión de recursos**: Patrones adecuados de disposición y manejo de memoria
- **Monitoreo de rendimiento**: Métricas y contadores de rendimiento integrados
- **Gestión de configuración**: Configuración segura con validación

## 🔧 Arquitectura técnica

### Componentes principales de herramientas en .NET

- **Microsoft.Extensions.AI**: Capa unificada de abstracción de herramientas
- **Microsoft.Agents.AI**: Orquestación de herramientas de nivel empresarial
- **Microsoft Foundry (Responses API)**: Cliente de API de alto rendimiento con agrupación de conexiones

### Pipeline de ejecución de herramientas

```mermaid
graph LR
    A[Solicitud del Usuario] --> B[Análisis del Agente]
    B --> C[Selección de Herramienta]
    C --> D[Validación de Tipo]
    B --> E[Vinculación de Parámetros]
    E --> F[Ejecución de la Herramienta]
    C --> F
    F --> G[Procesamiento de Resultados]
    D --> G
    G --> H[Respuesta]
```

## 🛠️ Categorías y patrones de herramientas

### 1. **Herramientas de procesamiento de datos**

- **Validación de entrada**: Tipificación fuerte con anotaciones de datos
- **Operaciones de transformación**: Conversión y formateo de datos con seguridad de tipo
- **Lógica de negocio**: Herramientas de cálculo y análisis específicos del dominio
- **Formateo de salida**: Generación estructurada de respuestas

### 2. **Herramientas de integración**

- **Conectores API**: Integración de servicios RESTful con HttpClient
- **Herramientas de bases de datos**: Integración con Entity Framework para acceso a datos
- **Operaciones de archivos**: Operaciones seguras en el sistema de archivos con validación
- **Servicios externos**: Patrones de integración con servicios de terceros

### 3. **Herramientas utilitarias**

- **Procesamiento de texto**: Utilidades para manipulación y formateo de cadenas
- **Operaciones de fecha/hora**: Cálculos de fecha/hora con consciencia cultural
- **Herramientas matemáticas**: Cálculos de precisión y operaciones estadísticas
- **Herramientas de validación**: Validación de reglas de negocio y verificación de datos

¿Listo para construir agentes a nivel empresarial con potentes capacidades de herramientas con seguridad de tipo en .NET? ¡Vamos a diseñar soluciones de nivel profesional! 🏢⚡

## 🚀 Comenzando

Los agentes de esta ejecución de ejemplo se ejecutan en proceso. Llaman a la API Responses del proyecto para la inferencia del modelo; no son versiones de agente registradas en Foundry. Los paquetes del SDK fijados marcan algunos tipos de Responses y de herramientas como experimentales; los ejemplos habilitan explícitamente esos diagnósticos.

### Requisitos previos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o superior
- Una [suscripción de Azure](https://azure.microsoft.com/free/) con un proyecto de Microsoft Foundry y una implementación de modelo compatible con Responses
- La [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — inicia sesión con `az login`

### Variables de entorno requeridas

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

O usando la CLI de dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Consulta [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) para el código completo.



---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->