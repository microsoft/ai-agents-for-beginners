# Testes de verificação rápida de agentes

## Verificações de regressão do executor de notebooks

Execute `python -m unittest discover -s tests -p test_validate_notebooks.py` com
o PowerShell (`pwsh`) no PATH. Estas verificações offline utilizam um interpretador simulado e
notebooks temporários; não executam células de notebooks, não utilizam credenciais do Azure
nem requerem dependências do curso. Verificam que a execução exige confiança e seleção explícitas, enquanto
nunca inicia o Python. A execução de notebooks em direto `-List` é independente e exige que reveja primeiro o executor e os notebooks selecionados; consulte
o
guia de validação [guia de validação](../.agents/skills/testing-course-samples/SKILL.md).

## Testes de verificação rápida de agentes alojados

Esta pasta contém **catálogos de testes de verificação rápida** para os agentes que cria no curso.
Um teste de verificação rápida é uma verificação simples e rápida de que um **agente alojado do Microsoft Foundry
agente** está acessível, responde e segue as instruções mais básicas do pedido
que lhe é enviado. É uma primeira etapa — não substitui o processo de avaliação completo
que aprende na [Lição 10](../10-ai-agents-production/README.md) e na
[Lição 16](../16-deploying-scalable-agents/README.md).

Os catálogos são utilizados pela [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action através do [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
fluxo de trabalho.

## Como executar

1. **Implemente o agente da lição** no Microsoft Foundry como agente alojado (consulte
   a Lição 16 para obter o fluxo de trabalho de implementação). Anote o **nome do agente** e o ponto final do seu
   **projeto do Foundry**.
2. Adicione estes segredos do repositório (Definições → Segredos e variáveis → Ações):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`A identidade federada
   apenas invoca o agente implementado; atribua a função **Foundry Agent Consumer**
   ao âmbito do agente, ou ao âmbito do projeto se testar vários agentes. Não
   precisa da função **Foundry User** . Consulte [RBAC do Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. No separador **Ações** execute **Testar agentes alojados** e escolha a
   `tests_file` correspondente à lição `agent_name` e
   `project_endpoint`.

## Catálogo → lição → nome do agente

| Catálogo | Lição | Implementar agente como |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introdução aos agentes de IA](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Utilização de ferramentas](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG agentic](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implementar agentes escaláveis](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Que lições têm testes de verificação rápida?

Os testes de verificação rápida aplicam-se às lições em que **implementa um agente** cujas respostas de texto podem ser
validadas com base em conteúdo conhecido. As lições que são conceptuais, que só são executadas localmente
ou que produzem resultados criativos não determinísticos são intencionalmente excluídas:

- **Lição 17 (Criar agentes de IA locais)** é executada inteiramente no seu computador com
  Foundry Local e **não** expõe um ponto final Foundry Responses, pelo que esta
  ação não se aplica. Valide-a executando o notebook localmente.
- As lições sobre padrões de conceção e teoria (02, 03, 06, 07, 09, 12) não incluem um único agente
  implementável para testar.

## Esquema do catálogo (referência rápida)

Cada catálogo é um documento JSON com um `tests` array de nível superior. Cada entrada envia um POST
com um pedido e valida a resposta:

| Campo | Significado |
|-------|---------|
| `id` | Identificador único da etapa apresentado no registo. |
| `description` | Finalidade legível por pessoas. |
| `prompt` | A mensagem enviada ao agente. |
| `assertions.status` | Código de estado HTTP esperado (predefinição: 200). |
| `assertions.contains_any` | Aprovação se a resposta contiver qualquer uma destas cadeias de texto. |
| `assertions.contains_all` | Aprovação se a resposta contiver todas estas cadeias de texto. |
| `assertions.contains_none` | Aprovação se a resposta não contiver nenhuma destas cadeias de texto. |
| `save_response_id_as` | Guarda o ID da resposta para uma etapa posterior com várias interações. |
| `use_previous_response_id` | Envia esta interação encadeada a um ID de resposta guardado. |

As validações de cadeias de texto não diferenciam maiúsculas de minúsculas. Consulte a
[documentação da ação](https://github.com/marketplace/actions/ai-smoke-test) para obter
o esquema completo, incluindo os recursos de conversação geridos pelo Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->