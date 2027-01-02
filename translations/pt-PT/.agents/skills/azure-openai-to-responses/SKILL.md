---
name: azure-openai-to-responses
license: MIT
description: 'Migre aplicações Python do Azure OpenAI Chat Completions para a Responses
  API. Abrange a migração dos clientes AzureOpenAI/AsyncAzureOpenAI para o endpoint
  v1, streaming, ferramentas, saída estruturada, múltiplas interações, autenticação
  EntraID e verificações de compatibilidade de modelos. Focado em Python e específico
  do Azure OpenAI. USE FOR: migrar para a Responses API, mudar de chat completions,
  openai responses, atualizar o SDK openai, migração para a Responses API, passar
  de completions para responses, migração para gpt-5, migração do Azure OpenAI para
  Python, passar de chat completions para responses, passar do cliente AzureOpenAI
  para o cliente OpenAI, atualização do Azure OpenAI para Python. DO NOT USE FOR:
  criar novas aplicações de raiz (comece diretamente com responses), migrações de
  Node/TypeScript/C#/Java/Go (esta competência é exclusiva para Python), configuração
  da infraestrutura do Azure (use azure-prepare), implementação de modelos (use microsoft-foundry).'
---
# Migrar aplicações Python do Azure OpenAI Chat Completions para a Responses API

> **ORIENTAÇÃO AUTORITATIVA — SIGA EXATAMENTE**
>
> Esta competência migra bases de código Python que utilizam Azure OpenAI Chat Completions
> para a Responses API unificada. Siga estas instruções rigorosamente.
> Não improvise mapeamentos de parâmetros nem invente formatos da API.

---

## Condições de ativação

Ative esta competência quando o utilizador pretender:
- Migrar uma aplicação Python de Azure OpenAI Chat Completions para a Responses API
- Atualizar a utilização do SDK OpenAI em Python para o formato mais recente da API com Azure OpenAI
- Preparar código Python para modelos GPT-5 ou posteriores que exigem Responses no Azure
- Mudar de `AzureOpenAI`/`AsyncAzureOpenAI` para o cliente padrão `OpenAI`/`AsyncOpenAI` com o ponto final v1
- Corrigir avisos de descontinuação relacionados com os construtores `AzureOpenAI` ou `api_version`

---

## ⚠️ Compatibilidade dos modelos — VERIFIQUE PRIMEIRO

> **Antes de migrar, verifique se a sua implementação do Azure OpenAI suporta a Responses API.**

### 1. Testar rapidamente a implementação (mais rápido)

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

> **Nota**: `max_output_tokens` tem um valor **mínimo de 16** no Azure OpenAI. Valores inferiores a 16 devolvem um erro 400. Utilize 50 ou mais nos testes rápidos.

Se isto devolver um erro 404, o modelo da implementação ainda não suporta Responses — consulte a referência abaixo ou volte a implementar com um modelo suportado.

### 2. Verificar os modelos disponíveis na sua região (recomendado)

Execute a ferramenta integrada de compatibilidade de modelos para ver o que está disponível com suporte para a Responses API na sua região específica:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Esta ferramenta consulta o Azure ARM em tempo real e apresenta uma matriz de compatibilidade — que modelos suportam Responses, saída estruturada, ferramentas, etc. Utilize `--filter gpt-5.1,gpt-5.2` para restringir os resultados ou `--json` para criar scripts.

### 3. Referência completa do suporte dos modelos

