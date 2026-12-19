# 🔍 RAG empresarial con Microsoft Foundry (.NET)

## 📋 Objetivos de aprendizaje

Usa Microsoft Agent Framework y un agente de Microsoft Foundry con versiones para responder una pregunta sobre seguros de viaje a partir del documento proporcionado `document.md`.

- Carga el documento y espera a que termine de indexarse en un almacén vectorial.
- Asigna al agente una herramienta File Search cuyo alcance se limite a ese almacén.
- Solicita una respuesta con citas. Prueba con una pregunta no relacionada para ver si el agente sigue la instrucción de rechazarla.
- Elimina el archivo cargado, el almacén y la versión del agente después del ejercicio.

## 🎯 Arquitectura de RAG empresarial

### Componentes empresariales principales
- **Microsoft Foundry**: Plataforma de IA empresarial administrada con seguridad y cumplimiento normativo
- **Agentes con versiones**: Una definición declarativa de agente de Foundry vincula File Search al almacén vectorial de esta ejecución
- **Administración del almacén vectorial**: Indexación y recuperación de documentos de nivel empresarial
- **Integración de identidad**: Autenticación de Microsoft Entra ID y control de acceso basado en roles

### Ventajas empresariales de .NET
- **Seguridad de tipos**: Validación en tiempo de compilación de las operaciones de RAG y las estructuras de datos
- **Rendimiento asíncrono**: Procesamiento de documentos y operaciones de búsqueda sin bloqueo
- **Administración de memoria**: Uso eficiente de los recursos para grandes colecciones de documentos
- **Patrones de integración**: Integración nativa de servicios de Azure con inyección de dependencias

## 🏗️ Arquitectura técnica

### Flujo de RAG empresarial
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Componentes principales de .NET
- **Azure.AI.Projects**: Crea un agente con versiones y obtiene clientes de archivos, almacenes vectoriales y Responses con ámbito de proyecto.
- **Azure.Identity**: Usa `AzureCliCredential` después de `az login`.
- **Microsoft Agent Framework**: Adapta el cliente Responses vinculado a la versión a un `AIAgent` y formula la pregunta en un `AgentSession`.

## 🔧 Funciones y ventajas empresariales

Las secciones sobre seguridad, escalado e implementación describen consideraciones para ampliar este ejemplo, no controles implementados por la demostración.

### Seguridad y cumplimiento normativo
- **Integración con Microsoft Entra ID**: Administración y autenticación de identidades empresariales
- **Acceso basado en roles**: Permisos detallados para el acceso a documentos y las operaciones
- **Protección de datos**: Cifrado en reposo y en tránsito para documentos confidenciales
- **Registro de auditoría**: Seguimiento integral de la actividad para cumplir los requisitos normativos

### Rendimiento y escalabilidad
- **Agrupación de conexiones**: Administración eficiente de conexiones a servicios de Azure
- **Procesamiento asíncrono**: Operaciones sin bloqueo para escenarios de alto rendimiento
- **Estrategias de almacenamiento en caché**: Almacenamiento inteligente en caché de documentos a los que se accede con frecuencia
- **Equilibrio de carga**: Procesamiento distribuido para implementaciones a gran escala

### Administración y supervisión
- **Comprobaciones de estado**: Supervisión integrada de los componentes del sistema de RAG
- **Métricas de rendimiento**: Análisis detallado de la calidad de búsqueda y los tiempos de respuesta
- **Gestión de errores**: Administración integral de excepciones con políticas de reintento
- **Administración de la configuración**: Configuración específica del entorno con validación

## ⚙️ Requisitos previos y configuración

Ejecuta desde `05-agentic-rag/code_samples` para que se resuelva. Usa un kernel de C `document.md` # (# (.NET Interactive) ) para el cuaderno. Los paquetes del SDK fijados a una versión marcan como experimentales algunos tipos de Responses y herramientas; los ejemplos habilitan explícitamente esos diagnósticos.

**Entorno de desarrollo:**
- SDK de .NET 10 o posterior
- Visual Studio con compatibilidad con .NET 10 o VS Code con# extensión
- Suscripción de Azure con acceso a Microsoft Foundry

