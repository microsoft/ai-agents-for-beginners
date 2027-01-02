# Folha de consulta da API Responses (Python + Azure OpenAI)

> Todos os trechos abaixo pressupõem `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` e `client` já estejam inicializados (consulte a configuração do cliente).

## Solicitação básica
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Configuração do cliente — EntraID (recomendado)
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## Configuração do cliente — chave de API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Configuração do cliente assíncrono — EntraID
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AsyncOpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## Configuração do cliente assíncrono — EntraID com tenant explícito (multitenant)

Quando o recurso do Azure OpenAI estiver em um **tenant diferente** do padrão, passe `tenant_id` explicitamente para a credencial. Isso é comum em cenários de desenvolvimento e/teste, nos quais o tenant principal do desenvolvedor é diferente do tenant do recurso.

```python
import os
from azure.identity.aio import (
    AzureDeveloperCliCredential,
    ChainedTokenCredential,
    ManagedIdentityCredential,
    get_bearer_token_provider,
)
from openai import AsyncOpenAI

# ManagedIdentityCredential for production (Azure Container Apps, App Service, etc.)
managed_identity_cred = ManagedIdentityCredential(
    client_id=os.getenv("AZURE_CLIENT_ID")  # user-assigned managed identity
)
# AzureDeveloperCliCredential for local dev — explicit tenant_id is critical
azd_cred = AzureDeveloperCliCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    process_timeout=60,
)
# Chain: try managed identity first, fall back to azd CLI
azure_credential = ChainedTokenCredential(managed_identity_cred, azd_cred)

token_provider = get_bearer_token_provider(
    azure_credential, "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## Migração do cliente assíncrono — antes/depois

Antes (obsoleto):
```python
from openai import AsyncAzureOpenAI

client = AsyncAzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_ad_token_provider=token_provider,
)

resp = await client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

Depois:
```python
from openai import AsyncOpenAI

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)

resp = await client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Migração completa síncrona — antes/depois

Antes (legado — Chat Completions do Azure OpenAI):
```python
from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

Depois (API Responses — endpoint v1 do Azure OpenAI):
```python
from openai import OpenAI
import os

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Streaming (síncrono)
```python
stream = client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()  # newline at end
```

## Streaming (assíncrono)
```python
stream = await client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
async for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## Streaming em aplicativos Web — formato do backend para o frontend

Ao migrar um aplicativo Web que transmite SSE/JSONL para um frontend, o **formato de serialização do backend** muda. Projete a nova saída do backend para preservar os padrões de acesso existentes do frontend, para que ele não precise de alterações.

**Antes** — o backend de Chat Completions geralmente serializava o `choices[0]` dict de cada bloco:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Leitura do frontend: `response.delta.content` (caminho profundo até o objeto choice).

**Depois** — o backend da API Responses emite um formato mínimo que preserva o mesmo caminho de acesso do frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
O frontend ainda lê `response.delta.content` — **não são necessárias alterações no frontend**.

> **Principal conclusão**: O formato de streaming da API Responses (`event.type` + `event.delta`) é fundamentalmente diferente do Chat Completions (`chunk.choices[0].delta.content`). Mas o contrato entre o backend e o frontend é definido por você. Formate a saída do backend para corresponder ao que o frontend já espera.

## Sequência de eventos do streaming

Quando `stream: true`, a API emite eventos nesta ordem:
1. `response.created` – objeto de resposta inicializado
2. `response.in_progress` – geração iniciada
3. `response.output_item.added` – item de saída criado
4. `response.content_part.added` – parte do conteúdo iniciada
5. `response.output_text.delta` – blocos de texto (vários, cada um tem `delta: string`)
6. `response.output_text.done` – geração de texto concluída
7. `response.content_part.done` – parte do conteúdo concluída
8. `response.output_item.done` – item de saída concluído
9. `response.completed` – resposta completa

Para streaming básico de texto, trate apenas `response.output_text.delta` (para blocos de texto) e `response.completed` (para conclusão).

## Tratamento de erros de streaming em aplicativos Web

Ao fazer streaming em um aplicativo Web, envolva a iteração assíncrona em `try/except` e envie os erros como JSON para que o frontend possa exibi-los de forma adequada (por exemplo, limites de taxa e falhas transitórias):

