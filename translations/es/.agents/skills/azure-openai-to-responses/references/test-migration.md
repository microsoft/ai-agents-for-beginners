# Migración de la infraestructura de pruebas

Al migrar una base de código de Chat Completions a Responses API, **las pruebas fallan de formas predecibles**. Esta referencia explica qué debes corregir.

---

## Simulación de respuestas en streaming (pytest de Python)

### Clases de simulación principales

```python
class MockResponseEvent:
    """Simulates a Responses API streaming event."""
    def __init__(self, event_type: str, delta: str | None = None):
        self.type = event_type
        self.delta = delta

class AsyncResponseIterator:
    """Async iterator that yields Responses API streaming events from a string answer."""
    def __init__(self, answer: str):
        self.event_index = 0
        self.events = []
        for i, word in enumerate(answer.split(" ")):
            # Preserve whitespace: prepend space to all words except the first
            if i > 0:
                word = " " + word
            self.events.append(MockResponseEvent("response.output_text.delta", delta=word))
        self.events.append(MockResponseEvent("response.completed"))

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.event_index < len(self.events):
            event = self.events[self.event_index]
            self.event_index += 1
            return event
        raise StopAsyncIteration
```

### Enrutamiento de respuestas simuladas según el contenido del mensaje

Las aplicaciones reales ofrecen respuestas distintas según el prompt. Enruta según `input` (no `messages`):

```python
async def mock_acreate(*args, **kwargs):
    # Responses API uses 'input' not 'messages'
    last_message = kwargs.get("input", [])[-1]["content"]
    if last_message == "What is the capital of France?":
        return AsyncResponseIterator("The capital of France is Paris.")
    elif last_message == "What is the capital of Germany?":
        return AsyncResponseIterator("The capital of Germany is Berlin.")
    else:
        raise ValueError(f"Unexpected message: {last_message}")
```

### Rutas de monkeypatch

| Tipo de cliente | Ruta de monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (síncrono) | `openai.resources.responses.Responses.create` |

> **Antes** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Después** (Responses): `openai.resources.responses.AsyncResponses.create`

### Ejemplo completo de fixture

```python
@pytest.fixture
def mock_openai_responses(monkeypatch):
    # ... MockResponseEvent and AsyncResponseIterator classes here ...

    async def mock_acreate(*args, **kwargs):
        last_message = kwargs.get("input", [])[-1]["content"]
        if last_message == "What is the capital of France?":
            return AsyncResponseIterator("The capital of France is Paris.")
        else:
            raise ValueError(f"Unexpected message: {last_message}")

    monkeypatch.setattr("openai.resources.responses.AsyncResponses.create", mock_acreate)
```

---

## 1. Actualizar los fixtures de simulación

Reemplaza `ChatCompletionChunk`como base para las simulaciones por el `MockResponseEvent` / `AsyncResponseIterator` patrón anterior. Cambios clave:

| Antes (Simulación de Chat Completions) | Después (Simulación de Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` en el fragmento | `event.type == "response.completed"` |
| Específico de Azure `prompt_filter_results` fragmento | Eliminar por completo |
| Específico de Azure `content_filter_results` por elección | Eliminar por completo |
| `kwargs.get("messages")` en la simulación | `kwargs.get("input")` en la simulación |

---

## 2. Actualizar las instantáneas / y los archivos de referencia

Si el conjunto de pruebas usa pruebas con instantáneas (p. ej., `pytest-snapshot`, syrupy o instantáneas JSONL creadas manualmente), cambia la estructura de la salida esperada:

**Antes** (JSONL de streaming de Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Después** (JSONL de streaming de Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

El nuevo formato es mucho más sencillo: no hay `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ni `content_filter_results` campos. Actualiza o vuelve a generar todos los archivos de instantáneas.

> **Consejo**: Ejecuta las pruebas con `--snapshot-update` (pytest-snapshot) o `--update-snapshots` (syrupy) después de la migración para regenerarlas automáticamente.

---

## 3. Actualizar las aserciones de prueba

Problemas habituales con las aserciones:

| Aserción anterior | Problema | Aserción nueva |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` no tiene `_azure_ad_token_provider` atributo | `isinstance(client, AsyncOpenAI)` y `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | No hay `api_version` en `OpenAI`/`AsyncOpenAI` | Eliminar por completo |
| `isinstance(client, AsyncAzureOpenAI)` | El tipo de cliente cambió | `isinstance(client, AsyncOpenAI)` |

---

## 4. Actualizar las variables de entorno en los fixtures de prueba

Las pruebas suelen establecer variables de entorno mediante `monkeypatch.setenv`. Actualiza estas:

| Variable de entorno anterior | Variable de entorno nueva | Notas |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Convención estándar del SDK de Azure Identity |
| `AZURE_OPENAI_VERSION` | Eliminar | No `api_version` necesario |
| `AZURE_OPENAI_API_VERSION` | Eliminar | No `api_version` necesario |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Conservar (sigue siendo necesario para `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Conservar (nombre de implementación para `model` parámetro) |

---

## 5. Buscar código de prueba que deba migrarse

```bash
# Test-specific legacy patterns
rg "ChatCompletionChunk" tests/
rg "AsyncCompletions\.create" tests/
rg "chat\.completions" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results" tests/
rg "content_filter_results" tests/
rg "AZURE_OPENAI_VERSION|AZURE_OPENAI_API_VERSION" tests/
rg "AZURE_OPENAI_CLIENT_ID" tests/
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->