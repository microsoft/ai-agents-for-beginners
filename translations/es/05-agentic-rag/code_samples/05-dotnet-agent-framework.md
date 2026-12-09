# 🔍 RAG Empresarial con Microsoft Foundry (.NET)

## 📋 Objetivos de Aprendizaje

Use Microsoft Agent Framework y un agente versionado de Microsoft Foundry para responder una pregunta sobre seguros de viaje a partir de `document.md` proporcionado.

- Sube el documento y espera a que termine de indexarse en un almacén vectorial.
- Proporciona al agente una herramienta File Search con acceso limitado a ese almacén.
- Pide una respuesta con citas. Prueba con una pregunta no relacionada para ver si el agente sigue la instrucción de rechazarla.
- Elimina el archivo subido, el almacén y la versión del agente después del ejercicio.

## 🎯 Arquitectura RAG Empresarial

### Componentes Empresariales Clave
- **Microsoft Foundry**: Plataforma de IA empresarial administrada con seguridad y cumplimiento normativo
- **Agentes versionados**: Una definición declarativa de agente de Foundry vincula File Search al almacén vectorial de esta ejecución
- **Administración del almacén vectorial**: Indexación y recuperación de documentos de nivel empresarial
- **Integración de identidad**: Autenticación de Microsoft Entra ID y control de acceso basado en roles

### Beneficios de .NET Empresarial
- **Seguridad de Tipos**: Validación en tiempo de compilación para operaciones y estructuras de datos RAG
- **Rendimiento Async**: Procesamiento y búsqueda de documentos sin bloqueo
- **Gestión de Memoria**: Utilización eficiente de recursos para colecciones de documentos grandes
- **Patrones de Integración**: Integración nativa con servicios Azure con inyección de dependencias

## 🏗️ Arquitectura Técnica

### Pipeline RAG Empresarial
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Componentes Clave de .NET
- **Azure.AI.Projects**: Crea un agente con versión y obtén clientes de archivos, almacenes vectoriales y Responses con ámbito de proyecto.
- **Azure.Identity**: Usa `AzureCliCredential` después de `az login`.
- **Microsoft Agent Framework**: Adapta el cliente de Responses vinculado a la versión a un `AIAgent` y formula la pregunta en un `AgentSession`.

## 🔧 Características y Beneficios Empresariales

Las secciones sobre seguridad, escalabilidad e implementación describen aspectos que deben tenerse en cuenta para ampliar este ejemplo, no controles implementados por la demostración.

### Seguridad y Cumplimiento
- **Integración de Microsoft Entra ID**: Gestión de identidades y autenticación empresarial
- **Acceso basado en roles**: Permisos detallados para el acceso a documentos y las operaciones
- **Protección de datos**: Cifrado en reposo y en tránsito para documentos confidenciales
- **Registro de auditoría**: Seguimiento integral de la actividad para cumplir los requisitos de conformidad

### Rendimiento y Escalabilidad
- **Pooling de Conexiones**: Gestión eficiente de conexiones a servicios Azure
- **Procesamiento Async**: Operaciones sin bloqueo para escenarios de alto rendimiento
- **Estrategias de Caché**: Caché inteligente para documentos accedidos frecuentemente
- **Balanceo de Carga**: Procesamiento distribuido para despliegues a gran escala

### Gestión y Monitoreo
- **Cheques de Salud**: Monitoreo integrado de componentes del sistema RAG
- **Métricas de Rendimiento**: Analíticas detalladas de calidad de búsqueda y tiempos de respuesta
- **Manejo de Errores**: Gestión completa de excepciones con políticas de reintento
- **Gestión de Configuración**: Configuraciones específicas de entorno con validación

## ⚙️ Requisitos Previos y Configuración

Ejecute desde `05-agentic-rag/code_samples` para que `document.md` se resuelva. Use un kernel C# (.NET Interactive) para el cuaderno. Los paquetes SDK fijados marcan algunos tipos de Responses y herramientas como experimentales; los ejemplos aceptan explícitamente esos diagnósticos.

**Entorno de Desarrollo:**
- SDK de .NET 10 o superior
- Visual Studio con compatibilidad con .NET 10 o VS Code con la extensión de C#
- Suscripción de Azure con acceso a Microsoft Foundry