```python
@stream_with_context
async def response_stream():
    chat_coroutine = client.responses.create(
        model=deployment,
        input=all_messages,
        max_output_tokens=1000,
        stream=True,
        store=False,
    )
    try:
        async for event in await chat_coroutine:
            if event.type == "response.output_text.delta":
                yield json.dumps({"delta": {"content": event.delta}}) + "\n"
            elif event.type == "response.completed":
                yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
    except Exception as e:
        current_app.logger.error(e)
        yield json.dumps({"error": str(e)}) + "\n"
```

> **Por que isso é importante**: O Azure OpenAI retorna `429 Too Many Requests` ao limitar a taxa. Sem o `try/except`, a resposta de streaming simplesmente termina sem aviso. Com ele, o frontend recebe `{"error": "Too Many Requests"}` e pode exibir uma solicitação para tentar novamente.

## Tipos de eventos de streaming (SDK do Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Formato da conversa
```python
# The Responses API supports conversation format via input array
response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are an Azure cloud architect."},
        {"role": "user", "content": "Design a scalable web application architecture."},
    ],
    max_output_tokens=1000,
)
print(response.output_text)
```

## Tratamento de erros do filtro de conteúdo

A estrutura do corpo do erro mudou do Chat Completions para a API Responses.

Antes (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Depois (API Responses):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Principais diferenças:
- `innererror` o wrapper **foi removido** — os detalhes do filtro de conteúdo agora estão no nível superior de `error.body`.
- `content_filter_result` (singular) → `content_filters` (array no plural) contendo `content_filter_results` (plural) dentro de cada entrada.
- Cada entrada em `content_filters` inclui `blocked`, `source_type`e `content_filter_results` com detalhes por categoria (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Formato completo do corpo de erro do filtro de conteúdo da API Responses:
```json
{
  "message": "The response was filtered...",
  "type": "invalid_request_error",
  "param": "prompt",
  "code": "content_filter",
  "content_filters": [
    {
      "blocked": true,
      "source_type": "prompt",
      "content_filter_results": {
        "jailbreak": { "detected": true, "filtered": true },
        "hate": { "filtered": false, "severity": "safe" },
        "sexual": { "filtered": false, "severity": "safe" },
        "violence": { "filtered": false, "severity": "safe" },
        "self_harm": { "filtered": false, "severity": "safe" }
      }
    }
  ]
}
```

## Migração de HTTP bruto (requests/httpx)

Se o aplicativo chamar a API REST do Azure OpenAI diretamente, em vez de usar o SDK:

Antes (Chat Completions):
```python
endpoint = f"{azure_endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-03-01-preview"
data = {
    "messages": [{"role": "user", "content": query}],
    "model": model_name,
    "temperature": 0,
}
response = requests.post(endpoint, headers=headers, json=data)
message = response.json()["choices"][0]["message"]["content"]
```

Depois (API Responses):
```python
endpoint = f"{azure_endpoint}/openai/v1/responses"
data = {
    "model": deployment,
    "input": [{"role": "user", "content": query}],
    "temperature": 0,
    "max_output_tokens": 1000,
    "store": False,
}
response = requests.post(endpoint, headers=headers, json=data)
output_text = response.json()["output"][0]["content"][0]["text"]
```

> **Observação**: `output_text` é uma propriedade de conveniência do objeto `Response` do SDK do Python. A resposta JSON REST bruta não tem um campo `output_text` de nível superior — o texto está em `output[0].content[0].text`.

## Conversa com vários turnos
```python
# Build a conversation with Responses API
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Write a Python function to calculate factorial"},
]

response = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)

# Add assistant's response to conversation
messages.append({"role": "assistant", "content": response.output_text})

# Continue the conversation
messages.append({"role": "user", "content": "Now optimize it with memoization"})

response2 = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)
print(response2.output_text)
```

Conversa com vários turnos tipada por conteúdo (explícito `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Vários turnos via `previous_response_id` (alternativa)

Em vez de gerenciar o array da conversa por conta própria, você pode encadear respostas
no servidor usando `previous_response_id`. A API armazena cada resposta e
acrescenta automaticamente os turnos anteriores.

```python
# First turn
response = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Write a Python function to calculate factorial"}],
)
print(response.output_text)

# Subsequent turns — just pass the new user message + previous response ID
response2 = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Now optimize it with memoization"}],
    previous_response_id=response.id,
)
print(response2.output_text)
```

**Quando usar cada opção:**

| Abordagem | Vantagens | Desvantagens |
|---|---|---|
| `input` array (manual) | Controle total sobre o histórico; é possível reduzi-lo ou/resumi-lo; não é necessário armazenamento no servidor (`store=False`) | Mais código; você gerencia o array |
| `previous_response_id` | Código mais simples; encadeamento automático | Requer `store=True` (padrão); conversa armazenada no servidor; não é possível modificar o histórico entre turnos |

> **Nota sobre a migração:** A maioria dos aplicativos de Chat Completions já gerencia seu próprio array de mensagens, então converter para um `input` array é uma migração mais direta, na proporção de 1:1. Use `previous_response_id` para código novo ou quando não precisar manipular o histórico da conversa.

## Modelos de raciocínio da série O (o1, o3-mini, o3, o4-mini)

Os modelos da série O têm restrições exclusivas de parâmetros ao migrar para a API Responses.

### Mapeamento de parâmetros para a série O

| Chat Completions (série O) | API Responses | Observações |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Defina um valor alto para (4096+) — os tokens de raciocínio contam para o limite |
| `reasoning_effort` | `reasoning.effort` | Mantenha como está, se presente (baixo/médio/alto) |
| `temperature` | Remova ou defina como `1` | A série O aceita apenas `1` |
| `top_p` | Remova | Não compatível com a série O |
| `seed` | Remova | Não compatível com a API Responses |

### Série O — antes/depois

Antes (Chat Completions com modelos da série O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Depois (API Responses):
```python
resp = client.responses.create(
    model=deployment,
    input="Solve this step by step: 2x + 5 = 13",
    max_output_tokens=4096,
    reasoning={"effort": "medium"},
    store=False,
)
print(resp.output_text)
```

> **Observação**: Os modelos da série O podem armazenar a saída em buffer durante o raciocínio antes de emitir deltas de texto. O streaming continua funcionando, mas o primeiro `response.output_text.delta` evento pode chegar com um atraso maior do que nos modelos GPT.

## Acesso aos tokens de raciocínio
```python
# Reasoning models use internal reasoning — you can see how many reasoning tokens were used
response = client.responses.create(
    model=deployment,
    input="Explain quantum computing in simple terms",
    max_output_tokens=1000,
)
print(response.output_text)
print(f"Status: {response.status}")
print(f"Reasoning tokens: {response.usage.output_tokens_details.reasoning_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
```

> **Importante**: Use `max_output_tokens=1000` (não 50–200) para levar em conta o processo interno de raciocínio dos modelos de raciocínio. O modelo usa tokens de raciocínio internamente antes de gerar a saída final.

## Saída estruturada — JSON Schema
```python
resp = client.responses.create(
    model=deployment,
    input="What is the capital of France?",
    max_output_tokens=500,
    text={
        "format": {
            "type": "json_schema",
            "name": "Output",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
                "additionalProperties": False,
            },
        }
    },
    store=False,
)
import json
data = json.loads(resp.output_text)
print(data["answer"])
```

## Uso de ferramentas

- Defina funções em `tools` com o formato **plano da API Responses** — `name`, `description`, e `parameters` no nível superior (em vez de aninhado em `function`).
- Quando o modelo solicitar uma chamada de ferramenta, execute-a no aplicativo e inclua o resultado da ferramenta na próxima solicitação como um `function_call_output` item dentro de `input`.
- Mantenha os esquemas simples; valide as entradas antes da execução.
- Ao usar `strict: true`, todas as propriedades devem ser listadas em `required` e `additionalProperties: false` é obrigatório.

> **⚠️ `pydantic_function_tool()` é incompatível**: O auxiliar `openai.pydantic_function_tool()` ainda gera o formato aninhado antigo do Chat Completions (`{"type": "function", "function": {"name": ...}}`). Não o use com `responses.create()`. Defina os esquemas de ferramentas manualmente ou escreva um wrapper para achatar a saída.

### Formato de definição de ferramentas

A API Responses usa um formato de ferramenta **plano** — `name`, `description`, `parameters` são chaves de nível superior (em vez de aninhadas em `function`).

**Antes (Chat Completions — aninhado):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Depois (API Responses — plano):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Exemplo completo:
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],
            "additionalProperties": False,
        },
    }
]

response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are a weather chatbot."},
        {"role": "user", "content": "What's the weather in Berkeley?"},
    ],
    tools=tools,
    tool_choice="auto",
    store=False,
)
```

Com `strict: true` (imposição de esquema):
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],       # All properties MUST be listed
            "additionalProperties": False,   # Required for strict mode
        },
    }
]
```

### Ciclo completo de chamada de ferramenta (executar e retornar resultados)

Quando o modelo solicitar uma chamada de ferramenta, use `response.output` itens + `function_call_output` — **não** o padrão de Chat Completions `role: assistant` + `role: tool` .

```python
import json

