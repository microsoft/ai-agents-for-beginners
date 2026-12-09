---
name: deploying-scalable-agents
license: MIT
---
# Implementar agentes escaláveis com Microsoft Foundry

> Competência complementar para a [Lição 16 – Implementar agentes escaláveis](../../../16-deploying-scalable-agents/README.md).
> Utilize-a para ajudar um formando a passar um agente do protótipo para uma implementação
> de produção escalável e observável. Fundamente todas as recomendações no conteúdo da lição e
> no notebook executável; não invente APIs do Foundry.

## Acionadores

Ative esta competência quando um formando pretender:
- Implementar um agente no Microsoft Foundry como **agente alojado** e torná-lo versionado/observável.
- Escolher entre padrões de implementação **alojados no cliente, agente alojado e fluxo de trabalho de agente**.
- Adicionar **encaminhamento de modelos**, **cache de respostas** ou **concorrência limitada** para controlar a latência e os custos.
- Adicionar uma **barreira de avaliação** para impedir a implementação de uma versão deficiente do agente.
- Adicionar uma etapa de **aprovação com intervenção humana** para ações de alto risco.
- Instrumentar um agente com rastreio **OpenTelemetry** para observabilidade em produção.
- **Testar rapidamente** um agente implementado como verificação rápida após a implementação.

## Modelo mental essencial

Um agente de produção é, na sua maioria, o esqueleto operacional *em torno* do modelo (~80%),
não o próprio modelo. Relacione cada recomendação com uma destas preocupações:

| Preocupação | Protótipo → Produção |
|---------|------------------------|
| Alojamento | notebook → serviço alojado com versões |
| Identidade | o seu `az login` → identidade gerida + RBAC com âmbito definido |
| Estado | em memória → armazenamento externo de threads/memória |
| Falhas | traceback → novas tentativas, alternativas, alertas |
| Custo | "alguns cêntimos" → monitorizado, encaminhado, armazenado em cache, orçamentado |
| Qualidade | avaliação a olho → barreira de avaliação automatizada |
| Confiança | aprovação por si → política + intervenção humana |

## Padrões de implementação (escolha um ou combine-os)

1. **Alojado no cliente** — o ciclo de raciocínio é executado no seu processo. Controlo máximo; é responsável pela escalabilidade/estado.
2. **Agente alojado (Foundry Agent Service)** — o Foundry aloja o ciclo, armazena threads, aplica RBAC/segurança de conteúdo e apresenta o agente no portal. Menos controlo, muito menos encargos operacionais.
3. **Fluxo de trabalho de agente** — vários agentes/ferramentas compostos num grafo com ramificações, nós de aprovação e pontos de controlo persistentes.

## Ciclo de vida (o ciclo que põe um agente em produção)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**A avaliação offline é uma barreira, não algo a fazer depois** — uma versão não é implementada
a menos que ultrapasse o limiar. A observabilidade online fornece as falhas reais
ao conjunto de testes offline.

## Alavancas de escalabilidade e custo (por ordem de prioridade)

1. **Dimensione corretamente o modelo** — utilize o modelo mais pequeno que ultrapasse a barreira de avaliação.
2. **Encaminhe por complexidade** — modelo pequeno/rápido para pedidos simples, modelo grande para raciocínio real (classificador próprio ou Foundry Model Router).
3. **Utilize cache** — responda a pedidos quase duplicados sem chamar um modelo.
4. **Conceção sem estado + concorrência limitada** — externalize o estado; volte a tentar com espera progressiva.

## Padrões principais a reproduzir

Indique ao formando estes elementos do notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Processador de pedidos**: cache → encaminhar por complexidade → intervalo de rastreio → executar → cache.
- **Barreira de avaliação**: avaliar um conjunto de testes offline; devolver `pass_rate >= threshold` e implementar apenas se for verdadeiro.
- **Aprovação humana**: `@tool(approval_mode="always_require")` para ações como reembolsos avultados.
- **Rastreio**: envolver cada pedido em `tracer.start_as_current_span(...)` e definir atributos como `routed.model`, `customer.id`.

## Testes rápidos de um agente implementado

Após a implementação, confirme que o ponto final responde efetivamente (uma implementação bem-sucedida pode continuar
sem resposta). Utilize a ação [Teste de Fumo de IA](https://github.com/marketplace/actions/ai-smoke-test)
através de [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
com o catálogo em [`tests/`](../../../tests/README.md). O executor envia por POST cada
pedido para `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
e verifica o texto da resposta. Utilize **Foundry Agent Consumer** no agente ou
no projeto para vários agentes. Peça um token destinado ao público do Foundry.

Encadeie as barreiras: **teste rápido** (acessível/responde, em cada implementação) → **avaliação
offline** (suficientemente bom para implementar, antes da promoção) → **avaliação online** (como
está a funcionar em produção real, continuamente).

## Controlos empresariais

- **RBAC**: atribua a cada agente alojado uma identidade gerida com o mínimo de privilégios.
- **MCP em produção**: trate cada servidor MCP como um limite não fiável — fixe a versão, limite o âmbito da identidade, valide os resultados, limite a frequência dos pedidos e nunca exponha segredos.

## Salvaguardas para o assistente

- Prefira o padrão canónico `FoundryChatClient(...)` + `provider.as_agent(...)` utilizado em todo o curso.
- Não prometa resultados do Azure em tempo real que não tenha verificado; recomende o fluxo de trabalho de teste rápido para confirmar uma implementação.
- Mantenha as recomendações sobre avaliação e custos interligadas: a avaliação define o nível mínimo de qualidade e o encaminhamento/cache mantêm os custos próximos desse nível.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->