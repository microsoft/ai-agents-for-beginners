[![Wzorzec projektowy planowania](../../../translated_images/pl/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknij powyższy obraz, aby obejrzeć nagranie wideo z tej lekcji)_

# Projektowanie planowania

## Wprowadzenie

Ta lekcja obejmuje

* Określanie jasnego celu ogólnego i dzielenie złożonego zadania na możliwe do wykonania zadania.
* Wykorzystywanie ustrukturyzowanych danych wyjściowych w celu uzyskania bardziej niezawodnych odpowiedzi, które są czytelne dla maszyn.
* Stosowanie podejścia opartego na zdarzeniach do obsługi dynamicznych zadań i nieoczekiwanych danych wejściowych.

## Cele edukacyjne

Po ukończeniu tej lekcji zrozumiesz:

* Jak określić i wyznaczyć cel ogólny dla agenta AI, aby jasno wiedział, co należy osiągnąć.
* Jak rozłożyć złożone zadanie na możliwe do wykonania podzadania i uporządkować je w logicznej kolejności.
* Jak wyposażyć agentów w odpowiednie narzędzia (np. narzędzia wyszukiwania lub analizy danych), zdecydować, kiedy i jak ich używać, oraz radzić sobie z nieoczekiwanymi sytuacjami.
* Jak oceniać wyniki podzadań, mierzyć wydajność i iteracyjnie udoskonalać działania, aby poprawić wynik końcowy.

## Określanie celu ogólnego i dzielenie zadania

![Określanie celów i zadań](../../../translated_images/pl/defining-goals-tasks.d70439e19e37c47a.webp)

Większość zadań w rzeczywistym świecie jest zbyt złożona, by wykonać je w jednym kroku. Agent AI potrzebuje zwięzłego celu, który pokieruje jego planowaniem i działaniami. Rozważmy na przykład następujący cel:

    "Generate a 3-day travel itinerary."

Choć łatwo go sformułować, nadal wymaga doprecyzowania. Im jaśniejszy cel, tym lepiej agent (i wszyscy współpracujący z nim ludzie) może skupić się na osiągnięciu właściwego rezultatu, na przykład stworzeniu kompleksowego planu podróży obejmującego opcje lotów, propozycje hoteli i sugestie atrakcji.

### Dekompozycja zadań

Duże lub skomplikowane zadania stają się łatwiejsze do wykonania, gdy podzieli się je na mniejsze podzadania ukierunkowane na cel.
W przypadku przykładowego planu podróży cel można podzielić na:

* Rezerwacja lotu
* Rezerwacja hotelu
* Wynajem samochodu
* Personalizacja

Każde podzadanie można następnie powierzyć wyspecjalizowanym agentom lub procesom. Jeden agent może specjalizować się w wyszukiwaniu najlepszych ofert lotów, inny zajmować się rezerwacją hoteli i tak dalej. Agent koordynujący lub „nadrzędny” może następnie zebrać te wyniki w jeden spójny plan podróży dla użytkownika końcowego.

Takie modułowe podejście umożliwia również stopniowe wprowadzanie ulepszeń. Można na przykład dodać wyspecjalizowanych agentów ds. rekomendacji kulinarnych lub lokalnych atrakcji i z czasem udoskonalać plan podróży.

### Ustrukturyzowane dane wyjściowe

Duże modele językowe (LLM) mogą generować ustrukturyzowane dane wyjściowe (np. JSON), które agenci lub usługi dalszego przetwarzania mogą łatwiej analizować i przetwarzać. Jest to szczególnie przydatne w kontekście wielu agentów, ponieważ po otrzymaniu danych wyjściowych planowania można podjąć działania związane z tymi zadaniami.

Poniższy fragment kodu w języku Python przedstawia prostego agenta planującego, który rozkłada cel na podzadania i generuje ustrukturyzowany plan:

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

### Agent planujący z orkiestracją wielu agentów

W tym przykładzie agent Semantic Router otrzymuje prośbę użytkownika (np. „Potrzebuję planu dotyczącego hoteli na moją podróż”).

Następnie agent planujący:

* Otrzymuje plan hotelowy: Agent planujący pobiera wiadomość użytkownika i na podstawie promptu systemowego (zawierającego informacje o dostępnych agentach) generuje ustrukturyzowany plan podróży.
* Wyświetla listę agentów i ich narzędzi: Rejestr agentów zawiera listę agentów (np. do obsługi lotów, hoteli, wynajmu samochodów i atrakcji) wraz z oferowanymi przez nich funkcjami lub narzędziami.
* Przekazuje plan odpowiednim agentom: Zależnie od liczby podzadań agent planujący wysyła wiadomość bezpośrednio do wyspecjalizowanego agenta (w przypadku pojedynczego zadania) lub koordynuje współpracę za pośrednictwem menedżera czatu grupowego (w przypadku współpracy wielu agentów).
* Podsumowuje wynik: Na koniec agent planujący podsumowuje wygenerowany plan, aby był bardziej przejrzysty.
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

Poniżej znajduje się wynik działania poprzedniego kodu. Następnie możesz użyć tych ustrukturyzowanych danych wyjściowych, aby przekierować je do `assigned_agent` i podsumować plan podróży dla użytkownika końcowego.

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

Ukończ [konfigurację notesu Foundry](../00-course-setup/README.md#verify-your-setup), a następnie uruchom [notes planowania](./code_samples/07-python-agent-framework.ipynb). Narzędzia do rezerwacji są w nim symulowane; nie są potrzebne dane logowania do usług turystycznych.

### Planowanie iteracyjne

Niektóre zadania wymagają wielokrotnej wymiany informacji lub ponownego planowania, gdy wynik jednego podzadania wpływa na następne. Jeśli na przykład agent odkryje nieoczekiwany format danych podczas rezerwacji lotów, może być konieczne dostosowanie jego strategii przed przejściem do rezerwacji hoteli.

Ponadto opinie użytkownika (np. decyzja człowieka, że woli wcześniejszy lot) mogą uruchomić częściowe ponowne planowanie. To dynamiczne, iteracyjne podejście gwarantuje, że ostateczne rozwiązanie będzie zgodne z rzeczywistymi ograniczeniami i zmieniającymi się preferencjami użytkownika.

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

Aby zapoznać się z bardziej kompleksowym planowaniem, sprawdź <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">wpis na blogu</a> o rozwiązaniu Magnetic One do realizacji złożonych zadań.

## Podsumowanie

W tym artykule przyjrzeliśmy się przykładowi tworzenia agenta planującego, który może dynamicznie wybierać zdefiniowanych dostępnych agentów. Dane wyjściowe agenta planującego dzielą zadania na podzadania i przypisują je agentom, aby mogli je wykonać. Zakłada się, że agenci mają dostęp do funkcji/narzędzi wymaganych do wykonania zadania. Oprócz agentów można uwzględnić inne wzorce, takie jak refleksja, podsumowywanie i czat w trybie round-robin, aby jeszcze bardziej dostosować rozwiązanie.

## Dodatkowe zasoby

Magentic One — ogólny system wieloagentowy do rozwiązywania złożonych zadań, który osiągnął imponujące wyniki w wielu wymagających testach porównawczych dla agentów. Źródło: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. W tej implementacji orkiestrator tworzy plany dostosowane do konkretnych zadań i deleguje je dostępnym agentom. Oprócz planowania orkiestrator wykorzystuje również mechanizm śledzenia, aby monitorować postępy zadania i w razie potrzeby ponownie je zaplanować.

### Masz więcej pytań na temat wzorca projektowego planowania?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczących się, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Poprzednia lekcja

[Tworzenie godnych zaufania agentów AI](../06-building-trustworthy-agents/README.md)

## Następna lekcja

[Wzorzec projektowy wielu agentów](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->