# Criar um agente no Microsoft Foundry

Neste exercício, vai criar um agente de prompt num projeto do Microsoft Foundry e testá-lo com informações fictícias sobre voos. O Foundry guarda uma versão do modelo, as instruções e as ferramentas e, em seguida, executa o ciclo do agente de prompt quando o invoca. Este exercício não estabelece ligação a uma companhia aérea real nem reserva voos.

## Pré-requisitos

- Uma subscrição do Azure e um projeto do Microsoft Foundry com um modelo de chat implementado.
- A função **Foundry User** no projeto. Siga [Configuração do curso](../00-course-setup/README.md) para iniciar sessão e verificar o acesso.
- Uma implementação de modelo disponível na região do seu projeto. As chamadas ao modelo podem implicar custos.

## Criar um agente de prompt

1. Abra [Microsoft Foundry](https://ai.azure.com) e selecione o seu projeto.
2. Na página inicial do projeto, em **Criar um agente**, selecione **Criar um agente**.
3. Introduza um nome exclusivo para o agente, como `flight-assistant-demo`.
4. Escolha um modelo implementado.
5. Adicione instruções como:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Selecione **Criar** para abrir o ambiente de teste do agente. Reveja e guarde a definição do agente, se tal lhe for pedido.

## Testar uma conversa com várias interações

1. Pergunte: `What time does Northstar 204 depart?`
2. Faça uma pergunta de seguimento: `Which cities does it connect?`
3. Confirme que o agente responde com base nas instruções fictícias e compreende a pergunta de seguimento na mesma conversa.

O agente não tem dados de voos em tempo real. As respostas demonstram o comportamento de um agente de prompt baseado em instruções; não são informações de viagem.

## Experimentar a pré-visualização do harness do Microsoft Copilot

O harness do Microsoft Copilot é um ambiente de execução opcional para um **novo agente de prompt**, e não um tipo de agente separado. Para o experimentar no portal, crie outro agente de prompt e selecione **Utilizar o harness do Microsoft Copilot** durante a criação. Na pré-visualização atual, não é possível mudar um agente existente para este ambiente de execução.

O projeto tem de estar numa região suportada e ter um modelo que suporte raciocínio e chamadas a ferramentas. A pré-visualização ativa por predefinição ferramentas de espaço de trabalho isoladas, sujeitas às políticas do serviço e da organização. Teste com dados fictícios, consulte as limitações da pré-visualização no [guia do harness do Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)e não utilize esta pré-visualização em cargas de trabalho de produção.

Para o percurso do SDK, consulte o exemplo executável de [harness de agente de prompt](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Este cria um agente com um nome exclusivo, invoca-o através de um endpoint Responses específico do agente e remove a conversa e o agente.

## Escolher um agente alojado quando precisar do seu próprio código

Um agente alojado segue um percurso de implementação diferente: fornece o código e a framework da aplicação, e o Foundry executa o serviço resultante. A implementação requer permissões adicionais no projeto e configuração do serviço; uma definição de agente de prompt ou um local `ResponsesHostServer` por si só não implementa código.

Siga o [guia de início rápido atual para agentes alojados](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e o respetivo [exemplo de Responses do Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Este documenta as permissões do projeto, os pré-requisitos do modelo e do rastreio, a implementação, a invocação e a limpeza. Para saber a diferença entre agentes locais de framework e agentes implementados, consulte [Lição 16](../16-deploying-scalable-agents/README.md).

## Limpeza

Elimine apenas o agente de demonstração que criou, caso já não precise dele. Mantenha o projeto partilhado e a implementação do modelo se forem utilizados por outras lições ou por outros formandos. O exemplo do harness do SDK remove automaticamente a versão e a conversa que criou.

## Leitura adicional

- [Criar um agente de prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agentes de prompt no Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Utilizar o harness do Microsoft Copilot com agentes de prompt (pré-visualização)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Implementar um agente alojado](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Controlo de acesso baseado em funções do Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->