- **Consulta em tempo real**: `python migrate.py models` (consulte acima — específica da região e sempre atualizada)
- **Consultar disponibilidade**: [Tabela de resumo dos modelos e disponibilidade por região](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Guia de início rápido e orientações**: **https://aka.ms/openai/start**

### ⚠️ Limitações dos modelos mais antigos

> **AVISO**: Os modelos mais antigos (anteriores a `gpt-4.1`) podem não suportar totalmente todas as funcionalidades da Responses API.
>
> Limitações conhecidas dos modelos mais antigos:
> - **`reasoning` parâmetro**: Não é suportado em muitos modelos sem raciocínio. Migre apenas `reasoning` se já estivesse presente no código original.
> - **`seed` parâmetro**: Não é suportado de todo na Responses API — remova-o de todos os pedidos.
> - **Saída estruturada através de `text.format`**: Os modelos mais antigos poderão não impor `strict: true` os esquemas JSON de forma fiável.
> - **Orquestração de ferramentas**: O GPT-5+ orquestra chamadas a ferramentas como parte do raciocínio interno. Os modelos mais antigos com Responses também funcionam, mas não têm esta integração profunda.
> - **Restrições de temperatura**: Ao migrar para `gpt-5`, a temperatura tem de ser omitida ou definida como `1`. Os modelos mais antigos não têm esta restrição.

### Modelos de raciocínio da série O (o1, o3-mini, o3, o4-mini)

Os modelos da série O têm restrições de parâmetros próprias. Ao migrar aplicações que visam modelos da série O:

- **`temperature`**: Tem de ser `1` (ou omitido). Os modelos da série O não aceitam outros valores.
- **`max_completion_tokens` → `max_output_tokens`**: As aplicações que utilizam o parâmetro específico do Azure `max_completion_tokens` têm de mudar para `max_output_tokens`. Defina valores elevados (4096+) porque os tokens de raciocínio contam para o limite.
- **`reasoning_effort`**: Se a aplicação utilizar `reasoning_effort` (baixo/médio/alto), mantenha-o — a Responses API suporta este parâmetro nos modelos da série O.
- **Comportamento do streaming**: Os modelos da série O podem acumular a saída até o raciocínio estar concluído antes de emitir eventos delta de texto. O streaming continua a funcionar, mas o primeiro `response.output_text.delta` pode chegar com um atraso maior do que nos modelos GPT.
- **`top_p`**: Não é suportado nos modelos da série O — remova-o, se estiver presente.
- **Utilização de ferramentas**: Os modelos da série O suportam ferramentas através da Responses API, tal como os modelos GPT, mas a qualidade da orquestração de chamadas a ferramentas varia consoante o modelo.

**Ação — recomendação proativa sobre o modelo**: Durante a fase de análise, verifique que modelo a aplicação utiliza (nomes das implementações, variáveis de ambiente, configuração). Se o modelo for anterior a `gpt-4.1` (não for GPT-4.1 ou posterior), informe proativamente o utilizador:
- A migração funcionará para texto básico, chat, streaming e ferramentas no modelo atual.
- Os modelos mais recentes (`gpt-5.1`, `gpt-5.2`) oferecem melhor orquestração de ferramentas, imposição de saída estruturada, raciocínio e disponibilidade entre regiões.
- Devem considerar atualizar a implementação quando estiverem preparados — isso não impede a migração.

Não bloqueie nem recuse a migração com base na versão do modelo. A recomendação é meramente informativa.

### O GitHub Models NÃO suporta a Responses API

> **O GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) não suporta a Responses API.**

Se a base de código tiver um caminho de código para o GitHub Models (procure `base_url` que aponte para `models.github.ai` ou `models.inference.ai.azure.com`), **remova-o completamente** durante a migração. A Responses API requer Azure OpenAI, OpenAI ou um ponto final local compatível (por exemplo, Ollama com suporte para Responses).

Ação durante a análise:
- Assinale todos os caminhos de código do GitHub Models para remoção.

---

## Migração de frameworks

Muitas aplicações utilizam frameworks de nível superior sobre o OpenAI. Ao migrá-las, as alterações à API do próprio framework — e não apenas às chamadas OpenAI subjacentes — também têm de ser consideradas.

### Microsoft Agent Framework (MAF)

**Verifique primeiro a versão do MAF** — a migração depende de estar a utilizar o MAF 1.0.0+ ou uma versão beta anterior à 1.0.0/ou rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **já utiliza a Responses API** — não é necessária qualquer migração. Se a base de código utilizar o legado `OpenAIChatCompletionClient` (que utiliza `chat.completions.create`), substitua-o por `OpenAIChatClient`.

| Antes | Depois |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Para verificar a sua versão: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF anterior à 1.0.0 (versões beta/e rc)

Nas versões do MAF anteriores à 1.0.0, `OpenAIChatClient` utilizava Chat Completions. Atualize para `agent-framework-openai>=1.0.0` em que `OpenAIChatClient` utiliza a Responses API por predefinição.

Não são necessárias outras alterações — as APIs de `Agent` e das ferramentas continuam iguais.

### LangChain (`langchain-openai`)

Adicione `use_responses_api=True` a `ChatOpenAI()`. Atualize também o acesso à resposta de `.content` para `.text`.

| Antes | Depois |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Para ver exemplos completos de código antes e/depois, consulte [cheat-sheet.md](./references/cheat-sheet.md).

---

## Orientações para a migração do frontend

> **A Responses API é uma preocupação do lado do servidor.** Migre o backend Python; o contrato HTTP do frontend deve permanecer inalterado, a menos que o backend seja apenas um encaminhador — nesse caso, considere adotar o formato do pedido Responses para eliminar uma camada de tradução. Se o frontend chamar diretamente o OpenAI com uma chave do lado do cliente, transfira primeiro essas chamadas para um backend.

