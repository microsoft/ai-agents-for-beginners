[![Explorar frameworks de agentes de IA](../../../translated_images/pt-PT/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Explorar frameworks de agentes de IA

Os frameworks de agentes de IA são plataformas de software concebidas para simplificar a criação, a implementação e a gestão de agentes de IA. Estes frameworks fornecem aos programadores componentes pré-criados, abstrações e ferramentas que simplificam o desenvolvimento de sistemas de IA complexos.

Estes frameworks ajudam os programadores a concentrarem-se nos aspetos únicos das suas aplicações, fornecendo abordagens normalizadas para desafios comuns no desenvolvimento de agentes de IA. Melhoram a escalabilidade, a acessibilidade e a eficiência na criação de sistemas de IA.

## Introdução 

Esta lição aborda:

- O que são frameworks de agentes de IA e o que permitem aos programadores alcançar?
- Como podem as equipas utilizá-los para criar rapidamente protótipos, iterar e melhorar as capacidades dos seus agentes?
- Quais são as diferenças entre os frameworks e as ferramentas criados pela Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> e o <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Posso integrar diretamente as ferramentas do meu ecossistema Azure existente ou preciso de soluções autónomas?
- O que é o Microsoft Foundry Agent Service e como me pode ajudar?
- Que tipos de agentes da Microsoft se adequam às suas necessidades e como é que o harness do Microsoft Copilot (pré-visualização) altera o runtime?

## Objetivos de aprendizagem

Os objetivos desta lição são ajudá-lo a compreender:

- O papel dos frameworks de agentes de IA no desenvolvimento de IA.
- Como tirar partido dos frameworks de agentes de IA para criar agentes inteligentes.
- As principais capacidades possibilitadas pelos frameworks de agentes de IA.
- As diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service.
- Como escolher tipos de agentes da Microsoft consoante quem controla a orquestração e o runtime, e distinguir um tipo de agente do harness do Microsoft Copilot (pré-visualização).

## O que são frameworks de agentes de IA e o que permitem aos programadores fazer?

Os frameworks de IA tradicionais podem ajudar a integrar a IA nas suas aplicações e a melhorá-las das seguintes formas:

- **Personalização**: a IA pode analisar o comportamento e as preferências dos utilizadores para fornecer recomendações, conteúdos e experiências personalizados.
Exemplo: serviços de streaming como a Netflix utilizam IA para sugerir filmes e programas com base no histórico de visualização, aumentando o envolvimento e a satisfação dos utilizadores.
- **Automatização e eficiência**: a IA pode automatizar tarefas repetitivas, simplificar fluxos de trabalho e melhorar a eficiência operacional.
Exemplo: as aplicações de apoio ao cliente utilizam chatbots baseados em IA para tratar de questões comuns, reduzindo os tempos de resposta e libertando os agentes humanos para questões mais complexas.
- **Melhoria da experiência do utilizador**: a IA pode melhorar a experiência geral do utilizador ao fornecer funcionalidades inteligentes, como reconhecimento de voz, processamento de linguagem natural e texto preditivo.
Exemplo: assistentes virtuais como a Siri e o Google Assistant utilizam IA para compreender e responder a comandos de voz, facilitando a interação dos utilizadores com os seus dispositivos.

### Parece tudo ótimo, certo? Então, porque precisamos do framework de agentes de IA?

Os frameworks de agentes de IA representam algo mais do que simples frameworks de IA. Foram concebidos para permitir a criação de agentes inteligentes que podem interagir com utilizadores, outros agentes e o ambiente para alcançar objetivos específicos. Estes agentes podem apresentar um comportamento autónomo, tomar decisões e adaptar-se a condições em mudança. Vejamos algumas das principais capacidades possibilitadas pelos frameworks de agentes de IA:

- **Colaboração e coordenação entre agentes**: permitem criar vários agentes de IA que podem trabalhar em conjunto, comunicar e coordenar-se para resolver tarefas complexas.
- **Automatização e gestão de tarefas**: fornecem mecanismos para automatizar fluxos de trabalho com várias etapas, delegar tarefas e gerir dinamicamente tarefas entre agentes.
- **Compreensão e adaptação contextual**: dotam os agentes da capacidade de compreender o contexto, adaptar-se a ambientes em mudança e tomar decisões com base em informações em tempo real.

Em suma, os agentes permitem-lhe fazer mais, levar a automatização ao próximo nível e criar sistemas mais inteligentes que se podem adaptar e aprender com o seu ambiente.

## Como criar rapidamente protótipos, iterar e melhorar as capacidades dos agentes?

Este é um cenário em rápida evolução, mas há alguns elementos comuns à maioria dos frameworks de agentes de IA que podem ajudá-lo a criar protótipos e a iterar rapidamente, nomeadamente componentes modulares, ferramentas colaborativas e aprendizagem em tempo real. Vamos explorá-los:

- **Utilizar componentes modulares**: os SDKs de IA oferecem componentes pré-criados, como conectores de IA e de memória, chamada de funções através de linguagem natural ou plug-ins de código, modelos de pedidos e muito mais.
- **Tirar partido de ferramentas colaborativas**: conceba agentes com funções e tarefas específicas, permitindo-lhes testar e aperfeiçoar fluxos de trabalho colaborativos.
- **Aprender em tempo real**: implemente ciclos de feedback em que os agentes aprendem com as interações e ajustam dinamicamente o seu comportamento.

### Utilizar componentes modulares

SDKs como o Microsoft Agent Framework oferecem componentes pré-criados, como conectores de IA, definições de ferramentas e gestão de agentes.

**Como as equipas os podem utilizar**: as equipas podem reunir rapidamente estes componentes para criar um protótipo funcional sem começar do zero, permitindo experiências e iterações rápidas.

**Como funciona na prática**: pode utilizar um analisador sintático pré-criado para extrair informações dos dados introduzidos pelo utilizador, um módulo de memória para armazenar e obter dados e um gerador de pedidos para interagir com os utilizadores, sem ter de criar estes componentes de raiz.

**Código de exemplo**. Vejamos um exemplo de como pode utilizar o Microsoft Agent Framework com `FoundryChatClient` para que o modelo responda aos dados introduzidos pelo utilizador através da chamada de ferramentas:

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

Este exemplo mostra como pode tirar partido de um analisador sintático pré-criado para extrair informações essenciais dos dados introduzidos pelo utilizador, como a origem, o destino e a data de um pedido de reserva de voo. Esta abordagem modular permite-lhe concentrar-se na lógica de alto nível.

### Tirar partido de ferramentas colaborativas

Frameworks como o Microsoft Agent Framework facilitam a criação de vários agentes que podem trabalhar em conjunto.

**Como as equipas os podem utilizar**: as equipas podem conceber agentes com funções e tarefas específicas, permitindo-lhes testar e aperfeiçoar fluxos de trabalho colaborativos e melhorar a eficiência geral do sistema.

**Como funciona na prática**: pode criar uma equipa de agentes em que cada agente tem uma função especializada, como a obtenção de dados, a análise ou a tomada de decisões. Estes agentes podem comunicar e partilhar informações para alcançar um objetivo comum, como responder a uma pergunta de um utilizador ou concluir uma tarefa.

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

O código anterior mostra como pode criar uma tarefa que envolve vários agentes a trabalhar em conjunto para analisar dados. Cada agente executa uma função específica e a tarefa é realizada através da coordenação dos agentes para alcançar o resultado pretendido. Ao criar agentes dedicados com funções especializadas, pode melhorar a eficiência e o desempenho das tarefas.

### Aprender em tempo real

Os frameworks avançados fornecem capacidades para a compreensão e adaptação contextual em tempo real.

**Como as equipas os podem utilizar**: as equipas podem implementar ciclos de feedback em que os agentes aprendem com as interações e ajustam dinamicamente o seu comportamento, levando à melhoria contínua e ao aperfeiçoamento das capacidades.

**Como funciona na prática**: os agentes podem analisar o feedback dos utilizadores, os dados ambientais e os resultados das tarefas para atualizar a sua base de conhecimentos, ajustar os algoritmos de tomada de decisões e melhorar o desempenho ao longo do tempo. Este processo de aprendizagem iterativo permite aos agentes adaptarem-se a condições em mudança e às preferências dos utilizadores, aumentando a eficácia geral do sistema.

## Quais são as diferenças entre o Microsoft Agent Framework e o Microsoft Foundry Agent Service?

Há muitas formas de comparar estas abordagens, mas vejamos algumas diferenças fundamentais em termos de conceção, capacidades e casos de utilização pretendidos:

## Microsoft Agent Framework (MAF)

O Microsoft Agent Framework fornece SDKs para criar agentes e fluxos de trabalho com vários agentes. `FoundryChatClient` liga a sua aplicação a uma implementação de modelo num projeto Foundry; não cria nem publica um agente gerido pelo Foundry. O código e as ferramentas são executados no processo que faz a chamada, e a identidade do Azure permite o acesso sem chaves.

**Casos de utilização**: criação de agentes de IA prontos para produção com utilização de ferramentas, fluxos de trabalho com várias etapas e cenários de integração empresarial.

Eis alguns conceitos fundamentais importantes do Microsoft Agent Framework:

- **Agentes**. `FoundryChatClient` é o cliente do modelo. A chamada a `provider.as_agent()` cria um agente do Agent Framework na sua aplicação, configurado com um nome, instruções e ferramentas. O agente pode:
  - **Processar mensagens dos utilizadores** e gerar respostas utilizando uma implementação de modelo no seu projeto Foundry.
  - **Chamar ferramentas** automaticamente com base no contexto da conversa.
  - **Dar continuidade a uma conversa** quando a sua aplicação reutiliza o mesmo thread.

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

- **Coordenação entre vários agentes**. Pode criar vários agentes com diferentes especializações e coordenar o seu trabalho:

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

O Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service) é uma plataforma gerida para criar, implementar e dimensionar agentes. Suporta agentes de pedidos, agentes de pedidos com voz e agentes alojados, com modelos e ferramentas compatíveis do Microsoft Foundry.

O Foundry fornece identidade, dimensionamento e observabilidade. A escolha do tipo de agente determina se o Foundry gere a orquestração ou executa o seu próprio código de agente.

O bloco de notas Python principal executa o agente no seu kernel e envia pedidos para a API Responses do projeto. Para executar o agente no Foundry, crie um agente de pedidos gerido ou implemente o código do seu framework como agente alojado.

### Criar um agente de pedidos gerido

Ao contrário de `provider.as_agent()`, `project.agents.create_version()` guarda uma definição com controlo de versões no seu projeto. Este exemplo utiliza a configuração de [Configuração do curso](../00-course-setup/README.md). Faz duas perguntas a um assistente de menus na mesma conversa e, em seguida, remove a conversa e a versão que criou.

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

### Criar um agente de pedidos com o harness do Microsoft Copilot (pré-visualização)

O harness é um runtime opcional para um **novo agente de pedidos**, não outro tipo de agente. Execute o [exemplo de criação e invocação do harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) a partir da raiz do repositório após concluir a [Configuração do curso](../00-course-setup/README.md). Utiliza o ponto final do projeto e a implementação do modelo em `.env`, cria um agente de pedidos com um nome único, invoca-o através de um cliente Responses associado ao agente e, em seguida, elimina a conversa e o agente.

O exemplo pede ao harness para criar e ler um itinerário fictício no seu espaço de trabalho isolado. As ferramentas de espaço de trabalho incorporadas estão ativadas por predefinição, mas a disponibilidade de modelos e ferramentas depende da região do projeto e das políticas do serviço. O projeto precisa da função **Foundry User**, e o modelo tem de suportar raciocínio e chamada de ferramentas numa região compatível com o harness. As funcionalidades de pré-visualização podem mudar, e a Microsoft não recomenda a utilização da pré-visualização do harness do Foundry em produção. O harness requer uma conversa explícita e o ponto final associado ao agente; não o substitua pelo ponto final Responses ao nível do projeto ou por `previous_response_id`.

### Implementar um agente alojado

Um agente alojado executa o seu código de framework no Foundry. Ao contrário do exemplo do agente de pedidos acima, este percurso empacota e implementa código de aplicação e requer a função **Foundry Project Manager**, um projeto/modelo compatível e pré-requisitos para agentes alojados, como o Application Insights. Siga o [guia de início rápido de agentes alojados](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e o respetivo [exemplo de Responses do Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) para obter um fluxo de trabalho atualizado de ponta a ponta para criar, implementar, invocar e limpar.

O [host de Responses do LangGraph da Lição 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) existente demonstra como o código de um framework pode servir localmente o protocolo Responses; por si só, não é uma implementação no Foundry. Consulte a [Lição 16](../16-deploying-scalable-agents/README.md) para conhecer padrões de implementação em produção.

### Conceitos fundamentais

- **Versão do agente**: o modelo, as instruções e as ferramentas armazenados no Foundry. Ao referenciar o agente pelo nome, o serviço pode utilizar essa definição em cada turno.
- **Conversa**: o histórico do lado do serviço partilhado por ambas as chamadas. Reutilizar o respetivo ID permite ao assistente de menus compreender a que se refere «isso».
- **Resposta**: o resultado de um turno, que pode incluir texto e chamadas de ferramentas. Leia `output_text` para obter uma resposta em texto.

Consulte o [guia de início rápido de agentes de pedidos do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) para conhecer o ciclo de vida do serviço e ver exemplos noutras linguagens.

**Casos de utilização**: o Microsoft Foundry Agent Service foi concebido para aplicações empresariais que requerem a implementação segura, escalável e flexível de agentes de IA.

## Qual é a diferença entre estas abordagens?
 
Parece haver alguma sobreposição, mas existem diferenças fundamentais em termos de conceção, capacidades e casos de utilização pretendidos:
 
- **Microsoft Agent Framework (MAF)**: é um SDK pronto para produção para criar agentes de IA. Fornece uma API simplificada para criar agentes com chamada de ferramentas, gestão de conversas e integração com a identidade do Azure.
- **Microsoft Foundry Agent Service**: é uma plataforma e um serviço de implementação de agentes no Microsoft Foundry. Oferece conectividade incorporada a serviços como o Azure OpenAI, o Azure AI Search, o Bing Search e a execução de código.
 
Continua sem saber qual escolher?

### Casos de utilização
 
Vejamos se o podemos ajudar, analisando alguns casos de utilização comuns:
 
> P: Estou a criar aplicações de agentes de IA para produção e quero começar rapidamente
>

>R: O Microsoft Agent Framework é uma excelente opção. Fornece uma API simples e idiomática para Python através de `FoundryChatClient`, que lhe permite definir agentes com ferramentas e instruções em apenas algumas linhas de código.

>P: Preciso de uma implementação de nível empresarial com integrações Azure, como a Pesquisa e a execução de código
>
> A: O Microsoft Foundry Agent Service é a melhor opção. É um serviço de plataforma que disponibiliza capacidades integradas para vários modelos, Azure AI Search, Bing Search e Azure Functions. Facilita a criação dos seus agentes no Foundry Portal e a respetiva implementação em grande escala.
 
> Q: Continuo confuso, dê-me apenas uma opção
>
> A: Comece pelo Microsoft Agent Framework para criar os seus agentes e, em seguida, use o Microsoft Foundry Agent Service quando precisar de os implementar e dimensionar em produção. Esta abordagem permite-lhe iterar rapidamente na lógica do agente, mantendo um caminho claro para a implementação empresarial.
 
Vamos resumir as principais diferenças numa tabela:

| Framework | Foco | Conceitos principais | Casos de utilização |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK de agentes simplificado com chamadas a ferramentas | Agentes, ferramentas, Azure Identity | Criação de agentes de IA, utilização de ferramentas, fluxos de trabalho com várias etapas |
| Microsoft Foundry Agent Service | Modelos flexíveis, segurança empresarial, geração de código, chamadas a ferramentas | Modularidade, colaboração, orquestração de processos | Implementação segura, escalável e flexível de agentes de IA |

## Tipos de agentes Microsoft em resumo

A Microsoft classifica os agentes por plataforma, pelo que a mesma palavra pode descrever opções diferentes. Comece com uma pergunta: **quem é responsável pela orquestração e pelo runtime — a Microsoft ou você?** Orquestração significa decidir o que acontece a seguir: chamar um modelo, utilizar uma ferramenta ou delegar trabalho. O runtime é o ambiente que executa esses passos.

Mantenha essa pergunta separada dos tipos de agentes baseados no comportamento, abordados na Lição 01. Um assistente de viagens orientado para objetivos pode utilizar várias plataformas Microsoft diferentes. Aqui, está a escolher como o criar e executar, não a alterar o seu objetivo. Primeiro, decida até que ponto precisa de ser responsável pela execução do agente e, em seguida, compare as opções de plataforma.

### Microsoft 365 Copilot

Se os seus utilizadores trabalham no Microsoft 365 Copilot, escolha entre expandir o próprio motor do Copilot e ligar um agente com o seu próprio motor. Ambas as abordagens podem disponibilizar um agente no local onde as pessoas trabalham; a diferença importante é quem controla os respetivos modelos e a orquestração.

| Tipo | O que é | Quem o executa | Criar com |
| --- | --- | --- | --- |
| Agente declarativo | Adiciona as suas instruções, conhecimentos e ações ao orquestrador e aos modelos do Copilot. Herda os requisitos de segurança, conformidade e IA Responsável do Microsoft 365. | A Microsoft executa o motor no Microsoft 365. Não é necessário alojamento adicional do agente. | Agent Builder ou Copilot Studio; Work IQ Dev Tools é a recomendação atual para cenários suportados de desenvolvimento profissional com código. |
| Agente de motor personalizado | Permite-lhe escolher modelos, orquestração, conhecimentos e competências para cenários complexos, autónomos ou entre agentes. | O motor escolhido é executado fora da orquestração integrada do Copilot. As soluções personalizadas requerem alojamento fora do Microsoft 365; o Copilot Studio disponibiliza uma opção gerida. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Não escolha apenas com base na aplicação em que o agente aparece. Uma experiência no Teams ou no Outlook não significa automaticamente que se trata de um agente declarativo. Se precisar dos seus próprios modelos e da sua própria orquestração por detrás dessa experiência, considere antes um agente de motor personalizado. Com um motor personalizado, também é responsável por garantir que a sua solução cumpre os requisitos de segurança, conformidade e IA Responsável.

### Microsoft Foundry Agent Service

No Azure, o Foundry Agent Service oferece uma escolha semelhante entre configuração e código. Escolha um agente de pedidos quando as instruções, um modelo e as ferramentas descrevem aquilo de que precisa. Escolha um agente alojado quando a sua aplicação precisar de fornecer a framework e a orquestração.

| Tipo | O que é | Quem o executa | Escolha-o quando |
| --- | --- | --- | --- |
| Agente de pedidos | Uma configuração com controlo de versões do modelo, das instruções e das ferramentas, invocada através da Responses API. | O Foundry executa a orquestração e o runtime. | Pretende o caminho mais rápido sem implementar código de orquestração. |
| Agente de pedidos com o Microsoft Copilot harness (pré-visualização) | O mesmo tipo de agente de pedidos, com um runtime de harness gerido opcional. | O Foundry executa o harness e o respetivo espaço de trabalho isolado. | Precisa de operações suportadas com ficheiros, ferramentas ou competências em várias etapas e aceita as limitações da pré-visualização. |
| Agente de pedidos baseado em voz | Um agente de voz em tempo real ligado através do Voice Live. | O Foundry gere a orquestração de voz. | Precisa de interações faladas sem alojar a orquestração de voz. |
| Agente alojado | O seu código e a sua framework, como o Microsoft Agent Framework ou o LangGraph, executados num contentor. | É responsável pela lógica do agente; o Foundry fornece o ponto final, a identidade, o dimensionamento e a observabilidade. | Precisa da sua própria framework, estado, middleware ou orquestração multiagente. Este é o caminho de implementação para o código do Agent Framework do curso. |

Não é necessário guardar um agente para chamar o Foundry. Chame diretamente a Responses API se a sua aplicação fornecer o modelo, as instruções e as ferramentas em cada pedido. Não confunda esta opção com um agente de pedidos guardado: a definição do agente reside na sua aplicação e não num recurso de agente do Foundry com controlo de versões.

> [!NOTE]
> Os fluxos de trabalho declarativos do Foundry (pré-visualização) foram descontinuados a 1 de dezembro de 2026. Utilize a orquestração baseada em código com o Microsoft Agent Framework. Esta descontinuação não afeta a orquestração baseada em código em agentes alojados. Consulte as [orientações para a migração de fluxos de trabalho](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — um runtime, não um novo tipo de agente

Um harness é o motor em torno do modelo que executa o ciclo do agente. O **Microsoft Copilot harness (pré-visualização)** decide o passo seguinte durante a execução, chama ferramentas, aplica competências, trabalha com ficheiros numa área restrita e delega tarefas em subagentes. A Microsoft executa esse ciclo e essa área restrita; você fornece os conhecimentos, as competências e as ferramentas.

**No Foundry (pré-visualização pública)**, anunciado a 28 de outubro de 2026, o harness é um runtime opcional para agentes de pedidos. O seu recurso continua a ser um agente de pedidos e continua a invocá-lo através da Responses API. Selecionar este runtime não transforma o agente num agente alojado.

Acrescenta ferramentas integradas para sistema de ficheiros, shell, obtenção de conteúdo da Web e subagentes, além de ferramentas MCP suportadas e competências reutilizáveis empacotadas como pastas com `SKILL.md`. Cada conversa recebe um espaço de trabalho isolado separado. Relacione esta ideia com a [engenharia de contexto na Lição 12](../12-context-engineering/README.md): as competências fornecem ao agente procedimentos reutilizáveis e contexto de suporte para o seu trabalho.

**No Copilot Studio (pré-visualização)**, o harness é uma alternativa ao harness padrão. Descreva o agente em linguagem natural em vez de criar tópicos de conversa explícitos. As competências substituem as ferramentas de pedidos, os hooks substituem os tópicos e o interpretador de código está integrado. A memória (pré-visualização) acrescenta contexto de interações anteriores; consulte a [Lição 13](../13-agent-memory/README.md) para conhecer os conceitos subjacentes à memória. A criação, o teste, a avaliação e a utilização destes agentes podem consumir Copilot Credits através de faturação baseada na utilização.

Verifique as limitações da pré-visualização antes de escolher esta opção. No Foundry, selecione o harness apenas ao criar o agente; não pode mudar um agente existente, e não é suportada a utilização do seu próprio modelo. No Copilot Studio, também escolhe durante a criação, mas a documentação atual suporta a criação de um agente com harness a partir de um agente com harness padrão; não é suportada a migração inversa. Não parta do princípio de que as duas plataformas têm opções de migração idênticas. A Microsoft não recomenda o harness do Foundry em pré-visualização para cargas de trabalho de produção.

### Qual devo escolher?

> Q: O meu agente está no Teams ou no Outlook e quero que a Microsoft execute tudo.
>
> A: Escolha um agente declarativo que utilize o motor do Microsoft 365 Copilot.

> Q: Quero o agente governado mais rápido no Azure.
>
> A: Comece com um agente de pedidos do Foundry.

> Q: O meu agente de pedidos precisa de executar operações com ficheiros, ferramentas e competências em várias etapas, e a pré-visualização é aceitável.
>
> A: Considere um agente de pedidos com o Microsoft Copilot harness (pré-visualização).

> Q: Preciso da minha própria framework, estado, middleware ou orquestração multiagente.
>
> A: Escolha um agente alojado do Foundry.

> Q: Preciso dos meus próprios modelos e da minha própria orquestração, mas os utilizadores interagem com o agente no Microsoft 365 Copilot.
>
> A: Escolha um agente de motor personalizado.

Regra prática: **Quer que a Microsoft execute o cérebro? Agente declarativo ou agente de pedidos. Precisa de ser responsável pelo cérebro? Agente de motor personalizado ou agente alojado.** Neste contexto, «cérebro» significa orquestração, não apenas seleção do modelo.

### Verificação de conhecimentos

**1. O Microsoft Copilot harness é um novo tipo de agente?**

<details>
<summary>Resposta</summary>

Não. É uma opção de runtime; um agente de pedidos do Foundry continua a ser um agente de pedidos.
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

## Posso integrar diretamente as ferramentas existentes do meu ecossistema Azure ou preciso de soluções autónomas?

A resposta é sim: pode integrar diretamente as ferramentas existentes do seu ecossistema Azure, especialmente com o Microsoft Foundry Agent Service, uma vez que foi criado para funcionar perfeitamente com outros serviços do Azure. Por exemplo, pode integrar o Bing, o Azure AI Search e o Azure Functions. Existe também uma integração profunda com o Microsoft Foundry.

O Microsoft Agent Framework também se integra com os serviços do Azure através de `FoundryChatClient` e do Azure identity, permitindo-lhe chamar diretamente serviços do Azure a partir das ferramentas do agente.

## Códigos de exemplo

Para o bloco de notas do Foundry, conclua as [verificações de configuração do curso e início de sessão](../00-course-setup/README.md#verify-your-setup). O bloco de notas separado do Azure OpenAI chama diretamente um modelo; uma execução bem-sucedida nesse bloco não verifica o acesso ao seu projeto do Foundry.

- Exercício no portal: [Criar um agente no Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Criar e invocar um agente de pedidos do Foundry com o Copilot harness (pré-visualização)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementar um agente alojado do Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Tem mais perguntas sobre frameworks de agentes de IA?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Referências

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Descrição geral do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparar agentes declarativos e de motor personalizado do Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Descrição geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agentes de pedidos no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementar um agente alojado</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exemplo de agente alojado do Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Utilizar o Microsoft Copilot harness com agentes de pedidos (pré-visualização)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anúncio do Microsoft Copilot harness no Foundry (28 de outubro de 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness no Copilot Studio (pré-visualização)</a>

## Lição anterior

[Introdução aos agentes de IA e casos de utilização de agentes](../01-intro-to-ai-agents/README.md)

## Lição seguinte

[Compreender os padrões de conceção agêntica](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->