**Paquetes NuGet Requeridos:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Entorno y permisos:** Inicia sesión con `az login`. Tu identidad necesita el **rol Foundry User** en el proyecto para crear la versión del agente y usar File Search. Sigue [Configuración del curso](../../00-course-setup/README.md) para verificar el acceso al proyecto. Define estas variables de shell o guárdalas en un archivo sin seguimiento `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

La implementación debe admitir Responses y File Search. La aplicación carga únicamente el `document.md` proporcionado, espera a que se indexe y luego consulta la versión que creó. Intenta eliminar esa versión, el almacén de vectores y el archivo cargado en `finally`. Si se interrumpe una ejecución, comprueba si quedan elementos residuales en el proyecto.

## 📊 Patrones Empresariales RAG

### Patrones de Gestión Documental
- **Carga Masiva**: Procesamiento eficiente de grandes colecciones de documentos
- **Actualizaciones Incrementales**: Adición y modificación de documentos en tiempo real
- **Control de Versiones**: Versionado y seguimiento de cambios en documentos
- **Gestión de Metadatos**: Atributos y taxonomía rica para documentos

### Patrones de Búsqueda y Recuperación
- **Búsqueda Híbrida**: Combinación de búsqueda semántica y por palabras clave para resultados óptimos
- **Búsqueda Facetada**: Filtrado y categorización multidimensional
- **Ajuste de Relevancia**: Algoritmos de puntuación personalizados según necesidades del dominio
- **Clasificación de Resultados**: Ranking avanzado con integración de lógica de negocio

### Patrones de Seguridad
- **Seguridad a Nivel de Documento**: Control de acceso granular por documento
- **Clasificación de Datos**: Etiquetado automático de sensibilidad y protección
- **Rastros de Auditoría**: Registro completo de todas las operaciones RAG
- **Protección de Privacidad**: Detección y redacción de Información Personal Identificable (PII)

## 🔒 Características de Seguridad Empresarial

### Autenticación y Autorización
`AIProjectClient` usa tu identidad de Azure CLI. Las asignaciones de roles del proyecto, no las instrucciones del mensaje, controlan quién puede crear agentes o leer archivos cargados.

### Protección de Datos
- **Cifrado**: Cifrado de extremo a extremo para documentos e índices de búsqueda
- **Controles de acceso**: Integración con Microsoft Entra ID para permisos de usuarios y grupos
- **Residencia de datos**: Controles de ubicación geográfica de los datos para el cumplimiento normativo
- **Copia de seguridad y recuperación**: Capacidades automatizadas de copia de seguridad y recuperación ante desastres

## 📈 Optimización de Rendimiento

### Patrones de Procesamiento Async
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Gestión de Memoria
- **Procesamiento por Streaming**: Manejo de documentos grandes sin problemas de memoria
- **Pooling de Recursos**: Reutilización eficiente de recursos costosos
- **Recolección de Basura**: Patrones optimizados para asignación de memoria
- **Gestión de Conexiones**: Ciclo de vida adecuado para conexiones a servicios Azure

### Estrategias de Caché
- **Caché de Consultas**: Cachear búsquedas ejecutadas frecuentemente
- **Caché de Documentos**: Caché en memoria para documentos calientes
- **Caché de Índices**: Caché optimizada de índices vectoriales
- **Caché de Resultados**: Caché inteligente de respuestas generadas

## 📊 Casos de Uso Empresariales

### Gestión del Conocimiento
- **Wiki Corporativo**: Búsqueda inteligente en bases de conocimiento empresariales
- **Políticas y Procedimientos**: Cumplimiento automatizado y guía de procedimientos
- **Materiales de Capacitación**: Asistencia inteligente para aprendizaje y desarrollo
- **Bases de Datos de Investigación**: Sistemas de análisis de documentos académicos y de investigación

### Soporte al Cliente
- **Base de Conocimiento de Soporte**: Respuestas automatizadas al cliente
- **Documentación de Productos**: Recuperación inteligente de información de productos
- **Guías de Solución de Problemas**: Asistencia contextual en resolución de problemas
- **Sistemas FAQ**: Generación dinámica de FAQ a partir de colecciones documentales

### Cumplimiento Normativo
- **Análisis de Documentos Legales**: Inteligencia para contratos y documentos legales
- **Monitoreo de Cumplimiento**: Verificación automatizada de cumplimiento regulatorio
- **Evaluación de Riesgos**: Análisis y reportes de riesgos basados en documentos
- **Soporte a Auditorías**: Descubrimiento inteligente de documentos para auditorías

## 🚀 Despliegue en Producción

### Monitoreo y Observabilidad
- **Application Insights**: Telemetría detallada y monitoreo de rendimiento
- **Métricas Personalizadas**: Seguimiento y alertas de KPI específicos de negocio
- **Trazabilidad Distribuida**: Seguimiento de solicitudes end-to-end entre servicios
- **Dashboards de Salud**: Visualización en tiempo real de salud y rendimiento del sistema

### Escalabilidad y Confiabilidad
- **Autoescalado**: Escalado automático basado en carga y métricas de rendimiento
- **Alta Disponibilidad**: Despliegue multi-región con capacidades de failover
- **Pruebas de Carga**: Validación del rendimiento bajo condiciones empresariales
- **Recuperación ante Desastres**: Procedimientos automatizados de respaldo y recuperación

¿Listo para construir sistemas RAG de nivel empresarial que puedan manejar documentos sensibles a escala? ¡Vamos a diseñar sistemas inteligentes de conocimiento para la empresa! 🏢📖✨

## Implementación de Código

[Edición para cuadernos](./05-dotnet-agent-framework.ipynb) · [Aplicación basada en archivos](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Para ejecutar el ejemplo:

```bash
# Hacer el script ejecutable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Ejecutar la aplicación de archivo único .NET
./05-dotnet-agent-framework.cs
```

O usa `dotnet run` directamente:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

El código demuestra:

1. **Instalación de Paquetes**: Instalación de paquetes NuGet requeridos para Azure AI Agents
2. **Configuración del Entorno**: Carga del endpoint de Microsoft Foundry y configuración de modelos
3. **Carga de Documentos**: Subida de un documento para procesamiento RAG
4. **Creación de Almacén Vectorial**: Creación de un almacén vectorial para búsqueda semántica
5. **Configuración del Agente**: Configuración de un agente AI con capacidades de búsqueda en archivos
6. **Ejecución de Consultas**: Realización de consultas contra el documento subido

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->