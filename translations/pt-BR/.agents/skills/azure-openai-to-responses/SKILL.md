---
name: azure-openai-to-responses
license: MIT
---
# Migrar aplicativos Python do Azure OpenAI Chat Completions para a Responses API

> **ORIENTAÇÃO OFICIAL — SIGA EXATAMENTE**
>
> Esta skill migra bases de código Python que usam Azure OpenAI Chat Completions
> para a Responses API unificada. Siga estas instruções à risca.
> Não improvise mapeamentos de parâmetros nem invente formatos de API.

---

## Acionadores

Ative esta skill quando o usuário quiser:
- Migrar um aplicativo Python do Azure OpenAI Chat Completions para a Responses API
- Atualizar o uso do SDK OpenAI em Python para o formato de API mais recente com Azure OpenAI
- Preparar código Python para modelos GPT-5 ou mais recentes que exigem Responses no Azure
- Mudar de `AzureOpenAI`/`AsyncAzureOpenAI` para o padrão `OpenAI`/`AsyncOpenAI` client com o endpoint v1
- Corrigir avisos de descontinuação relacionados a `AzureOpenAI` construtores ou `api_version`

---

## ⚠️ Compatibilidade de modelos — VERIFIQUE PRIMEIRO

> **Antes de migrar, verifique se sua implantação do Azure OpenAI é compatível com a Responses API.**

### 1. Faça um teste rápido da implantação (mais rápido)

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

> **Observação**: `max_output_tokens` tem um mínimo de **16** no Azure OpenAI. Valores abaixo de 16 retornam um erro 400. Use 50+ para testes rápidos.

Se isso retornar um 404, o modelo da implantação ainda não é compatível com Responses — consulte a referência abaixo ou implante novamente com um modelo compatível.

### 2. Verifique os modelos disponíveis na sua região (recomendado)

Execute a ferramenta integrada de compatibilidade de modelos para ver o que está disponível com suporte à Responses API na sua região específica:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Isso consulta o Azure ARM em tempo real e exibe uma matriz de compatibilidade — quais modelos são compatíveis com Responses, saída estruturada, ferramentas etc. Use `--filter gpt-5.1,gpt-5.2` para restringir os resultados ou `--json` para executar scripts.

### 3. Referência completa de compatibilidade de modelos

