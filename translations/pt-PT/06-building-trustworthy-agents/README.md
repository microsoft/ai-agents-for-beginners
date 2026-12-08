[![Agentes de IA fiáveis](../../../translated_images/pt-PT/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Criar agentes de IA fiáveis

## Introdução

Esta lição abordará:

- Como criar e implementar agentes de IA seguros e eficazes
- Considerações de segurança importantes ao desenvolver agentes de IA.
- Como manter a privacidade dos dados e dos utilizadores ao desenvolver agentes de IA.

## Objetivos de aprendizagem

Após concluir esta lição, saberá como:

- Identificar e mitigar riscos ao criar agentes de IA.
- Implementar medidas de segurança para garantir que os dados e o acesso são geridos corretamente.
- Criar agentes de IA que protejam a privacidade dos dados e proporcionem uma experiência de utilização de qualidade.

## Segurança

Comecemos por analisar a criação de aplicações agênticas seguras. Segurança significa que o agente de IA funciona conforme concebido. Enquanto criadores de aplicações agênticas, dispomos de métodos e ferramentas para maximizar a segurança:

### Criar uma estrutura de mensagens de sistema

Se alguma vez criou uma aplicação de IA com modelos de linguagem de grande dimensão (LLMs), conhece a importância de conceber um prompt ou uma mensagem de sistema robustos. Estes prompts estabelecem as metarregras, instruções e diretrizes que determinam a forma como o LLM irá interagir com o utilizador e os dados.

No caso dos agentes de IA, o prompt de sistema é ainda mais importante, uma vez que os agentes de IA precisam de instruções altamente específicas para concluir as tarefas que concebemos para eles.

Para criar prompts de sistema escaláveis, podemos utilizar uma estrutura de mensagens de sistema para criar um ou mais agentes na nossa aplicação:

![Criar uma estrutura de mensagens de sistema](../../../translated_images/pt-PT/system-message-framework.3a97368c92d11d68.webp)

#### Passo 1: Criar uma mensagem de metassistema 

O metaprompt será utilizado por um LLM para gerar os prompts de sistema dos agentes que criamos. Concebemo-lo como um modelo para podermos criar vários agentes de forma eficiente, se necessário.

Eis um exemplo de uma mensagem de metassistema que forneceríamos ao LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Passo 2: Criar um prompt básico

O passo seguinte consiste em criar um prompt básico para descrever o agente de IA. Deve incluir a função do agente, as tarefas que irá executar e quaisquer outras responsabilidades do agente.

Eis um exemplo:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Passo 3: Fornecer uma mensagem de sistema básica ao LLM

Agora podemos otimizar esta mensagem de sistema fornecendo a mensagem de metassistema como mensagem de sistema e a nossa mensagem de sistema básica.

Isto produzirá uma mensagem de sistema mais bem concebida para orientar os nossos agentes de IA:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Passo 4: Iterar e melhorar

A vantagem desta estrutura de mensagens de sistema é permitir escalar mais facilmente a criação de mensagens de sistema para vários agentes, bem como melhorar as mensagens de sistema ao longo do tempo. É raro ter uma mensagem de sistema que funcione à primeira para todo o seu caso de utilização. Poder fazer pequenos ajustes e melhorias, alterando a mensagem de sistema básica e executando-a através do sistema, permite-lhe comparar e avaliar os resultados.

## Compreender as ameaças

Para criar agentes de IA fiáveis, é importante compreender e mitigar os riscos e as ameaças que os afetam. Vejamos apenas algumas das diferentes ameaças aos agentes de IA e como pode planear e preparar-se melhor para as enfrentar.

![Compreender as ameaças](../../../translated_images/pt-PT/understanding-threats.89edeada8a97fc0f.webp)

### Tarefas e instruções

**Descrição:** Os atacantes tentam alterar as instruções ou os objetivos do agente de IA através de prompts ou da manipulação de entradas.

**Mitigação**: Execute verificações de validação e filtros de entrada para detetar prompts potencialmente perigosos antes de serem processados pelo agente de IA. Uma vez que estes ataques exigem normalmente uma interação frequente com o agente, limitar o número de turnos numa conversa é outra forma de prevenir este tipo de ataques.

### Acesso a sistemas críticos

**Descrição**: Se um agente de IA tiver acesso a sistemas e serviços que armazenam dados confidenciais, os atacantes podem comprometer a comunicação entre o agente e esses serviços. Estes ataques podem ser diretos ou tentativas indiretas de obter informações sobre esses sistemas através do agente.

**Mitigação**: Os agentes de IA devem ter acesso aos sistemas apenas quando necessário, para prevenir este tipo de ataques. A comunicação entre o agente e o sistema também deve ser segura. A implementação de autenticação e controlo de acesso é outra forma de proteger estas informações.

### Sobrecarga de recursos e serviços

**Descrição:** Os agentes de IA podem aceder a diferentes ferramentas e serviços para concluir tarefas. Os atacantes podem utilizar esta capacidade para atacar esses serviços, enviando um grande volume de pedidos através do agente de IA, o que pode resultar em falhas do sistema ou custos elevados.

**Mitigação:** Implemente políticas para limitar o número de pedidos que um agente de IA pode fazer a um serviço. Limitar o número de turnos de conversa e de pedidos ao seu agente de IA é outra forma de prevenir este tipo de ataques.

### Envenenamento da base de conhecimento

**Descrição:** Este tipo de ataque não tem como alvo direto o agente de IA, mas sim a base de conhecimento e outros serviços que o agente de IA irá utilizar. Pode envolver a corrupção dos dados ou das informações que o agente de IA utilizará para concluir uma tarefa, levando a respostas tendenciosas ou não intencionais para o utilizador.

**Mitigação:** Verifique regularmente os dados que o agente de IA irá utilizar nos seus fluxos de trabalho. Certifique-se de que o acesso a esses dados é seguro e que só são alterados por pessoas de confiança, para evitar este tipo de ataque.

### Erros em cascata

**Descrição:** Os agentes de IA acedem a várias ferramentas e serviços para concluir tarefas. Os erros causados por atacantes podem levar a falhas noutros sistemas aos quais o agente de IA está ligado, fazendo com que o ataque se alastre e seja mais difícil de resolver.

**Mitigação**: Uma forma de evitar esta situação é fazer com que o agente de IA funcione num ambiente limitado, por exemplo, executando tarefas num contentor Docker, para prevenir ataques diretos ao sistema. Criar mecanismos de contingência e lógica de repetição quando determinados sistemas respondem com um erro é outra forma de evitar falhas mais abrangentes do sistema.

## Intervenção humana

Outra forma eficaz de criar sistemas de agentes de IA fiáveis é recorrer à intervenção humana. Isto cria um fluxo em que os utilizadores podem dar feedback aos agentes durante a execução. Os utilizadores atuam essencialmente como agentes num sistema multiagente, aprovando ou terminando o processo em execução.

![Intervenção humana](../../../translated_images/pt-PT/human-in-the-loop.5f0068a678f62f4f.webp)

Eis um excerto de código que utiliza o Microsoft Agent Framework para mostrar como este conceito é implementado:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Conclusão

A criação de agentes de IA fiáveis exige uma conceção cuidadosa, medidas de segurança robustas e iteração contínua. Ao implementar sistemas estruturados de metaprompting, compreender as ameaças potenciais e aplicar estratégias de mitigação, os programadores podem criar agentes de IA seguros e eficazes. Além disso, a inclusão de uma abordagem com intervenção humana garante que os agentes de IA continuam alinhados com as necessidades dos utilizadores, minimizando os riscos. À medida que a IA continua a evoluir, manter uma postura proativa em relação à segurança, à privacidade e às considerações éticas será fundamental para fomentar a confiança e a fiabilidade nos sistemas baseados em IA.

## Exemplos de código

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Demonstração passo a passo da estrutura de mensagens de sistema com metaprompt.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Aprovações antes da ação, classificação por níveis de risco e registo de auditoria para agentes fiáveis.

### Tem mais perguntas sobre a criação de agentes de IA fiáveis?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsável para o Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Avaliação e observabilidade no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Mensagens de sistema de segurança</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Modelo de avaliação de riscos</a>

## Lição anterior

[RAG agêntica](../05-agentic-rag/README.md)

## Lição seguinte

[Padrão de conceção de planeamento](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->