messages = [
    {"role": "system", "content": "You are a weather chatbot."},
    {"role": "user", "content": "Is it sunny in Berkeley?"},
]

response = client.responses.create(
    model=deployment, input=messages, tools=tools, store=False,
)

tool_calls = [item for item in response.output if item.type == "function_call"]
if tool_calls:
    # Add the model's function_call items to conversation
    messages.extend(response.output)

    # Execute each tool and add results
    for tc in tool_calls:
        result = execute_tool(tc.name, json.loads(tc.arguments))
        messages.append({
            "type": "function_call_output",
            "call_id": tc.call_id,
            "output": json.dumps(result),
        })

    # Get final response with tool results
    response = client.responses.create(
        model=deployment, input=messages, tools=tools, store=False,
    )
    print(response.output_text)
```

### Exemplos de chamadas de ferramenta few-shot

Ao fornecer exemplos few-shot de chamadas de ferramentas em `input`, use `function_call` e `function_call_output` itens. Os IDs devem começar com `fc_`.

```python
messages = [
    {"role": "system", "content": "You are a product search assistant."},
    {"role": "user", "content": "Find climbing gear for outdoors"},
    {
        "type": "function_call",
        "id": "fc_example1",
        "call_id": "call_example1",
        "name": "search_database",
        "arguments": '{"search_query": "climbing gear outdoor"}',
    },
    {
        "type": "function_call_output",
        "call_id": "call_example1",
        "output": "Results: ...",
    },
    {"role": "user", "content": "Now find shoes under $50"},
]
```

```python
# Built-in web search example
resp = client.responses.create(
    model=deployment,
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?",
    store=False,
)
print(resp.output_text)
```

## Entrada de imagem

Os itens de conteúdo de imagem mudam o tipo de `image_url` para `input_image`, e a URL muda de um objeto aninhado para uma string simples.

### Entrada de imagem — antes (Chat Completions)
```python
resp = client.chat.completions.create(
    model=deployment,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/image.jpg"},
                },
            ],
        }
    ],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