**Paquetes NuGet necesarios:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Entorno y permisos:** Inicia sesión con `az login`. Tu identidad necesita el rol **Foundry User** en el proyecto para crear la versión del agente y usar File Search. Sigue las instrucciones de [Configuración del curso](../../00-course-setup/README.md) para verificar el acceso al proyecto. Define estas variables de shell o guárdalas en un archivo `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

La implementación debe admitir Responses y File Search. La aplicación solo carga el documento proporcionado `document.md`, espera a que se indexe y luego consulta la versión que creó. Intenta eliminar esa versión, el almacén vectorial y el archivo cargado en `finally`. Si se interrumpe una ejecución, comprueba si quedan elementos en el proyecto.

## 📊 Patrones de RAG empresarial

### Patrones de administración de documentos
- **Carga en bloque**: Procesamiento eficiente de grandes colecciones de documentos
- **Actualizaciones incrementales**: Adición y modificación de documentos en tiempo real
- **Control de versiones**: Control de versiones de documentos y seguimiento de cambios
- **Administración de metadatos**: Atributos y taxonomía detallados de los documentos

### Patrones de búsqueda y recuperación
- **Búsqueda híbrida**: Combinación de búsqueda semántica y por palabras clave para obtener resultados óptimos
- **Búsqueda por facetas**: Filtrado y categorización multidimensionales
- **Ajuste de relevancia**: Algoritmos de puntuación personalizados para necesidades específicas del dominio
- **Clasificación de resultados**: Clasificación avanzada con integración de lógica de negocio

### Patrones de seguridad
- **Seguridad a nivel de documento**: Control de acceso detallado para cada documento
- **Clasificación de datos**: Etiquetado automático de confidencialidad y protección
- **Registros de auditoría**: Registro integral de todas las operaciones de RAG
- **Protección de la privacidad**: Capacidades de detección y ocultamiento de información de identificación personal

## 🔒 Funciones de seguridad empresarial

### Autenticación y autorización
`AIProjectClient` usa tu identidad de Azure CLI. Las asignaciones de roles del proyecto, no las instrucciones del mensaje, controlan quién puede crear agentes o leer los archivos cargados.

### Protección de datos
- **Cifrado**: Cifrado integral de documentos e índices de búsqueda
- **Controles de acceso**: Integración con Microsoft Entra ID para permisos de usuarios y grupos
- **Residencia de datos**: Controles de ubicación geográfica de los datos para cumplir la normativa
- **Copia de seguridad y recuperación**: Capacidades automatizadas de copia de seguridad y recuperación ante desastres

## 📈 Optimización del rendimiento

### Patrones de procesamiento asíncrono
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Administración de memoria
- **Procesamiento por secuencias**: Procesa documentos grandes sin problemas de memoria
- **Agrupación de recursos**: Reutilización eficiente de recursos costosos
- **Recolección de elementos no utilizados**: Patrones optimizados de asignación de memoria
- **Administración de conexiones**: Ciclo de vida adecuado de las conexiones a servicios de Azure

### Estrategias de almacenamiento en caché
- **Almacenamiento en caché de consultas**: Almacena en caché las búsquedas que se ejecutan con frecuencia
- **Almacenamiento en caché de documentos**: Almacenamiento en caché en memoria de documentos de acceso frecuente
- **Almacenamiento en caché de índices**: Almacenamiento en caché optimizado de índices vectoriales
- **Almacenamiento en caché de resultados**: Almacenamiento inteligente en caché de respuestas generadas

## 📊 Casos de uso empresariales

### Administración del conocimiento
- **Wiki corporativa**: Búsqueda inteligente en bases de conocimiento de la empresa
- **Políticas y procedimientos**: Orientación automatizada sobre cumplimiento normativo y procedimientos
- **Materiales de formación**: Asistencia inteligente para el aprendizaje y el desarrollo
- **Bases de datos de investigación**: Sistemas de análisis de artículos académicos y de investigación

### Atención al cliente
- **Base de conocimientos de soporte**: Respuestas automatizadas para la atención al cliente
- **Documentación del producto**: Recuperación inteligente de información sobre productos
- **Guías de solución de problemas**: Asistencia contextual para resolver problemas
- **Sistemas de preguntas frecuentes**: Generación dinámica de preguntas frecuentes a partir de colecciones de documentos

### Cumplimiento normativo
- **Análisis de documentos jurídicos**: Inteligencia sobre contratos y documentos jurídicos
- **Supervisión del cumplimiento normativo**: Verificación automatizada del cumplimiento normativo
- **Evaluación de riesgos**: Análisis e informes de riesgos basados en documentos
- **Asistencia para auditorías**: Búsqueda inteligente de documentos para auditorías

## 🚀 Implementación en producción

### Supervisión y observabilidad
- **Application Insights**: Telemetría detallada y supervisión del rendimiento
- **Métricas personalizadas**: Seguimiento y alertas de indicadores clave de rendimiento específicos del negocio
- **Seguimiento distribuido**: Seguimiento integral de solicitudes en todos los servicios
- **Paneles de estado**: Visualización en tiempo real del estado y el rendimiento del sistema

### Escalabilidad y confiabilidad
- **Escalado automático**: Escalado automático según la carga y las métricas de rendimiento
- **Alta disponibilidad**: Implementación en varias regiones con capacidades de conmutación por error
- **Pruebas de carga**: Validación del rendimiento en condiciones de carga empresarial
- **Recuperación ante desastres**: Procedimientos automatizados de copia de seguridad y recuperación

¿Listo para crear sistemas de RAG de nivel empresarial capaces de manejar documentos confidenciales a gran escala? Diseñemos sistemas inteligentes de conocimiento para la empresa! 🏢📖✨

## Implementación del código

[Versión para cuaderno](./05-dotnet-agent-framework.ipynb) · [Aplicación basada en archivos](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Para ejecutar el ejemplo:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

O usa `dotnet run` directamente:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

El código demuestra lo siguiente:

1. **Instalación de paquetes**: Instalación de los paquetes NuGet necesarios para Azure AI Agents
2. **Configuración del entorno**: Carga del punto de conexión de Microsoft Foundry y la configuración del modelo
3. **Carga de documentos**: Carga de un documento para su procesamiento con RAG
4. **Creación de un almacén vectorial**: Creación de un almacén vectorial para la búsqueda semántica
5. **Configuración del agente**: Configuración de un agente de IA con capacidades de búsqueda de archivos
6. **Ejecución de consultas**: Ejecución de consultas sobre el documento cargado

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->