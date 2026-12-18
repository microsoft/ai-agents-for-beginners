# Resolução de problemas, tabela de riscos e armadilhas

## Resolução de problemas de erros 400

| Erro | Correção |
|-------|-----|
| `missing_required_parameter: tools[0].name` | A definição da ferramenta usa o formato aninhado antigo de Chat Completions | Achate de `{"type": "function", "function": {"name": ...}}` para `{"type": "function", "name": ..., "parameters": ...}` — o nome, a descrição e os parâmetros passam para o nível superior |
| `unknown_parameter: input[N].tool_calls` | Os resultados de ferramentas em várias interações usam o formato antigo de Chat Completions | Substitua `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` por `response.output` itens + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` falta a ferramenta `required` matriz | Quando `strict: true`, todas as propriedades têm de estar listadas em `required` e `additionalProperties: false` tem de estar definido |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` falta a ferramenta `additionalProperties: false` | Adicione `"additionalProperties": false` ao objeto de parâmetros |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | O function_call do ID está incorreto | Os IDs de chamadas de função têm de começar por `fc_` (por exemplo, `fc_example1`), e não por `call_` |
| `missing_required_parameter: text.format.name` | Adicione a `"name"` chave ao dicionário de formato (por exemplo, `"name": "Output"`) |
| `invalid_type: text.format` | Certifique-se de que `text.format` é um dicionário com chaves `type`, `name`, `strict`, `schema` — e não uma cadeia de caracteres |
| `invalid input content type` | Use `input_text`/`output_text` tipos de conteúdo em vez de tipos Chat `text` |
| `invalid input content type` (imagem) | O conteúdo de imagem continua a usar `"type": "image_url"` | Altere para `"type": "input_image"` |
| `Expected object, got string` em `image_url` | `image_url` continua a ser um objeto aninhado `{"url": "..."}` | Achate para uma cadeia de caracteres simples: `"image_url": "https://..."` ou `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` para `max_output_tokens` | O mínimo é **16** no Azure OpenAI. Use 50 ou mais para testes e 1000 ou mais em produção. |
| `429 Too Many Requests` durante a transmissão | Com limite de taxa. Envolva a transmissão em `try/except`, envie JSON de erro para o frontend e implemente um recuo exponencial/de repetição. |
| `KeyError: 'innererror'` em caso de erro de filtro de conteúdo | A estrutura do corpo do erro de filtro de conteúdo foi alterada na Responses API | Chat Completions usava `error.body["innererror"]["content_filter_result"]`; a Responses API usa `error.body["content_filters"][0]["content_filter_results"]` (no plural, dentro de uma matriz). Reescreva todos os acessos a `innererror` . |

---

## Tabela de riscos de migração