### `@microsoft/ai-chat-protocol` descontinuação

O pacote `@microsoft/ai-chat-protocol` npm está descontinuado e deve ser substituído por [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Se o encontrar num frontend:

1. Substitua a etiqueta de script CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Remova a `AIChatProtocolClient` instanciação (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Substitua `client.getStreamedCompletion(messages)` por uma chamada direta `fetch()` ao ponto final de streaming do backend.
4. Substitua `for await (const response of result)` por `for await (const chunk of readNDJSONStream(response.body))`.
5. Atualize o acesso às propriedades de `response.delta.content` / `response.error` para `chunk.delta.content` / `chunk.error`.

---

## Objetivos

- Enumerar todos os pontos de chamada Python que utilizam Chat Completions ou Completions legado com Azure OpenAI.
- Propor um plano de migração e uma sequência de passos para a base de código Python.
- Aplicar alterações seguras e mínimas para mudar para a Responses API.
- Atualizar os chamadores para consumirem o esquema de saída Responses; não criar wrappers de compatibilidade com versões anteriores.
- Executar testes/e linters; corrigir problemas triviais introduzidos pela migração.
- Preparar conjuntos de alterações pequenos e fáceis de rever e fornecer um resumo final com diferenças (não efetuar commit).

---

## Restrições

- Modificar apenas ficheiros dentro do espaço de trabalho Git. Nunca escrever fora dele.
- Não preservar mecanismos de compatibilidade com versões anteriores; migrar o código para o novo formato da API.
- Não deixar comentários de transição/residuais nem ficheiros de cópia de segurança.
- Preservar a semântica do streaming, se já for utilizada; caso contrário, utilizar o modo sem streaming.
- Pedir aprovação antes de executar comandos ou chamadas de rede, se estiver em modo de aprovação.
- Não executar `git add`/`git commit`/`git push`; produzir apenas alterações na árvore de trabalho.

---

## Passo 0: Migração do cliente Azure OpenAI (Pré-requisito)

Se a base de código utilizar `AzureOpenAI` ou `AsyncAzureOpenAI` construtores, migre primeiro para os construtores padrão `OpenAI` / `AsyncOpenAI` . Os construtores específicos do Azure estão descontinuados em `openai>=1.108.1`.

### Porquê o caminho da API v1?

O novo ponto final `/openai/v1` utiliza o cliente padrão `OpenAI()` em vez de `AzureOpenAI()`, não requer o parâmetro `api_version` e funciona da mesma forma no OpenAI e no Azure OpenAI. O mesmo código do cliente fica preparado para o futuro — não é necessário gerir versões.

### Principais alterações

| Antes | Depois |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Remover completamente |

### Lista de verificação da limpeza

- Remover `api_version` o argumento da criação do cliente.
- Remover as variáveis de ambiente `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` de `.env`, das definições da aplicação e dos ficheiros Bicep/de infraestrutura.
- Renomear `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` em `.env`, nas definições da aplicação, no Bicep/na infraestrutura e nos dados de teste (convenção padrão do SDK Azure Identity).
- Certifique-se de que `openai>=1.108.1` em `requirements.txt` ou `pyproject.toml`.

### Migração das variáveis de ambiente

| Variável de ambiente antiga | Ação | Notas |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Remover** | Não é necessária `api_version` com o ponto final v1 |
| `AZURE_OPENAI_API_VERSION` | **Remover** | Igual ao anterior |
| `AZURE_OPENAI_CLIENT_ID` | **Renomear** → `AZURE_CLIENT_ID` | Convenção padrão do SDK Azure Identity para `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Manter** | Continua a ser necessário para a criação de `base_url` construção |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Manter** | Utilizado como parâmetro `model` em `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Manter** | Utilizado como `api_key` para autenticação com chave |

Para exemplos de código de configuração do cliente (síncrona, assíncrona, EntraID, chave de API, vários inquilinos), consulte [cheat-sheet.md](./references/cheat-sheet.md).

---

## Passo 1: Detetar pontos de chamada legados

Execute o script [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) para encontrar todos os pontos de chamada que precisam de migração:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Em alternativa, execute estas pesquisas manualmente — cada resultado é um alvo de migração:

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

### Heurísticas (detetar e reescrever)

- **Cliente Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Construtores do cliente Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Ferramentas**: converta definições de ferramentas de chamada de funções do formato aninhado (`{"type": "function", "function": {"name": ...}}`) para o formato plano de Responses (`{"type": "function", "name": ...}`); utilize `tool_choice`; devolva os resultados das ferramentas como itens `{"type": "function_call_output", "call_id": ..., "output": ...}` items (em vez de outro formato `{"role": "tool", ...}`).
- **Ciclos completos de ferramentas**: quando o modelo devolve chamadas de função, acrescente `response.output` elementos à conversa (não um `{"role": "assistant", "tool_calls": [...]}` dicionário), e depois acrescente `function_call_output` elementos para cada resultado.
- **Exemplos de ferramentas few-shot**: se a conversa incluir exemplos codificados de chamadas de ferramentas, converta-os em `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elementos. Os IDs têm de começar por `fc_`.
- **`pydantic_function_tool()`**: este auxiliar continua a gerar o formato aninhado antigo e é **incompatível** com `responses.create()`. Substitua-o por definições manuais de ferramentas ou por um wrapper de achatamento.
- **Várias interações**: mantenha o histórico da conversa na aplicação; transmita os turnos anteriores através de `input` elementos.
- **Formatação**: substitua o `response_format` de nível superior do Chat por `text.format` no Responses. Forma canónica: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Elementos de conteúdo**: substitua o Chat `content[].type: "text"` por Responses `content[].type: "input_text"` para os turnos do utilizador/e do sistema.
- **Elementos de conteúdo de imagem**: substitua o Chat `content[].type: "image_url"` por Responses `content[].type: "input_image"`. O `image_url` campo muda de um objeto aninhado `{"url": "..."}` para uma cadeia simples. Consulte a folha de referência para ver exemplos de antes/e depois.
- **Esforço de raciocínio**: **migre apenas `reasoning` se já existir no código original**.
- **Tratamento de erros do filtro de conteúdo**: a estrutura do corpo do erro mudou. O Chat Completions usava `error.body["innererror"]["content_filter_result"]` (singular); a API Responses usa `error.body["content_filters"][0]["content_filter_results"]` (plural, dentro de um array). O código que acede a `innererror` irá gerar `KeyError`. Reescreva-o para usar o novo caminho.
- **Chamadas HTTP diretas**: se a aplicação chamar diretamente a API REST do Azure OpenAI (através de `requests`, `httpx`, etc.) usando `/openai/deployments/{name}/chat/completions?api-version=...`, reescreva para `/openai/v1/responses`. O corpo do pedido muda: `messages` → `input`, adicione `max_output_tokens` e `store: false`, remova o `api-version` parâmetro de consulta. O corpo da resposta muda: `choices[0].message.content` → `output[0].content[0].text` (nota: `output_text` é uma propriedade de conveniência do SDK que não está presente no JSON REST bruto).

---

## Passo 2: Aplicar a migração

### Notas de migração (Chat Completions → Responses)

- **Motivo da migração**: Responses é a API unificada para texto, ferramentas e transmissão em fluxo; Chat Completions é legado. Com GPT-5, Responses é necessária para obter o melhor desempenho.
- **HTTP**: O ponto final do Azure muda de `/openai/deployments/{name}/chat/completions` para `/openai/v1/responses`.
- **Campos**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` permanece.
- **Formatação**: `response_format` → `text.format` com um objeto adequado.
- **Elementos de conteúdo**: Substitua o Chat `content[].type: "text"` por Responses `content[].type: "input_text"` para os turnos do sistema/e do utilizador.
- **Elementos de conteúdo de imagem**: Substitua o Chat `content[].type: "image_url"` por Responses `content[].type: "input_image"`. Achate o `image_url` campo de `{"image_url": {"url": "..."}}` para `{"image_url": "..."}` (uma cadeia simples — um URL HTTPS ou um `data:image/...;base64,...` URI de dados).

### Referência de mapeamento de parâmetros

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array de elementos) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objeto) |
| `temperature` | `temperature` (inalterado) |
| `stop` | `stop` (inalterado) |
| `frequency_penalty` | `frequency_penalty` (inalterado) |
| `presence_penalty` | `presence_penalty` (inalterado) |
| `tools` / chamada de funções | `tools` (inalterado) |
| `seed` | **Remover** (não suportado) |
| `store` | `store` (definido como `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (cadeia simples) |

Para ver exemplos completos de código de antes/e depois, consulte [cheat-sheet.md](./references/cheat-sheet.md).

Para a migração da infraestrutura de testes (mocks, instantâneos, asserções), consulte [test-migration.md](./references/test-migration.md).

Para resolver erros e conhecer as particularidades, consulte [troubleshooting.md](./references/troubleshooting.md).

---

## Retenção de dados e estado

- Defina `store: false` em todos os pedidos Responses.
- Não dependa de IDs de mensagens anteriores nem de contexto armazenado no servidor; mantenha o estado gerido pelo cliente e minimize os metadados.

---

## Critérios de aceitação

### Critérios ao nível do código (todos têm de ser cumpridos)

- [ ] Zero ocorrências de `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` nos ficheiros migrados.
- [ ] Zero ocorrências de `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — todos os construtores usam `OpenAI`/`AsyncOpenAI` com o ponto final v1.
- [ ] Zero ocorrências de `rg "models\.github\.ai|models\.inference\.ai\.azure"` — os caminhos de código do GitHub Models foram removidos.
- [ ] Zero ocorrências de `rg "OpenAIChatCompletionClient"` — o código MAF 1.0.0+ usa `OpenAIChatClient` (que utiliza a API Responses). Em versões anteriores à 1.0.0, atualize para `agent-framework-openai>=1.0.0`.
- [ ] Todas as chamadas `ChatOpenAI(...)` incluem `use_responses_api=True`.
- [ ] Zero ocorrências de `rg "choices\[0\]"` — todo o acesso às respostas usa `resp.output_text` ou o esquema de saída Responses.
- [ ] Nenhum `response_format` ao nível superior; toda a saída estruturada usa `text={"format": {...}}`.
- [ ] `openai>=1.108.1` e `azure-identity` em `requirements.txt` ou `pyproject.toml`; dependências reinstaladas.
- [ ] `store=False` definido em todas as chamadas `responses.create` .
- [ ] Nenhum `api_version` na construção do cliente; `AZURE_OPENAI_API_VERSION` removido dos ficheiros de ambiente e da infraestrutura.

### Critérios da infraestrutura de testes (todos têm de ser cumpridos)

- [ ] Zero ocorrências de `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Zero ocorrências de `rg "_azure_ad_token_provider" tests/` — as asserções foram atualizadas para verificar `isinstance(client, AsyncOpenAI)` ou `base_url`.
- [ ] Zero ocorrências de `rg "prompt_filter_results|content_filter_results" tests/` — os mocks de filtros específicos do Azure foram removidos.
- [ ] Os dados de teste dos mocks usam `kwargs.get("input")` não `kwargs.get("messages")`.
- [ ] Os ficheiros dourados / dos instantâneos foram atualizados para o formato de transmissão em fluxo do Responses (sem `choices[0]`, `function_call`, `logprobs`, etc.).
- [ ] `pytest` passa sem falhas após todas as atualizações dos testes.

### Critérios de comportamento (verificar manualmente ou através de um sistema de testes)

- [ ] **Conclusão básica**: sem transmissão em fluxo `responses.create` devolve um `output_text`.
- [ ] **Paridade de transmissão em fluxo**: se o código original usava transmissão em fluxo, o código migrado transmite em fluxo e produz `response.output_text.delta` eventos com diferenças não vazias.
- [ ] **Saída estruturada**: se utilizar `text.format` com `json_schema`, `json.loads(resp.output_text)` é bem-sucedido e corresponde ao esquema.
- [ ] **Ciclo de chamadas de ferramentas**: se forem usadas ferramentas, o modelo emite chamadas de ferramentas, a aplicação executa-as e o pedido de seguimento devolve uma resposta final `output_text` (sem ciclo infinito).
- [ ] **Paridade assíncrona**: se `AsyncAzureOpenAI` era utilizado, `AsyncOpenAI` o equivalente funciona com `await`.
- [ ] **Taxa de erros**: nenhum novo erro 400 ou/401/404 em comparação com a referência anterior à migração.

### Entregáveis

- O resumo inclui os ficheiros editados, as contagens de antes/e depois dos pontos de chamada legados e os passos seguintes.
- As alterações são apenas edições na árvore de trabalho (sem commits).

---

## Requisitos de versão do SDK

| Pacote | Versão mínima |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Mais recente (para autenticação EntraID) |

---

## Referências

- [Folha de referência — todos os excertos de código](./references/cheat-sheet.md)
- [Migração de testes — mocks, instantâneos, asserções](./references/test-migration.md)
- [Resolução de problemas — erros, tabela de riscos, particularidades](./references/troubleshooting.md)
- [detect_legacy.py — analisador automático](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Documentação da API Responses do Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Ciclo de vida das versões da API do Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referência da API Responses da OpenAI](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->