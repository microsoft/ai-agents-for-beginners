# Folha de consulta da API Responses (Python + Azure OpenAI)

> Todos os fragmentos de código abaixo pressupõem que `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` e `client` já está inicializado (consulte a configuração do cliente).

## Pedido básico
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

## Configuração do cliente assíncrono — EntraID com inquilino explícito (multi-inquilino)

Quando o recurso do Azure OpenAI está num **inquilino diferente** do predefinido, passe `tenant_id` explicitamente à credencial. Isto é comum em cenários de desenvolvimento/e teste em que o inquilino inicial do programador é diferente do inquilino do recurso.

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

## Migração completa do cliente síncrono — antes/depois

Antes (legado — Azure OpenAI Chat Completions):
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

Depois (API Responses — ponto final v1 do Azure OpenAI):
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

## Transmissão em fluxo (síncrona)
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

## Transmissão em fluxo (assíncrona)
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

## Transmissão em fluxo na aplicação Web — estrutura do backend para o frontend

Ao migrar uma aplicação Web que transmite SSE/JSONL para um frontend, o **formato de serialização do backend** muda. Conceba a nova saída do backend de modo a preservar os padrões de acesso existentes do frontend, para que este não necessite de alterações.

**Antes** — o backend de Chat Completions serializava normalmente o `choices[0]` dicionário de cada fragmento:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Leitura pelo frontend: `response.delta.content` (caminho profundo no objeto choice).

**Depois** — o backend da API Responses emite uma estrutura mínima que preserva o mesmo caminho de acesso do frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
O frontend continua a ler `response.delta.content` — **não são necessárias alterações no frontend**.

> **Ideia principal**: A estrutura de transmissão em fluxo da API Responses (`event.type` + `event.delta`) é fundamentalmente diferente da de Chat Completions (`chunk.choices[0].delta.content`). Mas o contrato entre o backend e o frontend é definido por si. Estruture a saída do backend de modo a corresponder ao que o frontend já espera.

## Sequência de eventos da transmissão em fluxo

Quando `stream: true`, a API emite eventos por esta ordem:
1. `response.created` – objeto de resposta inicializado
2. `response.in_progress` – geração iniciada
3. `response.output_item.added` – item de saída criado
4. `response.content_part.added` – parte do conteúdo iniciada
5. `response.output_text.delta` – fragmentos de texto (vários, cada um com `delta: string`)
6. `response.output_text.done` – geração de texto concluída
7. `response.content_part.done` – parte do conteúdo concluída
8. `response.output_item.done` – item de saída concluído
9. `response.completed` – resposta completa

Para a transmissão básica de texto em fluxo, trate apenas `response.output_text.delta` (para os fragmentos de texto) e `response.completed` (para a conclusão).

## Tratamento de erros na transmissão em fluxo em aplicações Web

Ao transmitir em fluxo numa aplicação Web, envolva a iteração assíncrona em `try/except` e devolva os erros como JSON, para que o frontend os possa apresentar de forma adequada (por exemplo, limites de taxa, falhas transitórias):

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

> **Porque é que isto é importante**: O Azure OpenAI devolve `429 Too Many Requests` quando o limite de taxa é atingido. Sem o `try/except`, a resposta transmitida em fluxo termina silenciosamente. Com ele, o frontend recebe `{"error": "Too Many Requests"}` e pode apresentar uma sugestão para tentar novamente.

## Tipos de eventos de transmissão em fluxo (SDK do Python)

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