| Sintoma | Erro provável | Correção |
|---------|---------------|-----|
| Vazio `output_text` / resposta truncada | `max_output_tokens` demasiado baixo para modelos de raciocínio | Defina `max_output_tokens=1000` ou mais — os tokens de raciocínio contam para o limite |
| `400 invalid_type: text.format` | Passou uma `response_format` cadeia de caracteres em vez de um `text.format` dicionário | Use `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` em `/openai/v1/responses` | Incorreto `base_url` — falta o sufixo `/openai/v1/` sufixo | Certifique-se de que `base_url=f"{endpoint}/openai/v1/"` (tem uma barra final) |
| `401 Unauthorized` depois de mudar para `OpenAI()` | `api_key` não definido ou o fornecedor de tokens não foi passado corretamente | Para EntraID: `api_key=token_provider` (a função chamável). Para uma chave de API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| O modelo devolve `deployment not found` | `model` o parâmetro não corresponde ao nome da implementação do Azure | Use `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — este é o nome da implementação, não o nome do modelo |
| `json.loads(resp.output_text)` gera uma exceção `JSONDecodeError` | O esquema não é aplicado ou o modelo não suporta JSON estrito | Certifique-se de que `"strict": True` está no esquema e verifique se o modelo suporta saídas estruturadas |
| A transmissão não produz eventos `delta` eventos | Verificação do tipo de evento errado | Filtre por `event.type == "response.output_text.delta"`, não pelo `chat.completion.chunk` |
| `400` erro na entrada de imagem após a migração | O tipo de conteúdo da imagem não foi atualizado | Altere `"type": "image_url"` → `"type": "input_image"` e achate `"image_url": {"url": "..."}` → `"image_url": "..."` (para uma cadeia de caracteres simples) |
| As chamadas de ferramentas entram num ciclo infinito | Falta o resultado da ferramenta no seguimento `input` | Depois de executar uma ferramenta, acrescente um `{"type": "function_call_output", "call_id": ..., "output": ...}` item a `input` no pedido seguinte |
| `temperature` erro com GPT-5 ou modelos da série o | Valor `temperature` explícito diferente de 1 | Remova `temperature` ou defina como `1` para modelos GPT-5 e da série o (o1, o3-mini, o3, o4-mini) |
| `top_p` erro com modelos da série o | `top_p` não suportado | Remova `top_p` ao usar modelos da série o |
| `max_completion_tokens` não reconhecido | Utilização de um parâmetro específico do Azure | Substitua `max_completion_tokens` por `max_output_tokens`. Defina como 4096 ou mais para modelos da série o (os tokens de raciocínio contam para o limite). |
| Vazio/saída truncada de modelos da série o | `max_output_tokens` demasiado baixo | Os modelos da série o usam tokens de raciocínio internamente. Defina `max_output_tokens=4096` ou mais — não 500–1000. |
| `400 integer_below_min_value` para `max_output_tokens` | Valor inferior a 16 | O Azure OpenAI impõe `max_output_tokens >= 16`. Use 50 ou mais para testes rápidos e 1000 ou mais em produção. |
| `429 Too Many Requests` a meio da transmissão | Com limite de taxa pelo Azure OpenAI | A transmissão é interrompida silenciosamente sem tratamento de erros. Envolva sempre `async for event in await coroutine:` em `try/except` e envie `{"error": str(e)}` para o frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Inquilino incorreto ou sessão não iniciada | Passe `tenant_id=os.getenv("AZURE_TENANT_ID")` explicitamente. Execute `azd auth login --tenant <tenant-id>` localmente. |
| `404 Not Found` ao usar GitHub Models (`models.github.ai`) | GitHub Models não suporta a Responses API | Remova completamente o percurso de código do GitHub Models. Use Azure OpenAI, OpenAI ou um ponto final local compatível (por exemplo, Ollama com suporte para Responses). |
| O MAF `OpenAIChatCompletionClient` continua a usar Chat Completions | Utilização do cliente MAF legado na versão 1.0.0 ou posterior | No MAF 1.0.0 ou posterior, `OpenAIChatClient` usa a Responses API por predefinição. Substitua `OpenAIChatCompletionClient` por `OpenAIChatClient`. Em versões anteriores à 1.0.0, atualize para `agent-framework-openai>=1.0.0`. |
| O agente LangChain devolve vazio ou falha com chamadas de ferramentas | `ChatOpenAI` não está a usar a Responses API | Adicione `use_responses_api=True` a `ChatOpenAI(...)`. Altere também `.content` → `.text` nas mensagens de resposta. |
| `KeyError: 'innererror'` no processador de erros de filtro de conteúdo | A estrutura do corpo do erro foi alterada na Responses API | Reescreva `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. O invólucro `innererror` desapareceu; os detalhes do filtro de conteúdo estão agora numa matriz de nível superior `content_filters` com `content_filter_results` (no plural) dentro de cada entrada. |
| Chamada HTTP direta para `/openai/deployments/.../chat/completions` devolve 404 | Antigo ponto final REST de Chat Completions | Reescreva o URL para `/openai/v1/responses`. Altere o corpo do pedido: `messages` → `input`, adicione `max_output_tokens` + `store: false`, remova `api-version` o parâmetro de consulta. Altere a análise da resposta: `choices[0].message.content` → `output[0].content[0].text` (nota: `output_text` é uma propriedade de conveniência do SDK, não consta do JSON REST em bruto). |

