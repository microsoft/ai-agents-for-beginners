[![Explorar frameworks de agentes de IA](../../../translated_images/pt-PT/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Explorar frameworks de agentes de IA

Os frameworks de agentes de IA são plataformas de software concebidas para simplificar a criação, implementação e gestão de agentes de IA. Estes frameworks fornecem aos programadores componentes, abstrações e ferramentas pré-criados que simplificam o desenvolvimento de sistemas de IA complexos.

Estes frameworks ajudam os programadores a concentrarem-se nos aspetos específicos das suas aplicações, disponibilizando abordagens padronizadas para os desafios comuns do desenvolvimento de agentes de IA. Aumentam a escalabilidade, a acessibilidade e a eficiência na criação de sistemas de IA.

## Introdução 

Esta lição abordará:

- O que são frameworks de agentes de IA e o que permitem aos programadores fazer?
- Como podem as equipas utilizá-los para criar protótipos rapidamente, iterar e melhorar as capacidades dos seus agentes?
- Quais são as diferenças entre os frameworks e as ferramentas criados pela Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e o <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrar diretamente as ferramentas que já tenho no ecossistema do Azure ou preciso de soluções autónomas?
- O que é o Microsoft Foundry Agent Service e como me pode ajudar?
- Que tipos de agentes Microsoft se adequam às suas necessidades e de que forma o harness do Microsoft Copilot (de pré-visualização) altera o runtime?

## Objetivos de aprendizagem

Esta lição tem como objetivo ajudar a compreender:

- O papel dos frameworks de agentes de IA no desenvolvimento de IA.
- Como tirar partido dos frameworks de agentes de IA para criar agentes inteligentes.
- As principais capacidades proporcionadas pelos frameworks de agentes de IA.
- As diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service.
- Como escolher os tipos de agentes Microsoft consoante quem controla a orquestração e o runtime, e como distinguir um tipo de agente do harness do Microsoft Copilot (de pré-visualização).

## O que são frameworks de agentes de IA e o que permitem aos programadores fazer?

Os frameworks de IA tradicionais podem ajudar a integrar a IA nas suas aplicações e a melhorá-las das seguintes formas:

- **Personalização**: A IA pode analisar o comportamento e as preferências dos utilizadores para fornecer recomendações, conteúdos e experiências personalizados.
Exemplo: serviços de streaming como a Netflix utilizam a IA para sugerir filmes e séries com base no histórico de visualização, aumentando o envolvimento e a satisfação dos utilizadores.
- **Automatização e eficiência**: A IA pode automatizar tarefas repetitivas, simplificar fluxos de trabalho e melhorar a eficiência operacional.
Exemplo: as aplicações de apoio ao cliente utilizam chatbots com IA para tratar de perguntas comuns, reduzindo os tempos de resposta e libertando os agentes humanos para questões mais complexas.
- **Melhoria da experiência do utilizador**: A IA pode melhorar a experiência global do utilizador, disponibilizando funcionalidades inteligentes como o reconhecimento de voz, o processamento de linguagem natural e o texto preditivo.
Exemplo: assistentes virtuais como a Siri e o Google Assistant utilizam a IA para compreender e responder a comandos de voz, facilitando a interação dos utilizadores com os seus dispositivos.

### Tudo isto parece ótimo, certo? Então, por que precisamos do framework de agentes de IA?

Os frameworks de agentes de IA vão além dos frameworks de IA. Foram concebidos para permitir a criação de agentes inteligentes que podem interagir com utilizadores, outros agentes e o ambiente para alcançar objetivos específicos. Estes agentes podem apresentar um comportamento autónomo, tomar decisões e adaptar-se a condições em mudança. Vejamos algumas das principais capacidades proporcionadas pelos frameworks de agentes de IA:

- **Colaboração e coordenação entre agentes**: Permitem criar vários agentes de IA que podem trabalhar em conjunto, comunicar e coordenar-se para resolver tarefas complexas.
- **Automatização e gestão de tarefas**: Fornecem mecanismos para automatizar fluxos de trabalho com várias etapas, delegar tarefas e gerir dinamicamente as tarefas entre agentes.
- **Compreensão contextual e adaptação**: Dotam os agentes da capacidade de compreender o contexto, adaptar-se a ambientes em mudança e tomar decisões com base em informações em tempo real.

Em suma, os agentes permitem fazer mais, levar a automatização ao próximo nível e criar sistemas mais inteligentes que se podem adaptar ao ambiente e aprender com ele.

## Como criar rapidamente protótipos, iterar e melhorar as capacidades dos agentes?

Este é um cenário em rápida evolução, mas há aspetos comuns à maioria dos frameworks de agentes de IA que podem ajudar a criar protótipos e a iterar rapidamente: componentes modulares, ferramentas de colaboração e aprendizagem em tempo real. Vamos analisá-los:

- **Utilize componentes modulares**: Os SDKs de IA disponibilizam componentes pré-criados, como conectores de IA e memória, chamadas de funções através de linguagem natural ou plug-ins de código, modelos de prompts e muito mais.
- **Tire partido das ferramentas de colaboração**: Conceba agentes com funções e tarefas específicas, permitindo-lhes testar e aperfeiçoar fluxos de trabalho colaborativos.
- **Aprenda em tempo real**: Implemente ciclos de feedback em que os agentes aprendem com as interações e ajustam dinamicamente o seu comportamento.

### Utilize componentes modulares

SDKs como o Microsoft Agent Framework disponibilizam componentes pré-criados, como conectores de IA, definições de ferramentas e gestão de agentes.

**Como as equipas os podem utilizar**: As equipas podem combinar rapidamente estes componentes para criar um protótipo funcional sem começar do zero, permitindo experimentar e iterar rapidamente.

**Como funciona na prática**: Pode utilizar um analisador pré-criado para extrair informações da entrada do utilizador, um módulo de memória para armazenar e obter dados e um gerador de prompts para interagir com os utilizadores, tudo isto sem ter de criar esses componentes de raiz.

**Código de exemplo**. Vejamos um exemplo de como pode utilizar o Microsoft Agent Framework com `FoundryChatClient` para que o modelo responda à entrada do utilizador através de chamadas a ferramentas:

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

Neste exemplo, pode ver como tirar partido de um analisador pré-criado para extrair informações importantes da entrada do utilizador, como a origem, o destino e a data de um pedido de reserva de voo. Esta abordagem modular permite-lhe concentrar-se na lógica de alto nível.

### Tire partido das ferramentas de colaboração

Frameworks como o Microsoft Agent Framework facilitam a criação de vários agentes que podem trabalhar em conjunto.

**Como as equipas os podem utilizar**: As equipas podem conceber agentes com funções e tarefas específicas, permitindo-lhes testar e aperfeiçoar fluxos de trabalho colaborativos e melhorar a eficiência global do sistema.

**Como funciona na prática**: Pode criar uma equipa de agentes em que cada agente tem uma função especializada, como a obtenção de dados, a análise ou a tomada de decisões. Estes agentes podem comunicar e partilhar informações para alcançar um objetivo comum, como responder a uma consulta de um utilizador ou concluir uma tarefa.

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

O código anterior mostra como criar uma tarefa que envolve vários agentes a trabalhar em conjunto para analisar dados. Cada agente executa uma função específica e a tarefa é realizada através da coordenação dos agentes para alcançar o resultado pretendido. Ao criar agentes dedicados com funções especializadas, pode melhorar a eficiência e o desempenho das tarefas.

### Aprenda em tempo real

Os frameworks avançados oferecem capacidades de compreensão e adaptação contextual em tempo real.

**Como as equipas os podem utilizar**: As equipas podem implementar ciclos de feedback em que os agentes aprendem com as interações e ajustam dinamicamente o seu comportamento, melhorando e aperfeiçoando continuamente as suas capacidades.

**Como funciona na prática**: Os agentes podem analisar o feedback dos utilizadores, os dados ambientais e os resultados das tarefas para atualizar a sua base de conhecimentos, ajustar os algoritmos de tomada de decisão e melhorar o desempenho ao longo do tempo. Este processo de aprendizagem iterativo permite aos agentes adaptarem-se a condições em mudança e às preferências dos utilizadores, melhorando a eficácia global do sistema.

## Quais são as diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service?

Há várias formas de comparar estas abordagens, mas vejamos algumas diferenças importantes em termos de conceção, capacidades e casos de utilização previstos:

## Microsoft Agent Framework (MAF)

O Microsoft Agent Framework disponibiliza SDKs para criar agentes e fluxos de trabalho com vários agentes. `FoundryChatClient` liga a sua aplicação a uma implementação de modelo num projeto do Foundry; não cria nem publica um agente gerido pelo Foundry. O código e as ferramentas são executados no processo de chamada, e a identidade do Azure permite o acesso sem chaves.

**Casos de utilização**: Criar agentes de IA prontos para produção, com utilização de ferramentas, fluxos de trabalho com várias etapas e cenários de integração empresarial.

Eis alguns conceitos fundamentais importantes do Microsoft Agent Framework:

- **Agentes**. `FoundryChatClient` é o cliente do modelo. A chamada a `provider.as_agent()` cria um agente do Agent Framework na sua aplicação, configurado com um nome, instruções e ferramentas. O agente pode:
  - **Processar mensagens dos utilizadores** e gerar respostas utilizando uma implementação de modelo no seu projeto do Foundry.
  - **Chamar ferramentas** automaticamente, com base no contexto da conversa.
  - **Continuar uma conversa** quando a sua aplicação reutiliza o mesmo thread.

  Segue-se um excerto de código que mostra como criar um agente:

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

- **Ferramentas**. O framework permite definir ferramentas como funções Python que o agente pode invocar automaticamente. As ferramentas são registadas ao criar o agente:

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

- **Coordenação de vários agentes**. Pode criar vários agentes com diferentes especializações e coordenar o seu trabalho:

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

- **Integração com a identidade do Azure**. O framework utiliza `AzureCliCredential` (ou `DefaultAzureCredential`) para uma autenticação segura e sem chaves, eliminando a necessidade de gerir diretamente chaves de API.

## Microsoft Foundry Agent Service

O Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service) é uma plataforma gerida para criar, implementar e dimensionar agentes. Suporta agentes de prompts, agentes de prompts baseados em voz e agentes alojados, com modelos e ferramentas suportados pelo Microsoft Foundry.

O Foundry fornece identidade, dimensionamento e observabilidade. O tipo de agente escolhido determina se o Foundry gere a orquestração ou executa o seu próprio código de agente.

O principal notebook Python executa o agente no kernel e envia pedidos para a API Responses do projeto. Para executar o agente no Foundry, crie um agente de prompts gerido ou implemente o código do framework como um agente alojado.

### Criar um agente de prompts gerido

Ao contrário de `provider.as_agent()`, `project.agents.create_version()` guarda uma definição com versões no seu projeto. Este exemplo utiliza a configuração de [Configuração do curso](../00-course-setup/README.md). Coloca duas perguntas a um assistente de menu na mesma conversa e, em seguida, elimina a conversa e a versão que criou.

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

### Criar um agente de prompts com o harness do Microsoft Copilot (de pré-visualização)

O harness é um runtime opcional para um **novo agente de prompts**, não um tipo de agente diferente. Execute o [exemplo de criação e invocação do harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) a partir da raiz do repositório, depois de concluir a [Configuração do curso](../00-course-setup/README.md). Utiliza o ponto final do projeto e a implementação do modelo em `.env`, cria um agente de prompts com um nome único, invoca-o através de um cliente Responses associado ao agente e, em seguida, elimina a conversa e o agente.

O exemplo pede ao harness que crie e leia um itinerário fictício na respetiva área de trabalho isolada. As ferramentas de área de trabalho incorporadas estão ativadas por predefinição, mas a disponibilidade de modelos e ferramentas depende da região do projeto e das políticas do serviço. O projeto precisa da função **Foundry User**, e o modelo tem de suportar raciocínio e chamadas a ferramentas numa região que suporte o harness. As funcionalidades de pré-visualização podem mudar e a Microsoft não recomenda a utilização da pré-visualização do harness do Foundry em produção. O harness requer uma conversa explícita e o ponto final associado ao agente; não o substitua pelo ponto final Responses ao nível do projeto nem por `previous_response_id`.

### Implementar um agente alojado

Um agente alojado executa o código do seu framework no Foundry. Ao contrário do exemplo do agente de prompts acima, este percurso empacota e implementa código de aplicação e requer a função **Foundry Project Manager** no projeto compatível, um/modelo e pré-requisitos para agentes alojados, como o Application Insights. Siga o [guia de início rápido para agentes alojados](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e o respetivo [exemplo Responses do Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) para obter um fluxo de trabalho atualizado, completo, de criação, implementação, invocação e limpeza.

O existente [host LangGraph Responses da Lição 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) demonstra como o código de um framework pode servir localmente o protocolo Responses; por si só, não constitui uma implementação no Foundry. Consulte [a Lição 16](../16-deploying-scalable-agents/README.md) para conhecer padrões de implementação em produção.

### Conceitos fundamentais

- **Versão do agente**: o modelo, as instruções e as ferramentas armazenados no Foundry. Ao referenciar o agente pelo nome, o serviço pode utilizar essa definição em cada turno.
- **Conversa**: o histórico do lado do serviço partilhado pelas duas chamadas. Ao reutilizar o respetivo ID, o assistente de menu consegue compreender a que se refere «isso».
- **Resposta**: o resultado de um turno, que pode incluir texto e chamadas a ferramentas. Leia `output_text` para obter uma resposta em texto.

Consulte o [guia de início rápido de agentes de prompts do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) para conhecer o ciclo de vida do serviço e exemplos noutras linguagens.

**Casos de utilização**: O Microsoft Foundry Agent Service foi concebido para aplicações empresariais que requerem uma implementação segura, escalável e flexível de agentes de IA.

## Qual é a diferença entre estas abordagens?
 
É verdade que parecem sobrepor-se, mas existem diferenças importantes em termos de conceção, capacidades e casos de utilização previstos:
 
- **Microsoft Agent Framework (MAF)**: É um SDK pronto para produção para criar agentes de IA. Disponibiliza uma API simplificada para criar agentes com chamadas a ferramentas, gestão de conversas e integração com a identidade do Azure.
- **Microsoft Foundry Agent Service**: É uma plataforma e um serviço de implementação de agentes no Microsoft Foundry. Oferece conectividade incorporada a serviços como o Azure OpenAI, o Azure AI Search, o Bing Search e a execução de código.
 
Ainda não sabe qual escolher?

### Casos de utilização
 
Vejamos se o podemos ajudar, analisando alguns casos de utilização comuns:
 
> P: Estou a criar aplicações de agentes de IA para produção e quero começar rapidamente
>

>R: O Microsoft Agent Framework é uma excelente opção. Disponibiliza uma API simples e idiomática em Python através de `FoundryChatClient` que permite definir agentes com ferramentas e instruções em apenas algumas linhas de código.

>P: Preciso de uma implementação de nível empresarial, com integrações do Azure como o Search e a execução de código
>
> R: Microsoft Foundry Agent Service é a opção mais adequada. É um serviço de plataforma que disponibiliza funcionalidades integradas para vários modelos, Azure AI Search, Bing Search e Azure Functions. Facilita a criação dos seus agentes no Foundry Portal e a respetiva implementação em grande escala.
 
> P: Continuo confuso, dê-me simplesmente uma opção
>
> R: Comece por criar os seus agentes com o Microsoft Agent Framework e, em seguida, utilize o Microsoft Foundry Agent Service quando precisar de os implementar e dimensionar em produção. Esta abordagem permite-lhe iterar rapidamente na lógica do agente, mantendo um caminho claro para a implementação empresarial.
 
Vamos resumir as principais diferenças numa tabela:

| Estrutura | Foco | Conceitos fundamentais | Casos de utilização |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK simplificado de agentes com chamadas a ferramentas | Agentes, ferramentas, Azure Identity | Criação de agentes de IA, utilização de ferramentas, fluxos de trabalho com várias etapas |
| Microsoft Foundry Agent Service | Modelos flexíveis, segurança empresarial, geração de código, chamadas a ferramentas | Modularidade, colaboração, orquestração de processos | Implementação segura, escalável e flexível de agentes de IA |

## Tipos de agentes Microsoft em resumo

A Microsoft classifica os agentes por plataforma, pelo que a mesma palavra pode designar opções diferentes. Comece por uma pergunta: **quem controla a orquestração e o ambiente de execução — a Microsoft ou você?** Orquestração significa decidir o que acontece a seguir: chamar um modelo, utilizar uma ferramenta ou delegar trabalho. O ambiente de execução é o ambiente que executa essas etapas.

Mantenha esta questão separada dos tipos de agente baseados no comportamento abordados na Lição 01. Um assistente de viagens orientado para objetivos pode utilizar várias plataformas Microsoft diferentes. Neste caso, está a escolher como criá-lo e executá-lo, não a alterar o seu objetivo. Decida primeiro quanto da execução do agente precisa de controlar e, em seguida, compare as opções de plataforma.

### Microsoft 365 Copilot

Se os seus utilizadores trabalham no Microsoft 365 Copilot, escolha entre expandir o próprio motor do Copilot e ligar um agente com motor próprio. Ambas as abordagens podem disponibilizar um agente no local onde as pessoas trabalham; a diferença importante é quem controla os modelos e a orquestração.

| Tipo | O que é | Quem o executa | Criar com |
| --- | --- | --- | --- |
| Agente declarativo | Adiciona as suas instruções, conhecimentos e ações ao orquestrador e aos modelos do Copilot. Herda os requisitos de segurança, conformidade e IA Responsável do Microsoft 365. | A Microsoft executa o motor no Microsoft 365. Não é necessário alojamento adicional do agente. | Agent Builder ou Copilot Studio; Work IQ Dev Tools é a recomendação atual para os cenários de desenvolvimento profissional suportados. |
| Agente com motor personalizado | Permite-lhe escolher modelos, orquestração, conhecimentos e competências para cenários complexos, autónomos ou entre agentes. | O motor escolhido é executado fora da orquestração integrada do Copilot. As soluções personalizadas têm de ser alojadas fora do Microsoft 365; o Copilot Studio disponibiliza uma opção gerida. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Não escolha apenas com base na aplicação em que o agente aparece. Uma experiência no Teams ou no Outlook não significa automaticamente que se trate de um agente declarativo. Se precisar dos seus próprios modelos e da sua própria orquestração por detrás dessa experiência, considere um agente com motor personalizado. Com um motor personalizado, também é responsável por garantir que a sua solução cumpre os requisitos de segurança, conformidade e IA Responsável.

### Microsoft Foundry Agent Service

No Azure, o Foundry Agent Service oferece uma escolha semelhante entre configuração e código. Escolha um agente de prompt quando as instruções, um modelo e as ferramentas descrevem aquilo de que precisa. Escolha um agente alojado quando a sua aplicação tiver de fornecer a estrutura e a orquestração.

| Tipo | O que é | Quem o executa | Escolha esta opção quando |
| --- | --- | --- | --- |
| Agente de prompt | Uma configuração com controlo de versões de modelo, instruções e ferramentas, invocada através da Responses API. | O Foundry executa a orquestração e o ambiente de execução. | Pretende o caminho mais rápido sem implementar código de orquestração. |
| Agente de prompt com o Microsoft Copilot harness (pré-visualização) | O mesmo tipo de agente de prompt, com um ambiente de execução opcional e gerido do harness. | O Foundry executa o harness e o respetivo espaço de trabalho isolado. | Precisa de operações suportadas com ficheiros, ferramentas ou competências em várias etapas e aceita as limitações da pré-visualização. |
| Agente de prompt baseado em voz | Um agente de voz em tempo real ligado através do Voice Live. | O Foundry gere a orquestração de voz. | Precisa de interações por voz sem alojar a orquestração de voz. |
| Agente alojado | O seu código e estrutura, como o Microsoft Agent Framework ou o LangGraph, executados num contentor. | É responsável pela lógica do agente; o Foundry fornece o ponto final, a identidade, o dimensionamento e a observabilidade. | Precisa da sua própria estrutura, estado, middleware ou orquestração multiagente. Este é o caminho de implementação para o código do Agent Framework utilizado no curso. |

Chamar o Foundry não exige um agente guardado. Chame diretamente a Responses API se a sua aplicação fornecer o modelo, as instruções e as ferramentas em cada pedido. Distinga esta opção de um agente de prompt guardado: a definição do agente reside na sua aplicação e não num recurso de agente do Foundry com controlo de versões.

> [!NOTE]
> Fluxos de trabalho declarativos do Foundry (pré-visualização) retirados em 1 de dezembro de 2026. Utilize, em alternativa, a orquestração baseada em código com o Microsoft Agent Framework. Esta retirada não afeta a orquestração baseada em código nos agentes alojados. Consulte as [orientações para a migração dos fluxos de trabalho](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — um ambiente de execução, não um novo tipo de agente

Um harness é o motor em torno do modelo que executa o ciclo do agente. O **Microsoft Copilot harness (pré-visualização)** decide o passo seguinte em tempo de execução, chama ferramentas, aplica competências, trabalha com ficheiros numa sandbox e delega tarefas em subagentes. A Microsoft executa esse ciclo e a sandbox; você fornece os conhecimentos, as competências e as ferramentas.

**No Foundry (pré-visualização pública)**, anunciado em 28 de outubro de 2026, o harness é um ambiente de execução opcional para agentes de prompt. O seu recurso continua a ser um agente de prompt e continua a invocá-lo através da Responses API. A seleção deste ambiente de execução não transforma o seu agente num agente alojado.

Acrescenta ferramentas integradas de sistema de ficheiros, shell, obtenção de conteúdos da Web e subagentes, além de ferramentas MCP suportadas e competências reutilizáveis, empacotadas em pastas com `SKILL.md`. Cada conversa recebe um espaço de trabalho isolado separado. Relacione esta ideia com a [engenharia de contexto na Lição 12](../12-context-engineering/README.md): as competências fornecem ao agente procedimentos reutilizáveis e contexto de apoio para o seu trabalho.

**No Copilot Studio (pré-visualização)**, o harness é uma alternativa ao harness padrão. Descreva o agente em linguagem natural em vez de criar tópicos de conversa explícitos. As competências substituem as ferramentas de prompt, os hooks substituem os tópicos e o interpretador de código está integrado. A memória (pré-visualização) acrescenta contexto de interações anteriores; consulte a [Lição 13](../13-agent-memory/README.md) para conhecer os conceitos subjacentes à memória. A criação, o teste, a avaliação e a utilização destes agentes podem consumir Copilot Credits através da faturação baseada na utilização.

Verifique as limitações da pré-visualização antes de escolher esta opção. No Foundry, selecione o harness apenas ao criar o agente; não pode mudar um agente existente, e a utilização do seu próprio modelo não é suportada. No Copilot Studio, também escolhe esta opção durante a criação, mas a documentação atual permite criar um agente com harness a partir de um agente com harness padrão; não é suportada a migração no sentido inverso. Não parta do princípio de que as opções de migração são idênticas nas duas plataformas. A Microsoft não recomenda a pré-visualização do harness do Foundry para cargas de trabalho de produção.

### Qual devo escolher?

> P: O meu agente está no Teams ou no Outlook e quero que a Microsoft execute tudo.
>
> R: Escolha um agente declarativo que utilize o motor do Microsoft 365 Copilot.

> P: Quero o agente governado mais rápido no Azure.
>
> R: Comece com um agente de prompt do Foundry.

> P: O meu agente de prompt precisa de executar operações com ficheiros, ferramentas e competências em várias etapas, e a pré-visualização é aceitável.
>
> R: Considere um agente de prompt com o Microsoft Copilot harness (pré-visualização).

> P: Preciso da minha própria estrutura, estado, middleware ou orquestração multiagente.
>
> R: Escolha um agente alojado do Foundry.

> P: Preciso dos meus próprios modelos e da minha própria orquestração, mas os utilizadores interagem com o agente no Microsoft 365 Copilot.
>
> R: Escolha um agente com motor personalizado.

Regra geral: **Quer que a Microsoft execute o cérebro? Agente declarativo ou de prompt. Precisa de controlar o cérebro? Agente com motor personalizado ou alojado.** Neste caso, «cérebro» significa orquestração, não apenas seleção do modelo.

### Verificação de conhecimentos

**1. O Microsoft Copilot harness é um novo tipo de agente?**

<details>
<summary>Resposta</summary>

Não. É uma opção de ambiente de execução; um agente de prompt do Foundry continua a ser um agente de prompt.
</details>

**2. Que tipo de agente do Foundry implementa código do Microsoft Agent Framework?**

<details>
<summary>Resposta</summary>

Um agente alojado.
</details>

**3. Que tipo de agente do Microsoft 365 utiliza o próprio orquestrador do Copilot?**

<details>
<summary>Resposta</summary>

Um agente declarativo.
</details>

## Posso integrar diretamente as ferramentas que já tenho no meu ecossistema Azure ou preciso de soluções autónomas?

A resposta é sim: pode integrar diretamente as ferramentas que já tem no ecossistema Azure, sobretudo com o Microsoft Foundry Agent Service, uma vez que foi concebido para funcionar sem problemas com outros serviços do Azure. Por exemplo, pode integrar o Bing, o Azure AI Search e o Azure Functions. Também existe uma integração profunda com o Microsoft Foundry.

O Microsoft Agent Framework também se integra com os serviços do Azure através do `FoundryChatClient` e do Azure Identity, permitindo-lhe chamar diretamente os serviços do Azure a partir das ferramentas do seu agente.

## Exemplos de código

Para o bloco de notas do Foundry, conclua as [verificações de configuração do curso e de início de sessão](../00-course-setup/README.md#verify-your-setup). O bloco de notas separado do Azure OpenAI chama diretamente um modelo; uma execução bem-sucedida não verifica o acesso ao seu projeto do Foundry.

- Exercício no portal: [Criar um agente no Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Criar e invocar um agente de prompt do Foundry com o Copilot harness (pré-visualização)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementar um agente alojado do Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Tem mais perguntas sobre estruturas de agentes de IA?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Referências

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Descrição geral do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparar agentes declarativos do Microsoft 365 Copilot e agentes com motor personalizado</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Descrição geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agentes de prompt no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementar um agente alojado</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exemplo de agente alojado do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Utilizar o Microsoft Copilot harness com agentes de prompt (pré-visualização)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anúncio do Microsoft Copilot harness no Foundry (28 de outubro de 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness no Copilot Studio (pré-visualização)</a>

## Lição anterior

[Introdução aos agentes de IA e casos de utilização de agentes](../01-intro-to-ai-agents/README.md)

## Lição seguinte

[Compreender os padrões de conceção agentiva](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->