### Entrada de imagem — depois (API Responses, URL)
```python
resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": "https://example.com/image.jpg",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

### Entrada de imagem — depois (API Responses, base64)
```python
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image("path_to_your_image.jpg")

resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

> **Principais mudanças**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (objeto aninhado) → `"image_url": "..."` (string simples — URL HTTPS ou `data:image/...;base64,...` URI de dados), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migração

**Verifique primeiro a versão do MAF** — a migração depende de você estar usando o MAF 1.0.0+ ou uma versão beta anterior à 1.0.0/rc.

Para verificar: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

No MAF 1.0.0+, `OpenAIChatClient` **já usa a API Responses** — não é necessária nenhuma migração.

Se a base de código usar o legado `OpenAIChatCompletionClient` (que usa `chat.completions.create`), substitua-o por `OpenAIChatClient`:

Antes:
```python
from agent_framework.openai import OpenAIChatCompletionClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatCompletionClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

Depois:
```python
from agent_framework.openai import OpenAIChatClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

### MAF anterior à 1.0.0 (versões beta/versões rc)

Nas versões do MAF anteriores à 1.0.0, `OpenAIChatClient` usava Chat Completions. Atualize para `agent-framework-openai>=1.0.0` em que `OpenAIChatClient` usa a API Responses por padrão.

> **Observação**: O `Agent`, `MCPStreamableHTTPTool`, assim como as outras APIs do MAF, permanece inalterado — somente a importação e a instanciação da classe do cliente mudam.

## LangChain (`langchain-openai`) migração

Adicione `use_responses_api=True` a `ChatOpenAI()`. Atualize também o acesso ao conteúdo das mensagens de `.content` para `.text`.

Antes:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].content)
```

Depois:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
    use_responses_api=True,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].text)
```

> **Principais mudanças**: (1) `use_responses_api=True` no construtor, (2) `.content` → `.text` nas mensagens de resposta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->