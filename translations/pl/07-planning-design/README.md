[![Wzorzec projektowy planowania](../../../translated_images/pl/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

# Projektowanie planowania

## Wprowadzenie

W tej lekcji omówimy

* Określanie jasnego celu ogólnego i dzielenie złożonych zadań na łatwe do wykonania etapy.
* Wykorzystywanie ustrukturyzowanych danych wyjściowych, aby uzyskiwać bardziej niezawodne odpowiedzi, które można odczytywać maszynowo.
* Stosowanie podejścia sterowanego zdarzeniami do obsługi dynamicznych zadań i nieoczekiwanych danych wejściowych.

## Cele nauki

Po ukończeniu tej lekcji będziesz rozumieć, jak:

* Określić i wyznaczyć cel ogólny dla agenta AI, aby jasno wiedział, co należy osiągnąć.
* Podzielić złożone zadanie na łatwe do wykonania podzadania i uporządkować je w logicznej kolejności.
* Wyposażać agentów w odpowiednie narzędzia (np. narzędzia wyszukiwania lub analizy danych), decydować, kiedy i jak ich używać, oraz radzić sobie z nieoczekiwanymi sytuacjami.
* Oceniać wyniki podzadań, mierzyć skuteczność i iteracyjnie udoskonalać działania, aby poprawić wynik końcowy.

## Określanie celu ogólnego i dzielenie zadania na etapy

![Określanie celów i zadań](../../../translated_images/pl/defining-goals-tasks.d70439e19e37c47a.webp)

Większość zadań w rzeczywistym świecie jest zbyt złożona, by wykonać je w jednym kroku. Agent AI potrzebuje zwięzłego celu, który pokieruje jego planowaniem i działaniami. Rozważmy na przykład następujący cel:

    "Generate a 3-day travel itinerary."

Choć łatwo go sformułować, nadal wymaga doprecyzowania. Im jaśniejszy cel, tym lepiej agent (i wszyscy współpracujący ludzie) mogą skupić się na osiągnięciu właściwego rezultatu, takiego jak przygotowanie kompleksowego planu podróży z propozycjami lotów, hoteli i atrakcji.

### Dekompozycja zadań

Duże lub skomplikowane zadania łatwiej wykonać po podzieleniu ich na mniejsze podzadania ukierunkowane na cel.
W przypadku przykładowego planu podróży cel można podzielić na następujące zadania:

* Rezerwacja lotu
* Rezerwacja hotelu
* Wynajem samochodu
* Personalizacja

Każde podzadanie mogą następnie wykonać wyspecjalizowani agenci lub procesy. Jeden agent może specjalizować się w wyszukiwaniu najlepszych ofert lotów, inny skupiać się na rezerwacji hoteli i tak dalej. Agent koordynujący, nazywany też agentem „nadrzędnym”, może następnie połączyć te wyniki w jeden spójny plan podróży dla użytkownika końcowego.

Takie modułowe podejście umożliwia również stopniowe udoskonalanie rozwiązania. Można na przykład dodać wyspecjalizowanych agentów do rekomendowania restauracji lub lokalnych atrakcji i z czasem ulepszać plan podróży.

### Ustrukturyzowane dane wyjściowe

Duże modele językowe (LLM) mogą generować ustrukturyzowane dane wyjściowe (np. w formacie JSON) które łatwiej analizować i przetwarzać agentom lub usługom działającym na dalszych etapach. Jest to szczególnie przydatne w środowisku wieloagentowym, gdzie po otrzymaniu wyniku planowania można uruchomić te zadania.

Poniższy fragment kodu w języku Python pokazuje prostego agenta planującego, który dzieli cel na podzadania i generuje ustrukturyzowany plan:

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

### Agent planujący z orkiestracją wieloagentową

W tym przykładzie agent Semantic Router otrzymuje prośbę użytkownika (np. „Potrzebuję planu zakwaterowania na podróż”.).

Następnie planer:

* Otrzymuje plan zakwaterowania: planer pobiera wiadomość użytkownika i na podstawie promptu systemowego (zawierającego informacje o dostępnych agentach)generuje ustrukturyzowany plan podróży.
* Wyszczególnia agentów i ich narzędzia: rejestr agentów zawiera listę agentów (np. agentów obsługujących loty, hotele, wynajem samochodów i atrakcje) oraz oferowane przez nich funkcje i narzędzia.
* Przekazuje plan odpowiednim agentom: w zależności od liczby podzadań planer wysyła wiadomość bezpośrednio do wyspecjalizowanego agenta (w przypadku pojedynczego zadania) lub koordynuje działania za pośrednictwem menedżera czatu grupowego, aby umożliwić współpracę wielu agentów.
* Podsumowuje wynik: na koniec planer podsumowuje wygenerowany plan, aby był bardziej przejrzysty.
Poniższy przykładowy kod w języku Python ilustruje te kroki:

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

Poniżej znajduje się wynik działania poprzedniego kodu; następnie możesz użyć tych ustrukturyzowanych danych wyjściowych, aby przekazać je `assigned_agent` i podsumować plan podróży użytkownikowi końcowemu.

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

Ukończ [konfigurację notesu Foundry](../00-course-setup/README.md#verify-your-setup)a następnie uruchom [notes planowania](./code_samples/07-python-agent-framework.ipynb). Narzędzia do rezerwacji są symulowane; nie są potrzebne dane logowania do usług turystycznych.

### Planowanie iteracyjne

Niektóre zadania wymagają wymiany informacji lub ponownego planowania, ponieważ wynik jednego podzadania wpływa na następne. Na przykład, jeśli podczas rezerwacji lotów agent napotka nieoczekiwany format danych, być może będzie musiał zmienić strategię, zanim przejdzie do rezerwacji hoteli.

Ponadto opinie użytkownika (np. decyzja człowieka, że woli wcześniejszy lot) mogą spowodować częściowe ponowne zaplanowanie działań. To dynamiczne, iteracyjne podejście gwarantuje, że rozwiązanie końcowe uwzględnia rzeczywiste ograniczenia i zmieniające się preferencje użytkownika.

np. przykładowy kod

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

Aby poznać bardziej kompleksowe planowanie, zajrzyj do <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">wpisu na blogu</a> o rozwiązywaniu złożonych zadań.

## Podsumowanie

W tym artykule przedstawiliśmy przykład tworzenia planera, który może dynamicznie wybierać zdefiniowanych dostępnych agentów. Wynik działania planera obejmuje podział zadań i przypisanie agentów, którzy je wykonają. Zakłada się, że agenci mają dostęp do funkcji/i narzędzi potrzebnych do wykonania zadania. Oprócz agentów można uwzględnić inne wzorce, takie jak autorefleksja, podsumowywanie i czat w trybie round robin, aby dodatkowo dostosować rozwiązanie.

## Dodatkowe materiały

Magentic One — uniwersalny system wieloagentowy do rozwiązywania złożonych zadań, który osiągnął imponujące wyniki w wielu wymagających testach porównawczych dla agentów. Źródło: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. W tej implementacji orkiestrator tworzy plany dostosowane do zadań i deleguje je dostępным agentom. Oprócz planowania orkiestrator korzysta również z mechanizmu śledzenia postępów zadania i w razie potrzeby ponownie je planuje.

### Masz więcej pytań o wzorzec projektowy planowania?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , aby poznać innych uczących się, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Poprzednia lekcja

[Budowanie godnych zaufania agentów AI](../06-building-trustworthy-agents/README.md)

## Następna lekcja

[Wzorzec projektowy systemu wieloagentowego](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->