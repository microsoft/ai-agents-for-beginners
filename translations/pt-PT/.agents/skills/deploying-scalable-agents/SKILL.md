---
name: deploying-scalable-agents
license: MIT
---
# Implementar agentes escaláveis com o Microsoft Foundry

> Competência complementar para [Aula 16 – Implementar agentes escaláveis](../../../16-deploying-scalable-agents/README.md).
> Utilize-a para ajudar um formando a passar um agente do protótipo para uma implementação escalável e observável
> em produção. Fundamente todas as recomendações no conteúdo da aula e no
> bloco de notas executável; não invente APIs do Foundry.

## Acionadores

Ative esta competência quando um formando pretender:
- Implementar um agente no Microsoft Foundry como **agente alojado** e torná-lo versionado e/observável.
- Escolher entre padrões de implementação **alojados no cliente, como agente alojado e como fluxo de trabalho de agente** .
- Adicionar **encaminhamento de modelos**, **colocação de respostas em cache**, ou **concorrência limitada** para controlar a latência e os custos.
- Adicionar uma **barreira de avaliação** para impedir a disponibilização de uma versão deficiente do agente.
- Adicionar uma etapa de **aprovação humana no processo** para ações de alto risco.
- Instrumentar um agente com **rastreio do OpenTelemetry** para observabilidade em produção.
- **Testar superficialmente** um agente implementado como verificação rápida após a implementação.

## Modelo mental fundamental

Um agente de produção é, na sua maior parte, o esqueleto operacional *que envolve* o modelo (~80%),
e não o próprio modelo. Associe cada recomendação a uma destas preocupações:

| Preocupação | Protótipo → Produção |
|---------|------------------------|
| Alojamento | bloco de notas → serviço alojado com versões |
| Identidade | a sua `az login` → identidade gerida + RBAC com âmbito definido |
| Estado | em memória → thread externalizada/armazenamento de memória |
| Falhas | rastreamento de pilha → novas tentativas, alternativas, alertas |
| Custo | «alguns cêntimos» → monitorizado, encaminhado, colocado em cache e orçamentado |
| Qualidade | avaliação visual → barreira de avaliação automatizada |
| Confiança | aprovação sua → política + intervenção humana |

## Padrões de implementação (escolha um ou combine-os)

1. **Alojado no cliente** — o ciclo de raciocínio é executado no seu processo. Controlo máximo; é responsável pelo dimensionamento/e pelo estado.
2. **Agente alojado (Foundry Agent Service)** — o Foundry aloja o ciclo, armazena threads, aplica RBAC e segurança de conteúdo/e apresenta o agente no portal. Menos controlo, mas muito menos sobrecarga operacional.
3. **Fluxo de trabalho de agente** — vários agentes e/ferramentas compostos num grafo com ramificações, nós de aprovação e pontos de verificação persistentes.

## Ciclo de vida (o ciclo de implementação de um agente)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**A avaliação offline é uma barreira, não uma reflexão posterior** — uma versão não é disponibilizada
a menos que cumpra o limiar. A observabilidade online devolve as falhas reais
ao conjunto de testes offline.

## Alavancas de escalabilidade e custo (por ordem de prioridade)

1. **Dimensione corretamente o modelo** — utilize o modelo mais pequeno que passe a barreira de avaliação.
2. **Encaminhe com base na complexidade** — um modelo pequeno e/rápido para pedidos simples, um modelo grande para raciocínio efetivo (classificador próprio ou Foundry Model Router).
3. **Coloque em cache** — responda a pedidos quase duplicados sem recorrer ao modelo.
4. **Conceção sem estado + concorrência limitada** — externalize o estado; repita a tentativa com espera progressiva.

## Padrões fundamentais a reproduzir

Indique estes elementos do bloco de notas ao formando
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Processador de pedidos**: cache → encaminhar pela complexidade → intervalo de rastreio → executar → cache.
- **Barreira de avaliação**: avalie um conjunto de testes offline; devolva `pass_rate >= threshold` e implemente apenas se for verdadeiro.
- **Aprovação humana**: `@tool(approval_mode="always_require")` para ações como reembolsos de montante elevado.
- **Rastreio**: envolva cada pedido em `tracer.start_as_current_span(...)` e defina atributos como `routed.model`, `customer.id`.

## Testar superficialmente um agente implementado

Após a implementação, verifique se o ponto final responde efetivamente (uma implementação bem-sucedida pode continuar
sem resposta). Utilize a [Ação de teste de funcionamento de IA](https://github.com/marketplace/actions/ai-smoke-test)
através de [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
com o catálogo em [`tests/`](../../../tests/README.md). O executor envia por POST cada
pedido para `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
e verifica o texto da resposta. Utilize **Foundry Agent Consumer** no agente, ou
no projeto para vários agentes. Peça um token para o público do Foundry.

Encadeie as barreiras: **teste de funcionamento** (acessível/a responder, em cada implementação) → **avaliação
offline** (suficientemente boa para ser disponibilizada, antes da promoção) → **avaliação online** (como
está a funcionar em condições reais, de forma contínua).

## Controlos empresariais

- **RBAC**: atribua a cada agente alojado uma identidade gerida com o mínimo de privilégios.
- **MCP em produção**: trate cada servidor MCP como um limite não fiável — fixe a versão, defina o âmbito da identidade, valide os resultados, limite a taxa e nunca exponha segredos.

## Guardrails para o assistente

- Prefira o padrão canónico `FoundryChatClient(...)` + `provider.as_agent(...)` utilizado ao longo do curso.
- Não prometa resultados em tempo real no Azure que não tenha verificado; recomende o fluxo de trabalho de teste de funcionamento para confirmar uma implementação.
- Associe as recomendações de avaliação e de custos: a avaliação define o nível mínimo de qualidade; o encaminhamento e/a colocação em cache mantêm os custos próximos desse nível.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->