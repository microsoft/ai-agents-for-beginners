---
name: deploying-scalable-agents
license: MIT
---
# Implantando agentes escaláveis com o Microsoft Foundry

> Habilidade complementar para [Lição 16 – Implantando agentes escaláveis](../../../16-deploying-scalable-agents/README.md).
> Use-a para ajudar um aprendiz a levar um agente do protótipo a uma implantação escalável e observável
> em produção. Fundamente todas as recomendações no conteúdo da lição e
> no notebook executável; não invente APIs do Foundry.

## Gatilhos

Ative esta habilidade quando um aprendiz quiser:
- Implantar um agente no Microsoft Foundry como **agente hospedado** e torná-lo versionado/observável.
- Escolher entre padrões de implantação **hospedado no cliente, agente hospedado e fluxo de trabalho de agente**.
- Adicionar **roteamento de modelos**, **cache de respostas** ou **concorrência limitada** para controlar a latência e o custo.
- Adicionar um **gate de avaliação** para impedir que uma versão ruim do agente seja lançada.
- Adicionar uma etapa de **aprovação humana no loop** para ações de alto risco.
- Instrumentar um agente com rastreamento do **OpenTelemetry** para observabilidade em produção.
- **Testar rapidamente** um agente implantado como um gate rápido pós-implantação.

## Modelo mental central

Um agente de produção é, em sua maior parte, o esqueleto operacional *em torno* do modelo (~80%),
não o próprio modelo. Mapeie cada recomendação para uma destas preocupações:

| Preocupação | Protótipo → Produção |
|---------|------------------------|
| Hospedagem | notebook → serviço hospedado com controle de versões |
| Identidade | seu `az login` → identidade gerenciada + RBAC com escopo definido |
| Estado | em memória → armazenamento externo de threads/memória |
| Falhas | rastreamento de pilha → novas tentativas, alternativas, alertas |
| Custo | "alguns centavos" → monitorado, roteado, armazenado em cache, orçado |
| Qualidade | avaliação visual → gate de avaliação automatizado |
| Confiança | você aprova → política + humano no loop |

## Padrões de implantação (escolha um ou combine)

1. **Hospedado no cliente** — o loop de raciocínio é executado no seu processo. Controle máximo; você é responsável pelo dimensionamento/estado.
2. **Agente hospedado (Foundry Agent Service)** — o Foundry hospeda o loop, armazena threads, aplica RBAC/segurança de conteúdo e exibe o agente no portal. Menos controle, muito menos carga operacional.
3. **Fluxo de trabalho de agente** — vários agentes/ferramentas compostos em um grafo com ramificações, nós de aprovação e pontos de verificação duráveis.

## Ciclo de vida (o ciclo que coloca um agente em produção)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**A avaliação offline é um gate, não algo a ser deixado para depois** — uma versão não é lançada
a menos que atinja o limite. A observabilidade online alimenta o conjunto de testes offline
com falhas reais.

## Alavancas de escala e custo (em ordem de prioridade)

1. **Dimensione corretamente o modelo** — use o menor modelo que passe pelo gate de avaliação.
2. **Roteie por complexidade** — modelo pequeno/rápido para solicitações simples, modelo grande para raciocínio de fato (classificador próprio ou Foundry Model Router).
3. **Use cache** — atenda solicitações quase idênticas sem chamar um modelo.
4. **Projeto sem estado + concorrência limitada** — externalize o estado; tente novamente com espera progressiva.

## Principais padrões a reproduzir

Indique ao aprendiz estes itens do notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Manipulador de solicitações**: cache → roteamento por complexidade → intervalo de rastreamento → execução → cache.
- **Gate de avaliação**: avalie um conjunto de testes offline; retorne `pass_rate >= threshold` e implante somente se for verdadeiro.
- **Aprovação humana**: `@tool(approval_mode="always_require")` para ações como reembolsos de alto valor.
- **Rastreamento**: envolva cada solicitação em `tracer.start_as_current_span(...)` e defina atributos como `routed.model`, `customer.id`.

## Teste rápido de um agente implantado

Após a implantação, verifique se o endpoint realmente responde (uma implantação verde ainda pode
não responder). Use a ação [Teste de fumaça de IA](https://github.com/marketplace/actions/ai-smoke-test)
por meio de [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
com o catálogo em [`tests/`](../../../tests/README.md). O executor envia por POST cada
prompt para `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
e verifica o texto da resposta. Use **Foundry Agent Consumer** no agente ou
no projeto para vários agentes. Solicite um token para o público-alvo do Foundry.

Organize os gates em camadas: **teste de fumaça** (acessível/respondendo, em toda implantação) → **avaliação
offline** (bom o suficiente para lançamento, antes da promoção) → **avaliação online** (como
está se saindo no mundo real, continuamente).

## Controles empresariais

- **RBAC**: dê a cada agente hospedado uma identidade gerenciada com o mínimo de privilégios.
- **MCP em produção**: trate cada servidor MCP como um limite não confiável — fixe a versão, defina o escopo da identidade, valide as saídas, limite a taxa e nunca exponha segredos.

## Guardrails para o assistente

- Prefira o padrão canônico `FoundryChatClient(...)` + `provider.as_agent(...)` usado em todo o curso.
- Não prometa resultados do Azure em tempo real que você não verificou; recomende o fluxo de trabalho de teste de fumaça para confirmar uma implantação.
- Mantenha as orientações sobre avaliação e custo vinculadas: a avaliação define o nível mínimo de qualidade, e o roteamento/cache mantém o custo próximo desse nível.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->