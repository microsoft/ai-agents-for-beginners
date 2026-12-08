# Testes rápidos de agentes

Esta pasta contém **catálogos de testes rápidos** para os agentes que criar durante o curso.
Um teste rápido é uma verificação simples e rápida de que um **implementado e alojado no Microsoft Foundry
agente** está acessível, responde e segue as instruções mais básicas do prompt
esperadas. É uma primeira verificação — não substitui o pipeline de avaliação
que aprende na [Lição 10](../10-ai-agents-production/README.md) e na
[Lição 16](../16-deploying-scalable-agents/README.md).

Os catálogos são utilizados pela [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action através do [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
fluxo de trabalho.

## Como executar

1. **Implemente o agente da lição** no Microsoft Foundry como agente alojado (consulte
   a Lição 16 para obter informações sobre o fluxo de trabalho de implementação). Anote o **nome do agente** e o
   **ponto final do projeto Foundry**.
2. Adicione estes segredos do repositório (Definições → Segredos e variáveis → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. A identidade federada
   apenas invoca o agente implementado; atribua a função **Foundry Agent Consumer**
   ao âmbito do agente ou ao âmbito do projeto, se testar vários agentes. Não
   precisa da função de **Foundry User** . Consulte [RBAC do Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. No separador **Actions** , execute **Testar agentes alojados** e escolha o
   `tests_file` correspondente à lição e, em seguida, forneça o `agent_name` correspondente e o
   `project_endpoint`.

## Catálogo → lição → nome do agente

| Catálogo | Lição | Implementar agente como |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introdução aos agentes de IA](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Utilização de ferramentas](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG agêntica](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implementação de agentes escaláveis](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Que lições têm testes rápidos?

Os testes rápidos aplicam-se às lições em que **implementa um agente** cujas respostas de texto podem ser
comparadas com conteúdos conhecidos. As lições que são conceptuais, que são executadas apenas localmente
ou que produzem resultados criativos não determinísticos são intencionalmente excluídas:

- **Lição 17 (Criar agentes de IA locais)** é executada inteiramente no seu computador com o
  Foundry Local e não **expõe** um ponto final de Responses do Foundry, pelo que esta
  ação não se aplica. Valide-a executando o notebook localmente.
- As lições sobre padrões de conceção e teoria (02, 03, 06, 07, 09, 12) não incluem um único agente
  implementável para testar.

## Esquema do catálogo (referência rápida)

Cada catálogo é um documento JSON com um `tests` array na raiz. Cada entrada envia um POST com
um prompt e valida a resposta:

| Campo | Significado |
|-------|---------|
| `id` | Identificador único da etapa, apresentado no registo. |
| `description` | Finalidade legível por pessoas. |
| `prompt` | A mensagem enviada ao agente. |
| `assertions.status` | Estado HTTP esperado (predefinição: 200). |
| `assertions.contains_any` | Aprovado se a resposta contiver qualquer uma destas subcadeias. |
| `assertions.contains_all` | Aprovado se a resposta contiver todas estas subcadeias. |
| `assertions.contains_none` | Aprovado se a resposta não contiver nenhuma destas subcadeias. |
| `save_response_id_as` | Guarda o ID da resposta para uma etapa posterior com vários turnos. |
| `use_previous_response_id` | Envia este turno encadeado a um ID de resposta guardado. |

As validações de subcadeias não diferenciam maiúsculas de minúsculas. Consulte a
[documentação da ação](https://github.com/marketplace/actions/ai-smoke-test) para obter
o esquema completo, incluindo os recursos de conversação geridos pelo Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->