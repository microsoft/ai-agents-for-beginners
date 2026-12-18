[![Explorando frameworks de agentes de IA](../../../translated_images/pt-BR/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# Explore frameworks de agentes de IA

Frameworks de agentes de IA são plataformas de software projetadas para simplificar a criação, a implantação e o gerenciamento de agentes de IA. Esses frameworks fornecem aos desenvolvedores componentes, abstrações e ferramentas pré-criados que agilizam o desenvolvimento de sistemas de IA complexos.

Esses frameworks ajudam os desenvolvedores a se concentrarem nos aspectos exclusivos de suas aplicações, fornecendo abordagens padronizadas para desafios comuns no desenvolvimento de agentes de IA. Eles aumentam a escalabilidade, a acessibilidade e a eficiência na criação de sistemas de IA.

## Introdução 

Esta lição abordará:

- O que são frameworks de agentes de IA e o que eles permitem que os desenvolvedores façam?
- Como as equipes podem usá-los para prototipar, iterar e aprimorar rapidamente os recursos de seus agentes?
- Quais são as diferenças entre os frameworks e as ferramentas criados pela Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e o <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrar diretamente minhas ferramentas existentes do ecossistema do Azure ou preciso de soluções independentes?
- O que é o Microsoft Foundry Agent Service e como ele pode me ajudar?
- Quais tipos de agentes da Microsoft atendem às suas necessidades e como a estrutura do Microsoft Copilot (versão prévia) altera o runtime?

## Objetivos de aprendizagem

Os objetivos desta lição são ajudar você a entender:

- O papel dos frameworks de agentes de IA no desenvolvimento de IA.
- Como aproveitar frameworks de agentes de IA para criar agentes inteligentes.
- Os principais recursos habilitados pelos frameworks de agentes de IA.
- As diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service.
- Como escolher tipos de agentes da Microsoft com base em quem controla a orquestração e o runtime, e diferenciar um tipo de agente da estrutura do Microsoft Copilot (versão prévia).

## O que são frameworks de agentes de IA e o que eles permitem que os desenvolvedores façam?

Os frameworks tradicionais de IA podem ajudar você a integrar IA aos seus aplicativos e aprimorá-los das seguintes maneiras:

- **Personalização**: A IA pode analisar o comportamento e as preferências dos usuários para fornecer recomendações, conteúdo e experiências personalizados.
Exemplo: serviços de streaming como a Netflix usam IA para sugerir filmes e séries com base no histórico de visualização, aumentando o engajamento e a satisfação dos usuários.
- **Automação e eficiência**: A IA pode automatizar tarefas repetitivas, simplificar fluxos de trabalho e melhorar a eficiência operacional.
Exemplo: aplicativos de atendimento ao cliente usam chatbots com IA para lidar com dúvidas comuns, reduzindo o tempo de resposta e liberando os atendentes para questões mais complexas.
- **Experiência do usuário aprimorada**: A IA pode melhorar a experiência geral do usuário ao oferecer recursos inteligentes, como reconhecimento de voz, processamento de linguagem natural e texto preditivo.
Exemplo: assistentes virtuais como Siri e Google Assistant usam IA para entender e responder a comandos de voz, facilitando a interação dos usuários com seus dispositivos.

### Tudo isso parece ótimo, certo? Então, por que precisamos de frameworks de agentes de IA?

Os frameworks de agentes de IA representam algo além dos frameworks de IA. Eles foram projetados para possibilitar a criação de agentes inteligentes capazes de interagir com usuários, outros agentes e o ambiente para alcançar objetivos específicos. Esses agentes podem apresentar comportamento autônomo, tomar decisões e se adaptar a condições variáveis. Vamos conferir alguns dos principais recursos habilitados pelos frameworks de agentes de IA:

- **Colaboração e coordenação entre agentes**: Permitem criar vários agentes de IA que podem trabalhar juntos, comunicar-se e coordenar-se para resolver tarefas complexas.
- **Automação e gerenciamento de tarefas**: Fornecem mecanismos para automatizar fluxos de trabalho com várias etapas, delegar tarefas e gerenciar dinamicamente as tarefas entre agentes.
- **Compreensão contextual e adaptação**: Dão aos agentes a capacidade de entender o contexto, adaptar-se a ambientes em mudança e tomar decisões com base em informações em tempo real.

Em resumo, os agentes permitem fazer mais, levar a automação ao próximo nível e criar sistemas mais inteligentes, capazes de se adaptar e aprender com o ambiente.

## Como prototipar, iterar e aprimorar rapidamente os recursos dos agentes?

Este é um cenário que evolui rapidamente, mas há aspectos comuns à maioria dos frameworks de agentes de IA que podem ajudar você a prototipar e iterar com rapidez: componentes modulares, ferramentas colaborativas e aprendizado em tempo real. Vamos explorá-los:

- **Use componentes modulares**: Os SDKs de IA oferecem componentes pré-criados, como conectores de IA e memória, chamadas de função usando linguagem natural ou plug-ins de código, modelos de prompt e muito mais.
- **Aproveite ferramentas colaborativas**: Projete agentes com funções e tarefas específicas, permitindo que eles testem e aprimorem fluxos de trabalho colaborativos.
- **Aprenda em tempo real**: Implemente ciclos de feedback nos quais os agentes aprendem com as interações e ajustam seu comportamento dinamicamente.

### Use componentes modulares

SDKs como o Microsoft Agent Framework oferecem componentes pré-criados, como conectores de IA, definições de ferramentas e gerenciamento de agentes.

**Como as equipes podem usar esses componentes**: As equipes podem combinar esses componentes rapidamente para criar um protótipo funcional sem começar do zero, permitindo experimentar e iterar com rapidez.

**Como funciona na prática**: Você pode usar um analisador pré-criado para extrair informações da entrada do usuário, um módulo de memória para armazenar e recuperar dados e um gerador de prompts para interagir com os usuários, tudo isso sem precisar criar esses componentes do zero.

**Exemplo de código**. Vamos ver um exemplo de como você pode usar o Microsoft Agent Framework com `FoundryChatClient` para fazer com que o modelo responda às entradas do usuário usando chamadas de ferramentas:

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

Neste exemplo, você pode ver como aproveitar um analisador pré-criado para extrair informações importantes da entrada do usuário, como a origem, o destino e a data de uma solicitação de reserva de voo. Essa abordagem modular permite que você se concentre na lógica de alto nível.

### Aproveite ferramentas colaborativas

Frameworks como o Microsoft Agent Framework facilitam a criação de vários agentes que podem trabalhar juntos.

**Como as equipes podem usar esses recursos**: As equipes podem projetar agentes com funções e tarefas específicas, permitindo que testem e aprimorem fluxos de trabalho colaborativos e melhorem a eficiência geral do sistema.

**Como funciona na prática**: Você pode criar uma equipe de agentes em que cada agente tenha uma função especializada, como recuperação de dados, análise ou tomada de decisões. Esses agentes podem se comunicar e compartilhar informações para alcançar um objetivo comum, como responder a uma consulta do usuário ou concluir uma tarefa.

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

No código anterior, você pode ver como criar uma tarefa que envolve vários agentes trabalhando juntos para analisar dados. Cada agente executa uma função específica, e a tarefa é realizada coordenando os agentes para alcançar o resultado desejado. Ao criar agentes dedicados com funções especializadas, você pode aumentar a eficiência e o desempenho das tarefas.

### Aprenda em tempo real

Frameworks avançados oferecem recursos para compreensão e adaptação contextuais em tempo real.

**Como as equipes podem usar esses recursos**: As equipes podem implementar ciclos de feedback nos quais os agentes aprendem com as interações e ajustam seu comportamento dinamicamente, aprimorando e refinando continuamente seus recursos.

**Como funciona na prática**: Os agentes podem analisar o feedback dos usuários, os dados do ambiente e os resultados das tarefas para atualizar sua base de conhecimento, ajustar algoritmos de tomada de decisão e melhorar o desempenho ao longo do tempo. Esse processo de aprendizado iterativo permite que os agentes se adaptem a condições e preferências dos usuários em constante mudança, melhorando a eficácia geral do sistema.

## Quais são as diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service?

Há muitas maneiras de comparar essas abordagens, mas vamos conferir algumas diferenças importantes em termos de design, recursos e casos de uso previstos:

## Microsoft Agent Framework (MAF)

O Microsoft Agent Framework fornece SDKs para criar agentes e fluxos de trabalho multiagente. `FoundryChatClient` conecta seu aplicativo a uma implantação de modelo em um projeto do Foundry; ele não cria nem publica um agente gerenciado pelo Foundry. O código e as ferramentas são executados no processo que faz a chamada, e a identidade do Azure permite acesso sem chave.

**Casos de uso**: Criação de agentes de IA prontos para produção com uso de ferramentas, fluxos de trabalho com várias etapas e cenários de integração empresarial.

Confira alguns conceitos fundamentais importantes do Microsoft Agent Framework:

- **Agentes**. `FoundryChatClient` é o cliente do modelo. A chamada de `provider.as_agent()` cria um agente do Agent Framework no seu aplicativo, configurado com um nome, instruções e ferramentas. O agente pode:
  - **Processar mensagens dos usuários** e gerar respostas usando uma implantação de modelo no seu projeto do Foundry.
  - **Chamar ferramentas** automaticamente com base no contexto da conversa.
  - **Continuar uma conversa** quando seu aplicativo reutiliza o mesmo thread.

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

## Microsoft Foundry Agent Service

O Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service) é uma plataforma gerenciada para criar, implantar e dimensionar agentes. Ela oferece suporte a agentes de prompt, agentes de prompt com voz e agentes hospedados, usando modelos e ferramentas compatíveis do Microsoft Foundry.

O Foundry fornece identidade, escalabilidade e observabilidade. O tipo de agente escolhido determina se o Foundry gerencia a orquestração ou executa seu próprio código de agente.

O notebook Python principal executa o agente no seu kernel e envia solicitações à Responses API do projeto. Para executar o agente no Foundry, crie um agente de prompt gerenciado ou implante o código do seu framework como um agente hospedado.

### Criar um agente de prompt gerenciado

Ao contrário de `provider.as_agent()`, `project.agents.create_version()` salva uma definição versionada no seu projeto. Este exemplo usa a configuração de [Configuração do curso](../00-course-setup/README.md). Ele faz duas perguntas a um assistente de cardápio na mesma conversa e, em seguida, remove a conversa e a versão que criou.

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

### Criar um agente de prompt com a estrutura do Microsoft Copilot (versão prévia)

A estrutura é um runtime opcional para um **novo agente de prompt**, e não um outro tipo de agente. Execute o [exemplo de criação e invocação da estrutura](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) a partir da raiz do repositório depois de concluir a [Configuração do curso](../00-course-setup/README.md). Ele usa o endpoint do projeto e a implantação do modelo em `.env`, cria um agente de prompt com um nome exclusivo, invoca-o por meio de um cliente Responses com escopo de agente e, em seguida, exclui a conversa e o agente.

O exemplo pede à estrutura que crie e leia um itinerário fictício em seu espaço de trabalho isolado. As ferramentas de espaço de trabalho integradas são habilitadas por padrão, mas a disponibilidade de modelos e ferramentas depende da região do projeto e das políticas do serviço. O projeto precisa da função **Foundry User**, e o modelo precisa oferecer suporte a raciocínio e chamadas de ferramentas em uma região compatível com a estrutura. Os recursos em versão prévia podem mudar, e a Microsoft não recomenda o uso da versão prévia da estrutura do Foundry em produção. A estrutura exige uma conversa explícita e o endpoint com escopo de agente; não o substitua pelo endpoint Responses no nível do projeto nem por `previous_response_id`.

### Implantar um agente hospedado

Um agente hospedado executa o código do seu framework no Foundry. Diferentemente do exemplo de agente de prompt acima, esse caminho empacota e implanta o código do aplicativo e requer a função **Foundry Project Manager** do projeto, um modelo/compatível e pré-requisitos para agentes hospedados, como o Application Insights. Siga o [guia de início rápido de agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e o [exemplo de Responses do Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) para ver um fluxo de trabalho completo e atualizado de criação, implantação, invocação e limpeza.

O [host de Responses do LangGraph da Lição 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) existente demonstra como o código de um framework pode fornecer o protocolo Responses localmente; por si só, ele não é uma implantação no Foundry. Consulte a [Lição 16](../16-deploying-scalable-agents/README.md) para ver padrões de implantação em produção.

### Conceitos fundamentais

- **Versão do agente**: o modelo, as instruções e as ferramentas armazenados no Foundry. Referenciar o agente pelo nome permite que o serviço use essa definição em cada turno.
- **Conversa**: o histórico no lado do serviço compartilhado pelas duas chamadas. Reutilizar o ID permite que o assistente de cardápio entenda a que “isso” se refere.
- **Resposta**: o resultado de um turno, que pode incluir texto e chamadas de ferramentas. Leia `output_text` para obter uma resposta em texto.

Consulte o [guia de início rápido para agentes de prompt do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) para ver o ciclo de vida do serviço e exemplos em outras linguagens.

**Casos de uso**: O Microsoft Foundry Agent Service foi projetado para aplicações empresariais que exigem implantação segura, escalável e flexível de agentes de IA.

## Qual é a diferença entre essas abordagens?
 
Parece mesmo haver sobreposição, mas existem algumas diferenças importantes em termos de design, recursos e casos de uso previstos:
 
- **Microsoft Agent Framework (MAF)**: É um SDK pronto para produção para criar agentes de IA. Ele oferece uma API simplificada para criar agentes com chamadas de ferramentas, gerenciamento de conversas e integração com a identidade do Azure.
- **Microsoft Foundry Agent Service**: É uma plataforma e um serviço de implantação de agentes no Microsoft Foundry. Ele oferece conectividade integrada a serviços como Azure OpenAI, Azure AI Search, Bing Search e execução de código.
 
Ainda não sabe qual escolher?

### Casos de uso
 
Vamos ver se podemos ajudar, passando por alguns casos de uso comuns:
 
> P: Estou criando aplicações de agentes de IA para produção e quero começar rapidamente
>

>R: O Microsoft Agent Framework é uma ótima opção. Ele oferece uma API simples e idiomática em Python por meio de `FoundryChatClient` que permite definir agentes com ferramentas e instruções em apenas algumas linhas de código.

>P: Preciso de implantação de nível empresarial com integrações do Azure, como Search e execução de código
>
> R: O Microsoft Foundry Agent Service é a melhor opção. É um serviço de plataforma que oferece recursos integrados para vários modelos, Azure AI Search, Bing Search e Azure Functions. Ele facilita a criação de agentes no Foundry Portal e a implantação deles em escala.
 
> P: Ainda estou confuso. Dê-me apenas uma opção
>
> R: Comece com o Microsoft Agent Framework para criar seus agentes e, em seguida, use o Microsoft Foundry Agent Service quando precisar implantá-los e dimensioná-los em produção. Essa abordagem permite iterar rapidamente na lógica do agente e, ao mesmo tempo, oferece um caminho claro para a implantação empresarial.
 
Vamos resumir as principais diferenças em uma tabela:

| Framework | Foco | Conceitos principais | Casos de uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK de agentes simplificado com chamadas de ferramentas | Agentes, ferramentas, Azure Identity | Criação de agentes de IA, uso de ferramentas, fluxos de trabalho com várias etapas |
| Microsoft Foundry Agent Service | Modelos flexíveis, segurança empresarial, geração de código, chamadas de ferramentas | Modularidade, colaboração, orquestração de processos | Implantação segura, escalável e flexível de agentes de IA |

## Tipos de agentes da Microsoft em resumo

A Microsoft classifica os agentes por plataforma, então a mesma palavra pode descrever opções diferentes. Comece com uma pergunta: **quem controla a orquestração e o runtime — a Microsoft ou você?** Orquestração significa decidir o que acontece em seguida: chamar um modelo, usar uma ferramenta ou delegar trabalho. O runtime é o ambiente que executa essas etapas.

Mantenha essa pergunta separada dos tipos de agente baseados em comportamento da Lição 01. Um assistente de viagem orientado a objetivos pode usar várias plataformas diferentes da Microsoft. Aqui, você está escolhendo como criá-lo e executá-lo, não mudando seu objetivo. Primeiro, decida quanto da execução do agente você precisa controlar; depois, compare as opções de plataforma.

### Microsoft 365 Copilot

Se seus usuários trabalham no Microsoft 365 Copilot, escolha entre estender o próprio mecanismo do Copilot e conectar um agente com mecanismo próprio. As duas abordagens podem disponibilizar um agente no ambiente de trabalho das pessoas; a diferença importante é quem controla os modelos e a orquestração.

| Tipo | O que é | Quem o executa | Crie com |
| --- | --- | --- | --- |
| Agente declarativo | Adiciona suas instruções, conhecimentos e ações ao orquestrador e aos modelos do Copilot. Herda os requisitos de segurança, conformidade e IA Responsável do Microsoft 365. | A Microsoft executa o mecanismo no Microsoft 365. Não é necessária hospedagem adicional do agente. | Agent Builder ou Copilot Studio; Work IQ Dev Tools é a recomendação atual para cenários compatíveis de desenvolvimento profissional. |
| Agente de mecanismo personalizado | Permite escolher modelos, orquestração, conhecimentos e habilidades para cenários complexos, autônomos ou entre agentes. | O mecanismo escolhido por você é executado fora da orquestração integrada do Copilot. Soluções personalizadas precisam ser hospedadas fora do Microsoft 365; o Copilot Studio oferece uma opção gerenciada. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Não escolha apenas pelo aplicativo em que o agente aparece. Uma experiência no Teams ou no Outlook não significa automaticamente que se trata de um agente declarativo. Se você precisa de seus próprios modelos e orquestração por trás dessa experiência, considere um agente de mecanismo personalizado. Com um mecanismo personalizado, você também é responsável por garantir que sua solução atenda aos requisitos de segurança, conformidade e IA Responsável.

### Microsoft Foundry Agent Service

No Azure, o Foundry Agent Service oferece uma escolha semelhante entre configuração e código. Escolha um agente de prompt quando instruções, um modelo e ferramentas descreverem o que você precisa. Escolha um agente hospedado quando seu aplicativo precisar fornecer o framework e a orquestração.

| Tipo | O que é | Quem o executa | Escolha quando |
| --- | --- | --- | --- |
| Agente de prompt | Uma configuração versionada de modelo, instruções e ferramentas, invocada por meio da Responses API. | O Foundry executa a orquestração e o runtime. | Você quer o caminho mais rápido sem implantar código de orquestração. |
| Agente de prompt com o harness do Microsoft Copilot (versão prévia) | O mesmo tipo de agente de prompt, com um runtime de harness gerenciado opcional. | O Foundry executa o harness e seu espaço de trabalho isolado. | Você precisa de suporte para tarefas de várias etapas com arquivos, ferramentas ou habilidades e aceita as limitações da versão prévia. |
| Agente de prompt baseado em voz | Um agente de voz em tempo real conectado por meio do Voice Live. | O Foundry gerencia a orquestração de voz. | Você precisa de interações faladas sem hospedar a orquestração de voz. |
| Agente hospedado | Seu código e framework, como Microsoft Agent Framework ou LangGraph, executados em um contêiner. | Você controla a lógica do agente; o Foundry fornece o ponto de extremidade, a identidade, o dimensionamento e a observabilidade. | Você precisa de seu próprio framework, estado, middleware ou orquestração multiagente. Este é o caminho de implantação para o código do Agent Framework usado no curso. |

Chamar o Foundry não exige um agente salvo. Chame diretamente a Responses API se seu aplicativo fornecer o modelo, as instruções e as ferramentas em cada solicitação. Diferencie essa opção de um agente de prompt salvo: a definição do agente fica no seu aplicativo, e não em um recurso de agente versionado do Foundry.

> [!NOTE]
> Fluxos de trabalho declarativos do Foundry (versão prévia) descontinuados em 1º de dezembro de 2026. Use orquestração baseada em código com o Microsoft Agent Framework. Essa descontinuação não afeta a orquestração baseada em código em agentes hospedados. Consulte as [orientações para migração de fluxos de trabalho](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Harness do Microsoft Copilot — um runtime, não um novo tipo de agente

Um harness é o mecanismo ao redor do modelo que executa o ciclo do agente. O **harness do Microsoft Copilot (versão prévia)** decide a próxima etapa em tempo de execução, chama ferramentas, aplica habilidades, trabalha com arquivos em um ambiente isolado e delega tarefas a subagentes. A Microsoft executa esse ciclo e esse ambiente isolado; você fornece os conhecimentos, as habilidades e as ferramentas.

**No Foundry (versão prévia pública)**, anunciado em 28 de outubro de 2026, o harness é um runtime opcional para agentes de prompt. Seu recurso continua sendo um agente de prompt, e você ainda o invoca por meio da Responses API. Selecionar esse runtime não transforma seu agente em um agente hospedado.

Ele adiciona ferramentas integradas de sistema de arquivos, shell, busca na Web e subagentes, além de ferramentas MCP compatíveis e habilidades reutilizáveis empacotadas como pastas com `SKILL.md`. Cada conversa recebe um espaço de trabalho isolado separado. Relacione essa ideia à [engenharia de contexto na Lição 12](../12-context-engineering/README.md): as habilidades fornecem ao agente procedimentos reutilizáveis e contexto de apoio para o trabalho.

**No Copilot Studio (versão prévia)**, o harness é uma alternativa ao harness padrão. Descreva o agente em linguagem natural em vez de criar tópicos de conversa explícitos. As habilidades substituem as ferramentas de prompt, os hooks substituem os tópicos e o interpretador de código é integrado. A memória (versão prévia) adiciona contexto de interações anteriores; consulte a [Lição 13](../13-agent-memory/README.md) para entender os conceitos básicos de memória. Criar, testar, avaliar e usar esses agentes pode consumir Copilot Credits, por meio da cobrança baseada no uso.

Verifique os limites da versão prévia antes de escolhê-la. No Foundry, selecione o harness somente ao criar o agente; não é possível mudar um agente existente, e não há suporte para trazer seu próprio modelo. No Copilot Studio, você também escolhe no momento da criação, mas a documentação atual dá suporte à criação de um agente com harness a partir de um agente com harness padrão; não há suporte para reverter a transferência. Não presuma que as opções de migração são idênticas nas duas plataformas. A Microsoft não recomenda o harness do Foundry em versão prévia para cargas de trabalho de produção.

### Qual devo escolher?

> P: Meu agente está no Teams ou no Outlook, e quero que a Microsoft execute tudo.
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

> P: Preciso dos meus próprios modelos e da minha própria orquestração, mas os usuários acessam o agente no Microsoft 365 Copilot.
>
> R: Escolha um agente de mecanismo personalizado.

Regra geral: **Quer que a Microsoft execute o cérebro? Agente declarativo ou de prompt. Precisa controlar o cérebro? Agente de mecanismo personalizado ou hospedado.** Aqui, “cérebro” significa orquestração, não apenas seleção do modelo.

### Teste seus conhecimentos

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

## Posso integrar diretamente minhas ferramentas existentes do ecossistema do Azure ou preciso de soluções independentes?

A resposta é sim: você pode integrar diretamente suas ferramentas existentes do ecossistema do Azure, especialmente com o Microsoft Foundry Agent Service, pois ele foi desenvolvido para funcionar perfeitamente com outros serviços do Azure. Por exemplo, você pode integrar o Bing, o Azure AI Search e o Azure Functions. Também há integração profunda com o Microsoft Foundry.

O Microsoft Agent Framework também se integra aos serviços do Azure por meio de `FoundryChatClient` e do Azure identity, permitindo chamar serviços do Azure diretamente pelas ferramentas do seu agente.

## Exemplos de código

Para o notebook do Foundry, conclua as [etapas de configuração do curso e as verificações de entrada](../00-course-setup/README.md#verify-your-setup). O notebook separado do Azure OpenAI chama um modelo diretamente; uma execução bem-sucedida nele não verifica o acesso ao seu projeto do Foundry.

- Exercício no portal: [Criar um agente no Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Criar e invocar um agente de prompt do Foundry com o harness do Copilot (versão prévia)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implantar um agente hospedado do Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Tem mais dúvidas sobre frameworks de agentes de IA?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de plantões de dúvidas e obter respostas às suas perguntas sobre agentes de IA.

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

[Entendendo padrões de design agêntico](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->