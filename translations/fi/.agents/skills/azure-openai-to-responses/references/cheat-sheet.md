# Responses API -pikaopas (Python + Azure OpenAI)

> Kaikissa alla olevissa koodiesimerkeissä oletetaan, että `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` ja `client` on jo alustettu (katso asiakkaan määritys).

## Peruspyyntö
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Asiakkaan määritys — EntraID (suositeltu)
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

## Asiakkaan määritys — API-avain
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Async-asiakkaan määritys — EntraID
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

## Async-asiakkaan määritys — EntraID eksplisiittisellä tenantilla (usean tenantin)

Kun Azure OpenAI -resurssi on **eri tenantissa** kuin oletusarvoinen, välitä `tenant_id` eksplisiittisesti tunnistetiedolle. Tämä on yleistä kehitys-/ja testitilanteissa, joissa kehittäjän kotitenantti eroaa resurssin tenantista.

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

## Async-asiakkaan siirtymä — ennen/jälkeen

Ennen (vanhentunut):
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

Jälkeen:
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

## Täysi synkroninen siirtymä — ennen/jälkeen

Ennen (vanha — Azure OpenAI Chat Completions):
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

Jälkeen (Responses API — Azure OpenAI v1 -päätepiste):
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

## Suoratoisto (synkroninen)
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

## Suoratoisto (asynkroninen)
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

## Verkkosovelluksen suoratoisto — taustapalvelusta käyttöliittymään kulkeva muoto

Kun siirrät SSE-virtaa suoratoistavan verkkosovelluksen/JSONL-muotoon käyttöliittymää varten, **taustapalvelun sarjallistusmuoto** muuttuu. Suunnittele taustapalvelun uusi tulostemuoto niin, että käyttöliittymän nykyiset käyttötavat säilyvät eikä käyttöliittymää tarvitse muuttaa.

**Ennen** — Chat Completions -taustapalvelu sarjallisti yleensä kunkin osan `choices[0]` dict-muotoon:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Käyttöliittymä luki: `response.delta.content` (syvä polku choice-olioon).

**Jälkeen** — Responses API -taustapalvelu tuottaa minimaalisen muodon, joka säilyttää saman käyttöliittymän käyttämän polun:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Käyttöliittymä lukee edelleen `response.delta.content` — **käyttöliittymää ei tarvitse muuttaa**.

> **Keskeinen huomio**: Responses API -suoratoiston muoto (`event.type` + `event.delta`) eroaa perustavanlaatuisesti Chat Completionsista (`chunk.choices[0].delta.content`). Taustapalvelun ja käyttöliittymän välinen sopimus on kuitenkin sinun määriteltävissäsi. Muotoile taustapalvelun tuloste vastaamaan käyttöliittymän nykyisiä odotuksia.

## Suoratoiston tapahtumajärjestys

Kun `stream: true`, API lähettää tapahtumat tässä järjestyksessä:
1. `response.created` – vastausolio alustetaan
2. `response.in_progress` – generointi alkaa
3. `response.output_item.added` – tulostekohde luodaan
4. `response.content_part.added` – sisältöosa alkaa
5. `response.output_text.delta` – tekstipalat (useita, kullakin on `delta: string`)
6. `response.output_text.done` – tekstin generointi päättyy
7. `response.content_part.done` – sisältöosa päättyy
8. `response.output_item.done` – tulostekohde päättyy
9. `response.completed` – koko vastaus valmistuu

Perustekstin suoratoistossa käsittele vain `response.output_text.delta` (tekstipaloille) ja `response.completed` (valmistumiselle).

## Suoratoistovirheiden käsittely verkkosovelluksissa

Kun suoratoistat verkkosovelluksessa, kääri asynkroninen iteraatio kohteeseen `try/except` ja palauta virheet JSON-muodossa, jotta käyttöliittymä voi näyttää ne hallitusti (esim. nopeusrajoitukset, tilapäiset virheet):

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

> **Miksi tämä on tärkeää**: Azure OpenAI palauttaa `429 Too Many Requests` nopeusrajoituksen aikana. Ilman `try/except`, suoratoistovastaus lakkaa äänettömästi. Sen kanssa käyttöliittymä saa `{"error": "Too Many Requests"}` ja voi näyttää uudelleenyrityskehotteen.

## Suoratoiston tapahtumatyypit (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Keskustelun muoto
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

