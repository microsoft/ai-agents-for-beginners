---
name: microsoft-docs
description: Consulta la documentación oficial de Microsoft para encontrar conceptos,
  tutoriales y ejemplos de código sobre Azure, .NET, Agent Framework, Aspire, VS Code,
  GitHub y más. Usa Microsoft Learn MCP de forma predeterminada, y Context7 y Aspire
  MCP para contenido que se encuentra fuera de learn.microsoft.com.
---
# Microsoft Docs

Habilidad de investigación para el ecosistema de tecnologías de Microsoft. Abarca learn.microsoft.com y la documentación que se encuentra fuera de este sitio (repositorios de VS Code, GitHub, Aspire y Agent Framework).

---

## Predeterminado: Microsoft Learn MCP

Usa estas herramientas para **todo lo que hay en learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows y más. Esta es la herramienta principal para la gran mayoría de las consultas sobre la documentación de Microsoft.

| Herramienta | Propósito |
|------|---------|
| `microsoft_docs_search` | Busca en learn.microsoft.com conceptos, guías, tutoriales y configuración |
| `microsoft_code_sample_search` | Busca fragmentos de código funcionales en la documentación de Learn. Pasa `language` (`python`, `csharp`, etc.) para obtener los mejores resultados |
| `microsoft_docs_fetch` | Obtén el contenido completo de una página a partir de una URL específica (cuando los extractos de búsqueda no sean suficientes) |

Usa `microsoft_docs_fetch` después de buscar cuando necesites tutoriales completos, todas las opciones de configuración o cuando los extractos de búsqueda estén truncados.

---

## Excepciones: cuándo usar otras herramientas

Las siguientes categorías se encuentran **fuera de** learn.microsoft.com. Usa la herramienta indicada en su lugar.

### Aspire: usa Aspire MCP Server (preferido) o Context7

La documentación de Aspire está en **aspire.dev**, no en Learn. La mejor herramienta depende de tu versión de Aspire CLI:

**CLI 13.2+** (recomendado) — El servidor MCP de Aspire incluye herramientas integradas para buscar documentación:

| Herramienta MCP | Descripción |
|----------|-------------|
| `list_docs` | Enumera toda la documentación disponible en aspire.dev |
| `search_docs` | Búsqueda léxica ponderada en el contenido de aspire.dev |
| `get_doc` | Recupera un documento específico por su slug |

Estas herramientas se incluyen en Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Para actualizar: `aspire update --self --channel daily`.

**CLI 13.1** — El servidor MCP proporciona búsqueda de integraciones (`list_integrations`, `get_integration_docs`) pero **no** búsqueda de documentación. Como alternativa, usa Context7:

| ID de biblioteca | Usar para |
|---|---|
| `/microsoft/aspire.dev` | Principal: guías, integraciones, referencia de CLI y despliegue |
| `/microsoft/aspire` | Código fuente del entorno de ejecución: aspectos internos de la API y detalles de implementación |
| `/communitytoolkit/aspire` | Integraciones de la comunidad: Go, Java, Node.js y Ollama |

### VS Code: usa Context7

La documentación de VS Code está en **code.visualstudio.com**, no en Learn.

| ID de biblioteca | Usar para |
|---|---|
| `/websites/code_visualstudio` | Documentación para usuarios: configuración, características, depuración y desarrollo remoto |
| `/websites/code_visualstudio_api` | API de extensiones: webviews, TreeViews, comandos y puntos de contribución |

### GitHub: usa Context7

La documentación de GitHub está en **docs.github.com** y **cli.github.com**.

| ID de biblioteca | Usar para |
|---|---|
| `/websites/github_en` | Actions, API, repositorios, seguridad, administración y Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) comandos y opciones |

### Agent Framework: usa Learn MCP + Context7

Los tutoriales de Agent Framework están en learn.microsoft.com (úsalo `microsoft_docs_search`), pero el **repositorio de GitHub** contiene detalles a nivel de API que suelen estar más actualizados que la documentación publicada, en particular la referencia de la API REST de DevUI, las opciones de CLI y la integración de .NET.

| ID de biblioteca | Usar para |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutoriales: guías de DevUI, seguimiento y orquestación de flujos de trabajo |
| `/microsoft/agent-framework` | Detalles de la API: puntos de conexión REST de DevUI, opciones de CLI, autenticación y .NET `AddDevUI`/`MapDevUI` |

**Consejo sobre DevUI:** Consulta la fuente del sitio web de Learn para encontrar guías prácticas y, luego, la fuente del repositorio para obtener detalles específicos a nivel de API (esquemas de puntos de conexión, configuración del proxy y tokens de autenticación).

---

## Configuración de Context7

Para cualquier consulta de Context7, primero resuelve el ID de biblioteca (una vez por sesión):

1. Llama a `mcp_context7_resolve-library-id` con el nombre de la tecnología
2. Llama a `mcp_context7_query-docs` con el ID de biblioteca devuelto y una consulta específica

---

## Cómo redactar consultas eficaces

Sé específico: incluye la versión, el objetivo y el lenguaje:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Incluye contexto:
- **Versión** cuando corresponda (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Objetivo de la tarea** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Lenguaje** para documentación multilingüe (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->