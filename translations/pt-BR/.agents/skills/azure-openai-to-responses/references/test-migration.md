# Migração da infraestrutura de testes

Ao migrar uma base de código de Chat Completions para a Responses API, **os testes falham de maneiras previsíveis**. Esta referência aborda o que corrigir.

---

## Simulação de respostas em streaming (pytest para Python)

### Classes principais de simulação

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

### Roteamento de respostas simuladas pelo conteúdo da mensagem

Aplicações reais fornecem respostas diferentes dependendo do prompt. Faça o roteamento por `input` (não `messages`):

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

### Caminhos para monkeypatch

| Tipo de cliente | Caminho para monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (síncrono) | `openai.resources.responses.Responses.create` |

> **Antes** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Depois** (Responses): `openai.resources.responses.AsyncResponses.create`

### Exemplo completo de fixture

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

## 1. Atualize as fixtures de simulação

Substitua `ChatCompletionChunk`baseadas em por `MockResponseEvent` / `AsyncResponseIterator` padrão acima. Principais mudanças:

| Antes (Simulação de Chat Completions) | Depois (Simulação de Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` no bloco | `event.type == "response.completed"` |
| Específico do Azure `prompt_filter_results` bloco | Remova por completo |
| Específico do Azure `content_filter_results` por escolha | Remova por completo |
| `kwargs.get("messages")` na simulação | `kwargs.get("input")` na simulação |

---

## 2. Atualize os arquivos / de referência

Se o conjunto de testes usar testes com snapshots (por exemplo, `pytest-snapshot`, syrupy ou snapshots JSONL criados manualmente), o formato da saída esperada muda:

**Antes** (JSONL de streaming de Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Depois** (JSONL de streaming da Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

O novo formato é muito mais simples — sem `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, nem `content_filter_results` campos. Atualize ou gere novamente todos os arquivos de snapshot.

> **Dica**: Execute os testes com `--snapshot-update` (pytest-snapshot) ou `--update-snapshots` (syrupy) após a migração para regenerá-los automaticamente.

---

## 3. Atualize as verificações dos testes

Falhas comuns nas verificações:

| Verificação antiga | Problema | Nova verificação |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` não tem `_azure_ad_token_provider` atributo | `isinstance(client, AsyncOpenAI)` e `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Nenhum `api_version` em `OpenAI`/`AsyncOpenAI` | Remova por completo |
| `isinstance(client, AsyncAzureOpenAI)` | O tipo de cliente mudou | `isinstance(client, AsyncOpenAI)` |

---

## 4. Atualize as variáveis de ambiente nas fixtures de teste

Os testes geralmente definem variáveis de ambiente usando `monkeypatch.setenv`. Atualize estas variáveis:

| Variável de ambiente antiga | Nova variável de ambiente | Observações |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Convenção padrão do SDK do Azure Identity |
| `AZURE_OPENAI_VERSION` | Remova | Nenhum `api_version` necessário |
| `AZURE_OPENAI_API_VERSION` | Remova | Nenhum `api_version` necessário |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Mantenha (ainda é necessário para `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Mantenha (nome da implantação para `model` parâmetro) |

---

## 5. Procure código de teste que precise de migração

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
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->