# Solução de problemas, tabela de riscos e armadilhas

## Solução de problemas de erros 400

| Erro | Correção |
|-------|-----|
| `missing_required_parameter: tools[0].name` | A definição da ferramenta usa o formato aninhado antigo de Chat Completions | Achate de `{"type": "function", "function": {"name": ...}}` para `{"type": "function", "name": ..., "parameters": ...}` — name, description e parameters ficam no nível superior |
| `unknown_parameter: input[N].tool_calls` | Os resultados de ferramentas em várias interações usam o formato antigo de Chat Completions | Substitua `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` por `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool ausente `required` array | Quando `strict: true`, todas as propriedades devem ser listadas em `required` e `additionalProperties: false` deve ser definido |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool ausente `additionalProperties: false` | Adicione `"additionalProperties": false` ao objeto parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call O ID tem o prefixo errado | Os IDs de chamadas de função devem começar com `fc_` (por exemplo, `fc_example1`), não `call_` |
| `missing_required_parameter: text.format.name` | Adicione `"name"` a chave ao dict de formato (por exemplo, `"name": "Output"`) |
| `invalid_type: text.format` | Garanta que `text.format` seja um dict com chaves `type`, `name`, `strict`, `schema` — não uma string |
| `invalid input content type` | Use `input_text`/`output_text` tipos de conteúdo em vez dos de Chat `text` |
| `invalid input content type` (imagem) | O conteúdo de imagem ainda usa `"type": "image_url"` | Altere para `"type": "input_image"` |
| `Expected object, got string` em `image_url` | `image_url` ainda é um objeto aninhado `{"url": "..."}` | Achate para uma string simples: `"image_url": "https://..."` ou `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` para `max_output_tokens` | O mínimo é **16** no Azure OpenAI. Use 50+ para testes e 1000+ em produção. |
| `429 Too Many Requests` durante o streaming | Limitado por taxa. Envolva o streaming em `try/except`, envie um JSON de erro ao frontend e implemente o recuo exponencial/nova tentativa. |
| `KeyError: 'innererror'` em caso de erro de filtro de conteúdo | A estrutura do corpo do erro de filtro de conteúdo mudou na Responses API | Chat Completions usava `error.body["innererror"]["content_filter_result"]`; a Responses API usa `error.body["content_filters"][0]["content_filter_results"]` (no plural, dentro de um array). Reescreva todos os acessos a `innererror` acesso. |

---

## Tabela de riscos da migração

| Sintoma | Erro provável | Correção |
|---------|---------------|-----|
| Vazia `output_text` / resposta truncada | `max_output_tokens` muito baixo para modelos de raciocínio | Defina `max_output_tokens=1000` ou mais — os tokens de raciocínio contam para o limite |
| `400 invalid_type: text.format` | Passou `response_format` uma string em vez de um `text.format` dict | Use `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` em `/openai/v1/responses` | Incorreto `base_url` — falta o sufixo `/openai/v1/` sufixo | Garanta `base_url=f"{endpoint}/openai/v1/"` (com barra final) |
| `401 Unauthorized` após mudar para `OpenAI()` | `api_key` não definido ou provedor de token passado incorretamente | Para EntraID: `api_key=token_provider` (o objeto chamável). Para chave de API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| O modelo retorna `deployment not found` | `model` o parâmetro não corresponde ao nome da implantação no Azure | Use `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — este é o nome da implantação, não o nome do modelo |
| `json.loads(resp.output_text)` gera um erro `JSONDecodeError` | O esquema não é aplicado ou o modelo não oferece suporte a JSON estrito | Garanta que `"strict": True` esteja no esquema e verifique se o modelo oferece suporte a saída estruturada |
| O streaming não gera eventos `delta` eventos | Verificação do tipo de evento errado | Filtre por `event.type == "response.output_text.delta"`, não pelo `chat.completion.chunk` |
| `400` erro na entrada de imagem após a migração | O tipo de conteúdo da imagem não foi atualizado | Altere `"type": "image_url"` → `"type": "input_image"` e achate `"image_url": {"url": "..."}` → `"image_url": "..."` (string simples) |
| Chamadas de ferramenta entram em loop infinito | Resultado da ferramenta ausente na solicitação seguinte `input` | Após executar uma ferramenta, acrescente um item `{"type": "function_call_output", "call_id": ..., "output": ...}` à `input` na próxima solicitação |
| `temperature` erro com GPT-5 ou modelos da série o | Valor `temperature` explícito diferente de 1 | Remova `temperature` ou defina como `1` para GPT-5 e modelos da série o (o1, o3-mini, o3, o4-mini) |
| `top_p` erro com modelos da série o | `top_p` não é compatível | Remova `top_p` ao usar modelos da série o |
| `max_completion_tokens` não reconhecido | Uso de parâmetro específico do Azure | Substitua `max_completion_tokens` por `max_output_tokens`. Defina como 4096+ para modelos da série o (os tokens de raciocínio contam para o limite). |
| Vazia/saída truncada de modelos da série o | `max_output_tokens` muito baixo | A série o usa tokens de raciocínio internamente. Defina `max_output_tokens=4096` ou mais — não 500–1000. |
| `400 integer_below_min_value` para `max_output_tokens` | Valor abaixo de 16 | O Azure OpenAI exige `max_output_tokens >= 16`. Use 50+ para testes rápidos e 1000+ em produção. |
| `429 Too Many Requests` no meio do streaming | Limitado por taxa pelo Azure OpenAI | O fluxo é interrompido silenciosamente sem tratamento de erros. Sempre envolva `async for event in await coroutine:` em `try/except` e envie `{"error": str(e)}` ao frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Locatário incorreto ou usuário não conectado | Passe `tenant_id=os.getenv("AZURE_TENANT_ID")` explicitamente. Execute `azd auth login --tenant <tenant-id>` localmente. |
| `404 Not Found` usando GitHub Models (`models.github.ai`) | O GitHub Models não oferece suporte à Responses API | Remova completamente o caminho de código do GitHub Models. Use Azure OpenAI, OpenAI ou um endpoint local compatível (por exemplo, Ollama com suporte à Responses). |
| MAF `OpenAIChatCompletionClient` ainda usando Chat Completions | Uso do cliente MAF legado na versão 1.0.0+ | No MAF 1.0.0+, `OpenAIChatClient` usa a Responses API por padrão. Substitua `OpenAIChatCompletionClient` por `OpenAIChatClient`. Para versões anteriores à 1.0.0, atualize para `agent-framework-openai>=1.0.0`. |
| O agente LangChain retorna vazio ou falha com chamadas de ferramenta | `ChatOpenAI` não está usando a Responses API | Adicione `use_responses_api=True` a `ChatOpenAI(...)`. Altere também `.content` → `.text` nas mensagens de resposta. |
| `KeyError: 'innererror'` no manipulador de erros de filtro de conteúdo | A estrutura do corpo do erro mudou na Responses API | Reescreva `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. O wrapper `innererror` foi removido; os detalhes do filtro de conteúdo agora estão em um array `content_filters` de nível superior com `content_filter_results` (no plural) dentro de cada entrada. |
| Chamada HTTP bruta para `/openai/deployments/.../chat/completions` retorna 404 | Endpoint REST antigo de Chat Completions | Reescreva a URL para `/openai/v1/responses`. Altere o corpo da solicitação: `messages` → `input`, adicione `max_output_tokens` + `store: false`, remova `api-version` o parâmetro de consulta. Altere a análise da resposta: `choices[0].message.content` → `output[0].content[0].text` (observação: `output_text` é uma propriedade de conveniência do SDK, não consta no JSON REST bruto). |

---

## Armadilhas

1. Se você usava Chat Completions para manter o estado da conversa, gerencie explicitamente seu próprio estado com Responses.
2. Prefira `max_output_tokens` ao legado `max_tokens`.
3. Ao migrar para `gpt-5`, garanta que `temperature` não seja especificado ou seja definido como `1`.
4. Substitua Chat `content[].type: "text"` por Responses `content[].type: "input_text"` para entradas de usuário/e de sistema.
5. Para `text.format`, forneça um dict adequado (por exemplo, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), não uma string simples.
6. O parâmetro `seed` não é compatível com Responses; remova-o das solicitações.
7. **Raciocínio**: Inclua apenas `reasoning` se o código original já o usava. Não adicione `reasoning` a chamadas de API que não o tinham — muitos modelos sem raciocínio não oferecem suporte a esse parâmetro.
8. **`max_output_tokens` dimensionamento**: Para modelos de raciocínio (GPT-5-mini, GPT-5, modelos da série o), use `max_output_tokens=4096` ou mais — não 50–1000. O modelo usa tokens de raciocínio internamente antes de gerar a saída visível; limites baixos demais causam respostas truncadas ou vazias.
9. **Modelos da série o `max_completion_tokens`**: Se o código original usava `max_completion_tokens` (específico do Azure para modelos da série o), substitua por `max_output_tokens`. A Responses API não aceita `max_completion_tokens`.
10. **Modelos da série o `reasoning_effort`**: Se o código original usa `reasoning_effort` (baixo/médio/alto), migre para `reasoning={"effort": "<value>"}` na chamada da Responses API.
11. **Atraso no streaming da série o**: Os modelos da série o fazem raciocínio interno antes de gerar a saída. Durante o streaming, espere um atraso maior antes do primeiro `response.output_text.delta` evento. Isso é normal — o modelo está raciocinando, não travado.
9. **`_azure_ad_token_provider` foi removido**: `AsyncOpenAI` / `OpenAI` não tem `_azure_ad_token_provider` atributo. Testes ou código que acessem esse atributo falharão com `AttributeError`. O provedor de token é passado como `api_key` e não pode ser inspecionado no objeto cliente.
10. **Arquivos de snapshot / de referência**: Se o conjunto de testes usa testes de snapshot, **todos os** arquivos de snapshot que contêm estruturas de streaming de Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, etc.) devem ser atualizados para a nova estrutura de Responses. Isso é fácil de deixar passar e causa falhas nas asserções de snapshot.
11. **Caminho do monkeypatch do mock**: O alvo do monkeypatch muda de `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (ou `Responses.create` para execução síncrona). Usar o caminho antigo não faz nada silenciosamente — o mock não interceptará a chamada, e os testes acessarão a API real ou falharão.
12. **`input` não `messages`**: As funções de mock devem ler `kwargs.get("input")` não `kwargs.get("messages")`. A Responses API usa `input` para o histórico da conversa.
13. **Nomenclatura de variáveis de ambiente**: O SDK Azure Identity usa `AZURE_CLIENT_ID` (não `AZURE_OPENAI_CLIENT_ID`) para `ManagedIdentityCredential(client_id=...)`. Renomeie nos testes, `.env` arquivos, configurações do app e infraestrutura Bicep/infraestrutura.
14. **`max_output_tokens` o mínimo é 16**: O Azure OpenAI rejeita valores abaixo de 16 com `400 integer_below_min_value`. Use `50` para testes rápidos, `1000`+ em produção. O antigo `max_tokens` não tinha esse mínimo.
15. **`tenant_id` para `AzureDeveloperCliCredential`**: Quando o recurso do Azure OpenAI estiver em outro locatário, você **deve** passá-lo `tenant_id` explicitamente — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Sem isso, a credencial usa silenciosamente o locatário incorreto e retorna `401`.
16. **Os limites de taxa se manifestam de forma diferente no streaming**: Com Chat Completions, um erro 429 normalmente impedia o início do streaming. No streaming da Responses API, um erro 429 pode ocorrer **no meio do streaming** — o iterador assíncrono gera uma exceção. Sempre envolva o loop de streaming em `try/except` e envie uma linha JSON de erro para que o frontend possa tratá-la corretamente.
17. **O tratamento de erros de streaming é obrigatório para apps web**: O padrão `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` é essencial. Sem ele, o fluxo SSE/JSONL é encerrado silenciosamente diante de qualquer erro do servidor, e o frontend fica travado.
18. **As definições de ferramentas devem usar o formato plano**: A Responses API espera `{"type": "function", "name": ..., "parameters": ...}` — não o formato aninhado de Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Esse é o erro de migração mais comum em código que chama funções.
19. **`pydantic_function_tool()` é incompatível**: O helper `openai.pydantic_function_tool()` ainda gera o formato aninhado antigo. Não o use com `responses.create()`. Defina os esquemas das ferramentas manualmente ou achate a saída.
20. **Os resultados das ferramentas usam `function_call_output`, não `role: tool`**: Após executar uma ferramenta, acrescente `{"type": "function_call_output", "call_id": ..., "output": ...}` — não `{"role": "tool", "tool_call_id": ..., "content": ...}`. Para a solicitação de ferramenta do assistente, use `messages.extend(response.output)` — não um `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` exige `required` + `additionalProperties: false`**: Ao usar `strict: true` em uma ferramenta, todas as propriedades devem estar listadas no `required` array e `additionalProperties` deve ser `false`. A ausência de qualquer um dos dois causa um erro 400.
22. **Os IDs de chamadas de função têm prefixos específicos**: Ao fornecer exemplos few-shot `function_call` como itens em `input`, o campo `id` deve começar com `fc_` e o campo `call_id` deve começar com `call_` (por exemplo, `"id": "fc_example1", "call_id": "call_example1"`). Usar o prefixo antigo de Chat Completions `call_` para `id` é rejeitado.
23. **O GitHub Models não oferece suporte à Responses API**: Se o aplicativo tiver um caminho de código do GitHub Models (`base_url` apontando para `models.github.ai` ou `models.inference.ai.azure.com`), remova-o completamente. Não há caminho de migração — mude para Azure OpenAI, OpenAI ou um endpoint local compatível.
24. **A estrutura do corpo dos erros de filtro de conteúdo mudou**: Os erros do Chat Completions usavam `error.body["innererror"]["content_filter_result"]` (singular)Os erros da Responses API usam `error.body["content_filters"][0]["content_filter_results"]` (plural, dentro de um array)A `innererror` chave não existe mais. O código que acessa diretamente `innererror` gerará `KeyError` em tempo de execução — isso é fácil de passar despercebido durante a migração, pois só aparece quando o filtro de conteúdo é realmente acionado. Sempre procure por `innererror` durante a migração.
25. **Chamadas HTTP brutas exigem reescrever a URL e o corpo**: Aplicativos que chamam diretamente a API REST do Azure OpenAI (por meio de `requests`, `httpx`, `aiohttp`) usando `/openai/deployments/{name}/chat/completions?api-version=...` devem mudar para `/openai/v1/responses`O corpo da solicitação usa `input` em vez de `messages`exige `max_output_tokens` e `store`e o `api-version` parâmetro de consulta é descartado. O texto do corpo da resposta fica em `output[0].content[0].text` — **e não** `output_text`que é uma propriedade de conveniência do SDK, ausente no JSON REST bruto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->