---
name: deploying-scalable-agents
license: MIT
---
# Implantação de agentes escaláveis com o Microsoft Foundry

> Skill complementar para [Lição 16 – Implantação de agentes escaláveis](../../../16-deploying-scalable-agents/README.md).
> Use-a para ajudar um aluno a levar um agente do protótipo a uma implantação escalável e observável
> em produção. Fundamente cada recomendação no conteúdo da lição e no
> notebook executável; não invente APIs do Foundry.

## Acionadores

Ative esta skill quando um aluno quiser:
- Implantar um agente no Microsoft Foundry como um **agente hospedado** e torná-lo versionado e/observável.
- Escolher entre padrões de implantação **hospedado pelo cliente, agente hospedado e fluxo de trabalho de agente** .
- Adicionar **roteamento de modelos**, **cache de respostas**, ou **concorrência limitada** para controlar a latência e os custos.
- Adicionar uma **etapa de avaliação** para impedir que uma versão ruim do agente seja lançada.
- Adicionar uma **etapa de aprovação com intervenção humana** para ações de alto risco.
- Instrumentar um agente com rastreamento do **OpenTelemetry** para observabilidade em produção.
- **Testar rapidamente** um agente implantado como uma verificação ágil após a implantação.

## Modelo mental fundamental

Um agente de produção é, em grande parte, o esqueleto operacional *em torno* do modelo (~80%),
e não o próprio modelo. Relacione cada recomendação a uma destas preocupações:

| Preocupação | Protótipo → Produção |
|---------|------------------------|
| Hospedagem | notebook → serviço hospedado e versionado |
| Identidade | suas `az login` → identidade gerenciada + RBAC com escopo definido |
| Estado | em memória → thread externalizada/armazenamento de memória |
| Falhas | rastreamento de pilha → novas tentativas, alternativas, alertas |
| Custo | “alguns centavos” → monitorado, roteado, armazenado em cache, orçado |
| Qualidade | avaliação visual → etapa de avaliação automatizada |
| Confiança | você aprova → política + intervenção humana |

## Padrões de implantação (escolha um ou combine vários)

1. **Hospedado pelo cliente** — o ciclo de raciocínio é executado no seu processo. Controle máximo; você é responsável pelo dimensionamento/e pelo estado.
2. **Agente hospedado (Foundry Agent Service)** — o Foundry hospeda o ciclo, armazena threads e aplica RBAC,/segurança de conteúdo e exibe o agente no portal. Menos controle, muito menos carga operacional.
3. **Fluxo de trabalho de agente** — vários agentes e/ferramentas compostos em um grafo com ramificações, nós de aprovação e pontos de verificação duráveis.

## Ciclo de vida (o ciclo de lançamento de um agente)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**A avaliação offline é uma etapa obrigatória, não algo a ser considerado depois** — uma versão não é lançada
a menos que atinja o limite. A observabilidade online envia falhas reais de volta
ao conjunto de testes offline.

## Alavancas de escalabilidade e custo (em ordem de prioridade)

1. **Dimensione o modelo corretamente** — use o menor modelo que passe pela etapa de avaliação.
2. **Roteie de acordo com a complexidade** — um modelo pequeno e/rápido para solicitações simples, um modelo grande para raciocínio de fato (classificador próprio ou Foundry Model Router).
3. **Armazenamento em cache** — atenda solicitações quase duplicadas sem chamar um modelo.
4. **Design sem estado + concorrência limitada** — externalize o estado; tente novamente com espera crescente.

## Padrões principais a reproduzir

Aponte o aluno para estes padrões no notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Manipulador de solicitações**: cache → roteie pela complexidade → trecho de rastreamento → execute → cache.
- **Etapa de avaliação**: avalie um conjunto de testes offline; retorne `pass_rate >= threshold` e implante somente se for verdadeiro.
- **Aprovação humana**: `@tool(approval_mode="always_require")` para ações como reembolsos de alto valor.
- **Rastreamento**: envolva cada solicitação em `tracer.start_as_current_span(...)` e defina atributos como `routed.model`, `customer.id`.

## Teste rápido de um agente implantado

Após a implantação, verifique se o endpoint realmente responde (uma implantação verde ainda pode ficar
silenciosa). Use a [ação AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
por meio de [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
com o catálogo em [`tests/`](../../../tests/README.md). O executor envia cada
prompt para `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
e verifica o texto da resposta. Use **Foundry Agent Consumer** no agente ou
no projeto para vários agentes. Solicite um token para o público do Foundry.

Combine as etapas de verificação: **teste de fumaça** (acessível/respondendo; em cada implantação,) → **avaliação
offline** (bom o suficiente para lançar, antes da promoção) → **avaliação online** (como
está se saindo em produção, de forma contínua).

## Controles corporativos

- **RBAC**: atribua a cada agente hospedado uma identidade gerenciada com o mínimo de privilégios.
- **MCP em produção**: trate cada servidor MCP como um limite não confiável — fixe a versão, restrinja o escopo da identidade, valide as saídas, limite a taxa de solicitações e nunca exponha segredos.

## Proteções para o assistente

- Prefira o padrão canônico `FoundryChatClient(...)` + `provider.as_agent(...)` usado ao longo do curso.
- Não prometa resultados em tempo real no Azure que você não tenha verificado; recomende o fluxo de trabalho de teste de fumaça para confirmar uma implantação.
- Mantenha as recomendações sobre avaliação e custo vinculadas: a avaliação define o patamar mínimo de qualidade; o roteamento e/o cache mantêm o custo próximo desse patamar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->