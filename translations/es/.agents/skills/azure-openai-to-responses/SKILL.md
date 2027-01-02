---
name: azure-openai-to-responses
license: MIT
---
# Migrar aplicaciones Python de Azure OpenAI Chat Completions a Responses API

> **GUÍA OFICIAL: SIGUE ESTAS INSTRUCCIONES EXACTAMENTE**
>
> Esta habilidad migra bases de código Python que usan Azure OpenAI Chat Completions
> a la API Responses unificada. Sigue estas instrucciones con precisión.
> No improvises asignaciones de parámetros ni inventes estructuras de API.

---

## Activadores

Activa esta habilidad cuando el usuario quiera:
- Migrar una aplicación Python de Azure OpenAI Chat Completions a Responses API
- Actualizar el uso del SDK de OpenAI para Python a la estructura de API más reciente con Azure OpenAI
- Preparar código Python para GPT-5 o modelos más recientes que requieren Responses en Azure
- Cambiar de `AzureOpenAI`/`AsyncAzureOpenAI` al cliente estándar `OpenAI`/`AsyncOpenAI` con el endpoint v1
- Corregir advertencias de obsolescencia relacionadas con los constructores `AzureOpenAI` o `api_version`

---

## ⚠️ Compatibilidad de modelos: COMPRUÉBALA PRIMERO

> **Antes de migrar, verifica que tu implementación de Azure OpenAI admita Responses API.**

### 1. Prueba rápida de la implementación (más rápido)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Nota**: `max_output_tokens` tiene un mínimo de 16 **tokens en Azure OpenAI. Los valores inferiores a 16 devuelven un error 400. Usa 50 o más para las pruebas rápidas.** Si esto devuelve un 404, el modelo de la implementación aún no admite Responses. Consulta la referencia siguiente o vuelve a implementarla con un modelo compatible.

Si esto devuelve un 404, el modelo de la implementación aún no admite Responses. Consulta la referencia siguiente o vuelve a implementarla con un modelo compatible.

### 2. Comprueba los modelos disponibles en tu región (recomendado)

Ejecuta la herramienta integrada de compatibilidad de modelos para ver cuáles están disponibles y admiten Responses API en tu región específica:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Esto consulta Azure ARM en tiempo real y muestra una matriz de compatibilidad: qué modelos admiten Responses, salida estructurada, herramientas, etc. Usa `--filter gpt-5.1,gpt-5.2` para filtrar los resultados o `--json` para crear scripts.

### 3. Referencia completa de compatibilidad de modelos