## Sisältösuodattimen virheiden käsittely

Virheen rungon rakenne muuttui siirryttäessä Chat Completionsista Responses API:in.

Ennen (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Jälkeen (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Keskeiset erot:
- `innererror` kääre **on poistettu** — sisältösuodattimen tiedot ovat nyt kohteen `error.body`.
- `content_filter_result` (yksittäinen) → `content_filters` (monikkoarvoinen taulukko) joka sisältää `content_filter_results` (monikkomuotoisen) kunkin kohteen sisällä.
- Jokainen kohteen `content_filters` sisältää `blocked`, `source_type`, sekä `content_filter_results` luokkakohtaiset tiedot (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API -sisältösuodattimen virheen koko runkorakenne:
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

## Raaka-HTTP-siirtymä (requests/httpx)

Jos sovellus kutsuu Azure OpenAI REST -rajapintaa suoraan SDK:n sijaan:

Ennen (Chat Completions):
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

Jälkeen (Responses API):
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

> **Huomautus**: `output_text` on Python SDK:n `Response` olion apuominaisuus. Raaka REST JSON -vastaus ei sisällä ylimmän tason `output_text` kenttää — teksti löytyy kohdasta `output[0].content[0].text`.

## Monivuoroinen keskustelu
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

Sisältötyypitetty monivuoroinen keskustelu (eksplisiittinen `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Monivuoroinen keskustelu käyttäen `previous_response_id` (vaihtoehto)

Sen sijaan, että hallinnoisit keskustelutaulukkoa itse, voit ketjuttaa vastaukset
palvelinpuolella käyttäen `previous_response_id`. API tallentaa kunkin vastauksen ja
liittää aiemmat vuorot automaattisesti alkuun.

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

**Milloin mitäkin kannattaa käyttää:**

| Lähestymistapa | Edut | Haitat |
|---|---|---|
| `input` taulukko (manuaalinen) | Täysi hallinta historiasta; sitä voi lyhentää/tai tiivistää; palvelinpuolen tallennusta ei tarvita (`store=False`) | Enemmän koodia; hallinnoit taulukkoa itse |
| `previous_response_id` | Yksinkertaisempi koodi; automaattinen ketjutus | Edellyttää `store=True` (oletusarvoista); keskustelu tallennetaan palvelinpuolelle; historiaa ei voi muokata vuorojen välillä |

> **Siirtymää koskeva huomautus:** Useimmat Chat Completions -sovellukset hallinnoivat jo omaa viestitaulukkoaan, joten siirtyminen kohteen `input` taulukkoon on suoraviivaisempi 1:1-siirtymä. Käytä kohdetta `previous_response_id` uudessa koodissa tai kun keskusteluhistoriaa ei tarvitse käsitellä.

## O-sarjan päättelymallit (o1, o3-mini, o3, o4-mini)

O-sarjan malleilla on ainutlaatuisia parametrirajoituksia siirryttäessä Responses API:in.

### O-sarjan parametrien vastaavuudet

| Chat Completions (O-sarja) | Responses API | Huomautukset |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Aseta suureksi (4096+) — päättelytokenit lasketaan rajoitukseen |
| `reasoning_effort` | `reasoning.effort` | Säilytä ennallaan, jos määritetty (matala/keskitaso/korkea) |
| `temperature` | Poista tai aseta arvoon `1` | O-sarja hyväksyy vain arvon `1` |
| `top_p` | Poista | Ei tuettu O-sarjassa |
| `seed` | Poista | Ei tuettu Responses API:ssa |

### O-sarja ennen/jälkeen

Ennen (Chat Completions O-sarjan malleilla):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Jälkeen (Responses API):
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

> **Huomautus**: O-sarjan mallit saattavat puskuroida tulostetta päättelyn aikana ennen tekstidelta-arvojen lähettämistä. Suoratoisto toimii silti, mutta ensimmäinen `response.output_text.delta` tapahtuma voi saapua huomattavasti myöhemmin kuin GPT-malleilla.

## Päättelytokenien käyttäminen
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

> **Tärkeää**: Käytä arvoa `max_output_tokens=1000` (älä arvoa 50–200) jotta päättelymallien sisäinen päättelyprosessi tulee huomioiduksi. Malli käyttää päättelytokeneita sisäisesti ennen lopullisen tulosteen muodostamista.

## Rakenteinen tuloste — JSON Schema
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

## Työkalujen käyttö

- Määritä funktiot kohteessa `tools` käyttäen **Responses API:n litteää muotoa** — `name`, `description`, ja `parameters` ylimmällä tasolla (älä sisäkkäin kohteen alla `function`).
- Kun malli pyytää työkalun kutsumista, suorita se sovelluksessasi ja sisällytä työkalun tulos seuraavaan pyyntöön `function_call_output` kohteen sisällä `input`.
- Pidä skeemat suppeina; validoi syötteet ennen suorittamista.
- Kun käytät kohdetta `strict: true`, kaikki ominaisuudet on lueteltava kohteessa `required` ja `additionalProperties: false` on pakollinen.

> **⚠️ `pydantic_function_tool()` ei ole yhteensopiva**: Kohde `openai.pydantic_function_tool()` apuohjelma muodostaa edelleen vanhan Chat Completionsin sisäkkäisen muodon (`{"type": "function", "function": {"name": ...}}`). Älä käytä sitä kohteen `responses.create()`kanssa. Määritä työkalujen skeemat itse tai kirjoita kääre, joka muuntaa tulosteen litteäksi.

### Työkalun määritysmuoto

Responses API käyttää **litteää** työkalumuotoa — `name`, `description`, `parameters` ovat ylimmän tason avaimia (eivät sisäkkäin kohteen alla `function`).

**Ennen (Chat Completions — sisäkkäinen):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Jälkeen (Responses API — litteä):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Koko esimerkki:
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

Kohteen `strict: true` (skeeman pakotus):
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

### Työkalukutsun edestakainen käsittely (suorita ja palauta tulokset)

Kun malli pyytää työkalukutsua, käytä kohteita `response.output` + `function_call_output` — **älä** Chat Completionsin `role: assistant` + `role: tool` mallia.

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

### Muutaman esimerkin työkalukutsut

Kun annat muutaman esimerkin työkalukutsuista kohteessa `input`, käytä kohteita `function_call` ja `function_call_output` . Tunnisteiden on alettava merkkijonolla `fc_`.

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

## Kuvasyöte

Kuvan sisältökohteiden tyyppi muuttuu muodosta `image_url` muotoon `input_image`, ja URL muuttuu sisäkkäisestä oliosta litteäksi merkkijonoksi.

### Kuvasyöte — ennen (Chat Completions)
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

### Kuvasyöte — jälkeen (Responses API, URL)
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

### Kuvasyöte — jälkeen (Responses API, base64)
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

> **Keskeiset muutokset**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (sisäkkäinen olio) → `"image_url": "..."` (litteä merkkijono — joko HTTPS-URL tai `data:image/...;base64,...` data-URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) siirtymä

**Tarkista ensin MAF-versiosi** — siirtymä riippuu siitä, käytätkö MAF-versiota 1.0.0+ vai sitä edeltävää beetaversiota/rc.

Tarkista näin: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF-versiossa 1.0.0+, `OpenAIChatClient` **käyttää jo Responses API:a** — siirtymää ei tarvita.

Jos koodikannassa käytetään vanhaa `OpenAIChatCompletionClient` (joka käyttää kohdetta `chat.completions.create`), korvaa se kohteella `OpenAIChatClient`:

Ennen:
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

Jälkeen:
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

### MAF ennen versiota 1.0.0 (beeta-/rc-julkaisut)

MAF:n versioissa ennen 1.0.0:aa `OpenAIChatClient` käytti Chat Completionsia. Päivitä versioon `agent-framework-openai>=1.0.0` jossa `OpenAIChatClient` käytetään oletusarvoisesti Responses API:a.

> **Huomautus**: Kohde `Agent`, `MCPStreamableHTTPTool`, ja muut MAF-rajapinnat pysyvät ennallaan — vain asiakasluokan tuonti ja alustaminen muuttuvat.

## LangChain (`langchain-openai`) siirtymä

Lisää `use_responses_api=True` kohteeseen `ChatOpenAI()`. Päivitä myös viestin sisällön käyttö muodosta `.content` muotoon `.text`.

Ennen:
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

Jälkeen:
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

> **Keskeiset muutokset**: (1) `use_responses_api=True` konstruktorissa, (2) `.content` → `.text` vastausviesteissä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->