[![Padrão de Design de Planejamento](../../../translated_images/pt-BR/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# Design de Planejamento

## Introdução

Esta lição abordará

* Definir um objetivo geral claro e dividir uma tarefa complexa em tarefas gerenciáveis.
* Aproveitar a saída estruturada para obter respostas mais confiáveis e legíveis por máquina.
* Aplicar uma abordagem orientada a eventos para lidar com tarefas dinâmicas e entradas inesperadas.

## Objetivos de Aprendizagem

Ao concluir esta lição, você entenderá como:

* Identificar e definir um objetivo geral para um agente de IA, garantindo que ele saiba claramente o que precisa alcançar.
* Decompor uma tarefa complexa em subtarefas gerenciáveis e organizá-las em uma sequência lógica.
* Equipar os agentes com as ferramentas certas (por exemplo, ferramentas de pesquisa ou de análise de dados), decidir quando e como elas serão usadas e lidar com situações inesperadas que surgirem.
* Avaliar os resultados das subtarefas, medir o desempenho e iterar sobre as ações para aprimorar o resultado final.

## Definir o Objetivo Geral e Dividir uma Tarefa

![Definindo objetivos e tarefas](../../../translated_images/pt-BR/defining-goals-tasks.d70439e19e37c47a.webp)

A maioria das tarefas do mundo real é complexa demais para ser executada em uma única etapa. Um agente de IA precisa de um objetivo conciso para orientar seu planejamento e suas ações. Por exemplo, considere o objetivo:

    "Generate a 3-day travel itinerary."

Embora seja simples de enunciar, ele ainda precisa ser refinado. Quanto mais claro for o objetivo, melhor o agente (e quaisquer colaboradores humanos) poderão se concentrar em alcançar o resultado desejado, como criar um itinerário completo com opções de voos, recomendações de hotéis e sugestões de atividades.

### Decomposição de tarefas

Tarefas grandes ou complexas se tornam mais gerenciáveis quando divididas em subtarefas menores e orientadas a objetivos.
No exemplo do itinerário de viagem, você poderia decompor o objetivo em:

* Reserva de voos
* Reserva de hotel
* Aluguel de carro
* Personalização

Cada subtarefa pode então ser executada por agentes ou processos dedicados. Um agente pode se especializar em buscar as melhores ofertas de voos, enquanto outro se concentra nas reservas de hotéis, e assim por diante. Um agente coordenador ou “posterior” pode então reunir esses resultados em um itinerário coeso para o usuário final.

Essa abordagem modular também permite aprimoramentos incrementais. Por exemplo, você poderia adicionar agentes especializados em recomendações de restaurantes ou sugestões de atividades locais e refinar o itinerário ao longo do tempo.

### Saída estruturada

Modelos de linguagem grandes (MLGs) podem gerar saídas estruturadas (por exemplo, JSON) que são mais fáceis de analisar e processar por agentes ou serviços posteriores. Isso é especialmente útil em um contexto multiagente, no qual podemos executar essas tarefas após receber a saída do planejamento.

O trecho de código Python a seguir demonstra um agente de planejamento simples decompondo um objetivo em subtarefas e gerando um plano estruturado:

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

### Agente de planejamento com orquestração multiagente

Neste exemplo, um agente Semantic Router recebe uma solicitação do usuário (por exemplo, “Preciso de um plano de hospedagem para minha viagem.”).

O planejador então:

* Recebe o plano de hospedagem: o planejador recebe a mensagem do usuário e, com base em um prompt do sistema (que inclui detalhes dos agentes disponíveis), gera um plano de viagem estruturado.
* Lista agentes e suas ferramentas: o registro de agentes contém uma lista de agentes (por exemplo, para voos, hotéis, aluguel de carros e atividades) bem como as funções ou ferramentas que eles oferecem.
* Encaminha o plano aos agentes correspondentes: dependendo do número de subtarefas, o planejador envia a mensagem diretamente a um agente dedicado (em cenários de tarefa única) ou coordena a colaboração multiagente por meio de um gerenciador de chat em grupo.
* Resume o resultado: por fim, o planejador resume o plano gerado para maior clareza.
O exemplo de código Python a seguir ilustra essas etapas:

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

A seguir está a saída do código anterior; você pode então usar essa saída estruturada para encaminhá-la a `assigned_agent` e resumir o plano de viagem para o usuário final.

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

Conclua a [configuração do notebook do Foundry](../00-course-setup/README.md#verify-your-setup), depois execute o [notebook de planejamento](./code_samples/07-python-agent-framework.ipynb). As ferramentas de reserva são simuladas; não são necessárias credenciais de serviços de viagem.

### Planejamento iterativo

Algumas tarefas exigem idas e vindas ou um novo planejamento, no qual o resultado de uma subtarefa influencia a próxima. Por exemplo, se o agente descobrir um formato de dados inesperado durante a reserva de voos, talvez precise adaptar sua estratégia antes de prosseguir com as reservas de hotéis.

Além disso, o feedback do usuário (por exemplo, uma pessoa decidir que prefere um voo mais cedo) pode acionar um replanejamento parcial. Essa abordagem dinâmica e iterativa garante que a solução final esteja alinhada às restrições do mundo real e às preferências em evolução do usuário.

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

Para um planejamento mais abrangente, confira o Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">artigo do blog</a> para resolver tarefas complexas.

## Resumo

Neste artigo, vimos um exemplo de como podemos criar um planejador capaz de selecionar dinamicamente os agentes disponíveis definidos. A saída do planejador decompõe as tarefas e atribui os agentes para que elas possam ser executadas. Pressupõe-se que os agentes tenham acesso às funções/e ferramentas necessárias para realizar a tarefa. Além dos agentes, você pode incluir outros padrões, como reflexão, sumarização e chat round robin, para personalizar ainda mais.

## Recursos adicionais

Magentic One — um sistema multiagente generalista para resolver tarefas complexas, que alcançou resultados impressionantes em vários benchmarks desafiadores de agentes. Referência: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Nesta implementação, o orquestrador cria planos específicos para as tarefas e as delega aos agentes disponíveis. Além do planejamento, o orquestrador também emprega um mecanismo de acompanhamento para monitorar o progresso da tarefa e replanejar conforme necessário.

### Mais dúvidas sobre o padrão de design de planejamento?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de horários de atendimento e obter respostas às suas perguntas sobre agentes de IA.

## Lição anterior

[Construindo agentes de IA confiáveis](../06-building-trustworthy-agents/README.md)

## Próxima lição

[Padrão de design multiagente](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->