- **Consulta en tiempo real**: `python migrate.py models` (consulta la sección anterior: específica de la región y siempre actualizada)
- **Consultar disponibilidad**: [Tabla de resumen de modelos y disponibilidad por región](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Guía de inicio rápido y orientación**: **https://aka.ms/openai/start**

### ⚠️ Limitaciones de modelos antiguos

> **ADVERTENCIA**: Es posible que los modelos antiguos (anteriores a `gpt-4.1`) no admitan completamente todas las funciones de Responses API.
>
> Limitaciones conocidas de los modelos antiguos:
> - **`reasoning` parámetro**: No es compatible con muchos modelos que no son de razonamiento. Migra `reasoning` solo si ya estaba presente en el código original.
> - **`seed` parámetro**: No es compatible en absoluto con Responses API; elimínalo de todas las solicitudes.
> - **Salida estructurada mediante `text.format`**: Es posible que los modelos antiguos no apliquen de forma fiable los esquemas `strict: true` JSON.
> - **Orquestación de herramientas**: GPT-5+ orquesta las llamadas a herramientas como parte del razonamiento interno. Los modelos antiguos en Responses siguen funcionando, pero carecen de esta integración profunda.
> - **Restricciones de temperatura**: Al migrar a `gpt-5`, se debe omitir temperature o establecerlo en `1`. Los modelos antiguos no tienen esta restricción.

### Modelos de razonamiento de la serie o (o1, o3-mini, o3, o4-mini)

Los modelos de la serie o tienen restricciones de parámetros particulares. Al migrar aplicaciones que usan modelos de la serie o:

- **`temperature`**: Debe ser `1` (u omitirse). Los modelos de la serie o no aceptan otros valores.
- **`max_completion_tokens` → `max_output_tokens`**: Las aplicaciones que usan el parámetro específico de Azure `max_completion_tokens` deben cambiar a `max_output_tokens`. Establece valores altos (4096+) porque los tokens de razonamiento cuentan para el límite.
- **`reasoning_effort`**: Si la aplicación usa `reasoning_effort` (bajo/medio/alto), consérvalo: Responses API admite este parámetro para los modelos de la serie o.
- **Comportamiento de streaming**: Es posible que los modelos de la serie o almacenen en búfer la salida hasta que termine el razonamiento antes de emitir eventos de delta de texto. El streaming sigue funcionando, pero el primer `response.output_text.delta` puede tardar más en llegar que con los modelos GPT.
- **`top_p`**: No es compatible con la serie o; elimínalo si está presente.
- **Uso de herramientas**: Los modelos de la serie o admiten herramientas mediante Responses API igual que los modelos GPT, pero la calidad de la orquestación de llamadas a herramientas varía según el modelo.

**Acción: asesoramiento proactivo sobre el modelo**: Durante la fase de análisis, comprueba qué modelo usa la aplicación (nombres de implementaciones, variables de entorno y configuración). Si el modelo es anterior a `gpt-4.1` (no es gpt-4.1 o superior), informa al usuario de forma proactiva:
- La migración funcionará para texto básico, chat, streaming y herramientas con el modelo actual.
- Los modelos más recientes (`gpt-5.1`, `gpt-5.2`) ofrecen una mejor orquestación de herramientas, aplicación de salida estructurada, razonamiento y disponibilidad entre regiones.
- Deberían considerar actualizar su implementación cuando estén listos; esto no impide la migración.

No bloquees ni rechaces la migración según la versión del modelo. El aviso es informativo.

### GitHub Models NO admite Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) no admite Responses API.**

Si la base de código tiene una ruta de código de GitHub Models (busca `base_url` que apunte a `models.github.ai` o `models.inference.ai.azure.com`), **elimínala por completo** durante la migración. Responses API requiere Azure OpenAI, OpenAI o un endpoint local compatible (por ejemplo, Ollama con compatibilidad con Responses).

Acción durante el análisis:
- Señala cualquier ruta de código de GitHub Models para eliminarla.

---

## Migración de frameworks

Muchas aplicaciones usan frameworks de nivel superior basados en OpenAI. Al migrarlas, cambian las API propias del framework, no solo las llamadas subyacentes a OpenAI.

### Microsoft Agent Framework (MAF)

**Comprueba primero tu versión de MAF** : la migración depende de si usas MAF 1.0.0+ o una versión beta anterior a 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ya usa Responses API** ; no hace falta migrar. Si la base de código usa el legado `OpenAIChatCompletionClient` (que usa `chat.completions.create`), sustitúyelo por `OpenAIChatClient`.

| Antes | Después |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Para comprobar tu versión: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF anterior a 1.0.0 (versiones beta/versiones rc)

En versiones de MAF anteriores a 1.0.0, `OpenAIChatClient` usaba Chat Completions. Actualiza a `agent-framework-openai>=1.0.0` donde `OpenAIChatClient` usa Responses API de forma predeterminada.

No se requieren otros cambios: `Agent` y las API de herramientas siguen siendo iguales.

### LangChain (`langchain-openai`)

Añade `use_responses_api=True` a `ChatOpenAI()`. Actualiza también el acceso a la respuesta de `.content` a `.text`.

| Antes | Después |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Para ver ejemplos completos de código antes y/después, consulta [cheat-sheet.md](./references/cheat-sheet.md).

---

## Guía de migración del frontend

> **Responses API es una cuestión del servidor.** Migra tu backend de Python; el contrato HTTP del frontend debe permanecer sin cambios, a menos que tu backend sea un simple intermediario. En ese caso, considera adoptar la estructura de solicitud de Responses para eliminar una capa de traducción. Si el frontend llama directamente a OpenAI con una clave del lado del cliente, traslada primero esas llamadas a un backend.

### `@microsoft/ai-chat-protocol` obsolescencia

El paquete `@microsoft/ai-chat-protocol` npm está obsoleto y debe sustituirse por [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Si lo encuentras en un frontend:

1. Sustituye la etiqueta de script CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Elimina la instanciación de `AIChatProtocolClient` instanciación (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Sustituye `client.getStreamedCompletion(messages)` por una llamada directa `fetch()` al endpoint de streaming del backend.
4. Sustituye `for await (const response of result)` por `for await (const chunk of readNDJSONStream(response.body))`.
5. Actualiza el acceso a las propiedades de `response.delta.content` / `response.error` a `chunk.delta.content` / `chunk.error`.

---

## Objetivos

- Enumerar todos los puntos de llamada Python que usen Chat Completions o Completions heredado con Azure OpenAI.
- Proponer un plan de migración y una secuencia para la base de código Python.
- Aplicar cambios seguros y mínimos para cambiar a Responses API.
- Actualizar los llamadores para que consuman el esquema de salida de Responses; sin envoltorios de compatibilidad con versiones anteriores.
- Ejecutar pruebas/y linters; corregir los errores triviales introducidos por la migración.
- Preparar conjuntos de cambios pequeños y fáciles de revisar, y proporcionar un resumen final con las diferencias (no confirmar los cambios).

---

## Límites de seguridad

- Modificar solo archivos dentro del espacio de trabajo de Git. Nunca escribir fuera de él.
- No conservar adaptadores de compatibilidad con versiones anteriores; migrar el código a la nueva estructura de API.
- No dejar comentarios de transición/residuales ni archivos de respaldo.
- Conservar la semántica de streaming si ya se usaba; de lo contrario, usar el modo sin streaming.
- Solicitar aprobación antes de ejecutar comandos o llamadas de red si el modo de aprobación está activado.
- No ejecutar `git add`/`git commit`/`git push`; realizar únicamente cambios en el árbol de trabajo.

---

## Paso 0: Migración del cliente de Azure OpenAI (Requisito previo)

Si la base de código usa `AzureOpenAI` o `AsyncAzureOpenAI` constructores, migra primero a los constructores `OpenAI` / `AsyncOpenAI` estándar. Los constructores específicos de Azure están obsoletos en `openai>=1.108.1`.

### ¿Por qué la ruta de API v1?

El nuevo endpoint `/openai/v1` usa el cliente estándar `OpenAI()` en lugar de `AzureOpenAI()`, no requiere el parámetro `api_version` y funciona de forma idéntica en OpenAI y Azure OpenAI. El mismo código de cliente está preparado para el futuro: no se necesita gestionar versiones.

### Cambios clave

| Antes | Después |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Eliminar por completo |

### Lista de comprobación de limpieza

- Eliminar `api_version` el argumento de la creación del cliente.
- Eliminar las variables de entorno `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` de `.env`, la configuración de la aplicación y los archivos de infraestructura de Bicep./archivos de infraestructura.
- Cambiar el nombre de `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` en `.env`, la configuración de la aplicación, la infraestructura de Bicep/y los archivos de pruebas (convención estándar del SDK de Azure Identity).
- Asegurarse de que `openai>=1.108.1` en `requirements.txt` o `pyproject.toml`.

### Migración de variables de entorno

| Variable de entorno anterior | Acción | Notas |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Eliminar** | No se necesita `api_version` con el endpoint v1 |
| `AZURE_OPENAI_API_VERSION` | **Eliminar** | Igual que arriba |
| `AZURE_OPENAI_CLIENT_ID` | **Cambiar el nombre** → `AZURE_CLIENT_ID` | Convención estándar del SDK de Azure Identity para `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Conservar** | Sigue siendo necesario para la creación de `base_url` construcción |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Conservar** | Se usa como parámetro `model` en `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Conservar** | Se usa como `api_key` para la autenticación con clave |

Para ver ejemplos de código de configuración del cliente (sincrónico, asincrónico, EntraID, clave de API, multiinquilino), consulta [cheat-sheet.md](./references/cheat-sheet.md).

---

## Paso 1: Detectar puntos de llamada heredados

Ejecuta el script [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) para encontrar todos los puntos de llamada que requieren migración:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

O ejecuta estas búsquedas manualmente: cada coincidencia es un objetivo de migración:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Heurísticas (detectar y reescribir)

- **Cliente de Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Constructores del cliente de Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Herramientas**: convertir las definiciones de herramientas de llamada a funciones del formato anidado (`{"type": "function", "function": {"name": ...}}`) al formato plano de Responses (`{"type": "function", "name": ...}`); usar `tool_choice`; devolver los resultados de las herramientas como elementos `{"type": "function_call_output", "call_id": ..., "output": ...}` elementos (no `{"role": "tool", ...}`).
- **Interacciones de ida y vuelta con herramientas**: cuando el modelo devuelva llamadas a funciones, añade `response.output` elementos a la conversación (no un `{"role": "assistant", "tool_calls": [...]}` dict), luego añade `function_call_output` elementos para cada resultado.
- **Ejemplos de herramientas con pocas muestras**: si la conversación incluye ejemplos codificados de llamadas a herramientas, conviértelos en `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elementos. Los ID deben comenzar con `fc_`.
- **`pydantic_function_tool()`**: este helper sigue generando el formato anidado antiguo y es **incompatible** con `responses.create()`. Sustitúyelo por definiciones manuales de herramientas o por un wrapper de aplanamiento.
- **Varios turnos**: mantén el historial de conversación en la aplicación; pasa los turnos anteriores mediante `input` elementos.
- **Formato**: sustituye el `response_format` de nivel superior de Chat por `text.format` en Responses. Forma canónica: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Elementos de contenido**: sustituye Chat `content[].type: "text"` por Responses `content[].type: "input_text"` para los turnos de usuario/y del sistema.
- **Elementos de contenido de imagen**: sustituye Chat `content[].type: "image_url"` por Responses `content[].type: "input_image"`. El campo `image_url` cambia de un objeto anidado `{"url": "..."}` a una cadena plana. Consulta la hoja de referencia para ver ejemplos de antes/y después.
- **Nivel de esfuerzo de razonamiento**: **migra solo `reasoning` si ya existe en el código original**.
- **Manejo de errores del filtro de contenido**: la estructura del cuerpo del error cambió. Chat Completions usaba `error.body["innererror"]["content_filter_result"]` (singular); la API Responses usa `error.body["content_filters"][0]["content_filter_results"]` (plural, dentro de una matriz). El código que acceda a `innererror` generará `KeyError`. Reescríbelo para usar la nueva ruta.
- **Llamadas HTTP sin procesar**: si la aplicación llama directamente a la API REST de Azure OpenAI (mediante `requests`, `httpx`, etc.) usando `/openai/deployments/{name}/chat/completions?api-version=...`, reescríbelo para usar `/openai/v1/responses`. El cuerpo de la solicitud cambia: `messages` → `input`, añade `max_output_tokens` y `store: false`, elimina `api-version` el parámetro de consulta. El cuerpo de la respuesta cambia: `choices[0].message.content` → `output[0].content[0].text` (nota: `output_text` es una propiedad práctica del SDK que no está presente en el JSON REST sin procesar).

---

## Paso 2: Aplicar la migración

### Notas de migración (Chat Completions → Responses)

- **Motivo para migrar**: Responses es la API unificada para texto, herramientas y streaming; Chat Completions es heredada. Con GPT-5, Responses es necesaria para obtener el mejor rendimiento.
- **HTTP**: El endpoint de Azure cambia de `/openai/deployments/{name}/chat/completions` a `/openai/v1/responses`.
- **Campos**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` permanece.
- **Formato**: `response_format` → `text.format` con un objeto adecuado.
- **Elementos de contenido**: Sustituye Chat `content[].type: "text"` por Responses `content[].type: "input_text"` para los turnos del sistema/y del usuario.
- **Elementos de contenido de imagen**: Sustituye Chat `content[].type: "image_url"` por Responses `content[].type: "input_image"`. Aplana el campo `image_url` de `{"image_url": {"url": "..."}}` a `{"image_url": "..."}` (una cadena simple: una URL HTTPS o un URI de `data:image/...;base64,...` datos).

### Referencia de correspondencia de parámetros

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (matriz de elementos) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objeto) |
| `temperature` | `temperature` (sin cambios) |
| `stop` | `stop` (sin cambios) |
| `frequency_penalty` | `frequency_penalty` (sin cambios) |
| `presence_penalty` | `presence_penalty` (sin cambios) |
| `tools` / llamada a funciones | `tools` (sin cambios) |
| `seed` | **Eliminar** (no compatible) |
| `store` | `store` (establecido en `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (cadena plana) |

Para ver ejemplos completos de código de antes/y después, consulta [cheat-sheet.md](./references/cheat-sheet.md).

Para migrar la infraestructura de pruebas (mocks, instantáneas y aserciones), consulta [test-migration.md](./references/test-migration.md).

Para solucionar errores y evitar problemas, consulta [troubleshooting.md](./references/troubleshooting.md).

---

## Retención de datos y estado

- Establece `store: false` en todas las solicitudes de Responses.
- No dependas de los ID de mensajes anteriores ni del contexto almacenado en el servidor; mantén el estado en el cliente y minimiza los metadatos.

---

## Criterios de aceptación

### Requisitos a nivel de código (todos deben cumplirse)

- [ ] Cero coincidencias de `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` en los archivos migrados.
- [ ] Cero coincidencias de `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` : todos los constructores usan `OpenAI`/`AsyncOpenAI` con el endpoint v1.
- [ ] Cero coincidencias de `rg "models\.github\.ai|models\.inference\.ai\.azure"` : se eliminaron las rutas de código de GitHub Models.
- [ ] Cero coincidencias de `rg "OpenAIChatCompletionClient"` : el código de MAF 1.0.0+ usa `OpenAIChatClient` (, que usa la API Responses). En versiones anteriores a 1.0.0, actualiza a `agent-framework-openai>=1.0.0`.
- [ ] Todas las llamadas a `ChatOpenAI(...)` incluyen `use_responses_api=True`.
- [ ] Cero coincidencias de `rg "choices\[0\]"` : todo el acceso a respuestas usa `resp.output_text` o el esquema de salida de Responses.
- [ ] No debe haber `response_format` en el nivel superior; toda la salida estructurada usa `text={"format": {...}}`.
- [ ] `openai>=1.108.1` y `azure-identity` en `requirements.txt` o `pyproject.toml`; se reinstalaron las dependencias.
- [ ] `store=False` establecido en cada llamada a `responses.create` .
- [ ] No debe haber `api_version` en la construcción del cliente; `AZURE_OPENAI_API_VERSION` se eliminó de los archivos de entorno y de la infraestructura.

### Requisitos de la infraestructura de pruebas (todos deben cumplirse)

- [ ] Cero coincidencias de `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Cero coincidencias de `rg "_azure_ad_token_provider" tests/` : se actualizaron las aserciones para comprobar `isinstance(client, AsyncOpenAI)` o `base_url`.
- [ ] Cero coincidencias de `rg "prompt_filter_results|content_filter_results" tests/` : se eliminaron los mocks de filtros específicos de Azure.
- [ ] Los fixtures de mocks usan `kwargs.get("input")` no `kwargs.get("messages")`.
- [ ] Instantáneas / se actualizaron los archivos de referencia al formato de streaming de Responses (sin `choices[0]`, `function_call`, `logprobs`, etc.).
- [ ] `pytest` se ejecuta sin fallos después de actualizar todas las pruebas.

### Requisitos de comportamiento (verificar manualmente o mediante un entorno de pruebas)

- [ ] **Finalización básica**: sin streaming `responses.create` devuelve contenido no vacío `output_text`.
- [ ] **Paridad de streaming**: si el código original usaba streaming, el código migrado transmite y genera `response.output_text.delta` eventos con deltas no vacíos.
- [ ] **Salida estructurada**: si se usa `text.format` con `json_schema`, `json.loads(resp.output_text)` se completa correctamente y coincide con el esquema.
- [ ] **Bucle de llamadas a herramientas**: si se usan herramientas, el modelo realiza llamadas a herramientas, la aplicación las ejecuta y la solicitud de seguimiento devuelve una respuesta final `output_text` (sin bucle infinito).
- [ ] **Paridad asíncrona**: si se usaba `AsyncAzureOpenAI` , el equivalente funciona con `AsyncOpenAI` . `await`.
- [ ] **Tasa de errores**: ningún error 400 nuevo/401/ni errores 404 en comparación con la línea base previa a la migración.

### Entregables

- El resumen incluye los archivos editados, los recuentos antes/y después de los puntos de llamada heredados y los siguientes pasos.
- Los cambios son solo modificaciones del árbol de trabajo (sin commits).

---

## Requisitos de versión del SDK

| Paquete | Versión mínima |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Más reciente (para la autenticación EntraID) |

---

## Referencias

- [Hoja de referencia: todos los fragmentos de código](./references/cheat-sheet.md)
- [Migración de pruebas: mocks, instantáneas y aserciones](./references/test-migration.md)
- [Solución de problemas: errores, tabla de riesgos y problemas conocidos](./references/troubleshooting.md)
- [detect_legacy.py: analizador automatizado](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Documentación de la API Responses de Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Ciclo de vida de las versiones de la API de Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referencia de la API Responses de OpenAI](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->