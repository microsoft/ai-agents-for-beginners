[![Padrão de conceção de planeamento](../../../translated_images/pt-PT/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# Conceção do planeamento

## Introdução

Nesta lição, vamos abordar

* A definição de um objetivo geral claro e a decomposição de uma tarefa complexa em tarefas geríveis.
* A utilização de resultados estruturados para obter respostas mais fiáveis e legíveis por máquina.
* A aplicação de uma abordagem orientada por eventos para lidar com tarefas dinâmicas e dados de entrada inesperados.

## Objetivos de aprendizagem

Depois de concluir esta lição, compreenderá como:

* Identificar e definir um objetivo geral para um agente de IA, garantindo que sabe claramente o que tem de alcançar.
* Decompor uma tarefa complexa em subtarefas geríveis e organizá-las numa sequência lógica.
* Dotar os agentes das ferramentas adequadas (por exemplo, ferramentas de pesquisa ou de análise de dados), decidir quando e como são utilizadas e lidar com situações inesperadas.
* Avaliar os resultados das subtarefas, medir o desempenho e iterar as ações para melhorar o resultado final.

## Definir o objetivo geral e decompor uma tarefa

![Definir objetivos e tarefas](../../../translated_images/pt-PT/defining-goals-tasks.d70439e19e37c47a.webp)

A maioria das tarefas do mundo real é demasiado complexa para ser realizada num único passo. Um agente de IA precisa de um objetivo conciso que oriente o seu planeamento e as suas ações. Por exemplo, considere o objetivo:

    "Generate a 3-day travel itinerary."

Embora seja simples de enunciar, ainda precisa de ser aperfeiçoado. Quanto mais claro for o objetivo, melhor o agente (e quaisquer colaboradores humanos) se poderão concentrar em alcançar o resultado pretendido, como criar um itinerário abrangente com opções de voos, recomendações de hotéis e sugestões de atividades.

### Decomposição de tarefas

As tarefas grandes ou complexas tornam-se mais geríveis quando são divididas em subtarefas mais pequenas e orientadas para objetivos.
No exemplo do itinerário de viagem, poderia decompor o objetivo da seguinte forma:

* Reserva de voos
* Reserva de hotel
* Aluguer de automóvel
* Personalização

Cada subtarefa pode então ser realizada por agentes ou processos dedicados. Um agente pode especializar-se na pesquisa das melhores ofertas de voos, outro pode concentrar-se nas reservas de hotéis e assim por diante. Um agente coordenador, ou «a jusante», pode depois reunir estes resultados num itinerário coeso para o utilizador final.

Esta abordagem modular também permite melhorias incrementais. Por exemplo, poderia adicionar agentes especializados em recomendações gastronómicas ou sugestões de atividades locais e aperfeiçoar o itinerário ao longo do tempo.

### Resultados estruturados

Os grandes modelos de linguagem (LLMs) podem gerar resultados estruturados (por exemplo, JSON) que são mais fáceis de analisar e processar por agentes ou serviços a jusante. Isto é especialmente útil num contexto multiagente, em que podemos executar estas tarefas depois de receber o resultado do planeamento.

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

### Agente de planeamento com orquestração multiagente

Neste exemplo, um agente Semantic Router recebe um pedido do utilizador (por exemplo, «Preciso de um plano de alojamento para a minha viagem.»).

Em seguida, o agente de planeamento:

* Recebe o plano de alojamento: o agente de planeamento recebe a mensagem do utilizador e, com base num pedido de sistema (incluindo os detalhes dos agentes disponíveis), gera um plano de viagem estruturado.
* Enumera os agentes e as respetivas ferramentas: o registo de agentes contém uma lista de agentes (por exemplo, para voos, alojamento, aluguer de automóveis e atividades) bem como as funções ou ferramentas que disponibilizam.
* Encaminha o plano para os agentes adequados: dependendo do número de subtarefas, o agente de planeamento envia a mensagem diretamente para um agente dedicado (em cenários com uma única tarefa) ou coordena a colaboração multiagente através de um gestor de conversação de grupo.
* Resume o resultado: por fim, o agente de planeamento resume o plano gerado para maior clareza.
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

O que se segue é o resultado do código anterior; pode então utilizar este resultado estruturado para encaminhar para `assigned_agent` e resumir o plano de viagem para o utilizador final.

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

Conclua a [configuração do bloco de notas do Foundry](../00-course-setup/README.md#verify-your-setup)e, em seguida, execute o [bloco de notas de planeamento](./code_samples/07-python-agent-framework.ipynb). As ferramentas de reserva são simuladas; não são necessárias credenciais de serviços de viagens.

### Planeamento iterativo

Algumas tarefas exigem interação ou um novo planeamento, em que o resultado de uma subtarefa influencia a seguinte. Por exemplo, se o agente descobrir um formato de dados inesperado ao reservar voos, poderá ter de adaptar a sua estratégia antes de avançar para as reservas de hotéis.

Além disso, o feedback do utilizador (por exemplo, uma pessoa decidir que prefere um voo mais cedo) pode desencadear um replaneamento parcial. Esta abordagem dinâmica e iterativa garante que a solução final se adapta às limitações do mundo real e à evolução das preferências do utilizador.

por exemplo, código de exemplo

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

Para um planeamento mais abrangente, consulte o Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">artigo do blogue</a> para resolver tarefas complexas.

## Resumo

Neste artigo, analisámos um exemplo de como podemos criar um agente de planeamento que seleciona dinamicamente os agentes disponíveis definidos. O resultado do agente de planeamento decompõe as tarefas e atribui os agentes para que estas possam ser executadas. Parte-se do princípio de que os agentes têm acesso às funções/e ferramentas necessárias para realizar a tarefa. Além dos agentes, pode incluir outros padrões, como reflexão, sumarização e conversação round-robin, para personalizar ainda mais a solução.

## Recursos adicionais

Magentic One — um sistema multiagente generalista para resolver tarefas complexas, que obteve resultados impressionantes em vários benchmarks exigentes de agentes. Referência: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Nesta implementação, o orquestrador cria planos específicos para as tarefas e delega-as nos agentes disponíveis. Além do planeamento, o orquestrador também utiliza um mecanismo de acompanhamento para monitorizar o progresso da tarefa e voltar a planear conforme necessário.

### Tem mais perguntas sobre o padrão de conceção de planeamento?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros participantes, assistir a sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Lição anterior

[Criar agentes de IA fiáveis](../06-building-trustworthy-agents/README.md)

## Lição seguinte

[Padrão de conceção multiagente](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->