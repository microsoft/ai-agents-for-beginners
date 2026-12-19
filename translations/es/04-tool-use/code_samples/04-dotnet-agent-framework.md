# 🛠️ Uso avanzado de herramientas con Microsoft Foundry (Responses API) (.NET)

## 📋 Objetivos de aprendizaje

Este cuaderno muestra patrones de integración de herramientas de nivel empresarial con Microsoft Agent Framework en .NET y Microsoft Foundry (Responses API). Aprenderás a crear agentes sofisticados con múltiples herramientas especializadas, aprovechando C#con su sólido sistema de tipos y las características empresariales de .NET.

### Capacidades avanzadas de herramientas que dominarás

- 🔧 **Arquitectura con múltiples herramientas**: Creación de agentes con múltiples capacidades especializadas
- 🎯 **Ejecución de herramientas con seguridad de tipos**: Aprovechamiento de C#para la validación en tiempo de compilación
- 📊 **Patrones de herramientas empresariales**: Diseño de herramientas y gestión de errores listos para producción
- 🔗 **Composición de herramientas**: Combinación de herramientas para flujos de trabajo empresariales complejos

## 🎯 Ventajas de la arquitectura de herramientas de .NET

### Funciones empresariales para herramientas

- **Validación en tiempo de compilación**: El tipado fuerte garantiza la corrección de los parámetros de las herramientas
- **Inyección de dependencias**: Integración con el contenedor de IoC para administrar herramientas
- **Patrones async/await**: Ejecución no bloqueante de herramientas con una gestión adecuada de los recursos
- **Registro estructurado**: Integración de registro integrada para supervisar la ejecución de herramientas

### Patrones listos para producción

- **Gestión de excepciones**: Gestión integral de errores con excepciones tipadas
- **Gestión de recursos**: Patrones adecuados de liberación de recursos y gestión de memoria
- **Supervisión del rendimiento**: Métricas y contadores de rendimiento integrados
- **Gestión de la configuración**: Configuración con seguridad de tipos y validación

## 🔧 Arquitectura técnica

### Componentes principales de herramientas de .NET

- **Microsoft.Extensions.AI**: Capa unificada de abstracción de herramientas
- **Microsoft.Agents.AI**: Orquestación de herramientas de nivel empresarial
- **Microsoft Foundry (Responses API)**: Cliente de API de alto rendimiento con agrupación de conexiones

### Canalización de ejecución de herramientas

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Categorías y patrones de herramientas

### 1. **Herramientas de procesamiento de datos**

- **Validación de entradas**: Tipado fuerte con anotaciones de datos
- **Operaciones de transformación**: Conversión y formato de datos con seguridad de tipos
- **Lógica empresarial**: Herramientas de cálculo y análisis específicas del dominio
- **Formato de salida**: Generación de respuestas estructuradas

### 2. **Herramientas de integración** 

- **Conectores de API**: Integración con servicios REST mediante HttpClient
- **Herramientas de bases de datos**: Integración con Entity Framework para el acceso a datos
- **Operaciones con archivos**: Operaciones seguras del sistema de archivos con validación
- **Servicios externos**: Patrones de integración con servicios de terceros

### 3. **Herramientas de utilidades**

- **Procesamiento de texto**: Utilidades de manipulación y formato de cadenas
- **Operaciones de fecha/hora**: cálculos de fecha/hora con reconocimiento de la cultura
- **Herramientas matemáticas**: Cálculos de precisión y operaciones estadísticas
- **Herramientas de validación**: Validación de reglas empresariales y verificación de datos

¿Todo listo para crear agentes de nivel empresarial con potentes herramientas con seguridad de tipos en .NET? Diseñemos soluciones profesionales! 🏢⚡

## 🚀 Primeros pasos

Los agentes de este ejemplo se ejecutan en proceso. Llaman a la Responses API del proyecto para realizar inferencias del modelo; no son versiones de agentes registradas en Foundry. Los paquetes del SDK fijados a versiones específicas marcan algunos tipos de Responses y herramientas como experimentales; los ejemplos aceptan explícitamente esos diagnósticos.

### Requisitos previos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o superior
- Una [suscripción de Azure](https://azure.microsoft.com/free/) con un proyecto de Microsoft Foundry y una implementación de modelo compatible con Responses
- La [CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) : inicia sesión con `az login`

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

O bien, usando la CLI de dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Consulta [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) para ver el código completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->