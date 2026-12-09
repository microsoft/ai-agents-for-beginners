[![Padrão de Design de Planeamento](../../../translated_images/pt-PT/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Design de Planeamento

## Introdução

Esta lição irá abordar

* Definir um objetivo global claro e dividir uma tarefa complexa em tarefas geríveis.
* Tirar partido de resultados estruturados para obter respostas mais fiáveis e legíveis por máquina.
* Aplicar uma abordagem orientada por eventos para lidar com tarefas dinâmicas e entradas inesperadas.

## Objetivos de Aprendizagem

Após concluir esta lição, terá conhecimentos sobre como:

* Identificar e definir um objetivo global para um agente de IA, garantindo que este sabe claramente o que precisa de alcançar.
* Decompor uma tarefa complexa em subtarefas geríveis e organizá-las numa sequência lógica.
* Equipar os agentes com as ferramentas adequadas (por exemplo, ferramentas de pesquisa ou de análise de dados), decidir quando e como são utilizadas e lidar com situações inesperadas.
* Avaliar os resultados das subtarefas, medir o desempenho e iterar sobre as ações para melhorar o resultado final.

## Definir o Objetivo Global e Dividir uma Tarefa

![Definir Objetivos e Tarefas](../../../translated_images/pt-PT/defining-goals-tasks.d70439e19e37c47a.webp)

A maioria das tarefas do mundo real é demasiado complexa para ser abordada num único passo. Um agente de IA precisa de um objetivo conciso para orientar o seu planeamento e as suas ações. Por exemplo, considere o objetivo:

    "Generate a 3-day travel itinerary."

Embora seja simples de enunciar, ainda precisa de ser aperfeiçoado. Quanto mais claro for o objetivo, melhor o agente (e quaisquer colaboradores humanos) se poderá concentrar em alcançar o resultado certo, como criar um itinerário abrangente com opções de voos, recomendações de hotéis e sugestões de atividades.

### Decomposição de Tarefas

As tarefas grandes ou complexas tornam-se mais geríveis quando são divididas em subtarefas mais pequenas e orientadas para objetivos.
Para o exemplo do itinerário de viagem, poderia decompor o objetivo em:

* Reserva de voos
* Reserva de hotel
* Aluguer de automóvel
* Personalização

Cada subtarefa pode então ser tratada por agentes ou processos dedicados. Um agente poderá especializar-se na pesquisa das melhores ofertas de voos, outro poderá concentrar-se nas reservas de hotéis, e assim sucessivamente. Um agente coordenador ou «a jusante» poderá então reunir estes resultados num itinerário coeso para o utilizador final.

Esta abordagem modular também permite melhorias incrementais. Por exemplo, poderia adicionar agentes especializados em recomendações de restaurantes ou sugestões de atividades locais e aperfeiçoar o itinerário ao longo do tempo.

### Resultados estruturados

Os Grandes Modelos de Linguagem (LLM) podem gerar resultados estruturados (por exemplo, JSON) que são mais fáceis de analisar e processar por agentes ou serviços a jusante. Isto é especialmente útil num contexto multiagente, no qual podemos executar estas tarefas após receber o resultado do planeamento.

O seguinte excerto de Python demonstra um agente de planeamento simples que decompõe um objetivo em subtarefas e gera um plano estruturado:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### Agente de Planeamento com Orquestração Multiagente

Neste exemplo, um Agente de Encaminhamento Semântico recebe um pedido do utilizador (por exemplo, «Preciso de um plano de alojamento para a minha viagem.»).

O planeador:

* Recebe o plano de alojamento: o planeador recebe a mensagem do utilizador e, com base num pedido de sistema (que inclui os detalhes dos agentes disponíveis), gera um plano de viagem estruturado.
* Lista os agentes e as respetivas ferramentas: o registo de agentes contém uma lista de agentes (por exemplo, para voos, hotéis, aluguer de automóveis e atividades), juntamente com as funções ou ferramentas que disponibilizam.
* Encaminha o plano para os agentes correspondentes: consoante o número de subtarefas, o planeador envia a mensagem diretamente para um agente dedicado (em cenários com uma única tarefa) ou coordena a colaboração multiagente através de um gestor de conversação de grupo.
* Resume o resultado: por fim, o planeador resume o plano gerado para maior clareza.
O seguinte exemplo de código Python ilustra estes passos:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

A seguir, é apresentado o resultado do código anterior; pode então utilizar este resultado estruturado para encaminhar para `assigned_agent` e resumir o plano de viagem para o utilizador final.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

Conclua a [configuração do bloco de notas do Foundry](../00-course-setup/README.md#verify-your-setup) e, em seguida, execute o [bloco de notas de planeamento](./code_samples/07-python-agent-framework.ipynb). As ferramentas de reserva são simuladas; não são necessárias credenciais de serviços de viagem.

### Planeamento Iterativo

Algumas tarefas exigem um processo iterativo ou um novo planeamento, em que o resultado de uma subtarefa influencia a seguinte. Por exemplo, se o agente descobrir um formato de dados inesperado durante a reserva de voos, poderá ter de adaptar a sua estratégia antes de avançar para as reservas de hotéis.

Além disso, o feedback do utilizador (por exemplo, uma pessoa que decide que prefere um voo mais cedo) pode desencadear um novo planeamento parcial. Esta abordagem dinâmica e iterativa garante que a solução final está alinhada com as restrições do mundo real e com a evolução das preferências do utilizador.

por exemplo, código de amostra

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

Para um planeamento mais abrangente, consulte a <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">publicação no blogue</a> sobre o Magnetic One, destinada à resolução de tarefas complexas.

## Resumo

Neste artigo, vimos um exemplo de como podemos criar um planeador que seleciona dinamicamente os agentes disponíveis definidos. O resultado do Planeador decompõe as tarefas e atribui os agentes para que estas possam ser executadas. Parte-se do princípio de que os agentes têm acesso às funções/ferramentas necessárias para realizar a tarefa. Além dos agentes, pode incluir outros padrões, como reflexão, sumarização e conversação round robin, para personalizar ainda mais a solução.

## Recursos Adicionais

Magentic One - Um sistema multiagente generalista para resolver tarefas complexas, que alcançou resultados impressionantes em vários benchmarks desafiantes de agentes. Referência: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Nesta implementação, o orquestrador cria planos específicos para as tarefas e delega-as nos agentes disponíveis. Além do planeamento, o orquestrador também utiliza um mecanismo de acompanhamento para monitorizar o progresso da tarefa e voltar a planear conforme necessário.

### Tem mais perguntas sobre o Padrão de Design de Planeamento?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Lição Anterior

[Criar Agentes de IA Fiáveis](../06-building-trustworthy-agents/README.md)

## Lição Seguinte

[Padrão de Design Multiagente](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->