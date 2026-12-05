[![Eksploracja Frameworków Agentów AI](../../../translated_images/pl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknij powyższy obraz, aby obejrzeć wideo z tej lekcji)_

# Poznaj Frameworki Agentów AI

Frameworki agentów AI to platformy programistyczne zaprojektowane, aby uprościć tworzenie, wdrażanie i zarządzanie agentami AI. Frameworki te dostarczają deweloperom gotowe komponenty, abstrakcje i narzędzia, które usprawniają rozwój złożonych systemów AI.

Frameworki te pomagają deweloperom skupić się na unikalnych aspektach swoich aplikacji poprzez zapewnienie ustandaryzowanych podejść do powszechnych wyzwań w rozwoju agentów AI. Zwiększają skalowalność, dostępność i efektywność budowy systemów AI.

## Wprowadzenie

Ta lekcja omówi:

- Czym są frameworki agentów AI i co pozwalają osiągnąć deweloperom?
- Jak zespoły mogą szybko prototypować, iterować i ulepszać zdolności swoich agentów?
- Jakie są różnice między frameworkami i narzędziami stworzonymi przez Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> oraz <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Czy mogę bezpośrednio integrować moje istniejące narzędzia ekosystemu Azure, czy potrzebuję samodzielnych rozwiązań?
- Co to jest Microsoft Foundry Agent Service i jak mi pomaga?
- Które typy agentów Microsoft odpowiadają Twoim potrzebom, i jak zmienia środowisko wykonawcze Microsoft Copilot harness (preview)?

## Cele nauki

Celem tej lekcji jest pomoc w zrozumieniu:

- Roli frameworków agentów AI w rozwoju AI.
- Jak wykorzystać frameworki agentów AI do tworzenia inteligentnych agentów.
- Kluczowych możliwości oferowanych przez frameworki agentów AI.
- Różnic między Microsoft Agent Framework i Microsoft Foundry Agent Service.
- Jak wybierać typy agentów Microsoft według właściciela orkiestracji i środowiska wykonawczego oraz jak rozróżnić typ agenta od środowiska Microsoft Copilot harness (preview).

## Czym są frameworki agentów AI i co umożliwiają deweloperom?

Tradycyjne frameworki AI mogą pomóc zintegrować AI z Twoimi aplikacjami i poprawić je na następujące sposoby:

- **Personalizacja**: AI może analizować zachowanie i preferencje użytkownika, aby dostarczać spersonalizowane rekomendacje, treści i doświadczenia.
Przykład: Serwisy streamingowe jak Netflix używają AI do sugerowania filmów i seriali na podstawie historii oglądania, zwiększając zaangażowanie i zadowolenie użytkownika.
- **Automatyzacja i efektywność**: AI może automatyzować powtarzalne zadania, usprawniać procesy i poprawiać efektywność operacyjną.
Przykład: Aplikacje obsługi klienta korzystają z chatbotów zasilanych AI do obsługi typowych zapytań, skracając czas reakcji i odciążając pracowników od bardziej złożonych spraw.
- **Zwiększone doświadczenie użytkownika**: AI może poprawić ogólne doświadczenia użytkownika, oferując inteligentne funkcje, takie jak rozpoznawanie głosu, przetwarzanie języka naturalnego czy przewidywanie tekstu.
Przykład: Wirtualni asystenci jak Siri i Google Assistant wykorzystują AI do rozumienia i odpowiadania na polecenia głosowe, ułatwiając interakcję z urządzeniami.

### Brzmi świetnie, więc po co nam Framework Agentów AI?

Frameworki agentów AI to coś więcej niż zwykłe frameworki AI. Są stworzone, by umożliwić tworzenie inteligentnych agentów, którzy mogą wchodzić w interakcje z użytkownikami, innymi agentami i środowiskiem, aby osiągać określone cele. Agenci ci mogą wykazywać autonomiczne zachowania, podejmować decyzje i dostosowywać się do zmieniających się warunków. Spójrzmy na kluczowe możliwości, które oferują frameworki agentów AI:

- **Współpraca i koordynacja agentów**: Umożliwia tworzenie wielu agentów AI, którzy mogą razem pracować, komunikować się i koordynować, aby rozwiązywać złożone zadania.
- **Automatyzacja zadań i zarządzanie nimi**: Dostarczają mechanizmy do automatyzacji wieloetapowych procesów, delegowania zadań i dynamicznego zarządzania zadaniami między agentami.
- **Rozumienie kontekstu i adaptacja**: Wyposażają agentów w umiejętność rozumienia kontekstu, dostosowywania się do zmieniającego się środowiska oraz podejmowania decyzji na podstawie informacji w czasie rzeczywistym.

Podsumowując, agenci pozwalają robić więcej, przenieść automatyzację na wyższy poziom, tworzyć inteligentniejsze systemy, które potrafią się adaptować i uczyć od otoczenia.

## Jak szybko prototypować, iterować i ulepszać możliwości agenta?

To dynamicznie rozwijająca się dziedzina, lecz istnieją pewne wspólne elementy większości frameworków agentów AI, które pomagają szybko prototypować i iterować, mianowicie komponenty modułowe, narzędzia współpracy i uczenie się w czasie rzeczywistym. Przyjrzyjmy się im bliżej:

- **Używaj komponentów modułowych**: SDK AI oferują gotowe komponenty, takie jak złącza AI i moduły pamięci, wywoływanie funkcji za pomocą języka naturalnego lub wtyczek, szablony promptów i więcej.
- **Wykorzystuj narzędzia współpracy**: Projektuj agentów z określonymi rolami i zadaniami, co pozwala testować i doskonalić współpracę i przepływ pracy.
- **Ucz się w czasie rzeczywistym**: Implementuj pętle sprzężenia zwrotnego, gdzie agenci uczą się na podstawie interakcji i dynamicznie dostosowują swoje zachowanie.

### Używaj komponentów modułowych

SDK, takie jak Microsoft Agent Framework, oferują gotowe komponenty, na przykład złącza AI, definicje narzędzi i zarządzanie agentami.

**Jak zespoły mogą ich używać**: Zespoły mogą szybko składać te komponenty w funkcjonalny prototyp bez potrzeby budowania wszystkiego od zera, co pozwala na szybkie eksperymentowanie i iterację.

**Jak to działa w praktyce**: Możesz użyć gotowego parsera do wyciągania informacji z danych wejściowych użytkownika, modułu pamięci do przechowywania i odzyskiwania danych oraz generatora promptów do interakcji z użytkownikami, wszystko bez konieczności tworzenia tych komponentów od podstaw.

**Przykładowy kod**. Zobaczmy przykład, jak możesz użyć Microsoft Agent Framework z `FoundryChatClient`, aby model odpowiadał na dane wejściowe użytkownika, wywołując narzędzia:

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

Z tego przykładu widać, jak można wykorzystać gotowy parser do wyciągania kluczowych informacji z danych wejściowych użytkownika, takich jak miejsce rozpoczęcia, cel i data wniosku o rezerwację lotu. Takie modułowe podejście pozwala skupić się na ogólnej logice.

### Wykorzystuj narzędzia współpracy

Frameworki takie jak Microsoft Agent Framework ułatwiają tworzenie wielu agentów, którzy mogą współpracować.

**Jak zespoły mogą ich używać**: Zespoły mogą projektować agentów z określonymi rolami i zadaniami, umożliwiając testowanie i ulepszanie współpracy oraz poprawę efektywności systemu.

**Jak to działa w praktyce**: Możesz stworzyć zespół agentów, gdzie każdy ma specjalizowaną funkcję, np. pobieranie danych, analizę lub podejmowanie decyzji. Agenci mogą się komunikować i dzielić informacjami, aby osiągnąć wspólny cel, na przykład odpowiedzieć na zapytanie użytkownika lub wykonać zadanie.

**Przykładowy kod (Microsoft Agent Framework)**:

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

W powyższym kodzie widać, jak można stworzyć zadanie angażujące kilku agentów do wspólnej analizy danych. Każdy agent wykonuje specyficzną funkcję, a zadanie realizowane jest przez koordynację agentów w celu osiągnięcia pożądanego rezultatu. Tworząc dedykowanych agentów z wyspecjalizowanymi rolami, możesz poprawić efektywność zadania i jego wydajność.

### Ucz się w czasie rzeczywistym

Zaawansowane frameworki oferują możliwości rozumienia kontekstu w czasie rzeczywistym i adaptacji.

**Jak zespoły mogą ich używać**: Zespoły mogą implementować pętle informacji zwrotnej, gdzie agenci uczą się na podstawie interakcji i dynamicznie modyfikują swoje zachowanie, co prowadzi do ciągłego doskonalenia i ulepszania funkcjonalności.

**Jak to działa w praktyce**: Agenci mogą analizować opinie użytkowników, dane środowiskowe i wyniki zadań, aby aktualizować swoje bazy wiedzy, dostosowywać algorytmy podejmowania decyzji i poprawiać wydajność z czasem. Ten iteracyjny proces uczenia pozwala agentom przystosowywać się do zmieniających się warunków oraz preferencji użytkownika, zwiększając ogólną efektywność systemu.

## Jakie są różnice między Microsoft Agent Framework i Microsoft Foundry Agent Service?

Istnieje wiele sposobów porównania tych podejść, ale spójrzmy na kluczowe różnice pod względem konstrukcji, możliwości i docelowych zastosowań:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework zapewnia uproszczone SDK do tworzenia agentów AI przy użyciu `FoundryChatClient`. Umożliwia deweloperom tworzenie agentów wykorzystujących modele Azure OpenAI z wbudowanym wywoływaniem narzędzi, zarządzaniem konwersacją oraz bezpieczeństwem klasy enterprise za pośrednictwem tożsamości Azure.

**Przypadki użycia**: Budowanie produkcyjnych agentów AI z wykorzystaniem narzędzi, wieloetapowych przepływów pracy oraz scenariuszy integracji korporacyjnej.

Oto kilka istotnych podstawowych koncepcji Microsoft Agent Framework:

- **Agenci**. Agent jest tworzony poprzez `FoundryChatClient` i konfigurowany z nazwą, instrukcjami i narzędziami. Agent może:
  - **Przetwarzać wiadomości użytkownika** i generować odpowiedzi przy użyciu modeli Azure OpenAI.
  - **Automatycznie wywoływać narzędzia** na podstawie kontekstu konwersacji.
  - **Utrzymywać stan rozmowy** podczas wielu interakcji.

  Oto fragment kodu pokazujący, jak utworzyć agenta:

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

- **Narzędzia**. Framework wspiera definiowanie narzędzi jako funkcji Python, które agent może automatycznie wywoływać. Narzędzia są rejestrowane podczas tworzenia agenta:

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

- **Koordynacja wielu agentów**. Możesz stworzyć wielu agentów o różnych specjalizacjach i koordynować ich pracę:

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

- **Integracja z tożsamością Azure**. Framework korzysta z `AzureCliCredential` (lub `DefaultAzureCredential`) do bezpiecznego, bezkluczowego uwierzytelniania, eliminując konieczność zarządzania kluczami API bezpośrednio.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (dawniej Azure AI Agent Service) to zarządzana platforma do budowania, wdrażania i skalowania agentów. Obsługuje agentów z promptami, agentów głosowych oraz agentów hostowanych, z obsługiwanymi modelami i narzędziami od Microsoft Foundry.

Foundry zapewnia tożsamość, skalowanie i obserwowalność. Twój wybór typu agenta determinuje, czy Foundry zarządza orkiestracją, czy uruchamiasz własny kod agenta.

Ten kurs używa Microsoft Agent Framework z Foundry Agent Service V2. Wdrażaj swój kod frameworka jako agenta hostowanego, gdy chcesz hosting zarządzany przez Foundry.

Status wersji podglądowej zależy od funkcjonalności. Microsoft Copilot harness (preview) to opcjonalne środowisko wykonawcze, a nie status całej usługi.

Fragmenty SDK oraz koncepcje wątków/wykonań poniżej ilustrują starsze API Agent Service, nie stosowane API odpowiedzi V2 kursu. Użyj powiązanej [aktualnej dokumentacji prompt-agent](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) dla tego modelu. Starszy przykład tworzy agenta z narzędziem zdefiniowanym przez użytkownika:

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

### Podstawowe koncepcje

Microsoft Foundry Agent Service posiada następujące kluczowe koncepcje:

- **Agent**. Microsoft Foundry Agent Service integruje się z Microsoft Foundry. W ramach Microsoft Foundry, agent AI działa jako "inteligentna" mikrousługa, która może odpowiadać na pytania (RAG), wykonywać akcje lub całkowicie automatyzować przepływy pracy. Osiąga to dzięki połączeniu mocy generatywnych modeli AI z narzędziami umożliwiającymi dostęp i interakcję z rzeczywistymi źródłami danych. Oto przykład agenta:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    W tym przykładzie agent jest utworzony z modelem `gpt-5-mini`, nazwą `my-agent` oraz instrukcjami `You are helpful agent`. Agent jest wyposażony w narzędzia i zasoby do wykonywania zadań interpretacji kodu.

- **Wątek i wiadomości**. Wątek to kolejna ważna koncepcja. Reprezentuje rozmowę lub interakcję między agentem a użytkownikiem. Wątki służą do śledzenia postępu rozmowy, przechowywania informacji kontekstowych i zarządzania stanem interakcji. Oto przykład wątku:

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

    W poprzednim kodzie tworzony jest wątek. Następnie wysyłana jest wiadomość do wątku. Wywołując `create_and_process_run`, agent jest proszony o wykonanie pracy w wątku. Na koniec pobierane i logowane są wiadomości, aby zobaczyć odpowiedź agenta. Wiadomości wskazują na postęp rozmowy między użytkownikiem a agentem. Ważne jest też zrozumienie, że wiadomości mogą być różnego typu, takie jak tekst, obraz czy plik, co oznacza, że praca agenta może skutkować na przykład obrazem lub odpowiedzią tekstową. Jako deweloper możesz wtedy użyć tych informacji do dalszego przetwarzania odpowiedzi lub przedstawienia jej użytkownikowi.

- **Integruje się z Microsoft Agent Framework**. Microsoft Foundry Agent Service współpracuje bezproblemowo z Microsoft Agent Framework, co oznacza, że możesz tworzyć agentów korzystając z `FoundryChatClient` i wdrażać je poprzez Agent Service w scenariuszach produkcyjnych.

**Przypadki użycia**: Microsoft Foundry Agent Service jest przeznaczony dla aplikacji korporacyjnych wymagających bezpiecznego, skalowalnego i elastycznego wdrażania agentów AI.

## Jaka jest różnica między tymi podejściami?
 
Wygląda na to, że istnieje nakładanie się funkcji, ale są pewne kluczowe różnice pod względem konstrukcji, możliwości i docelowych zastosowań:
 
- **Microsoft Agent Framework (MAF)**: To gotowe do produkcji SDK do budowania agentów AI. Zapewnia uproszczone API do tworzenia agentów z wywoływaniem narzędzi, zarządzaniem konwersacją i integracją tożsamości Azure.
- **Microsoft Foundry Agent Service**: To platforma i usługa wdrożeniowa w Microsoft Foundry dla agentów. Oferuje wbudowane połączenia z usługami takimi jak Azure OpenAI, Azure AI Search, Bing Search oraz wykonywanie kodu.
 
Nadal nie wiesz, który wybrać?

### Przypadki użycia
 
Sprawdźmy, czy możemy pomóc, przedstawiając kilka typowych scenariuszy:
 
> P: Buduję produkcyjne aplikacje agentów AI i chcę zacząć szybko
>

>O: Microsoft Agent Framework to doskonały wybór. Zapewnia prosty, pythonowy API za pomocą `FoundryChatClient`, które pozwala definiować agentów z narzędziami i instrukcjami w zaledwie kilku liniach kodu.

>P: Potrzebuję wdrożenia klasy enterprise z integracjami Azure jak Search i wykonywanie kodu
>
> O: Microsoft Foundry Agent Service to najlepsze rozwiązanie. To platformowa usługa oferująca wbudowane funkcjonalności dla wielu modeli, Azure AI Search, Bing Search i Azure Functions. Ułatwia budowanie Twoich agentów w Foundry Portal i wdrażanie ich na dużą skalę.
 
> P: Wciąż jestem niezdecydowany, podaj mi jedną opcję
>
> O: Zacznij od Microsoft Agent Framework, aby zbudować agentów, a następnie użyj Microsoft Foundry Agent Service, gdy będziesz potrzebować ich wdrożyć i skalować w produkcji. Takie podejście pozwala szybko iterować logikę agenta, mając równocześnie jasną ścieżkę do wdrożenia korporacyjnego.
 
Podsumujmy kluczowe różnice w tabeli:

| Framework | Skupienie | Kluczowe koncepcje | Przypadki użycia |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Uproszczone SDK agenta z wywoływaniem narzędzi | Agenci, Narzędzia, Tożsamość Azure | Tworzenie agentów AI, użycie narzędzi, wieloetapowe przepływy pracy |
| Microsoft Foundry Agent Service | Elastyczne modele, zabezpieczenia korporacyjne, generowanie kodu, wywoływanie narzędzi | Modułowość, Współpraca, Orkiestracja procesów | Bezpieczne, skalowalne i elastyczne wdrażanie agentów AI |

## Typy agentów Microsoft na pierwszy rzut oka

Microsoft klasyfikuje agentów według platformy, więc to samo słowo może opisywać różne opcje. Zacznij od jednego pytania: **kto zarządza orkiestracją i środowiskiem uruchomieniowym — Microsoft czy ty?** Orkiestracja oznacza decydowanie, co nastąpi dalej: wywołanie modelu, użycie narzędzia lub delegowanie pracy. Środowisko uruchomieniowe to otoczenie, które realizuje te kroki.

Trzymaj to pytanie osobno od typów agentów opartych na zachowaniu z Lekcji 01. Asystent podróży oparty na celu może używać kilku różnych platform Microsoft. Tutaj wybierasz, jak go zbudować i uruchomić, nie zmieniając jego celu. Najpierw zdecyduj, jak dużą część wykonania agenta potrzebujesz kontrolować, a potem porównaj opcje platform.

### Microsoft 365 Copilot

Jeśli twoi użytkownicy pracują w Microsoft 365 Copilot, wybierz między rozszerzeniem własnego silnika Copilota a połączeniem agenta z własnym silnikiem. Oba podejścia mogą umieścić agenta tam, gdzie ludzie pracują; istotna różnica to, kto kontroluje jego modele i orkiestrację.

| Typ | Czym jest | Kto go uruchamia | Buduj za pomocą |
| --- | --- | --- | --- |
| Agent deklaratywny | Dodaje twoje instrukcje, wiedzę i działania do orkiestratora oraz modeli Copilota. Dziedziczy zabezpieczenia, zgodność i wymagania Responsible AI Microsoft 365. | Microsoft uruchamia silnik w Microsoft 365. Nie wymaga dodatkowego hostowania agenta. | Agent Builder lub Copilot Studio; Work IQ Dev Tools są obecnie rekomendowane dla wspieranych scenariuszy pro-code. |
| Agent z niestandardowym silnikiem | Pozwala wybrać modele, orkiestrację, wiedzę i umiejętności dla złożonych, autonomicznych lub scenariuszy agent-agenta. | Wybrany przez ciebie silnik działa poza wbudowaną orkiestracją Copilota. Rozwiązania niestandardowe wymagają hostingu poza Microsoft 365; Copilot Studio oferuje opcję zarządzaną. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nie wybieraj tylko wg aplikacji, w której agent się pojawia. Doświadczenie Teams lub Outlook nie oznacza automatycznie agenta deklaratywnego. Jeśli potrzebujesz własnych modeli i orkiestracji za tym doświadczeniem, rozważ agenta z niestandardowym silnikiem. W przypadku niestandardowego silnika jesteś też odpowiedzialny za zapewnienie, że twoje rozwiązanie spełnia wymagania bezpieczeństwa, zgodności i Responsible AI.

### Microsoft Foundry Agent Service

W Azure Foundry Agent Service oferuje podobny wybór między konfiguracją a kodem. Wybierz agenta prompt, gdy instrukcje, model i narzędzia opisują twoje potrzeby. Wybierz agenta hostowanego, gdy twoja aplikacja musi dostarczyć framework i orkiestrację.

| Typ | Czym jest | Kto go uruchamia | Wybierz, gdy |
| --- | --- | --- | --- |
| Agent prompt | Wersjonowana konfiguracja modelu, instrukcji i narzędzi, wywoływana przez Responses API. | Foundry zarządza orkiestracją i środowiskiem uruchomieniowym. | Chcesz najszybszą ścieżkę bez wdrażania kodu orkiestracji. |
| Agent prompt głosowy | Agent głosowy w czasie rzeczywistym połączony przez Voice Live. | Foundry zarządza orkiestracją głosową. | Potrzebujesz interakcji głosowych bez hostowania orkiestracji głosowej. |
| Agent hostowany | Twój kod i framework, np. Microsoft Agent Framework lub LangGraph, uruchamiane w kontenerze. | Posiadasz logikę agenta; Foundry dostarcza punkt końcowy, tożsamość, skalowanie i obserwowalność. | Potrzebujesz własnego frameworka, stanu, middleware lub orkiestracji wielu agentów. To jest ścieżka wdrożenia kodu Agent Framework z tego kursu. |

Wywoływanie Foundry nie wymaga zapisanego agenta. Wywołuj Responses API bezpośrednio, jeśli twoja aplikacja dostarcza model, instrukcje i narzędzia przy każdym żądaniu. Trzymaj tę opcję osobno od zapisanego agenta prompt: definicja agenta znajduje się w twojej aplikacji, a nie w wersjonowanym zasobie agenta Foundry.

> [!NOTE]
> Deklaratywne przepływy pracy Foundry (wersja zapoznawcza) zostały wycofane 1 grudnia 2026. Zamiast tego używaj orkiestracji opartej na kodzie z Microsoft Agent Framework. To wycofanie nie wpływa na orkiestrację opartą na kodzie w agentach hostowanych. Zobacz [wytyczne migracji przepływów pracy](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — środowisko uruchomieniowe, nie nowy typ agenta

Harness to silnik wokół modelu, który uruchamia pętlę agenta. **Microsoft Copilot harness (wersja zapoznawcza)** decyduje o kolejnym kroku w czasie działania, wywołuje narzędzia, stosuje umiejętności, pracuje z plikami w piaskownicy i deleguje zadania do podagentów. Microsoft zarządza pętlą i piaskownicą; ty dostarczasz wiedzę, umiejętności i narzędzia.

**W Foundry (public preview)**, ogłoszonym 28 października 2026, harness jest opcjonalnym środowiskiem uruchomieniowym dla agentów prompt. Twój zasób pozostaje agentem prompt i nadal wywołujesz go przez Responses API. Wybranie tego środowiska nie zmienia twojego agenta w agenta hostowanego.

Dodaje wbudowane narzędzia systemu plików, powłoki, pobierania sieciowego i podagentów, obok wspieranych narzędzi MCP i wielokrotnego użytku umiejętności pakowanych jako foldery z `SKILL.md`. Każda rozmowa otrzymuje osobne odizolowane środowisko pracy. Połącz tę koncepcję z [inżynierią kontekstu w Lekcji 12](../12-context-engineering/README.md): umiejętności dostarczają agentowi wielokrotnego użytku procedury i wspierający kontekst do pracy.

**W Copilot Studio (wersja zapoznawcza)**, harness to alternatywa dla standardowego środowiska. Opisujesz agenta w języku naturalnym, zamiast tworzyć jawne tematy rozmów. Umiejętności zastępują narzędzia prompt, hooki zastępują tematy, a interpreter kodu jest wbudowany. Pamięć (wersja zapoznawcza) dodaje kontekst z poprzednich interakcji; zobacz [Lekcję 13](../13-agent-memory/README.md) dla podstawowych koncepcji pamięci. Budowa, testowanie, ocenianie i używanie tych agentów może zużywać Copilot Credits przez rozliczenia oparte na użytkowaniu.

Sprawdź ograniczenia wersji zapoznawczej przed wyborem. W Foundry wybierz harness tylko przy tworzeniu agenta; nie można zmienić istniejącego agenta, a własne modele nie są wspierane. W Copilot Studio wybierasz też przy tworzeniu, ale obecna dokumentacja wspiera tworzenie agenta z harness z agenta ze standardowym harness; transfer wstecz nie jest wspierany. Nie zakładaj, że dwie platformy mają identyczne opcje migracji. Microsoft nie rekomenduje wersji zapoznawczej Foundry harness do obciążeń produkcyjnych.

### Który wybrać?

> P: Mój agent działa w Teams lub Outlook i chcę, aby Microsoft wszystkim zarządzał.
>
> O: Wybierz agenta deklaratywnego korzystającego z silnika Microsoft 365 Copilot.

> P: Chcę najszybszego nadzorowanego agenta w Azure.
>
> O: Zacznij od agenta prompt Foundry.

> P: Mój agent prompt wymaga wieloetapowej pracy z plikami, narzędziami i umiejętnościami, a wersja zapoznawcza jest OK.
>
> O: Rozważ agenta prompt z Microsoft Copilot harness (wersja zapoznawcza).

> P: Potrzebuję własnego frameworka, stanu, middleware lub orkiestracji wielu agentów.
>
> O: Wybierz agenta hostowanego Foundry.

> P: Potrzebuję własnych modeli i orkiestracji, ale użytkownicy spotykają agenta w Microsoft 365 Copilot.
>
> O: Wybierz agenta z niestandardowym silnikiem.

Zasada: **Chcesz, aby Microsoft zarządzał „mózgiem”? Agent deklaratywny lub prompt. Chcesz mieć kontrolę nad „mózgiem”? Niestandardowy silnik lub agent hostowany.** Tutaj „mózg” oznacza orkiestrację, nie tylko wybór modelu.

### Sprawdzenie wiedzy

**1. Czy Microsoft Copilot harness to nowy typ agenta?**

<details>
<summary>Odpowiedź</summary>

Nie. To wybór środowiska uruchomieniowego; agent prompt Foundry pozostaje agentem prompt.
</details>

**2. Który typ agenta Foundry wdraża kod Microsoft Agent Framework?**

<details>
<summary>Odpowiedź</summary>

Agent hostowany.
</details>

**3. Który typ agenta Microsoft 365 używa własnego orkiestratora Copilota?**

<details>
<summary>Odpowiedź</summary>

Agent deklaratywny.
</details>

## Czy mogę zintegrować moje istniejące narzędzia ekosystemu Azure bezpośrednio, czy potrzebuję samodzielnych rozwiązań?

Odpowiedź brzmi tak, możesz zintegrować swoje istniejące narzędzia ekosystemu Azure bezpośrednio, szczególnie z Microsoft Foundry Agent Service, ponieważ zostało ono zbudowane do płynnej współpracy z innymi usługami Azure. Możesz na przykład zintegrować Bing, Azure AI Search i Azure Functions. Jest też głęboka integracja z Microsoft Foundry.

Microsoft Agent Framework również integruje się z usługami Azure przez `FoundryChatClient` i tożsamość Azure, pozwalając na wywoływanie usług Azure bezpośrednio z narzędzi twojego agenta.

## Przykładowe kody

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Masz więcej pytań dotyczących frameworków agentów AI?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), aby spotkać innych uczących się, uczestniczyć w godzinach wsparcia i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Źródła

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Przegląd Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porównanie agentów deklaratywnych i z niestandardowym silnikiem Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Przegląd Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenci prompt w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Użycie Microsoft Copilot harness z agentami prompt (wersja zapoznawcza)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Ogłoszenie Microsoft Copilot harness w Foundry (28 października 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness w Copilot Studio (wersja zapoznawcza)</a>

## Poprzednia lekcja

[Wprowadzenie do agentów AI i przypadków użycia agentów](../01-intro-to-ai-agents/README.md)

## Następna lekcja

[Zrozumienie wzorców projektowych agentycznych](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->