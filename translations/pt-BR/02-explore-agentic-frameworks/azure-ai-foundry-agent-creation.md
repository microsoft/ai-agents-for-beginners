# Criar um agente no Microsoft Foundry

Neste exercício, você criará um agente de prompt em um projeto do Microsoft Foundry e o testará com informações fictícias sobre voos. O Foundry armazena uma versão do modelo, as instruções e as ferramentas e, em seguida, executa o ciclo do agente de prompt quando você o invoca. Este exercício não se conecta a uma companhia aérea real nem reserva voos.

## Pré-requisitos

- Uma assinatura do Azure e um projeto do Microsoft Foundry com um modelo de chat implantado.
- A **Foundry User** função no projeto. Siga [Configuração do curso](../00-course-setup/README.md) para entrar e verificar o acesso.
- Uma implantação de modelo disponível na região do seu projeto. As chamadas ao modelo podem gerar cobranças.

## Criar um agente de prompt

1. Abra [Microsoft Foundry](https://ai.azure.com) e selecione seu projeto.
2. Na página inicial do projeto, em **Criar um agente**, selecione **Criar um agente**.
3. Insira um nome exclusivo para o agente, como `flight-assistant-demo`.
4. Escolha um modelo implantado.
5. Adicione instruções como:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Selecione **Criar** para abrir o playground do agente. Revise e salve a definição do agente, se solicitado.

## Testar uma conversa com várias interações

1. Pergunte: `What time does Northstar 204 depart?`
2. Faça uma pergunta complementar: `Which cities does it connect?`
3. Confirme se o agente responde com base nas instruções fictícias e entende a pergunta complementar na mesma conversa.

O agente não tem dados de voos em tempo real. As respostas demonstram como se comporta um agente de prompt baseado em instruções; não são informações de viagem.

## Experimentar a versão prévia do harness do Microsoft Copilot

O harness do Microsoft Copilot é um ambiente de execução opcional para um **novo agente de prompt**, e não um tipo de agente separado. Para experimentá-lo no portal, crie outro agente de prompt e selecione **Usar o harness do Microsoft Copilot** durante a criação. Na versão prévia atual, não é possível mudar um agente existente para esse ambiente de execução.

O projeto deve estar em uma região com suporte e ter um modelo compatível com raciocínio e chamada de ferramentas. Por padrão, a versão prévia habilita ferramentas de espaço de trabalho isoladas, sujeitas às políticas do serviço e da organização. Teste com dados fictícios, confira as limitações da versão prévia no [guia do harness do Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)e não use essa versão prévia em cargas de trabalho de produção.

Para seguir o caminho do SDK, consulte o exemplo executável de [harness de agente de prompt](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Ele cria um agente com nome exclusivo, invoca-o por meio de um endpoint Responses com escopo do agente e remove a conversa e o agente.

## Escolher um agente hospedado quando você precisa do seu próprio código

Um agente hospedado é um caminho de implantação diferente: você fornece o código do aplicativo e a estrutura de trabalho, e o Foundry executa o serviço resultante. A implantação requer permissões adicionais do projeto e configuração do serviço; uma definição de agente de prompt ou um `ResponsesHostServer` local, por si só, não implanta código.

Siga o [início rápido de agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e seu [exemplo de Responses do Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Ele documenta as permissões do projeto, os pré-requisitos de modelo e rastreamento, a implantação, a invocação e a limpeza. Para saber a diferença entre agentes locais do framework e agentes implantados, consulte [Lição 16](../16-deploying-scalable-agents/README.md).

## Limpar

Exclua somente o agente de demonstração que você criou, caso não precise mais dele. Mantenha o projeto compartilhado e a implantação do modelo se forem usados por outras lições ou alunos. O exemplo do harness do SDK remove automaticamente a versão e a conversa que criou.

## Leitura adicional

- [Criar um agente de prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agentes de prompt no Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Usar o harness do Microsoft Copilot com agentes de prompt (versão prévia)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Implantar um agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Controle de acesso baseado em função do Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->