- **Consulta em tempo real**: `python migrate.py models` (veja acima — específica por região e sempre atualizada)
- **Consultar disponibilidade**: [Tabela de resumo dos modelos e disponibilidade por região](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Guia de início rápido e orientações**: **https://aka.ms/openai/start**

### ⚠️ Limitações de modelos mais antigos

> **AVISO**: Modelos mais antigos (anteriores ao `gpt-4.1`) podem não oferecer suporte completo a todos os recursos da Responses API.
>
> Limitações conhecidas em modelos mais antigos:
> - **`reasoning` parâmetro**: Não é compatível com muitos modelos sem raciocínio. Migre `reasoning` somente se já estivesse presente no código original.
> - **`seed` parâmetro**: Não é compatível com a Responses API — remova de todas as solicitações.
> - **Saída estruturada via `text.format`**: Modelos mais antigos podem não aplicar `strict: true` esquemas JSON de forma confiável.
> - **Orquestração de ferramentas**: O GPT-5+ orquestra chamadas de ferramentas como parte do raciocínio interno. Modelos mais antigos na Responses ainda funcionam, mas não têm essa integração profunda.
> - **Restrições de temperatura**: Ao migrar para `gpt-5`, temperature deve ser omitido ou definido como `1`. Modelos mais antigos não têm essa restrição.

### Modelos de raciocínio da série O (o1, o3-mini, o3, o4-mini)

Os modelos da série O têm restrições de parâmetros exclusivas. Ao migrar aplicativos que usam modelos da série O:

- **`temperature`**: Deve ser `1` (ou omitido). Os modelos da série O não aceitam outros valores.
- **`max_completion_tokens` → `max_output_tokens`**: Aplicativos que usam o parâmetro específico do Azure `max_completion_tokens` devem mudar para `max_output_tokens`. Defina valores altos (4096+) porque os tokens de raciocínio contam para o limite.
- **`reasoning_effort`**: Se o aplicativo usar `reasoning_effort` (low/medium/high), mantenha — a Responses API é compatível com esse parâmetro nos modelos da série O.
- **Comportamento de streaming**: Os modelos da série O podem armazenar a saída em buffer até que o raciocínio seja concluído antes de emitir eventos de delta de texto. O streaming continua funcionando, mas o primeiro `response.output_text.delta` pode chegar com mais atraso do que nos modelos GPT.
- **`top_p`**: Não é compatível com a série O — remova se estiver presente.
- **Uso de ferramentas**: Os modelos da série O são compatíveis com ferramentas por meio da Responses API, assim como os modelos GPT, mas a qualidade da orquestração de chamadas de ferramentas varia conforme o modelo.

**Ação — aviso proativo sobre o modelo**: Durante a fase de análise, verifique qual modelo o aplicativo usa (nomes de implantação, variáveis de ambiente, configuração). Se o modelo for anterior ao `gpt-4.1` (não gpt-4.1+), informe proativamente o usuário:
- A migração funcionará para texto básico, chat, streaming e ferramentas no modelo atual.
- Modelos mais novos (`gpt-5.1`, `gpt-5.2`) oferecem melhor orquestração de ferramentas, aplicação de saída estruturada, raciocínio e disponibilidade entre regiões.
- O usuário deve considerar atualizar a implantação quando estiver pronto — isso não impede a migração.

Não bloqueie nem recuse a migração com base na versão do modelo. O aviso é apenas informativo.

### O GitHub Models NÃO é compatível com a Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) não é compatível com a Responses API.**

Se a base de código tiver um caminho de código do GitHub Models (procure `base_url` que aponte para `models.github.ai` ou `models.inference.ai.azure.com`), **remova-o completamente** durante a migração. A Responses API exige Azure OpenAI, OpenAI ou um endpoint local compatível (por exemplo, Ollama com suporte a Responses).

Ação durante a análise:
- Sinalize todos os caminhos de código do GitHub Models para remoção.

---

## Migração de frameworks

Muitos aplicativos usam frameworks de nível mais alto sobre o OpenAI. Ao migrá-los, as próprias APIs do framework mudam — não apenas as chamadas subjacentes ao OpenAI.

### Microsoft Agent Framework (MAF)

**Verifique primeiro a versão do MAF** — a migração depende de você estar usando MAF 1.0.0+ ou uma versão beta anterior à 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **já usa a Responses API** — não é necessária nenhuma migração. Se a base de código usar o legado `OpenAIChatCompletionClient` (que usa `chat.completions.create`), substitua-o por `OpenAIChatClient`.

| Antes | Depois |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Para verificar sua versão: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF anterior à 1.0.0 (versões beta/rc)

Nas versões do MAF anteriores à 1.0.0, `OpenAIChatClient` usava Chat Completions. Atualize para `agent-framework-openai>=1.0.0` em que `OpenAIChatClient` usa a Responses API por padrão.

Nenhuma outra alteração é necessária — as APIs de `Agent` e de ferramentas permanecem iguais.

### LangChain (`langchain-openai`)

Adicione `use_responses_api=True` a `ChatOpenAI()`. Atualize também o acesso à resposta de `.content` para `.text`.

| Antes | Depois |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Para ver exemplos completos de código antes e/depois, consulte [cheat-sheet.md](./references/cheat-sheet.md).

---

## Orientações para migração do frontend

> **A Responses API é uma preocupação do lado do servidor.** Migre o backend Python; o contrato HTTP do frontend deve permanecer inalterado, a menos que seu backend seja apenas um repasse — nesse caso, considere adotar o formato de solicitação da Responses para eliminar uma camada de tradução. Se o frontend chamar o OpenAI diretamente com uma chave do lado do cliente, mova essas chamadas primeiro para um backend.

### `@microsoft/ai-chat-protocol` obsoleto

O pacote `@microsoft/ai-chat-protocol` npm está obsoleto e deve ser substituído por [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Se você encontrá-lo em um frontend:

1. Substitua a tag de script do CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Remova a instanciação de `AIChatProtocolClient` instanciação (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Substitua `client.getStreamedCompletion(messages)` por uma chamada direta `fetch()` ao endpoint de streaming do backend.
4. Substitua `for await (const response of result)` por `for await (const chunk of readNDJSONStream(response.body))`.
5. Atualize o acesso às propriedades de `response.delta.content` / `response.error` para `chunk.delta.content` / `chunk.error`.

---

## Objetivos

- Identificar todos os pontos de chamada Python que usam Chat Completions ou Completions legado com Azure OpenAI.
- Propor um plano de migração e uma sequência de etapas para a base de código Python.
- Aplicar edições seguras e mínimas para mudar para a Responses API.
- Atualizar os chamadores para consumir o esquema de saída da Responses; não usar wrappers de compatibilidade retroativa.
- Executar testes/e linters; corrigir problemas triviais introduzidos pela migração.
- Preparar conjuntos de alterações pequenos e fáceis de revisar e fornecer um resumo final com diffs (não faça commit).

---

## Restrições

- Modifique apenas arquivos dentro do workspace do git. Nunca grave arquivos fora dele.
- Não preserve adaptações de compatibilidade retroativa; migre o código para o novo formato da API.
- Não deixe comentários de transição/obsoletos nem arquivos de backup.
- Preserve a semântica de streaming se ela já era usada; caso contrário, use chamadas sem streaming.
- Peça aprovação antes de executar comandos ou chamadas de rede se o modo de aprovação estiver ativado.
- Não execute `git add`/`git commit`/`git push`; faça apenas edições na árvore de trabalho.

---

## Etapa 0: migração do cliente do Azure OpenAI (Pré-requisito)

Se a base de código usar `AzureOpenAI` ou `AsyncAzureOpenAI` construtores, migre primeiro para os construtores padrão de `OpenAI` / `AsyncOpenAI` . Os construtores específicos do Azure estão obsoletos no `openai>=1.108.1`.

### Por que usar o caminho da API v1?

O novo endpoint `/openai/v1` usa o cliente padrão de `OpenAI()` em vez de `AzureOpenAI()`, não exige o parâmetro `api_version` e funciona da mesma forma no OpenAI e no Azure OpenAI. O mesmo código do cliente está preparado para o futuro — não é necessário gerenciar versões.

### Principais alterações

| Antes | Depois |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Remover completamente |

### Lista de verificação de limpeza

- Remova `api_version` o argumento da construção do cliente.
- Remova as variáveis de ambiente `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` de `.env`, das configurações do aplicativo e dos arquivos de infraestrutura Bicep/arquivos de infraestrutura.
- Renomeie `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` em `.env`, nas configurações do aplicativo, na infraestrutura Bicep/e nos arquivos de teste (convenção padrão do SDK do Azure Identity).
- Certifique-se de que `openai>=1.108.1` em `requirements.txt` ou `pyproject.toml`.

### Migração de variáveis de ambiente

| Variável de ambiente antiga | Ação | Observações |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Remover** | Não `api_version` é necessário com o endpoint v1 |
| `AZURE_OPENAI_API_VERSION` | **Remover** | Igual ao acima |
| `AZURE_OPENAI_CLIENT_ID` | **Renomear** → `AZURE_CLIENT_ID` | Convenção padrão do SDK do Azure Identity para `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Manter** | Ainda necessário para a construção de `base_url` construção |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Manter** | Usado como parâmetro `model` param em `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Manter** | Usado como `api_key` para autenticação por chave |

Para exemplos de código de configuração do cliente (síncrono, assíncrono, EntraID, chave de API, vários locatários), consulte [cheat-sheet.md](./references/cheat-sheet.md).

---

## Etapa 1: detectar pontos de chamada legados

Execute o script [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) para encontrar todos os pontos de chamada que precisam de migração:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Ou execute estas pesquisas manualmente — cada correspondência é um alvo de migração:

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

### Heurísticas (detectar e reescrever)

- **Cliente do Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Construtores do cliente do Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Ferramentas**: converta definições de ferramentas de chamada de função do formato aninhado (`{"type": "function", "function": {"name": ...}}`) para o formato plano da Responses (`{"type": "function", "name": ...}`); use `tool_choice`; retorne os resultados das ferramentas como itens `{"type": "function_call_output", "call_id": ..., "output": ...}` items (não como `{"role": "tool", ...}`).
- **Ciclos de ida e volta de chamadas de ferramentas**: quando o modelo retornar chamadas de função, acrescente `response.output` itens à conversa (não um `{"role": "assistant", "tool_calls": [...]}` dict), depois acrescente `function_call_output` itens para cada resultado.
- **Exemplos de ferramentas few-shot**: se a conversa incluir exemplos codificados manualmente de chamadas de ferramentas, converta-os em `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` itens. Os IDs devem começar com `fc_`.
- **`pydantic_function_tool()`**: este auxiliar ainda gera o formato aninhado antigo e é **incompatível** com `responses.create()`. Substitua-o por definições manuais de ferramentas ou por um wrapper que achate o formato.
- **Várias rodadas**: mantenha o histórico da conversa no aplicativo; passe as rodadas anteriores por meio de `input` itens.
- **Formatação**: substitua o campo de nível superior `response_format` do Chat por `text.format` no Responses. Formato canônico: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Itens de conteúdo**: substitua o Chat `content[].type: "text"` pelo Responses `content[].type: "input_text"` nas rodadas do usuário/e do sistema.
- **Itens de conteúdo de imagem**: substitua o Chat `content[].type: "image_url"` pelo Responses `content[].type: "input_image"`. O campo `image_url` passa de um objeto aninhado `{"url": "..."}` para uma string simples. Consulte a folha de consulta para ver exemplos de antes/e depois.
- **Esforço de raciocínio**: **migre somente `reasoning` se ele já existir no código original**.
- **Tratamento de erros do filtro de conteúdo**: a estrutura do corpo do erro mudou. O Chat Completions usava `error.body["innererror"]["content_filter_result"]` (no singular); a API Responses usa `error.body["content_filters"][0]["content_filter_results"]` (no plural, dentro de uma matriz). O código que acessa `innererror` gerará um erro `KeyError`. Reescreva-o para usar o novo caminho.
- **Chamadas HTTP diretas**: se o aplicativo chamar diretamente a API REST do Azure OpenAI (por meio de `requests`, `httpx`, etc.) usando `/openai/deployments/{name}/chat/completions?api-version=...`, reescreva para `/openai/v1/responses`. O corpo da solicitação muda: `messages` → `input`, adicione `max_output_tokens` e `store: false`, remova o parâmetro de consulta `api-version` . O corpo da resposta muda: `choices[0].message.content` → `output[0].content[0].text` (observação: `output_text` é uma propriedade de conveniência do SDK que não está presente no JSON REST bruto).

---

## Etapa 2: aplicar a migração

### Observações sobre a migração (Chat Completions → Responses)

- **Motivo da migração**: Responses é a API unificada para texto, ferramentas e streaming; Chat Completions é legado. Com o GPT-5, o Responses é necessário para obter o melhor desempenho.
- **HTTP**: O endpoint do Azure muda de `/openai/deployments/{name}/chat/completions` para `/openai/v1/responses`.
- **Campos**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` permanece.
- **Formatação**: `response_format` → `text.format` com um objeto apropriado.
- **Itens de conteúdo**: Substitua o Chat `content[].type: "text"` pelo Responses `content[].type: "input_text"` nas rodadas do sistema/e do usuário.
- **Itens de conteúdo de imagem**: Substitua o Chat `content[].type: "image_url"` pelo Responses `content[].type: "input_image"`. Achate o campo `image_url` de `{"image_url": {"url": "..."}}` para `{"image_url": "..."}` (uma string simples — um URL HTTPS ou um `data:image/...;base64,...` URI de dados).

### Referência de mapeamento de parâmetros

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (matriz de itens) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objeto) |
| `temperature` | `temperature` (inalterado) |
| `stop` | `stop` (inalterado) |
| `frequency_penalty` | `frequency_penalty` (inalterado) |
| `presence_penalty` | `presence_penalty` (inalterado) |
| `tools` / chamada de função | `tools` (inalterado) |
| `seed` | **Remover** (não compatível) |
| `store` | `store` (definido como `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (string simples) |

Para ver exemplos completos de código de antes/e depois, consulte [cheat-sheet.md](./references/cheat-sheet.md).

Para a migração da infraestrutura de testes (mocks, snapshots e asserções), consulte [test-migration.md](./references/test-migration.md).

Para solucionar erros e entender as particularidades, consulte [troubleshooting.md](./references/troubleshooting.md).

---

## Retenção de dados e estado

- Defina `store: false` em todas as solicitações do Responses.
- Não dependa de IDs de mensagens anteriores nem de contexto armazenado no servidor; mantenha o estado gerenciado pelo cliente e minimize os metadados.

---

## Critérios de aceitação

### Requisitos de código (todos devem ser atendidos)

- [ ] Nenhuma ocorrência de `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` nos arquivos migrados.
- [ ] Nenhuma ocorrência de `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — todos os construtores usam `OpenAI`/`AsyncOpenAI` com o endpoint v1.
- [ ] Nenhuma ocorrência de `rg "models\.github\.ai|models\.inference\.ai\.azure"` — caminhos de código do GitHub Models removidos.
- [ ] Nenhuma ocorrência de `rg "OpenAIChatCompletionClient"` — o código MAF 1.0.0+ usa `OpenAIChatClient` (que usa a API Responses). Em versões anteriores à 1.0.0, atualize para `agent-framework-openai>=1.0.0`.
- [ ] Todas as chamadas `ChatOpenAI(...)` incluem `use_responses_api=True`.
- [ ] Nenhuma ocorrência de `rg "choices\[0\]"` — todo o acesso às respostas usa `resp.output_text` ou o esquema de saída do Responses.
- [ ] Nenhum `response_format` no nível superior; toda a saída estruturada usa `text={"format": {...}}`.
- [ ] `openai>=1.108.1` e `azure-identity` em `requirements.txt` ou `pyproject.toml`; dependências reinstaladas.
- [ ] `store=False` definido em cada chamada `responses.create` .
- [ ] Nenhum `api_version` na construção do cliente; `AZURE_OPENAI_API_VERSION` removido dos arquivos de ambiente e da infraestrutura.

### Requisitos da infraestrutura de testes (todos devem ser atendidos)

- [ ] Nenhuma ocorrência de `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Nenhuma ocorrência de `rg "_azure_ad_token_provider" tests/` — as asserções foram atualizadas para verificar `isinstance(client, AsyncOpenAI)` ou `base_url`.
- [ ] Nenhuma ocorrência de `rg "prompt_filter_results|content_filter_results" tests/` — mocks de filtro específicos do Azure removidos.
- [ ] Fixtures de mock usam `kwargs.get("input")` e não `kwargs.get("messages")`.
- [ ] Arquivos snapshot / arquivos golden atualizados para o formato de streaming do Responses (sem `choices[0]`, `function_call`, `logprobs`, etc.).
- [ ] `pytest` é aprovado sem falhas após todas as atualizações dos testes.

### Requisitos comportamentais (verifique manualmente ou por meio de um ambiente de testes)

- [ ] **Conclusão básica**: sem streaming `responses.create` retorna conteúdo não vazio `output_text`.
- [ ] **Equivalência do streaming**: se o código original usava streaming, o código migrado transmite e gera `response.output_text.delta` eventos com deltas não vazios.
- [ ] **Saída estruturada**: se estiver usando `text.format` com `json_schema`, `json.loads(resp.output_text)` é bem-sucedido e corresponde ao esquema.
- [ ] **Loop de chamadas de ferramentas**: se forem usadas ferramentas, o modelo emite chamadas de ferramentas, o aplicativo as executa e a solicitação de acompanhamento retorna uma resposta final `output_text` (sem loop infinito).
- [ ] **Equivalência assíncrona**: se `AsyncAzureOpenAI` era usado, `AsyncOpenAI` o equivalente funciona com `await`.
- [ ] **Taxa de erros**: nenhum novo erro 400 ou/401/404 em comparação com a linha de base anterior à migração.

### Entregáveis

- O resumo inclui os arquivos editados, as contagens de pontos de chamada legados antes/e depois, e as próximas etapas.
- As alterações são apenas edições na árvore de trabalho (sem commits).

---

## Requisitos de versão do SDK

| Pacote | Versão mínima |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Mais recente (para autenticação EntraID) |

---

## Referências

- [Folha de consulta — todos os trechos de código](./references/cheat-sheet.md)
- [Migração de testes — mocks, snapshots e asserções](./references/test-migration.md)
- [Solução de problemas — erros, tabela de riscos e particularidades](./references/troubleshooting.md)
- [detect_legacy.py — scanner automatizado](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Kit inicial do Azure OpenAI](https://aka.ms/openai/start)
- [Documentação da API Azure OpenAI Responses](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Ciclo de vida das versões da API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referência da API OpenAI Responses](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->