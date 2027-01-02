# Testes smoke de agentes

## Verificações de regressão do executor de notebooks

Execute `python -m unittest discover -s tests -p test_validate_notebooks.py` com
PowerShell (`pwsh`) no PATH. Essas verificações offline usam um interpretador simulado e
notebooks temporários; elas não executam células de notebooks, usam credenciais do Azure,
nem exigem dependências do curso. Elas verificam se a execução exige confiança e seleção explícitas, enquanto
o executor nunca inicia o Python. A execução de notebooks ao vivo `-List` é
separada e exige revisar o executor e os notebooks selecionados primeiro; consulte
o [guia de validação](../.agents/skills/testing-course-samples/SKILL.md).

## Testes smoke em agentes hospedados

Esta pasta contém **catálogos de testes smoke** para os agentes que você cria no curso.
Um teste smoke é uma verificação rápida e de baixo custo para confirmar que um **agente hospedado do Microsoft Foundry
agente** está acessível, respondendo e seguindo as expectativas mais básicas do prompt
É uma primeira etapa — não substitui o pipeline completo de avaliação
que você aprenderá na [Lição 10](../10-ai-agents-production/README.md) e na
[Lição 16](../16-deploying-scalable-agents/README.md).

Os catálogos são consumidos pela [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action por meio do [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Como executar

1. **Implante o agente da lição** no Microsoft Foundry como agente hospedado (consulte
   a Lição 16 para ver o fluxo de implantação). Anote o **nome do agente** e o seu
   **endpoint do projeto Foundry**.
2. Adicione estes segredos ao repositório (Configurações → Segredos e variáveis → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. A identidade federada
   só invoca o agente implantado; atribua a função **Foundry Agent Consumer**
   no escopo do agente ou do projeto se testar vários agentes. Ela não
   precisa da função **Foundry User** . Consulte [RBAC do Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na guia **Actions** execute **Smoke-test hosted agents** e selecione o
   `tests_file` da lição e, em seguida, informe o correspondente `agent_name` e o
   `project_endpoint`.

## Catálogo → lição → nome do agente

| Catálogo | Lição | Implantar agente como |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introdução aos agentes de IA](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Uso de ferramentas](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG agêntico](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implantação de agentes escaláveis](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Quais lições têm testes smoke?

Os testes smoke se aplicam às lições em que você **implanta um agente** cujas respostas em texto podem
ser verificadas com base em conteúdo conhecido. Lições conceituais, executadas apenas localmente
ou que produzem resultados criativos não determinísticos são intencionalmente excluídas:

- **Lição 17 (Criando agentes de IA locais)** é executada inteiramente na sua estação de trabalho com
  Foundry Local e não **expõe** um endpoint de Foundry Responses, portanto esta
  ação não se aplica. Valide-a executando o notebook localmente.
- Lições sobre padrões de projeto e teoria (02, 03, 06, 07, 09, 12) não incluem um único agente
  implantável para testar com smoke tests.

## Esquema do catálogo (referência rápida)

Cada catálogo é um documento JSON com um `tests` array no nível superior. Cada entrada envia uma solicitação POST com
um prompt e verifica a resposta:

| Campo | Significado |
|-------|---------|
| `id` | Identificador exclusivo da etapa, exibido no registro. |
| `description` | Finalidade em linguagem simples. |
| `prompt` | A mensagem enviada ao agente. |
| `assertions.status` | Status HTTP esperado (padrão 200). |
| `assertions.contains_any` | Aprovado se a resposta contiver qualquer uma destas substrings. |
| `assertions.contains_all` | Aprovado se a resposta contiver todas estas substrings. |
| `assertions.contains_none` | Aprovado se a resposta não contiver nenhuma destas substrings. |
| `save_response_id_as` | Armazena o ID da resposta para uma etapa posterior com várias interações. |
| `use_previous_response_id` | Envia esta interação encadeada a um ID de resposta salvo. |

As verificações são buscas de substrings que não diferenciam maiúsculas de minúsculas. Consulte a
[documentação da action](https://github.com/marketplace/actions/ai-smoke-test) para ver
o esquema completo, incluindo recursos de conversa gerenciados pelo Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->