---

## Armadilhas

1. Se anteriormente usava Chat Completions para manter o estado da conversa, faça a gestão explícita do seu próprio estado com Responses.
2. Prefira `max_output_tokens` ao legado `max_tokens`.
3. Ao migrar para `gpt-5`, certifique-se de que `temperature` não está especificado ou está definido como `1`.
4. Substitua Chat `content[].type: "text"` por Responses `content[].type: "input_text"` para entradas do utilizador/e do sistema.
5. Para `text.format`, forneça um dicionário adequado (por exemplo, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), não uma cadeia de caracteres simples.
6. O parâmetro `seed` não é suportado em Responses; remova-o dos pedidos.
7. **Raciocínio**: Inclua apenas `reasoning` se o código original já o usava. Não o adicione `reasoning` a chamadas de API que não o tinham — muitos modelos sem raciocínio não suportam este parâmetro.
8. **`max_output_tokens` dimensionamento**: Para modelos de raciocínio (GPT-5-mini, GPT-5, série o), use `max_output_tokens=4096` ou mais — não 50–1000. O modelo usa tokens de raciocínio internamente antes de gerar a saída visível; limites demasiado baixos causam respostas truncadas ou vazias.
9. **Modelos da série o `max_completion_tokens`**: Se o código original usava `max_completion_tokens` (específico do Azure para modelos da série o), substitua por `max_output_tokens`. A Responses API não aceita `max_completion_tokens`.
10. **Modelos da série o `reasoning_effort`**: Se o código original usa `reasoning_effort` (baixo/médio/alto), migre para `reasoning={"effort": "<value>"}` na chamada à Responses API.
11. **Atraso na transmissão de modelos da série o**: Os modelos da série o executam raciocínio interno antes de gerar a saída. Ao transmitir, espere um atraso maior até ao primeiro `response.output_text.delta` evento. Isto é normal — o modelo está a raciocinar, não bloqueado.
9. **`_azure_ad_token_provider` desapareceu**: `AsyncOpenAI` / `OpenAI` não têm o atributo `_azure_ad_token_provider` . Os testes ou o código que acedam a este atributo falharão com `AttributeError`. O fornecedor de tokens é passado como `api_key` e não pode ser inspecionado no objeto cliente.
10. **Ficheiros / de referência**: Se o conjunto de testes usar testes com instantâneos, **todos os** ficheiros de instantâneos que contenham estruturas de transmissão de Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, etc.) têm de ser atualizados para a nova estrutura de Responses. É fácil não detetar isto, o que causa falhas nas asserções dos instantâneos.
11. **Caminho de monkeypatch de simulação**: O destino do monkeypatch muda de `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (ou `Responses.create` para chamadas síncronas). Usar o caminho antigo não produz qualquer efeito — a simulação não interceta as chamadas e os testes acedem à API real ou falham.
12. **`input` não `messages`**: As funções de simulação têm de ler `kwargs.get("input")` não `kwargs.get("messages")`. A Responses API usa `input` para o histórico da conversa.
13. **Nomenclatura das variáveis de ambiente**: O SDK Azure Identity usa `AZURE_CLIENT_ID` (não `AZURE_OPENAI_CLIENT_ID`) para `ManagedIdentityCredential(client_id=...)`. Altere o nome nos testes, `.env` ficheiros, definições da aplicação e infraestrutura Bicep/.
14. **`max_output_tokens` o mínimo é 16**: O Azure OpenAI rejeita valores inferiores a 16 com `400 integer_below_min_value`. Use `50` para testes rápidos, `1000`ou mais para produção. O antigo `max_tokens` não tinha esse mínimo.
15. **`tenant_id` para `AzureDeveloperCliCredential`**: Quando o recurso Azure OpenAI está noutro inquilino, **tem de** passá-lo `tenant_id` explicitamente — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Sem isso, a credencial usa silenciosamente o inquilino errado e devolve `401`.
16. **Os limites de taxa manifestam-se de forma diferente na transmissão**: Com Chat Completions, um erro 429 normalmente impedia o início da transmissão. Com a transmissão da Responses API, um erro 429 pode ocorrer **a meio da transmissão** — o iterador assíncrono gera uma exceção. Envolva sempre o ciclo de transmissão em `try/except` e envie uma linha JSON de erro para que o frontend a possa tratar corretamente.
17. **O tratamento de erros de transmissão é obrigatório para aplicações Web**: O padrão `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` é fundamental. Sem ele, o fluxo SSE/JSONL termina silenciosamente perante qualquer erro do lado do servidor e o frontend fica bloqueado.
18. **As definições das ferramentas têm de usar o formato achatado**: A Responses API espera `{"type": "function", "name": ..., "parameters": ...}` — não o formato aninhado de Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Este é o erro de migração mais comum no código de chamadas de funções.
19. **`pydantic_function_tool()` é incompatível**: O auxiliar `openai.pydantic_function_tool()` continua a gerar o formato aninhado antigo. Não o use com `responses.create()`. Defina os esquemas das ferramentas manualmente ou achate a saída.
20. **Os resultados das ferramentas usam `function_call_output`, não `role: tool`**: Depois de executar uma ferramenta, acrescente `{"type": "function_call_output", "call_id": ..., "output": ...}` — não `{"role": "tool", "tool_call_id": ..., "content": ...}`. Para o pedido da ferramenta do assistente, use `messages.extend(response.output)` — não um `{"role": "assistant", "tool_calls": [...]}` dicionário.
21. **`strict: true` exige `required` + `additionalProperties: false`**: Ao utilizar `strict: true` numa ferramenta, todas as propriedades têm de ser incluídas no `required` array e `additionalProperties` tem de ser `false`. A ausência de qualquer um dos dois causa um erro 400.
22. **Os IDs das chamadas de função têm prefixos específicos**: Ao fornecer exemplos few-shot `function_call` itens em `input`o `id` campo tem de começar por `fc_` e o `call_id` campo tem de começar por `call_` (por exemplo, `"id": "fc_example1", "call_id": "call_example1"`). Usar o prefixo antigo de Chat Completions `call_` para `id` é rejeitado.
23. **GitHub Models não suporta a Responses API**: Se a aplicação tiver um caminho de código de GitHub Models (`base_url` que aponte para `models.github.ai` ou `models.inference.ai.azure.com`), remova-o por completo. Não existe um caminho de migração — mude para Azure OpenAI, OpenAI ou um endpoint local compatível.
24. **A estrutura do corpo do erro do filtro de conteúdo foi alterada**: Os erros de Chat Completions utilizavam `error.body["innererror"]["content_filter_result"]` (singular)Os erros da Responses API utilizam `error.body["content_filters"][0]["content_filter_results"]` (plural, dentro de um array). A `innererror` chave já não existe. O código que acede diretamente a `innererror` irá gerar `KeyError` em tempo de execução — é fácil não detetar isto durante a migração, pois só se manifesta quando o filtro de conteúdo é efetivamente acionado. Procure sempre por `innererror` durante a migração.
25. **As chamadas HTTP diretas precisam de uma reescrita do URL e do corpo**: As aplicações que chamam diretamente a API REST do Azure OpenAI (através de `requests`, `httpx`, `aiohttp`) utilizando `/openai/deployments/{name}/chat/completions?api-version=...` têm de mudar para `/openai/v1/responses`. O corpo do pedido utiliza `input` em vez de `messages`, requer `max_output_tokens` e `store`, e o `api-version` parâmetro de consulta é removido. O texto do corpo da resposta encontra-se em `output[0].content[0].text` — **não** `output_text`, que é uma propriedade de conveniência do SDK que não está presente no JSON REST bruto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->