A estrutura do corpo do erro mudou de Chat Completions para a API Responses.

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
- `innererror` o invólucro **desapareceu** — os detalhes do filtro de conteúdo estão agora no nível superior de `error.body`.
- `content_filter_result` (singular) → `content_filters` (uma matriz plural) que contém `content_filter_results` (plural) dentro de cada entrada.
- Cada entrada em `content_filters` inclui `blocked`, `source_type`, e `content_filter_results` com detalhes por categoria (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Estrutura completa do corpo do erro do filtro de conteúdo da API Responses:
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

## Migração de HTTP em bruto (pedidos/httpx)

Se a aplicação chamar diretamente a API REST do Azure OpenAI, em vez de utilizar o SDK:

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

> **Nota**: `output_text` é uma propriedade de conveniência no objeto `Response` do SDK do Python. A resposta JSON REST em bruto não tem um campo `output_text` de nível superior — o texto está em `output[0].content[0].text`.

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

Conversa com vários turnos tipada por conteúdo (explícita `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Conversa com vários turnos através de `previous_response_id` (alternativa)

Em vez de gerir a matriz da conversa por conta própria, pode encadear respostas
no servidor através de `previous_response_id`. A API armazena cada resposta e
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

**Quando utilizar cada opção:**

| Abordagem | Vantagens | Desvantagens |
|---|---|---|
| `input` matriz (manual) | Controlo total sobre o histórico; pode reduzi-lo/ou resumi-lo; não é necessário armazenamento no servidor (`store=False`) | Mais código; a gestão da matriz fica a seu cargo |
| `previous_response_id` | Código mais simples; encadeamento automático | Requer `store=True` (predefinido); conversa armazenada no servidor; não é possível modificar o histórico entre turnos |

> **Nota sobre a migração:** A maioria das aplicações Chat Completions já gere a sua própria matriz de mensagens, pelo que converter para uma matriz `input` é uma migração 1:1 mais direta. Utilize `previous_response_id` para código novo ou quando não precisar de manipular o histórico da conversa.

## Modelos de raciocínio da série O (o1, o3-mini, o3, o4-mini)

Os modelos da série O têm restrições de parâmetros próprias ao migrar para a API Responses.

### Correspondência de parâmetros para a série O

| Chat Completions (série O) | API Responses | Notas |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Defina um valor elevado para (4096+) — os tokens de raciocínio contam para o limite |
| `reasoning_effort` | `reasoning.effort` | Mantenha o valor atual, se estiver definido (baixo/médio/alto) |
| `temperature` | Remova ou defina como `1` | A série O só aceita `1` |
| `top_p` | Remova | Não suportado na série O |
| `seed` | Remova | Não suportado na API Responses |

### Série O — antes/depois

Antes (Chat Completions com a série O):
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

> **Nota**: Os modelos da série O podem armazenar em buffer a saída durante o raciocínio antes de emitirem deltas de texto. A transmissão em fluxo continua a funcionar, mas o primeiro `response.output_text.delta` evento pode chegar com um atraso superior ao dos modelos GPT.

## Aceder aos tokens de raciocínio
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

> **Importante**: Utilize `max_output_tokens=1000` (e não 50–200) para ter em conta o processo de raciocínio interno dos modelos de raciocínio. O modelo utiliza tokens de raciocínio internamente antes de gerar a saída final.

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

## Utilização de ferramentas

- Defina funções em `tools` com o formato **simples da API Responses** — `name`, `description`, e `parameters` no nível superior (em vez de aninhado em `function`).
- Quando o modelo pedir para chamar uma ferramenta, execute-a na sua aplicação e inclua o resultado da ferramenta no pedido seguinte como um item `function_call_output` dentro de `input`.
- Mantenha os esquemas simples; valide as entradas antes da execução.
- Ao utilizar `strict: true`, todas as propriedades têm de estar listadas em `required` e `additionalProperties: false` é obrigatório.

> **⚠️ `pydantic_function_tool()` é incompatível**: O auxiliar `openai.pydantic_function_tool()` continua a gerar o formato aninhado antigo de Chat Completions (`{"type": "function", "function": {"name": ...}}`). Não o utilize com `responses.create()`. Defina manualmente os esquemas das ferramentas ou escreva um invólucro para nivelar a saída.

### Formato da definição da ferramenta

A API Responses utiliza um formato de ferramenta **simples** — `name`, `description`, `parameters` são chaves de nível superior (e não estão aninhadas em `function`).

**Antes (Chat Completions — aninhado):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Depois (API Responses — simples):**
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

Com `strict: true` (imposição do esquema):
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

### Ciclo completo da chamada da ferramenta (executar e devolver resultados)

Quando o modelo solicitar uma chamada de ferramenta, utilize `response.output` itens + `function_call_output` — **e não** o padrão de Chat Completions `role: assistant` + `role: tool` .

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

### Exemplos de chamadas de ferramentas few-shot

Ao fornecer exemplos few-shot de chamadas de ferramentas em `input`, utilize `function_call` e `function_call_output` itens. Os IDs têm de começar com `fc_`.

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

Os itens de conteúdo de imagem mudam o tipo de `image_url` para `input_image`, e o URL muda de um objeto aninhado para uma cadeia simples.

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

> **Principais alterações**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (objeto aninhado) → `"image_url": "..."` (cadeia simples — URL HTTPS ou `data:image/...;base64,...` URI de dados), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migração

**Verifique primeiro a versão do MAF** — a migração depende de estar a utilizar o MAF 1.0.0+ ou uma versão beta anterior à 1.0.0/ou rc.

Para verificar: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

No MAF 1.0.0+, `OpenAIChatClient` **já utiliza a API Responses** — não é necessária qualquer migração.

Se a base de código utilizar o legado `OpenAIChatCompletionClient` (que utiliza `chat.completions.create`), substitua-o por `OpenAIChatClient`:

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

### MAF anterior à 1.0.0 (versões beta/e versões rc)

Nas versões do MAF anteriores à 1.0.0, `OpenAIChatClient` utilizava Chat Completions. Atualize para `agent-framework-openai>=1.0.0` em que `OpenAIChatClient` utiliza a API Responses por predefinição.

> **Nota**: O `Agent`, `MCPStreamableHTTPTool`, bem como as outras APIs do MAF, permanece inalterado — só muda a importação e instanciação da classe do cliente.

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

> **Principais alterações**: (1) `use_responses_api=True` no construtor, (2) `.content` → `.text` nas mensagens de resposta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->