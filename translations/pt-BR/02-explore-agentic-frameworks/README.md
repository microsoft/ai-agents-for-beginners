[![Explorando frameworks de agentes de IA](../../../translated_images/pt-BR/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# Explore os frameworks de agentes de IA

Os frameworks de agentes de IA são plataformas de software projetadas para simplificar a criação, a implantação e o gerenciamento de agentes de IA. Esses frameworks fornecem aos desenvolvedores componentes pré-criados, abstrações e ferramentas que simplificam o desenvolvimento de sistemas de IA complexos.

Esses frameworks ajudam os desenvolvedores a se concentrar nos aspectos exclusivos de suas aplicações, oferecendo abordagens padronizadas para desafios comuns no desenvolvimento de agentes de IA. Eles melhoram a escalabilidade, a acessibilidade e a eficiência na criação de sistemas de IA.

## Introdução 

Esta lição abordará:

- O que são frameworks de agentes de IA e o que eles permitem que os desenvolvedores façam?
- Como as equipes podem usá-los para criar protótipos, iterar e aprimorar rapidamente os recursos de seus agentes?
- Quais são as diferenças entre os frameworks e as ferramentas criados pela Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Serviço de Agentes do Microsoft Foundry</a> e o <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrar diretamente minhas ferramentas existentes do ecossistema do Azure ou preciso de soluções independentes?
- O que é o Serviço de Agentes do Microsoft Foundry e como ele pode me ajudar?
- Quais tipos de agentes da Microsoft atendem às suas necessidades e como o harness do Microsoft Copilot (versão prévia) altera o runtime?

## Objetivos de aprendizagem

Os objetivos desta lição são ajudar você a entender:

- O papel dos frameworks de agentes de IA no desenvolvimento de IA.
- Como aproveitar os frameworks de agentes de IA para criar agentes inteligentes.
- Os principais recursos habilitados pelos frameworks de agentes de IA.
- As diferenças entre o Microsoft Agent Framework e o Serviço de Agentes do Microsoft Foundry.
- Como escolher os tipos de agentes da Microsoft conforme quem controla a orquestração e o runtime, e como distinguir um tipo de agente do harness do Microsoft Copilot (versão prévia).

## O que são frameworks de agentes de IA e o que eles permitem que os desenvolvedores façam?

Os frameworks tradicionais de IA podem ajudar você a integrar IA aos seus aplicativos e torná-los melhores das seguintes maneiras:

- **Personalização**: a IA pode analisar o comportamento e as preferências dos usuários para oferecer recomendações, conteúdo e experiências personalizados.
Exemplo: serviços de streaming como a Netflix usam IA para sugerir filmes e séries com base no histórico de visualização, aumentando o engajamento e a satisfação dos usuários.
- **Automação e eficiência**: a IA pode automatizar tarefas repetitivas, simplificar fluxos de trabalho e melhorar a eficiência operacional.
Exemplo: aplicativos de atendimento ao cliente usam chatbots com tecnologia de IA para lidar com dúvidas comuns, reduzindo o tempo de resposta e liberando agentes humanos para questões mais complexas.
- **Experiência do usuário aprimorada**: a IA pode melhorar a experiência geral do usuário oferecendo recursos inteligentes, como reconhecimento de voz, processamento de linguagem natural e texto preditivo.
Exemplo: assistentes virtuais como a Siri e o Google Assistant usam IA para entender e responder a comandos de voz, facilitando a interação dos usuários com seus dispositivos.

### Parece ótimo, certo? Então, por que precisamos do framework de agentes de IA?

Os frameworks de agentes de IA vão além dos frameworks de IA. Eles foram projetados para possibilitar a criação de agentes inteligentes que podem interagir com usuários, outros agentes e o ambiente para alcançar objetivos específicos. Esses agentes podem apresentar comportamento autônomo, tomar decisões e se adaptar a condições variáveis. Vamos conhecer alguns dos principais recursos habilitados pelos frameworks de agentes de IA:

- **Colaboração e coordenação entre agentes**: permitem a criação de vários agentes de IA que podem trabalhar juntos, comunicar-se e coordenar-se para resolver tarefas complexas.
- **Automação e gerenciamento de tarefas**: oferecem mecanismos para automatizar fluxos de trabalho com várias etapas, delegar tarefas e gerenciar dinamicamente as tarefas entre agentes.
- **Compreensão e adaptação contextual**: permitem que os agentes entendam o contexto, se adaptem a ambientes variáveis e tomem decisões com base em informações em tempo real.

Em resumo, os agentes permitem fazer mais, levar a automação a outro patamar e criar sistemas mais inteligentes que podem se adaptar e aprender com o ambiente.

## Como criar protótipos, iterar e aprimorar rapidamente os recursos do agente?

O cenário está evoluindo rapidamente, mas há alguns aspectos comuns à maioria dos frameworks de agentes de IA que podem ajudar você a criar protótipos e iterar rapidamente: componentes modulares, ferramentas colaborativas e aprendizado em tempo real. Vamos explorá-los:

- **Use componentes modulares**: os SDKs de IA oferecem componentes pré-criados, como conectores de IA e memória, chamadas de funções usando linguagem natural ou plug-ins de código, modelos de prompt e muito mais.
- **Aproveite as ferramentas colaborativas**: projete agentes com funções e tarefas específicas, permitindo que testem e aprimorem fluxos de trabalho colaborativos.
- **Aprenda em tempo real**: implemente ciclos de feedback em que os agentes aprendem com as interações e ajustam seu comportamento dinamicamente.

### Use componentes modulares

SDKs como o Microsoft Agent Framework oferecem componentes pré-criados, como conectores de IA, definições de ferramentas e gerenciamento de agentes.

**Como as equipes podem usá-los**: as equipes podem combinar rapidamente esses componentes para criar um protótipo funcional sem começar do zero, permitindo experimentação e iteração rápidas.

**Como funciona na prática**: você pode usar um analisador sintático pré-criado para extrair informações da entrada do usuário, um módulo de memória para armazenar e recuperar dados e um gerador de prompts para interagir com os usuários, tudo isso sem precisar criar esses componentes do zero.

**Código de exemplo**. Vamos ver um exemplo de como você pode usar o Microsoft Agent Framework com `FoundryChatClient` para fazer o modelo responder à entrada do usuário com chamadas de ferramentas:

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

Neste exemplo, você pode ver como aproveitar um analisador sintático pré-criado para extrair informações importantes da entrada do usuário, como a origem, o destino e a data de uma solicitação de reserva de voo. Essa abordagem modular permite que você se concentre na lógica de alto nível.

### Aproveite as ferramentas colaborativas

Frameworks como o Microsoft Agent Framework facilitam a criação de vários agentes que podem trabalhar juntos.

**Como as equipes podem usá-los**: as equipes podem projetar agentes com funções e tarefas específicas, permitindo que testem e aprimorem fluxos de trabalho colaborativos e melhorem a eficiência geral do sistema.

**Como funciona na prática**: você pode criar uma equipe de agentes em que cada agente tem uma função especializada, como recuperação de dados, análise ou tomada de decisões. Esses agentes podem se comunicar e compartilhar informações para alcançar um objetivo comum, como responder a uma consulta do usuário ou concluir uma tarefa.

**Código de exemplo (Microsoft Agent Framework)**:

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

O código anterior mostra como criar uma tarefa que envolve vários agentes trabalhando juntos para analisar dados. Cada agente executa uma função específica, e a tarefa é realizada coordenando os agentes para alcançar o resultado desejado. Ao criar agentes dedicados com funções especializadas, você pode melhorar a eficiência e o desempenho das tarefas.

### Aprenda em tempo real

Frameworks avançados oferecem recursos para compreensão contextual e adaptação em tempo real.

**Como as equipes podem usá-los**: as equipes podem implementar ciclos de feedback em que os agentes aprendem com as interações e ajustam seu comportamento dinamicamente, aprimorando e refinando continuamente seus recursos.

**Como funciona na prática**: os agentes podem analisar o feedback dos usuários, os dados do ambiente e os resultados das tarefas para atualizar sua base de conhecimento, ajustar algoritmos de tomada de decisão e melhorar o desempenho ao longo do tempo. Esse processo de aprendizado iterativo permite que os agentes se adaptem a condições variáveis e às preferências dos usuários, aumentando a eficácia geral do sistema.

## Quais são as diferenças entre o Microsoft Agent Framework e o Serviço de Agentes do Microsoft Foundry?

Há várias maneiras de comparar essas abordagens, mas vamos analisar algumas diferenças importantes em termos de design, recursos e casos de uso previstos:

## Microsoft Agent Framework (MAF)

O Microsoft Agent Framework fornece SDKs para criar agentes e fluxos de trabalho multiagente. `FoundryChatClient` conecta seu aplicativo a uma implantação de modelo em um projeto do Foundry; ele não cria nem publica um agente gerenciado pelo Foundry. O código e as ferramentas são executados no processo que faz a chamada, e a identidade do Azure permite acesso sem chave.

**Casos de uso**: criação de agentes de IA prontos para produção, com uso de ferramentas, fluxos de trabalho com várias etapas e cenários de integração empresarial.

Estes são alguns conceitos fundamentais importantes do Microsoft Agent Framework:

- **Agentes**. `FoundryChatClient` é o cliente do modelo. A chamada de `provider.as_agent()` cria um agente do Agent Framework no seu aplicativo, configurado com um nome, instruções e ferramentas. O agente pode:
  - **Processar mensagens do usuário** e gerar respostas usando uma implantação de modelo no seu projeto do Foundry.
  - **Chamar ferramentas** automaticamente com base no contexto da conversa.
  - **Dar continuidade a uma conversa** quando seu aplicativo reutiliza o mesmo thread.

  Veja um trecho de código que mostra como criar um agente:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Ferramentas**. O framework permite definir ferramentas como funções Python que o agente pode invocar automaticamente. As ferramentas são registradas durante a criação do agente:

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

- **Coordenação multiagente**. Você pode criar vários agentes com diferentes especializações e coordenar o trabalho deles:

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

- **Integração com a identidade do Azure**. O framework usa `AzureCliCredential` (ou `DefaultAzureCredential`) para autenticação segura e sem chave, eliminando a necessidade de gerenciar chaves de API diretamente.

## Serviço de Agentes do Microsoft Foundry

O Serviço de Agentes do Microsoft Foundry (anteriormente Serviço de Agentes de IA do Azure) é uma plataforma gerenciada para criar, implantar e dimensionar agentes. Ele dá suporte a agentes de prompt, agentes de prompt baseados em voz e agentes hospedados, com modelos e ferramentas compatíveis do Microsoft Foundry.

O Foundry oferece identidade, dimensionamento e observabilidade. O tipo de agente escolhido determina se o Foundry gerencia a orquestração ou executa seu próprio código de agente.

O notebook Python principal executa o agente no seu kernel e envia solicitações à API Responses do projeto. Para executar o agente no Foundry, crie um agente de prompt gerenciado ou implante o código do seu framework como um agente hospedado.

### Crie um agente de prompt gerenciado

Ao contrário de `provider.as_agent()`, `project.agents.create_version()` salva uma definição com controle de versão no seu projeto. Este exemplo usa a configuração de [Configuração do curso](../00-course-setup/README.md). Ele faz duas perguntas a um assistente de cardápio na mesma conversa e, em seguida, exclui a conversa e a versão que criou.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Crie um agente de prompt com o harness do Microsoft Copilot (versão prévia)

O harness é um runtime opcional para um **novo agente de prompt**, não outro tipo de agente. Execute o [exemplo de criação e invocação do harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) a partir da raiz do repositório depois de concluir a [Configuração do curso](../00-course-setup/README.md). Ele usa o endpoint do projeto e a implantação do modelo em `.env`, cria um agente de prompt com nome exclusivo, invoca-o por meio de um cliente Responses no escopo do agente e, em seguida, exclui a conversa e o agente.

O exemplo pede ao harness que crie e leia um itinerário fictício em seu espaço de trabalho isolado. As ferramentas de espaço de trabalho internas são habilitadas por padrão, mas a disponibilidade de modelos e ferramentas depende da região do projeto e da política do serviço. O projeto precisa da função **Usuário do Foundry**, e o modelo deve oferecer suporte a raciocínio e chamadas de ferramentas em uma região compatível com o harness. Os recursos em versão prévia podem mudar, e a Microsoft não recomenda o uso da versão prévia do harness do Foundry em produção. O harness exige uma conversa explícita e o endpoint no escopo do agente; não o substitua pelo endpoint Responses no nível do projeto nem por `previous_response_id`.

### Implante um agente hospedado

Um agente hospedado executa seu código de framework no Foundry. Ao contrário do exemplo de agente de prompt acima, esse caminho empacota e implanta o código do aplicativo e exige a função **Gerente de Projeto do Foundry**, um projeto/modelo compatível e pré-requisitos para agentes hospedados, como o Application Insights. Siga o [início rápido de agentes hospedados](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e o [exemplo de Responses do Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) para conhecer um fluxo de trabalho completo e atualizado de criação, implantação, invocação e limpeza.

O [host de Responses do LangGraph da Lição 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) existente demonstra como o código de um framework pode servir localmente ao protocolo Responses; isso, por si só, não é uma implantação no Foundry. Consulte a [Lição 16](../16-deploying-scalable-agents/README.md) para ver padrões de implantação em produção.

### Conceitos fundamentais

- **Versão do agente**: o modelo, as instruções e as ferramentas armazenados no Foundry. Referenciar o agente pelo nome permite que o serviço use essa definição em cada turno.
- **Conversa**: o histórico no serviço compartilhado por ambas as chamadas. Reutilizar o ID permite que o assistente de cardápio entenda a que “isso” se refere.
- **Resposta**: o resultado de um turno, que pode incluir texto e chamadas de ferramentas. Leia `output_text` para obter uma resposta em texto.

Consulte o [início rápido de agente de prompt do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) para conhecer o ciclo de vida do serviço e exemplos em outras linguagens.

**Casos de uso**: o Serviço de Agentes do Microsoft Foundry foi projetado para aplicações empresariais que exigem implantação segura, escalável e flexível de agentes de IA.

## Qual é a diferença entre essas abordagens?
 
Parece haver sobreposição, mas existem algumas diferenças importantes em termos de design, recursos e casos de uso previstos:
 
- **Microsoft Agent Framework (MAF)**: é um SDK pronto para produção para criar agentes de IA. Ele fornece uma API simplificada para criar agentes com chamadas de ferramentas, gerenciamento de conversas e integração com a identidade do Azure.
- **Serviço de Agentes do Microsoft Foundry**: é uma plataforma e um serviço de implantação de agentes no Microsoft Foundry. Ele oferece conectividade integrada a serviços como Azure OpenAI, Azure AI Search, Bing Search e execução de código.
 
Ainda não sabe qual escolher?

### Casos de uso
 
Vamos ver se podemos ajudar você analisando alguns casos de uso comuns:
 
> P: Estou criando aplicações de agentes de IA para produção e quero começar rapidamente
>

>R: O Microsoft Agent Framework é uma ótima opção. Ele oferece uma API simples e idiomática do Python por meio de `FoundryChatClient` que permite definir agentes com ferramentas e instruções em apenas algumas linhas de código.

>P: Preciso de uma implantação de nível empresarial com integrações do Azure, como Search e execução de código
>
> R: O Microsoft Foundry Agent Service é a melhor opção. É um serviço de plataforma que oferece recursos integrados para vários modelos, Azure AI Search, Bing Search e Azure Functions. Ele facilita a criação de agentes no Foundry Portal e a implantação deles em escala.
 
> P: Ainda estou confuso, me dê apenas uma opção
>
> R: Comece com o Microsoft Agent Framework para criar seus agentes e, depois, use o Microsoft Foundry Agent Service quando precisar implantá-los e escalá-los em produção. Essa abordagem permite iterar rapidamente na lógica do agente, mantendo um caminho claro para a implantação empresarial.
 
Vamos resumir as principais diferenças em uma tabela:

| Framework | Foco | Conceitos principais | Casos de uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK simplificado para agentes com chamada de ferramentas | Agentes, ferramentas, Azure Identity | Criação de agentes de IA, uso de ferramentas, fluxos de trabalho com várias etapas |
| Microsoft Foundry Agent Service | Modelos flexíveis, segurança empresarial, geração de código, chamada de ferramentas | Modularidade, colaboração, orquestração de processos | Implantação segura, escalável e flexível de agentes de IA |

## Tipos de agentes da Microsoft em resumo

A Microsoft classifica os agentes por plataforma, então a mesma palavra pode descrever opções diferentes. Comece com uma pergunta: **quem controla a orquestração e o runtime — a Microsoft ou você?** Orquestração significa decidir o que acontece a seguir: chamar um modelo, usar uma ferramenta ou delegar trabalho. O runtime é o ambiente que executa essas etapas.

Mantenha essa pergunta separada dos tipos de agentes baseados em comportamento da Lição 01. Um assistente de viagem baseado em objetivos pode usar várias plataformas diferentes da Microsoft. Aqui, você está escolhendo como criar e executar o agente, não mudando seu objetivo. Primeiro, decida quanto da execução do agente você precisa controlar e, depois, compare as opções de plataforma.

### Microsoft 365 Copilot

Se seus usuários trabalham no Microsoft 365 Copilot, escolha entre estender o próprio mecanismo do Copilot e conectar um agente com mecanismo próprio. Ambas as abordagens podem disponibilizar um agente onde as pessoas trabalham; a diferença importante é quem controla os modelos e a orquestração.

| Tipo | O que é | Quem o executa | Criar com |
| --- | --- | --- | --- |
| Agente declarativo | Adiciona suas instruções, conhecimento e ações ao orquestrador e aos modelos do Copilot. Herda os requisitos de segurança, conformidade e IA Responsável do Microsoft 365. | A Microsoft executa o mecanismo no Microsoft 365. Não é necessário hospedar o agente separadamente. | Agent Builder ou Copilot Studio; Work IQ Dev Tools é a recomendação atual para cenários de código profissional com suporte. |
| Agente de mecanismo personalizado | Permite escolher modelos, orquestração, conhecimento e habilidades para cenários complexos, autônomos ou entre agentes. | O mecanismo escolhido por você é executado fora da orquestração integrada do Copilot. Soluções personalizadas exigem hospedagem fora do Microsoft 365; o Copilot Studio oferece uma opção gerenciada. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Não escolha apenas pelo aplicativo em que o agente aparece. Uma experiência no Teams ou no Outlook não significa automaticamente que se trata de um agente declarativo. Se você precisa usar seus próprios modelos e orquestração nessa experiência, considere um agente de mecanismo personalizado. Com um mecanismo personalizado, você também é responsável por garantir que sua solução atenda aos requisitos de segurança, conformidade e IA Responsável.

### Microsoft Foundry Agent Service

No Azure, o Foundry Agent Service oferece uma escolha semelhante entre configuração e código. Escolha um agente de prompt quando instruções, um modelo e ferramentas atenderem às suas necessidades. Escolha um agente hospedado quando seu aplicativo precisar fornecer o framework e a orquestração.

| Tipo | O que é | Quem o executa | Escolha quando |
| --- | --- | --- | --- |
| Agente de prompt | Uma configuração versionada de modelo, instruções e ferramentas, invocada por meio da Responses API. | O Foundry executa a orquestração e o runtime. | Você quer o caminho mais rápido, sem implantar código de orquestração. |
| Agente de prompt com o harness do Microsoft Copilot (versão prévia) | O mesmo tipo de agente de prompt, com um runtime gerenciado opcional do harness. | O Foundry executa o harness e seu espaço de trabalho isolado. | Você precisa de suporte para tarefas de várias etapas com arquivos, ferramentas ou habilidades e aceita as limitações da versão prévia. |
| Agente de prompt baseado em voz | Um agente de voz em tempo real conectado por meio do Voice Live. | O Foundry gerencia a orquestração de voz. | Você precisa de interações por voz sem hospedar a orquestração de voz. |
| Agente hospedado | Seu código e framework, como Microsoft Agent Framework ou LangGraph, em execução em um contêiner. | Você controla a lógica do agente; o Foundry fornece o ponto de extremidade, a identidade, o dimensionamento e a observabilidade. | Você precisa do seu próprio framework, estado, middleware ou orquestração multiagente. Este é o caminho de implantação para o código do Agent Framework deste curso. |

Chamar o Foundry não exige um agente salvo. Chame a Responses API diretamente se seu aplicativo fornecer o modelo, as instruções e as ferramentas em cada solicitação. Diferencie essa opção de um agente de prompt salvo: a definição do agente fica no seu aplicativo, e não em um recurso de agente versionado do Foundry.

> [!NOTE]
> Os fluxos de trabalho declarativos do Foundry (versão prévia) foram desativados em 1º de dezembro de 2026. Use a orquestração baseada em código com o Microsoft Agent Framework. Essa desativação não afeta a orquestração baseada em código em agentes hospedados. Consulte as [orientações para migração de fluxos de trabalho](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Harness do Microsoft Copilot — um runtime, não um novo tipo de agente

Um harness é o mecanismo em torno do modelo que executa o ciclo do agente. O **harness do Microsoft Copilot (versão prévia)** decide a próxima etapa em tempo de execução, chama ferramentas, aplica habilidades, trabalha com arquivos em uma área restrita e delega tarefas a subagentes. A Microsoft executa esse ciclo e essa área restrita; você fornece o conhecimento, as habilidades e as ferramentas.

**No Foundry (versão prévia pública)**, anunciado em 28 de outubro de 2026, o harness é um runtime opcional para agentes de prompt. Seu recurso continua sendo um agente de prompt, e você ainda o invoca por meio da Responses API. Selecionar esse runtime não transforma seu agente em um agente hospedado.

Ele adiciona ferramentas integradas de sistema de arquivos, shell, busca na Web e subagentes, além de ferramentas MCP compatíveis e habilidades reutilizáveis empacotadas como pastas com `SKILL.md`. Cada conversa recebe um espaço de trabalho separado em área restrita. Relacione essa ideia à [engenharia de contexto na Lição 12](../12-context-engineering/README.md): as habilidades fornecem ao agente procedimentos reutilizáveis e o contexto de apoio para seu trabalho.

**No Copilot Studio (versão prévia)**, o harness é uma alternativa ao harness padrão. Descreva o agente em linguagem natural em vez de criar tópicos de conversa explícitos. As habilidades substituem as ferramentas de prompt, os hooks substituem os tópicos e o interpretador de código é integrado. A memória (versão prévia) adiciona contexto de interações anteriores; consulte a [Lição 13](../13-agent-memory/README.md) para conhecer os conceitos de memória subjacentes. Criar, testar, avaliar e usar esses agentes pode consumir Créditos do Copilot por meio da cobrança baseada no uso.

Verifique as limitações da versão prévia antes de escolhê-la. No Foundry, selecione o harness somente ao criar o agente; não é possível trocar o harness de um agente existente, e o uso do seu próprio modelo não é compatível. No Copilot Studio, você também escolhe ao criar, mas a documentação atual permite criar um agente com harness a partir de um agente com harness padrão; a transferência de volta não é compatível. Não presuma que as duas plataformas oferecem as mesmas opções de migração. A Microsoft não recomenda o harness do Foundry em versão prévia para cargas de trabalho de produção.

### Qual devo escolher?

> P: Meu agente fica no Teams ou no Outlook, e quero que a Microsoft execute tudo.
>
> R: Escolha um agente declarativo que use o mecanismo do Microsoft 365 Copilot.

> P: Quero o agente governado mais rápido no Azure.
>
> R: Comece com um agente de prompt do Foundry.

> P: Meu agente de prompt precisa executar tarefas de várias etapas com arquivos, ferramentas e habilidades, e a versão prévia é aceitável.
>
> R: Considere um agente de prompt com o harness do Microsoft Copilot (versão prévia).

> P: Preciso do meu próprio framework, estado, middleware ou orquestração multiagente.
>
> R: Escolha um agente hospedado do Foundry.

> P: Preciso dos meus próprios modelos e orquestração, mas os usuários encontram o agente no Microsoft 365 Copilot.
>
> R: Escolha um agente de mecanismo personalizado.

Regra geral: **Quer que a Microsoft execute o cérebro? Agente declarativo ou de prompt. Precisa controlar o cérebro? Agente de mecanismo personalizado ou hospedado.** Aqui, "cérebro" significa orquestração, não apenas a seleção do modelo.

### Verificação de conhecimentos

**1. O harness do Microsoft Copilot é um novo tipo de agente?**

<details>
<summary>Resposta</summary>

Não. É uma opção de runtime; um agente de prompt do Foundry continua sendo um agente de prompt.
</details>

**2. Qual tipo de agente do Foundry implanta código do Microsoft Agent Framework?**

<details>
<summary>Resposta</summary>

Um agente hospedado.
</details>

**3. Qual tipo de agente do Microsoft 365 usa o próprio orquestrador do Copilot?**

<details>
<summary>Resposta</summary>

Um agente declarativo.
</details>

## Posso integrar diretamente minhas ferramentas existentes do ecossistema Azure ou preciso de soluções independentes?

A resposta é sim: você pode integrar diretamente suas ferramentas existentes do ecossistema Azure, especialmente com o Microsoft Foundry Agent Service, pois ele foi desenvolvido para funcionar perfeitamente com outros serviços do Azure. Por exemplo, você pode integrar o Bing, o Azure AI Search e o Azure Functions. Também há uma integração profunda com o Microsoft Foundry.

O Microsoft Agent Framework também se integra aos serviços do Azure por meio de `FoundryChatClient` e da identidade do Azure, permitindo que você chame serviços do Azure diretamente pelas ferramentas do seu agente.

## Códigos de exemplo

Para o notebook do Foundry, conclua as [etapas de configuração do curso e verificações de entrada](../00-course-setup/README.md#verify-your-setup). O notebook separado do Azure OpenAI chama um modelo diretamente; uma execução bem-sucedida nele não verifica o acesso ao seu projeto do Foundry.

- Exercício no portal: [Criar um agente no Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Criar e invocar um agente de prompt do Foundry com o harness do Copilot (versão prévia)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implantar um agente hospedado do Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Tem mais dúvidas sobre frameworks de agentes de IA?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de sessões de atendimento e tirar suas dúvidas sobre agentes de IA.

## Referências

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Visão geral do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparar agentes declarativos e de mecanismo personalizado do Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Visão geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agentes de prompt no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implantar um agente hospedado</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exemplo de agente hospedado do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Usar o harness do Microsoft Copilot com agentes de prompt (versão prévia)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anúncio do harness do Microsoft Copilot no Foundry (28 de outubro de 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Harness do Microsoft Copilot no Copilot Studio (versão prévia)</a>

## Lição anterior

[Introdução aos agentes de IA e casos de uso de agentes](../01-intro-to-ai-agents/README.md)

## Próxima lição

[Compreendendo os padrões de design agêntico](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->