# Testes de fumaça de agentes

Esta pasta contém **catálogos de testes de fumaça** para os agentes que você cria no curso.
Um teste de fumaça é uma verificação rápida e de baixo custo para confirmar que um **agente hospedado implantado no Microsoft Foundry
agente** está acessível, respondendo e seguindo as expectativas mais básicas do prompt
. É uma primeira etapa de verificação — não substitui o pipeline completo de avaliação
que você aprende na [Lição 10](../10-ai-agents-production/README.md) e
[Lição 16](../16-deploying-scalable-agents/README.md).

Os catálogos são consumidos pela [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action por meio do [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
fluxo de trabalho.

## Como executar

1. **Implante o agente da lição** no Microsoft Foundry como agente hospedado (consulte
   a Lição 16 para ver o fluxo de implantação). Observe o **nome do agente** e o
   **endpoint do projeto do Foundry**.
2. Adicione estes segredos do repositório (Configurações → Segredos e variáveis → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. A identidade federada
   invoca apenas o agente implantado; atribua a função **Foundry Agent Consumer**
   no escopo do agente ou no escopo do projeto, se testar vários agentes. Ela não
   precisa da função **Foundry User** . Consulte [RBAC do Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na guia **Actions** , execute **Testar agentes hospedados** e escolha o
   `tests_file` correspondente à lição; em seguida, forneça o `agent_name` correspondente e
   `project_endpoint`.

## Catálogo → lição → nome do agente

| Catálogo | Lição | Implantar agente como |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introdução aos agentes de IA](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Uso de ferramentas](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG agêntico](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implantação de agentes escaláveis](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Quais lições têm testes de fumaça?

Os testes de fumaça se aplicam às lições em que você **implanta um agente** cujas respostas em texto podem
ser verificadas em relação a conteúdo conhecido. Lições que são conceituais, executadas apenas localmente
ou produzem conteúdo criativo não determinístico são intencionalmente excluídas:

- **Lição 17 (Criando agentes de IA locais)** é executada inteiramente na sua estação de trabalho com
  Foundry Local e não **expõe** um endpoint Foundry Responses, então esta
  ação não se aplica. Valide-a executando o notebook localmente.
- Lições sobre padrões de design e teoria (02, 03, 06, 07, 09, 12) não incluem um único
  agente implantável para teste de fumaça.

## Esquema do catálogo (referência rápida)

Cada catálogo é um documento JSON com um `tests` array de nível superior. Cada entrada envia uma solicitação POST
com um prompt e verifica a resposta:

| Campo | Significado |
|-------|---------|
| `id` | Identificador de etapa exclusivo exibido no log. |
| `description` | Finalidade descrita em linguagem simples. |
| `prompt` | A mensagem enviada ao agente. |
| `assertions.status` | Status HTTP esperado (padrão 200). |
| `assertions.contains_any` | Passa se a resposta contiver qualquer uma destas substrings. |
| `assertions.contains_all` | Passa se a resposta contiver todas estas substrings. |
| `assertions.contains_none` | Passa se a resposta não contiver nenhuma destas substrings. |
| `save_response_id_as` | Armazena o ID da resposta para uma etapa posterior com várias interações. |
| `use_previous_response_id` | Envia esta interação encadeada a um ID de resposta salvo. |

As verificações de substring não diferenciam maiúsculas de minúsculas. Consulte a
[documentação da ação](https://github.com/marketplace/actions/ai-smoke-test) para
ver o esquema completo, incluindo recursos de conversa gerenciados pelo Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->