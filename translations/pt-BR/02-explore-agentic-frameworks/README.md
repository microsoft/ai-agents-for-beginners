[![Explorando Frameworks de Agentes de IA](../../../translated_images/pt-BR/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Clique na imagem acima para assistir ao vídeo desta aula)_

# Explore Frameworks de Agentes de IA

Frameworks de agentes de IA são plataformas de software projetadas para simplificar a criação, implantação e gerenciamento de agentes de IA. Esses frameworks fornecem aos desenvolvedores componentes pré-construídos, abstrações e ferramentas que agilizam o desenvolvimento de sistemas complexos de IA.

Esses frameworks ajudam os desenvolvedores a focar nos aspectos únicos de suas aplicações, fornecendo abordagens padronizadas para desafios comuns no desenvolvimento de agentes de IA. Eles aumentam a escalabilidade, acessibilidade e eficiência na construção de sistemas de IA.

## Introdução 

Esta lição abordará:

- O que são Frameworks de Agentes de IA e o que eles permitem que os desenvolvedores realizem?
- Como as equipes podem usar esses frameworks para prototipar rapidamente, iterar e melhorar as capacidades dos seus agentes?
- Quais são as diferenças entre os frameworks e ferramentas criados pela Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e o <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrar minhas ferramentas existentes do ecossistema Azure diretamente, ou preciso de soluções independentes?
- O que é o Microsoft Foundry Agent Service e como ele está me ajudando?
- Quais tipos de agentes Microsoft atendem às suas necessidades, e como o Microsoft Copilot harness (prévia) altera o runtime?

## Objetivos de aprendizagem

Os objetivos desta lição são ajudar você a entender:

- O papel dos Frameworks de Agentes de IA no desenvolvimento de IA.
- Como aproveitar os Frameworks de Agentes de IA para construir agentes inteligentes.
- Capacidades chave habilitadas pelos Frameworks de Agentes de IA.
- As diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service.
- Como escolher tipos de agentes Microsoft baseado em quem gerencia a orquestração e o runtime, e distinguir um tipo de agente do Microsoft Copilot harness (prévia).

## O que são Frameworks de Agentes de IA e o que eles permitem que os desenvolvedores façam?

Frameworks tradicionais de IA podem ajudar você a integrar IA em suas aplicações e melhorar essas aplicações das seguintes maneiras:

- **Personalização**: IA pode analisar o comportamento e preferências do usuário para fornecer recomendações, conteúdo e experiências personalizadas.
Exemplo: Serviços de streaming como Netflix usam IA para sugerir filmes e programas com base no histórico de visualização, aumentando o engajamento e satisfação do usuário.
- **Automação e Eficiência**: IA pode automatizar tarefas repetitivas, agilizar fluxos de trabalho e melhorar a eficiência operacional.
Exemplo: Aplicativos de atendimento ao cliente usam chatbots movidos por IA para lidar com dúvidas comuns, reduzindo tempos de resposta e liberando agentes humanos para questões mais complexas.
- **Experiência do Usuário Aprimorada**: IA pode melhorar a experiência geral do usuário fornecendo recursos inteligentes como reconhecimento de voz, processamento de linguagem natural e texto preditivo.
Exemplo: Assistentes virtuais como Siri e Google Assistant usam IA para entender e responder a comandos de voz, facilitando a interação dos usuários com seus dispositivos.

### Isso tudo soa ótimo, certo? Então por que precisamos do Framework de Agentes de IA?

Frameworks de agentes de IA representam algo além de frameworks tradicionais de IA. Eles são projetados para permitir a criação de agentes inteligentes que podem interagir com usuários, outros agentes e o ambiente para atingir objetivos específicos. Esses agentes podem exibir comportamento autônomo, tomar decisões e se adaptar a condições mutáveis. Vamos ver algumas capacidades chave habilitadas pelos Frameworks de Agentes de IA:

- **Colaboração e Coordenação entre Agentes**: Permitem a criação de vários agentes de IA que podem trabalhar juntos, comunicar-se e coordenar para resolver tarefas complexas.
- **Automação e Gerenciamento de Tarefas**: Fornecem mecanismos para automatizar fluxos de trabalho multi-etapas, delegação de tarefas e gerenciamento dinâmico de tarefas entre agentes.
- **Compreensão Contextual e Adaptação**: Equipam agentes com a capacidade de entender o contexto, adaptar-se a ambientes mutáveis e tomar decisões baseadas em informações em tempo real.

Resumindo, agentes permitem que você faça mais, levar a automação ao próximo nível, criar sistemas mais inteligentes que possam se adaptar e aprender com seu ambiente.

## Como prototipar rapidamente, iterar e melhorar as capacidades do agente?

Este é um cenário em rápida evolução, mas existem algumas coisas que são comuns em quase todos os Frameworks de Agentes de IA que podem ajudá-lo a prototipar rápido e iterar, principalmente componentes modulares, ferramentas colaborativas e aprendizado em tempo real. Vamos explorar isso:

- **Use Componentes Modulares**: SDKs de IA oferecem componentes pré-construídos como conectores de IA e memória, chamadas de função usando linguagem natural ou plugins de código, templates de prompt e mais.
- **Aproveite Ferramentas Colaborativas**: Projete agentes com papéis e tarefas específicas, permitindo que testem e aprimorem fluxos de trabalho colaborativos.
- **Aprenda em Tempo Real**: Implemente ciclos de feedback onde agentes aprendem das interações e ajustam seu comportamento dinamicamente.

### Use Componentes Modulares

SDKs como o Microsoft Agent Framework oferecem componentes pré-construídos como conectores de IA, definições de ferramentas e gerenciamento de agentes.

**Como as equipes podem usar isso**: As equipes podem montar rapidamente esses componentes para criar um protótipo funcional sem começar do zero, permitindo experimentação e iteração rápidas.

**Como funciona na prática**: Você pode usar um parser pré-construído para extrair informações da entrada do usuário, um módulo de memória para armazenar e recuperar dados, e um gerador de prompts para interagir com usuários, tudo sem precisar construir esses componentes do zero.

**Exemplo de código**. Vamos ver um exemplo de como usar o Microsoft Agent Framework com `FoundryChatClient` para fazer o modelo responder à entrada do usuário com chamadas de ferramenta:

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

O que você pode ver neste exemplo é como aproveitar um parser pré-construído para extrair informações chave da entrada do usuário, como origem, destino e data de uma solicitação de reserva de voo. Essa abordagem modular permite que você foque na lógica de alto nível.

### Aproveite Ferramentas Colaborativas

Frameworks como o Microsoft Agent Framework facilitam a criação de múltiplos agentes que podem trabalhar juntos.

**Como as equipes podem usar isso**: As equipes podem projetar agentes com papéis e tarefas específicas, permitindo testar e aprimorar fluxos colaborativos e melhorar a eficiência geral do sistema.

**Como funciona na prática**: Você pode criar uma equipe de agentes onde cada agente tem uma função especializada, como recuperação de dados, análise ou tomada de decisão. Esses agentes podem se comunicar e compartilhar informações para atingir um objetivo comum, como responder a uma consulta do usuário ou completar uma tarefa.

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

O que você vê no código anterior é como criar uma tarefa que envolve múltiplos agentes trabalhando em conjunto para analisar dados. Cada agente executa uma função específica, e a tarefa é realizada coordenando os agentes para alcançar o resultado desejado. Criando agentes dedicados com papéis especializados, você pode melhorar a eficiência e o desempenho da tarefa.

### Aprenda em Tempo Real

Frameworks avançados fornecem capacidades para compreensão contextual em tempo real e adaptação.

**Como as equipes podem usar isso**: As equipes podem implementar ciclos de feedback onde agentes aprendem das interações e ajustam seu comportamento dinamicamente, levando a uma melhoria contínua e refinamento das capacidades.

**Como funciona na prática**: Os agentes podem analisar feedback do usuário, dados do ambiente e resultados de tarefas para atualizar sua base de conhecimento, ajustar algoritmos de decisão e melhorar o desempenho ao longo do tempo. Esse processo iterativo de aprendizado permite que agentes se adaptem a condições mutáveis e preferências do usuário, aumentando a eficácia geral do sistema.

## Quais são as diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service?

Existem várias formas de comparar essas abordagens, mas vamos ver algumas diferenças principais em termos de design, capacidades e casos de uso alvo:

## Microsoft Agent Framework (MAF)

O Microsoft Agent Framework fornece um SDK simplificado para construir agentes de IA usando `FoundryChatClient`. Ele permite que desenvolvedores criem agentes que utilizam modelos Azure OpenAI com chamadas de ferramenta integradas, gerenciamento de conversa e segurança de nível empresarial por meio da identidade Azure.

**Casos de Uso**: Construção de agentes de IA prontos para produção com uso de ferramentas, fluxos de trabalho multi-etapas e cenários de integração empresarial.

Aqui estão alguns conceitos centrais importantes do Microsoft Agent Framework:

- **Agentes**. Um agente é criado via `FoundryChatClient` e configurado com um nome, instruções e ferramentas. O agente pode:
  - **Processar mensagens do usuário** e gerar respostas usando modelos Azure OpenAI.
  - **Chamar ferramentas** automaticamente baseado no contexto da conversa.
  - **Manter estado da conversa** ao longo de múltiplas interações.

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

- **Ferramentas**. O framework suporta definir ferramentas como funções Python que o agente pode invocar automaticamente. As ferramentas são registradas na criação do agente:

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

- **Coordenação Multi-Agente**. Você pode criar múltiplos agentes com especializações diferentes e coordenar seu trabalho:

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

- **Integração com Identidade Azure**. O framework usa `AzureCliCredential` (ou `DefaultAzureCredential`) para autenticação segura sem chave, eliminando a necessidade de gerenciar diretamente chaves de API.

## Microsoft Foundry Agent Service

O Microsoft Foundry Agent Service (antigo Azure AI Agent Service) é uma plataforma gerenciada para construir, implantar e escalar agentes. Suporta agentes de prompt, agentes de prompt baseados em voz, e agentes hospedados, com modelos e ferramentas suportados pela Microsoft Foundry.

Foundry fornece identidade, escalabilidade e observabilidade. A escolha do tipo de agente determina se o Foundry gerencia a orquestração ou executa seu próprio código de agente.

Este curso usa Microsoft Agent Framework com Foundry Agent Service V2. Implante seu código de framework como um agente hospedado quando desejar hospedagem gerenciada pelo Foundry.

O status de prévia depende da capacidade. O Microsoft Copilot harness (prévia) é um runtime opcional, não o status do serviço inteiro.

Os trechos de SDK e os conceitos de thread/execução abaixo ilustram a API antiga do Agent Service, não a pilha V2 Responses API do curso. Use a [documentação atual de prompt-agent](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) para esse modelo. O exemplo antigo cria um agente com uma ferramenta definida pelo usuário:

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

### Conceitos centrais

O Microsoft Foundry Agent Service possui os seguintes conceitos centrais:

- **Agente**. O Microsoft Foundry Agent Service integra-se ao Microsoft Foundry. Dentro do Microsoft Foundry, um agente de IA atua como um microsserviço "inteligente" que pode ser usado para responder perguntas (RAG), executar ações ou automatizar completamente fluxos de trabalho. Isso é alcançado combinando o poder de modelos generativos de IA com ferramentas que permitem acessar e interagir com fontes de dados do mundo real. Aqui está um exemplo de agente:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Neste exemplo, um agente é criado com o modelo `gpt-5-mini`, um nome `my-agent`, e instruções `You are helpful agent`. O agente está equipado com ferramentas e recursos para executar tarefas de interpretação de código.

- **Thread e mensagens**. O thread é outro conceito importante. Ele representa uma conversa ou interação entre um agente e um usuário. Threads podem ser usados para acompanhar o progresso de uma conversa, armazenar informações de contexto e gerenciar o estado da interação. Aqui está um exemplo de thread:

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

    No código anterior, um thread é criado. Depois disso, uma mensagem é enviada ao thread. Ao chamar `create_and_process_run`, o agente é solicitado a realizar trabalho no thread. Finalmente, as mensagens são recuperadas e registradas para ver a resposta do agente. As mensagens indicam o progresso da conversa entre o usuário e o agente. Também é importante entender que as mensagens podem ser de tipos diferentes como texto, imagem ou arquivo, ou seja, o trabalho dos agentes resultou, por exemplo, em uma imagem ou uma resposta em texto. Como desenvolvedor, você pode então usar essa informação para processar ainda mais a resposta ou apresentá-la ao usuário.

- **Integração com Microsoft Agent Framework**. O Microsoft Foundry Agent Service funciona perfeitamente com o Microsoft Agent Framework, o que significa que você pode construir agentes usando `FoundryChatClient` e implantá-los via Agent Service para cenários de produção.

**Casos de Uso**: O Microsoft Foundry Agent Service é projetado para aplicações empresariais que exigem implantação de agentes de IA segura, escalável e flexível.

## Qual a diferença entre essas abordagens?
 
Parece que há sobreposição, mas existem algumas diferenças chave em termos de design, capacidades e casos de uso alvo:
 
- **Microsoft Agent Framework (MAF)**: É um SDK pronto para produção para construir agentes de IA. Ele oferece uma API simplificada para criar agentes com chamadas de ferramenta, gerenciamento de conversa e integração com identidade Azure.
- **Microsoft Foundry Agent Service**: É uma plataforma e serviço de implantação no Microsoft Foundry para agentes. Oferece conectividade embutida com serviços como Azure OpenAI, Azure AI Search, Bing Search e execução de código.
 
Ainda não tem certeza de qual escolher?

### Casos de Uso
 
Vamos ver se podemos ajudar você passando por alguns casos comuns:
 
> P: Estou construindo aplicações de agentes de IA para produção e quero começar rápido
>

>R: O Microsoft Agent Framework é uma ótima escolha. Ele fornece uma API simples, pythonica via `FoundryChatClient` que permite definir agentes com ferramentas e instruções em poucas linhas de código.

>P: Preciso de implantação de nível empresarial com integrações Azure como Search e execução de código
>
> R: O Microsoft Foundry Agent Service é a melhor opção. É um serviço de plataforma que fornece capacidades embutidas para múltiplos modelos, Azure AI Search, Bing Search e Azure Functions. Facilita construir seus agentes no Portal Foundry e implantá-los em escala.
 
> P: Ainda estou confuso, me dê apenas uma opção
>
> R: Comece com o Microsoft Agent Framework para construir seus agentes, e depois use o Microsoft Foundry Agent Service quando precisar implantar e escalar em produção. Essa abordagem permite iterar rapidamente na lógica do seu agente enquanto tem um caminho claro para implantação empresarial.
 
Vamos resumir as diferenças chave em uma tabela:

| Framework | Foco | Conceitos Centrais | Casos de Uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK de agente simplificado com chamada de ferramenta | Agentes, Ferramentas, Identidade Azure | Construindo agentes de IA, uso de ferramentas, fluxos de trabalho multi-etapas |
| Microsoft Foundry Agent Service | Modelos flexíveis, segurança empresarial, Geração de código, Chamada de ferramenta | Modularidade, Colaboração, Orquestração de processos | Implantação segura, escalável e flexível de agentes de IA |

## Tipos de agentes Microsoft em resumo

A Microsoft classifica agentes por plataforma, então a mesma palavra pode descrever escolhas diferentes. Comece com uma pergunta: **quem é o dono da orquestração e do runtime — Microsoft ou você?** Orquestração significa decidir o que acontece a seguir: chamar um modelo, usar uma ferramenta ou delegar trabalho. O runtime é o ambiente que executa essas etapas.

Mantenha essa pergunta separada dos tipos de agentes baseados em comportamento da Lição 01. Um assistente de viagem orientado a objetivos pode usar várias plataformas Microsoft diferentes. Aqui, você está escolhendo como construí-lo e executá-lo, não mudando seu objetivo. Primeiro decida quanto da execução do agente você precisa controlar, depois compare as opções de plataforma.

### Microsoft 365 Copilot

Se seus usuários trabalham no Microsoft 365 Copilot, escolha entre estender o próprio mecanismo do Copilot e conectar um agente com seu próprio mecanismo. Ambas as abordagens podem colocar um agente onde as pessoas trabalham; a diferença importante é quem controla seus modelos e orquestração.

| Tipo | O que é | Quem executa | Construa com |
| --- | --- | --- | --- |
| Agente declarativo | Adiciona suas instruções, conhecimento e ações ao orquestrador e modelos do Copilot. Herda segurança, conformidade e requisitos de IA Responsável do Microsoft 365. | A Microsoft executa o mecanismo no Microsoft 365. Não há hospedagem extra para o agente. | Agent Builder ou Copilot Studio; Work IQ Dev Tools é a recomendação atual para cenários pro-code suportados. |
| Agente com mecanismo personalizado | Permite escolher modelos, orquestração, conhecimento e habilidades para cenários complexos, autônomos ou de agente-para-agente. | Seu mecanismo escolhido roda fora da orquestração embutida do Copilot. Soluções personalizadas requerem hospedagem fora do Microsoft 365; o Copilot Studio oferece uma opção gerenciada. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Não escolha apenas pelo aplicativo onde o agente aparece. Uma experiência no Teams ou Outlook não significa automaticamente um agente declarativo. Se você precisa dos seus próprios modelos e orquestração por trás dessa experiência, considere um agente com mecanismo personalizado. Com um mecanismo personalizado, você também é responsável por garantir que sua solução atenda aos requisitos de segurança, conformidade e IA Responsável.

### Microsoft Foundry Agent Service

No Azure, o Foundry Agent Service oferece uma escolha semelhante entre configuração e código. Escolha um agente prompt quando instruções, um modelo e ferramentas descrevem o que você precisa. Escolha um agente hospedado quando seu aplicativo precisa fornecer a estrutura e orquestração.

| Tipo | O que é | Quem executa | Escolha quando |
| --- | --- | --- | --- |
| Agente prompt | Uma configuração versionada de modelo, instruções e ferramentas, invocada pela API Responses. | O Foundry executa orquestração e runtime. | Você quer o caminho mais rápido sem implantar código de orquestração. |
| Agente prompt baseado em voz | Um agente de voz em tempo real conectado via Voice Live. | O Foundry gerencia a orquestração de voz. | Você precisa de interações faladas sem hospedar orquestração de voz. |
| Agente hospedado | Seu código e estrutura, como Microsoft Agent Framework ou LangGraph, rodando em um container. | Você é dono da lógica do agente; o Foundry fornece endpoint, identidade, escalabilidade e observabilidade. | Você precisa da sua própria estrutura, estado, middleware ou orquestração multi-agente. Esse é o caminho de implantação para o código Agent Framework deste curso. |

Chamar o Foundry não requer um agente salvo. Chame diretamente a API Responses se seu aplicativo fornecer o modelo, instruções e ferramentas a cada solicitação. Mantenha essa opção distinta de um agente prompt salvo: a definição do agente vive no seu aplicativo, não em um recurso de agente Foundry versionado.

> [!NOTE]
> Workflows declarativos do Foundry (preview) foram aposentados em 1º de dezembro de 2026. Use orquestração baseada em código com Microsoft Agent Framework em vez disso. Essa aposentadoria não afeta orquestração baseada em código em agentes hospedados. Veja a [orientação de migração de workflow](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — um runtime, não um novo tipo de agente

Um harness é o mecanismo ao redor do modelo que executa o loop do agente. O **Microsoft Copilot harness (preview)** decide o próximo passo em tempo de execução, chama ferramentas, aplica habilidades, trabalha com arquivos em um sandbox e delega tarefas para subagentes. A Microsoft executa esse loop e sandbox; você fornece o conhecimento, habilidades e ferramentas.

**No Foundry (preview público)**, anunciado em 28 de outubro de 2026, o harness é um runtime opcional para agentes prompt. Seu recurso permanece um agente prompt, e você ainda o invoca pela API Responses. Selecionar esse runtime não transforma seu agente em um agente hospedado.

Ele adiciona ferramentas embutidas de sistema de arquivos, shell, web-fetch e subagentes, junto com ferramentas MCP suportadas e habilidades reutilizáveis empacotadas como pastas com `SKILL.md`. Cada conversa ganha um workspace sandbox separado. Conecte essa ideia à [engenharia de contexto na Lição 12](../12-context-engineering/README.md): habilidades dão ao agente procedimentos reutilizáveis e contexto de suporte para seu trabalho.

**No Copilot Studio (preview)**, o harness é uma alternativa ao harness padrão. Descreva o agente em linguagem natural em vez de criar tópicos de conversa explícitos. Habilidades substituem ferramentas prompt, hooks substituem tópicos e o interpretador de código está embutido. A memória (preview) adiciona contexto de interações anteriores; reveja a [Lição 13](../13-agent-memory/README.md) para os conceitos subjacentes de memória. Construir, testar, avaliar e usar esses agentes pode consumir Créditos Copilot por meio de cobrança baseada em uso.

Verifique os limites da prévia antes de escolhê-lo. No Foundry, selecione o harness apenas na criação do agente; você não pode trocar um agente existente, e trazer seu próprio modelo (BYOM) não é suportado. No Copilot Studio, você também escolhe na criação, mas a documentação atual suporta criar um agente com harness a partir de um agente com harness padrão; transferência de volta não é suportada. Não presuma que as duas plataformas tenham opções de migração idênticas. A Microsoft não recomenda a prévia do harness Foundry para cargas de trabalho em produção.

### Qual devo escolher?

> P: Meu agente está no Teams ou Outlook, e eu quero que a Microsoft execute tudo.
>
> R: Escolha um agente declarativo usando o mecanismo do Microsoft 365 Copilot.

> P: Quero o agente governado mais rápido no Azure.
>
> R: Comece com um agente prompt Foundry.

> P: Meu agente prompt precisa de trabalho multi-etapas com arquivos, ferramentas e habilidades, e prévia é aceitável.
>
> R: Considere um agente prompt com o Microsoft Copilot harness (preview).

> P: Preciso da minha própria estrutura, estado, middleware ou orquestração multi-agente.
>
> R: Escolha um agente hospedado Foundry.

> P: Preciso dos meus próprios modelos e orquestração, mas os usuários encontram o agente no Microsoft 365 Copilot.
>
> R: Escolha um agente com mecanismo personalizado.

Regra prática: **Quer que a Microsoft execute o cérebro? Agente declarativo ou prompt. Precisa ser dono do cérebro? Agente com mecanismo personalizado ou hospedado.** Aqui, "cérebro" significa orquestração, não apenas seleção de modelo.

### Verificação de conhecimento

**1. O Microsoft Copilot harness é um novo tipo de agente?**

<details>
<summary>Resposta</summary>

Não. É uma escolha de runtime; um agente prompt Foundry continua sendo um agente prompt.
</details>

**2. Qual tipo de agente Foundry implanta código do Microsoft Agent Framework?**

<details>
<summary>Resposta</summary>

Um agente hospedado.
</details>

**3. Qual tipo de agente Microsoft 365 usa o orquestrador próprio do Copilot?**

<details>
<summary>Resposta</summary>

Um agente declarativo.
</details>

## Posso integrar minhas ferramentas existentes do ecossistema Azure diretamente ou preciso de soluções independentes?

A resposta é sim, você pode integrar suas ferramentas existentes do ecossistema Azure diretamente especialmente com o Microsoft Foundry Agent Service, pois ele foi construído para funcionar perfeitamente com outros serviços Azure. Você poderia, por exemplo, integrar Bing, Azure AI Search e Azure Functions. Há também uma integração profunda com o Microsoft Foundry.

O Microsoft Agent Framework também se integra com serviços Azure através do `FoundryChatClient` e identidade Azure, permitindo que você chame serviços Azure diretamente das ferramentas do seu agente.

## Códigos de exemplo

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Quer mais perguntas sobre frameworks de agentes de IA?

Participe do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para encontrar outros alunos, participar de office hours e tirar suas dúvidas sobre Agentes de IA.

## Referências

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Visão geral do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparar agentes declarativos e agentes com mecanismo personalizado do Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Visão geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agentes prompt no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Usar o Microsoft Copilot harness com agentes prompt (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anúncio do Microsoft Copilot harness no Foundry (28 de outubro de 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness no Copilot Studio (preview)</a>

## Lição Anterior

[Introdução a Agentes de IA e Casos de Uso de Agente](../01-intro-to-ai-agents/README.md)

## Próxima Lição

[Compreendendo Padrões de Design Agentes](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->