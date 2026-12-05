[![Explorando Frameworks para Agentes de IA](../../../translated_images/pt-PT/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Explore frameworks para agentes de IA

Frameworks para agentes de IA são plataformas de software concebidas para simplificar a criação, implementação e gestão de agentes de IA. Estes frameworks fornecem aos programadores componentes pré-construídos, abstrações e ferramentas que facilitam o desenvolvimento de sistemas de IA complexos.

Estes frameworks ajudam os programadores a focar nos aspetos únicos das suas aplicações, proporcionando abordagens padronizadas para desafios comuns no desenvolvimento de agentes de IA. Melhoram a escalabilidade, acessibilidade e eficiência na construção de sistemas de IA.

## Introdução 

Esta lição irá abordar:

- O que são frameworks para agentes de IA e o que permitem aos programadores alcançar?
- Como é que as equipas podem usar estes frameworks para prototipar, iterar e melhorar rapidamente as capacidades dos seus agentes?
- Quais as diferenças entre os frameworks e ferramentas criados pela Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e o <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrar diretamente as minhas ferramentas do ecossistema Azure existentes, ou preciso de soluções independentes?
- O que é o Microsoft Foundry Agent Service e como isto me ajuda?
- Quais tipos de agentes Microsoft correspondem às suas necessidades, e como é que o Microsoft Copilot harness (pré-visualização) altera o runtime?

## Objetivos de aprendizagem

Os objetivos desta lição são ajudar a compreender:

- O papel dos frameworks para agentes de IA no desenvolvimento de IA.
- Como tirar partido dos frameworks para agentes de IA para construir agentes inteligentes.
- Capacidades chave permitidas pelos frameworks para agentes de IA.
- As diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service.
- Como escolher tipos de agentes Microsoft dependendo de quem gere a orquestração e o runtime, e distinguir um tipo de agente do Microsoft Copilot harness (pré-visualização).

## O que são frameworks para agentes de IA e o que permitem aos programadores fazer?

Frameworks tradicionais de IA podem ajudar a integrar IA nas suas aplicações e tornar essas aplicações melhores das seguintes formas:

- **Personalização**: A IA pode analisar o comportamento e preferências do utilizador para fornecer recomendações, conteúdos e experiências personalizadas.
Exemplo: Serviços de streaming como o Netflix usam IA para sugerir filmes e séries com base no histórico de visualização, melhorando o envolvimento e satisfação do utilizador.
- **Automatização e eficiência**: A IA pode automatizar tarefas repetitivas, simplificar fluxos de trabalho e melhorar a eficiência operacional.
Exemplo: Aplicações de serviço ao cliente usam chatbots alimentados por IA para lidar com dúvidas comuns, reduzindo tempos de resposta e libertando agentes humanos para questões mais complexas.
- **Melhoria da Experiência do Utilizador**: A IA pode melhorar a experiência geral do utilizador ao fornecer funcionalidades inteligentes como reconhecimento de voz, processamento de linguagem natural e texto preditivo.
Exemplo: Assistentes virtuais como a Siri e o Google Assistant usam IA para entender e responder a comandos de voz, tornando mais fácil para os utilizadores interagir com os seus dispositivos.

### Isso tudo soa muito bem, certo? Então por que precisamos do Framework para Agentes de IA?

Frameworks para agentes de IA representam algo mais do que apenas frameworks de IA. São concebidos para permitir a criação de agentes inteligentes que podem interagir com utilizadores, outros agentes e o ambiente para atingir objetivos específicos. Estes agentes podem exibir comportamento autónomo, tomar decisões e adaptar-se a condições em mudança. Vamos ver algumas capacidades chave permitidas pelos frameworks para agentes de IA:

- **Colaboração e Coordenação entre Agentes**: Permitem a criação de múltiplos agentes de IA que podem trabalhar conjuntamente, comunicar-se e coordenar-se para resolver tarefas complexas.
- **Automatização e Gestão de Tarefas**: Proporcionam mecanismos para automatizar fluxos de trabalho multi-etapa, delegação de tarefas e gestão dinâmica de tarefas entre agentes.
- **Compreensão Contextual e Adaptação**: Equipam os agentes com capacidade de entender o contexto, adaptar-se a ambientes em mudança e tomar decisões baseadas em informação em tempo real.

Portanto, em resumo, os agentes permitem fazer mais, elevar a automação a outro nível, criar sistemas mais inteligentes que se adaptam e aprendem com o seu ambiente.

## Como prototipar, iterar e melhorar rapidamente as capacidades do agente?

Este é um campo em rápida evolução, mas há algumas características comuns à maioria dos frameworks para agentes de IA que ajudam a prototipar e iterar rapidamente, nomeadamente componentes modulares, ferramentas colaborativas e aprendizagem em tempo real. Vamos explorar estas:

- **Utilizar Componentes Modulares**: SDKs de IA oferecem componentes pré-construídos como conectores AI e de memória, chamadas de função usando linguagem natural ou plugins de código, modelos de prompt, e mais.
- **Aproveitar Ferramentas Colaborativas**: Projetar agentes com papéis e tarefas específicas, permitindo testar e aperfeiçoar fluxos colaborativos.
- **Aprender em Tempo Real**: Implementar ciclos de feedback onde os agentes aprendem com interações e ajustam o seu comportamento dinamicamente.

### Utilizar Componentes Modulares

SDKs como o Microsoft Agent Framework oferecem componentes pré-construídos como conectores AI, definições de ferramentas e gestão de agentes.

**Como as equipas podem usar isto**: As equipas podem montar rapidamente estes componentes para criar um protótipo funcional sem começar do zero, permitindo experimentação e iteração rápidas.

**Como funciona na prática**: Pode usar um parser pré-construído para extrair informação da entrada do utilizador, um módulo de memória para armazenar e recuperar dados, e um gerador de prompt para interagir com os utilizadores, tudo sem precisar construir estes componentes do zero.

**Exemplo de código**. Vamos ver um exemplo de como usar o Microsoft Agent Framework com `FoundryChatClient` para que o modelo responda à entrada do utilizador com chamadas a ferramentas:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

O que pode ver neste exemplo é como tirar partido de um parser pré-construído para extrair informação chave da entrada do utilizador, como origem, destino e data de pedido de reserva de voo. Esta abordagem modular permite focar na lógica de alto nível.

### Aproveitar Ferramentas Colaborativas

Frameworks como o Microsoft Agent Framework facilitam a criação de múltiplos agentes que podem trabalhar em conjunto.

**Como as equipas podem usar isto**: As equipas podem desenhar agentes com papéis e tarefas específicas, permitindo testar e aprimorar fluxos colaborativos e melhorar a eficiência geral do sistema.

**Como funciona na prática**: Pode criar uma equipa de agentes em que cada agente tem uma função especializada, como recuperação de dados, análise ou tomada de decisões. Estes agentes podem comunicar-se e partilhar informação para atingir um objetivo comum, como responder a uma questão do utilizador ou completar uma tarefa.

**Exemplo de código (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

O que vê no código anterior é como criar uma tarefa que envolve múltiplos agentes a trabalhar em conjunto para analisar dados. Cada agente executa uma função específica, e a tarefa é realizada coordenando os agentes para atingir o resultado desejado. Criando agentes dedicados com papéis especializados, pode aumentar a eficiência e desempenho da tarefa.

### Aprender em Tempo Real

Frameworks avançados providenciam capacidades para compreensão e adaptação contextual em tempo real.

**Como as equipas podem usar isto**: As equipas podem implementar ciclos de feedback onde os agentes aprendem com as interações e ajustam o seu comportamento dinamicamente, promovendo melhoria contínua e aprimoramento das capacidades.

**Como funciona na prática**: Os agentes podem analisar feedback do utilizador, dados ambientais e resultados das tarefas para atualizar a base de conhecimento, ajustar algoritmos de decisão e melhorar o desempenho ao longo do tempo. Este processo iterativo permite que os agentes se adaptem a condições variáveis e preferências do utilizador, aumentando a eficácia global do sistema.

## Quais as diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service?

Existem muitas formas de comparar estas abordagens, mas vejamos algumas diferenças chave em termos do seu design, capacidades e casos de uso alvo:

## Microsoft Agent Framework (MAF)

O Microsoft Agent Framework fornece um SDK simplificado para construir agentes de IA usando `FoundryChatClient`. Permite aos programadores criar agentes que utilizam modelos Azure OpenAI com chamadas a ferramentas incorporadas, gestão de conversação e segurança de nível empresarial através da identidade Azure.

**Casos de uso**: Construção de agentes de IA prontos para produção com uso de ferramentas, fluxos de trabalho multi-etapa e cenários de integração empresarial.

Aqui estão alguns conceitos centrais importantes do Microsoft Agent Framework:

- **Agentes**. Um agente é criado via `FoundryChatClient` e configurado com um nome, instruções e ferramentas. O agente pode:
  - **Processar mensagens do utilizador** e gerar respostas usando modelos Azure OpenAI.
  - **Chamar ferramentas** automaticamente com base no contexto da conversação.
  - **Manter o estado da conversação** através de múltiplas interações.

  Aqui está um trecho de código mostrando como criar um agente:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Ferramentas**. O framework suporta definir ferramentas como funções Python que o agente pode invocar automaticamente. As ferramentas são registadas ao criar o agente:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Coordenação Multi-Agente**. Pode criar múltiplos agentes com diferentes especializações e coordenar o seu trabalho:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Integração com Identidade Azure**. O framework usa `AzureCliCredential` (ou `DefaultAzureCredential`) para autenticação segura sem necessidade de gerir diretamente chaves API.

## Microsoft Foundry Agent Service

O Microsoft Foundry Agent Service (antigo Azure AI Agent Service) é uma plataforma gerida para construir, implementar e escalar agentes. Suporta agentes de prompt, agentes de prompt por voz e agentes alojados, com modelos e ferramentas suportados pelo Microsoft Foundry.

O Foundry providencia identidade, escalabilidade e observabilidade. A escolha do tipo de agente determina se o Foundry gere a orquestração ou executa o seu próprio código de agente.

Este curso usa o Microsoft Agent Framework com Foundry Agent Service V2. Implemente o seu código de framework como um agente alojado quando desejar alojamento gerido pelo Foundry.

O estado de pré-visualização depende da capacidade. O Microsoft Copilot harness (pré-visualização) é um runtime opcional, não o estado de todo o serviço.

Os snippets SDK e conceitos de thread/execução abaixo ilustram a API antiga do Agent Service, não a stack do V2 Responses API do curso. Use a documentação vinculada [documentação atual do prompt-agent](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) para esse modelo. O exemplo mais antigo cria um agente com uma ferramenta definida pelo utilizador:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Conceitos principais

O Microsoft Foundry Agent Service tem os seguintes conceitos principais:

- **Agente**. O Microsoft Foundry Agent Service integra-se com o Microsoft Foundry. Dentro do Microsoft Foundry, um agente de IA atua como um microserviço "inteligente" que pode ser usado para responder a perguntas (RAG), executar ações ou automatizar completamente fluxos de trabalho. Consegue isto combinando o poder dos modelos generativos de IA com ferramentas que lhe permitem aceder e interagir com fontes de dados do mundo real. Aqui está um exemplo de um agente:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Neste exemplo, um agente é criado com o modelo `gpt-5-mini`, um nome `my-agent`, e instruções `You are helpful agent`. O agente está equipado com ferramentas e recursos para desempenhar tarefas de interpretação de código.

- **Thread e mensagens**. A thread é outro conceito importante. Representa uma conversação ou interação entre um agente e um utilizador. As threads podem ser usadas para acompanhar o progresso de uma conversação, armazenar informação contextual e gerir o estado da interação. Aqui está um exemplo de uma thread:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    No código anterior, uma thread é criada. Depois, uma mensagem é enviada para a thread. Ao chamar `create_and_process_run`, pede-se ao agente que realize trabalho na thread. Finalmente, as mensagens são obtidas e registadas para ver a resposta do agente. As mensagens indicam o progresso da conversação entre o utilizador e o agente. É também importante entender que as mensagens podem ser de diferentes tipos, como texto, imagem ou ficheiro, ou seja, o trabalho dos agentes resultou por exemplo numa imagem ou numa resposta de texto. Como programador, pode usar essa informação para processar melhor a resposta ou apresentá-la ao utilizador.

- **Integra-se com o Microsoft Agent Framework**. O Microsoft Foundry Agent Service funciona perfeitamente com o Microsoft Agent Framework, o que significa que pode construir agentes usando `FoundryChatClient` e implementá-los através do Agent Service para cenários de produção.

**Casos de uso**: O Microsoft Foundry Agent Service é desenhado para aplicações empresariais que requerem implementação segura, escalável e flexível de agentes de IA.

## Qual é a diferença entre estas abordagens?
 
Parece que há sobreposição, mas existem algumas diferenças chave em termos do seu design, capacidades e casos de uso alvo:
 
- **Microsoft Agent Framework (MAF)**: É um SDK pronto para produção para construir agentes de IA. Oferece uma API simplificada para criar agentes com chamadas a ferramentas, gestão de conversação e integração de identidade Azure.
- **Microsoft Foundry Agent Service**: É uma plataforma e serviço de implementação no Microsoft Foundry para agentes. Oferece conectividade incorporada a serviços como Azure OpenAI, Azure AI Search, Bing Search e execução de código.
 
Ainda não tem certeza de qual escolher?

### Casos de uso
 
Vamos ver se podemos ajudar passando por alguns casos de uso comuns:
 
> Q: Estou a construir aplicações de agentes de IA para produção e quero começar rapidamente
>

>A: O Microsoft Agent Framework é uma excelente escolha. Fornece uma API simples e pythonica via `FoundryChatClient` que lhe permite definir agentes com ferramentas e instruções em apenas algumas linhas de código.

>Q: Preciso de implementação de nível empresarial com integrações Azure como Search e execução de código
>
> A: O Microsoft Foundry Agent Service é o mais adequado. É um serviço de plataforma que providencia capacidades incorporadas para múltiplos modelos, Azure AI Search, Bing Search e Azure Functions. Facilita a construção dos seus agentes no Portal Foundry e a sua implementação em escala.
 
> Q: Ainda estou confuso, dê-me uma opção
>
> A: Comece com o Microsoft Agent Framework para construir os seus agentes, e depois use o Microsoft Foundry Agent Service quando precisar de implementar e escalar em produção. Esta abordagem permite iterar rapidamente sobre a lógica do agente enquanto tem um caminho claro para implementação empresarial.
 
Vamos resumir as principais diferenças numa tabela:

| Framework | Foco | Conceitos Centrais | Casos de Uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK de agente simplificado com chamada de ferramentas | Agentes, Ferramentas, Identidade Azure | Construção de agentes de IA, uso de ferramentas, fluxos de trabalho multi-etapas |
| Microsoft Foundry Agent Service | Modelos flexíveis, segurança empresarial, geração de código, chamada de ferramentas | Modularidade, Colaboração, Orquestração de Processos | Implantação de agentes de IA segura, escalável e flexível |

## Tipos de agentes Microsoft de um olhar

A Microsoft classifica agentes por plataforma, por isso a mesma palavra pode descrever opções diferentes. Comece com uma pergunta: **quem gere a orquestração e a runtime — a Microsoft ou você?** Orquestração significa decidir o que acontece a seguir: chamar um modelo, usar uma ferramenta ou delegar trabalho. A runtime é o ambiente que executa essas etapas.

Separe essa questão dos tipos de agente baseados no comportamento, abordados na Lição 01. Um assistente de viagem orientado por objetivos pode usar várias plataformas Microsoft diferentes. Aqui, você escolhe como construí-lo e executá-lo, não alterando seu objetivo. Primeiro decida quanto da execução do agente precisa controlar, depois compare as opções de plataforma.

### Microsoft 365 Copilot

Se os seus utilizadores trabalham no Microsoft 365 Copilot, escolha entre estender o motor próprio do Copilot ou ligar um agente com o seu próprio motor. Ambas as abordagens podem colocar um agente onde as pessoas trabalham; a diferença importante é quem controla os seus modelos e orquestração.

| Tipo | O que é | Quem o executa | Construir com |
| --- | --- | --- | --- |
| Agente declarativo | Adiciona as suas instruções, conhecimentos e ações ao orquestrador e modelos do Copilot. Herdar os requisitos de segurança, conformidade e IA responsável do Microsoft 365. | A Microsoft executa o motor no Microsoft 365. Sem alojamento extra do agente. | Agent Builder ou Copilot Studio; ferramentas Work IQ Dev são a recomendação atual para cenários pro-code suportados. |
| Agente com motor personalizado | Permite escolher modelos, orquestração, conhecimento e competências para cenários complexos, autónomos ou agente-a-agente. | O motor escolhido é executado fora da orquestração incorporada do Copilot. Soluções personalizadas requerem alojamento fora do Microsoft 365; o Copilot Studio oferece uma opção gerida. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Não escolha apenas pela aplicação onde o agente aparece. Uma experiência em Teams ou Outlook não significa automaticamente um agente declarativo. Se precisar dos seus próprios modelos e orquestração por trás dessa experiência, considere um agente com motor personalizado. Com um motor personalizado, também é sua responsabilidade garantir que a solução cumpre os requisitos de segurança, conformidade e IA responsável.

### Microsoft Foundry Agent Service

No Azure, o Foundry Agent Service oferece uma escolha semelhante entre configuração e código. Escolha um agente de prompt quando as instruções, um modelo e ferramentas descrevem o que precisa. Escolha um agente hospedado quando a sua aplicação precisar fornecer a estrutura e orquestração.

| Tipo | O que é | Quem o executa | Escolha quando |
| --- | --- | --- | --- |
| Agente de prompt | Uma configuração versionada de modelo, instruções e ferramentas, invocada através da API Responses. | O Foundry executa a orquestração e runtime. | Quer o caminho mais rápido sem implementar código de orquestração. |
| Agente de prompt por voz | Um agente de voz em tempo real ligado via Voice Live. | O Foundry gere a orquestração de voz. | Precisa de interações faladas sem alojar a orquestração de voz. |
| Agente hospedado | O seu código e estrutura, como Microsoft Agent Framework ou LangGraph, a correr num contentor. | Você é dono da lógica do agente; o Foundry fornece o endpoint, identidade, escalabilidade e observabilidade. | Precisa da sua própria estrutura, estado, middleware ou orquestração multi-agentes. Este é o caminho de implantação para o código Agent Framework do curso. |

Invocar o Foundry não requer um agente guardado. Chame diretamente a API Responses se a sua aplicação fornecer o modelo, instruções e ferramentas a cada pedido. Mantenha esta opção distinta de um agente de prompt guardado: a definição do agente vive na sua aplicação, não num recurso Foundry versionado.

> [!NOTE]
> Os fluxos de trabalho declarativos do Foundry (pré-visualização) foram descontinuados em 1 de dezembro de 2026. Use orquestração baseada em código com Microsoft Agent Framework em vez disso. Esta descontinuação não afeta a orquestração baseada em código nos agentes hospedados. Veja as [orientações de migração de workflow](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — uma runtime, não um novo tipo de agente

Um harness é o motor em torno do modelo que executa o ciclo do agente. O **Microsoft Copilot harness (pré-visualização)** decide o próximo passo no runtime, chama ferramentas, aplica competências, trabalha com ficheiros numa sandbox e delega tarefas a subagentes. A Microsoft executa esse ciclo e a sandbox; você fornece conhecimentos, competências e ferramentas.

**No Foundry (pré-visualização pública)**, anunciado em 28 de outubro de 2026, o harness é uma runtime opcional para agentes de prompt. O seu recurso mantém-se um agente de prompt, e ainda o invoca através da API Responses. Selecionar esta runtime não transforma o seu agente num agente hospedado.

Adiciona ferramentas integradas de sistema de ficheiros, shell, web-fetch e subagentes, juntamente com ferramentas MCP suportadas e competências reutilizáveis empacotadas como pastas com `SKILL.md`. Cada conversa obtém um espaço de trabalho sandbox separado. Conecte esta ideia à [engenharia de contexto na Lição 12](../12-context-engineering/README.md): as competências dão ao agente procedimentos reutilizáveis e contexto de suporte para o seu trabalho.

**No Copilot Studio (pré-visualização)**, o harness é uma alternativa ao harness padrão. Descreva o agente em linguagem natural em vez de criar tópicos de conversação explícitos. Competências substituem as ferramentas de prompt, hooks substituem os tópicos, e o interpretador de código está integrado. A memória (pré-visualização) adiciona contexto de interações anteriores; reveja a [Lição 13](../13-agent-memory/README.md) para os conceitos subjacentes de memória. Criar, testar, avaliar e usar estes agentes pode consumir Créditos Copilot através de faturação baseada em uso.

Verifique os limites da pré-visualização antes de escolher. No Foundry, selecione o harness apenas na criação do agente; não pode trocar um agente existente, e bring-your-own-model não é suportado. No Copilot Studio, também escolhe na criação, mas a documentação atual suporta criar um agente com harness a partir de um agente com harness padrão; o retorno não é suportado. Não presuma que as duas plataformas têm opções de migração idênticas. A Microsoft não recomenda a pré-visualização do harness do Foundry para cargas de trabalho de produção.

### Qual devo escolher?

> P: O meu agente vive no Teams ou Outlook, e eu quero que a Microsoft execute tudo.
>
> R: Escolha um agente declarativo usando o motor do Microsoft 365 Copilot.

> P: Quero o agente governado mais rápido no Azure.
>
> R: Comece com um agente de prompt Foundry.

> P: O meu agente de prompt precisa de trabalho multi-etapas com ficheiros, ferramentas e competências, e pré-visualização está OK.
>
> R: Considere um agente de prompt com o Microsoft Copilot harness (pré-visualização).

> P: Preciso da minha própria estrutura, estado, middleware ou orquestração multi-agente.
>
> R: Escolha um agente hospedado Foundry.

> P: Preciso dos meus próprios modelos e orquestração, mas os utilizadores encontram o agente no Microsoft 365 Copilot.
>
> R: Escolha um agente com motor personalizado.

Regra geral: **Quer que a Microsoft execute o cérebro? Agente declarativo ou de prompt. Precisa de controlar o cérebro? Motor personalizado ou agente hospedado.** Aqui, "cérebro" significa orquestração, não apenas seleção de modelo.

### Verificação de conhecimento

**1. O Microsoft Copilot harness é um novo tipo de agente?**

<details>
<summary>Resposta</summary>

Não. É uma escolha de runtime; um agente de prompt Foundry continua a ser um agente de prompt.
</details>

**2. Qual tipo de agente Foundry implementa código do Microsoft Agent Framework?**

<details>
<summary>Resposta</summary>

Um agente hospedado.
</details>

**3. Qual tipo de agente Microsoft 365 usa o seu próprio orquestrador do Copilot?**

<details>
<summary>Resposta</summary>

Um agente declarativo.
</details>

## Posso integrar diretamente as minhas ferramentas existentes do ecossistema Azure, ou preciso de soluções independentes?

A resposta é sim, pode integrar diretamente as suas ferramentas existentes do ecossistema Azure especialmente com o Microsoft Foundry Agent Service, pois foi construído para funcionar perfeitamente com outros serviços Azure. Pode, por exemplo, integrar o Bing, Azure AI Search e Azure Functions. Há também integração profunda com o Microsoft Foundry.

O Microsoft Agent Framework também integra com serviços Azure através de `FoundryChatClient` e identidade Azure, permitindo chamar serviços Azure diretamente a partir das ferramentas do seu agente.

## Códigos de exemplo

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Tem mais perguntas sobre frameworks de agentes de IA?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conhecer outros aprendizes, participar em horas de atendimento e obter respostas às suas perguntas sobre Agentes de IA.

## Referências

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Visão geral do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparar agentes declarativos e com motor personalizado do Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Visão geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agentes de prompt no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Usar o Microsoft Copilot harness com agentes de prompt (pré-visualização)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anúncio do Microsoft Copilot harness no Foundry (28 de outubro de 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness no Copilot Studio (pré-visualização)</a>

## Lição anterior

[Introdução a Agentes de IA e Casos de Uso](../01-intro-to-ai-agents/README.md)

## Próxima lição

[Compreendendo os Padrões de Design Agentes](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->