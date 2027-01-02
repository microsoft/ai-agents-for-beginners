[![Agentes de IA confiáveis](../../../translated_images/pt-BR/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# Criando agentes de IA confiáveis

## Introdução

Nesta lição, você aprenderá:

- Como criar e implantar agentes de IA seguros e eficazes
- Considerações importantes de segurança ao desenvolver agentes de IA.
- Como manter a privacidade dos dados e dos usuários ao desenvolver agentes de IA.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como:

- Identificar e mitigar riscos ao criar agentes de IA.
- Implementar medidas de segurança para garantir que os dados e o acesso sejam gerenciados adequadamente.
- Criar agentes de IA que mantenham a privacidade dos dados e proporcionem uma experiência de qualidade aos usuários.

## Segurança

Vamos primeiro ver como criar aplicações agênticas seguras. Segurança significa que o agente de IA funciona conforme o planejado. Como criadores de aplicações agênticas, temos métodos e ferramentas para maximizar a segurança:

### Criando uma estrutura de mensagens de sistema

Se você já criou um aplicativo de IA usando Modelos de Linguagem de Grande Escala (LLMs), sabe como é importante elaborar um prompt ou uma mensagem de sistema robustos. Esses prompts estabelecem as metarregras, instruções e diretrizes para a interação do LLM com o usuário e os dados.

Para agentes de IA, o prompt de sistema é ainda mais importante, pois eles precisam de instruções muito específicas para concluir as tarefas que planejamos para eles.

Para criar prompts de sistema escaláveis, podemos usar uma estrutura de mensagens de sistema para criar um ou mais agentes em nossa aplicação:

![Criando uma estrutura de mensagens de sistema](../../../translated_images/pt-BR/system-message-framework.3a97368c92d11d68.webp)

#### Etapa 1: criar uma mensagem de metassistema 

O metaprompt será usado por um LLM para gerar os prompts de sistema dos agentes que criarmos. Vamos elaborá-lo como um modelo para que possamos criar vários agentes com eficiência, se necessário.

Veja um exemplo de mensagem de metassistema que forneceríamos ao LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Etapa 2: criar um prompt básico

A próxima etapa é criar um prompt básico para descrever o agente de IA. Você deve incluir a função do agente, as tarefas que ele realizará e quaisquer outras responsabilidades que ele terá.

Veja um exemplo:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Etapa 3: fornecer a mensagem de sistema básica ao LLM

Agora podemos otimizar essa mensagem de sistema fornecendo a mensagem de metassistema como mensagem de sistema, junto com nossa mensagem de sistema básica.

Isso produzirá uma mensagem de sistema mais adequada para orientar nossos agentes de IA:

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

#### Etapa 4: iterar e aprimorar

O valor dessa estrutura de mensagens de sistema está em facilitar a criação de mensagens de sistema para vários agentes em escala e também em aprimorá-las ao longo do tempo. É raro que uma mensagem de sistema funcione perfeitamente para todo o seu caso de uso logo na primeira tentativa. Fazer pequenos ajustes e melhorias na mensagem de sistema básica e executá-la no sistema permite comparar e avaliar os resultados.

## Entendendo as ameaças

Para criar agentes de IA confiáveis, é importante entender e mitigar os riscos e as ameaças a eles. Vamos analisar apenas algumas das diferentes ameaças aos agentes de IA e como você pode se planejar melhor e se preparar para elas.

![Entendendo as ameaças](../../../translated_images/pt-BR/understanding-threats.89edeada8a97fc0f.webp)

### Tarefa e instrução

**Descrição:** Atacantes tentam alterar as instruções ou os objetivos do agente de IA por meio de prompts ou da manipulação de entradas.

**Mitigação**: Execute verificações de validação e filtros de entrada para detectar prompts potencialmente perigosos antes de serem processados pelo agente de IA. Como esses ataques geralmente exigem interações frequentes com o agente, limitar o número de turnos em uma conversa é outra forma de evitar esse tipo de ataque.

### Acesso a sistemas críticos

**Descrição**: Se um agente de IA tiver acesso a sistemas e serviços que armazenam dados confidenciais, os atacantes poderão comprometer a comunicação entre o agente e esses serviços. Isso pode ocorrer por meio de ataques diretos ou tentativas indiretas de obter informações sobre esses sistemas usando o agente.

**Mitigação**: Os agentes de IA devem ter acesso aos sistemas somente quando necessário, para evitar esse tipo de ataque. A comunicação entre o agente e o sistema também deve ser segura. Implementar autenticação e controle de acesso é outra forma de proteger essas informações.

### Sobrecarga de recursos e serviços

**Descrição:** Os agentes de IA podem acessar diferentes ferramentas e serviços para concluir tarefas. Os atacantes podem usar essa capacidade para atacar esses serviços, enviando um grande volume de solicitações por meio do agente de IA, o que pode resultar em falhas do sistema ou custos elevados.

**Mitigação:** Implemente políticas para limitar o número de solicitações que um agente de IA pode fazer a um serviço. Limitar o número de turnos da conversa e de solicitações ao agente de IA é outra forma de evitar esse tipo de ataque.

### Envenenamento da base de conhecimento

**Descrição:** Esse tipo de ataque não tem como alvo direto o agente de IA, mas sim a base de conhecimento e outros serviços que ele usará. Isso pode envolver corromper os dados ou as informações que o agente de IA usará para concluir uma tarefa, levando a respostas tendenciosas ou indesejadas para o usuário.

**Mitigação:** Verifique regularmente os dados que o agente de IA usará nos fluxos de trabalho. Garanta que o acesso a esses dados seja seguro e que eles só sejam alterados por pessoas confiáveis, a fim de evitar esse tipo de ataque.

### Erros em cascata

**Descrição:** Os agentes de IA acessam várias ferramentas e serviços para concluir tarefas. Erros causados por atacantes podem provocar falhas em outros sistemas aos quais o agente de IA está conectado, fazendo com que o ataque se espalhe e fique mais difícil de solucionar.

**Mitigação**: Uma forma de evitar isso é operar o agente de IA em um ambiente limitado, como um contêiner do Docker, para impedir ataques diretos ao sistema. Criar mecanismos de contingência e lógica de novas tentativas quando determinados sistemas retornarem um erro é outra forma de evitar falhas maiores no sistema.

## Supervisão humana

Outra forma eficaz de criar sistemas confiáveis com agentes de IA é incluir supervisão humana. Isso cria um fluxo em que os usuários podem fornecer feedback aos agentes durante a execução. Na prática, os usuários atuam como agentes em um sistema multiagente, aprovando ou encerrando o processo em andamento.

![Supervisão humana](../../../translated_images/pt-BR/human-in-the-loop.5f0068a678f62f4f.webp)

Veja um trecho de código que usa o Microsoft Agent Framework para mostrar como esse conceito é implementado:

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

Criar agentes de IA confiáveis exige planejamento cuidadoso, medidas de segurança robustas e iteração contínua. Ao implementar sistemas estruturados de metaprompting, compreender as possíveis ameaças e aplicar estratégias de mitigação, os desenvolvedores podem criar agentes de IA seguros e eficazes. Além disso, incluir uma abordagem com supervisão humana garante que os agentes de IA continuem alinhados às necessidades dos usuários e, ao mesmo tempo, minimiza os riscos. À medida que a IA continua evoluindo, adotar uma postura proativa em relação à segurança, à privacidade e às questões éticas será essencial para promover confiança e confiabilidade nos sistemas baseados em IA.

## Exemplos de código

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Demonstração passo a passo da estrutura de mensagens de sistema com metaprompt.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Etapas de aprovação antes das ações, classificação por nível de risco e registro de auditoria para agentes confiáveis.

### Tem mais dúvidas sobre como criar agentes de IA confiáveis?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas às suas dúvidas sobre agentes de IA.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsável para o Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Avaliação e observabilidade no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Mensagens de sistema de segurança</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Modelo de avaliação de riscos</a>

## Lição anterior

[RAG agêntico](../05-agentic-rag/README.md)

## Próxima lição

[Padrão de design de planejamento](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->