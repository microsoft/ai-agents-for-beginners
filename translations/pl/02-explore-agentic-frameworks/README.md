[![Poznajemy platformy agentów AI](../../../translated_images/pl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

# Poznaj platformy agentów AI

Platformy agentów AI to oprogramowanie zaprojektowane w celu uproszczenia tworzenia, wdrażania i zarządzania agentami AI. Udostępniają deweloperom gotowe komponenty, abstrakcje i narzędzia, które usprawniają tworzenie złożonych systemów AI.

Dzięki tym platformom deweloperzy mogą skupić się na unikatowych aspektach swoich aplikacji, korzystając ze standardowych rozwiązań typowych wyzwań związanych z tworzeniem agentów AI. Zwiększają one skalowalność, dostępność i wydajność tworzenia systemów AI.

## Wprowadzenie 

W tej lekcji omówimy:

- Czym są platformy agentów AI i co umożliwiają deweloperom?
- Jak zespoły mogą z ich pomocą szybko tworzyć prototypy, iterować i rozwijać możliwości swoich agentów?
- Czym różnią się platformy i narzędzia stworzone przez Microsoft: (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> oraz <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Czy mogę bezpośrednio zintegrować istniejące narzędzia z ekosystemu Azure, czy potrzebuję samodzielnych rozwiązań?
- Czym jest Microsoft Foundry Agent Service i jak może mi pomóc?
- Które typy agentów Microsoft odpowiadają Twoim potrzebom i jak harness Microsoft Copilot (w wersji zapoznawczej) zmienia środowisko uruchomieniowe?

## Cele nauki

Celem tej lekcji jest pomóc Ci zrozumieć:

- Rolę platform agentów AI w tworzeniu rozwiązań AI.
- Jak wykorzystywać platformy agentów AI do tworzenia inteligentnych agentów.
- Kluczowe możliwości zapewniane przez platformy agentów AI.
- Różnice między Microsoft Agent Framework a Microsoft Foundry Agent Service.
- Jak wybierać typy agentów Microsoft na podstawie tego, kto odpowiada za orkiestrację i środowisko uruchomieniowe, a także jak odróżnić typ agenta od harness Microsoft Copilot (w wersji zapoznawczej).

## Czym są platformy agentów AI i co umożliwiają deweloperom?

Tradycyjne platformy AI mogą pomóc Ci zintegrować AI z aplikacjami i ulepszyć je w następujący sposób:

- **Personalizacja**: AI może analizować zachowania i preferencje użytkowników, aby dostarczać spersonalizowane rekomendacje, treści i doświadczenia.
Przykład: serwisy streamingowe, takie jak Netflix, wykorzystują AI do proponowania filmów i seriali na podstawie historii oglądania, zwiększając zaangażowanie i zadowolenie użytkowników.
- **Automatyzacja i wydajność**: AI może automatyzować powtarzalne zadania, usprawniać przepływy pracy i poprawiać wydajność operacyjną.
Przykład: aplikacje obsługi klienta wykorzystują chatboty oparte na AI do obsługi typowych zapytań, skracając czas odpowiedzi i odciążając pracowników, którzy mogą zająć się bardziej złożonymi sprawami.
- **Lepsze doświadczenia użytkowników**: AI może poprawić ogólne doświadczenia użytkowników, oferując inteligentne funkcje, takie jak rozpoznawanie głosu, przetwarzanie języka naturalnego i tekst predykcyjny.
Przykład: wirtualni asystenci, tacy jak Siri i Google Assistant, wykorzystują AI do rozumienia poleceń głosowych i odpowiadania na nie, ułatwiając użytkownikom obsługę urządzeń.

### Brzmi świetnie, prawda? Po co nam więc platforma agentów AI?

Platformy agentów AI oferują więcej niż tylko platformy AI. Zostały zaprojektowane z myślą o tworzeniu inteligentnych agentów, którzy mogą wchodzić w interakcje z użytkownikami, innymi agentami i otoczeniem, aby osiągać konkretne cele. Agenci ci mogą działać autonomicznie, podejmować decyzje i dostosowywać się do zmieniających się warunków. Przyjrzyjmy się kilku kluczowym możliwościom zapewnianym przez platformy agentów AI:

- **Współpraca i koordynacja agentów**: Umożliwiają tworzenie wielu agentów AI, które mogą współpracować, komunikować się i koordynować działania, aby rozwiązywać złożone zadania.
- **Automatyzacja zadań i zarządzanie nimi**: Zapewniają mechanizmy automatyzacji wieloetapowych przepływów pracy, delegowania zadań i dynamicznego zarządzania zadaniami między agentami.
- **Rozumienie kontekstu i adaptacja**: Wyposażają agentów w zdolność rozumienia kontekstu, dostosowywania się do zmieniającego się otoczenia i podejmowania decyzji na podstawie informacji w czasie rzeczywistym.

Podsumowując, agenci pozwalają robić więcej i przenieść automatyzację na wyższy poziom, a także tworzyć inteligentniejsze systemy, które potrafią dostosowywać się do otoczenia i uczyć się na jego podstawie.

## Jak szybko tworzyć prototypy, iterować i rozwijać możliwości agentów?

To szybko zmieniający się obszar, ale większość platform agentów AI ma pewne wspólne cechy, które pomagają szybko tworzyć prototypy i iterować: komponenty modułowe, narzędzia do współpracy i uczenie się w czasie rzeczywistym. Przyjrzyjmy się im:

- **Korzystaj z komponentów modułowych**: Zestawy SDK AI oferują gotowe komponenty, takie jak łączniki AI i pamięci, wywoływanie funkcji za pomocą języka naturalnego lub wtyczek kodu, szablony promptów i nie tylko.
- **Wykorzystuj narzędzia do współpracy**: Projektuj agentów z określonymi rolami i zadaniami, aby umożliwić testowanie i doskonalenie współpracujących przepływów pracy.
- **Ucz się w czasie rzeczywistym**: Wdrażaj pętle informacji zwrotnych, dzięki którym agenci uczą się na podstawie interakcji i dynamicznie dostosowują swoje zachowanie.

### Korzystaj z komponentów modułowych

Zestawy SDK, takie jak Microsoft Agent Framework, oferują gotowe komponenty, na przykład łączniki AI, definicje narzędzi i mechanizmy zarządzania agentami.

**Jak mogą z nich korzystać zespoły**: Zespoły mogą szybko połączyć te komponenty, aby utworzyć działający prototyp bez zaczynania od zera, co pozwala na szybkie eksperymentowanie i iterowanie.

**Jak to działa w praktyce**: Możesz użyć gotowego parsera do wyodrębniania informacji z danych wejściowych użytkownika, modułu pamięci do przechowywania i pobierania danych oraz generatora promptów do interakcji z użytkownikami — bez konieczności tworzenia tych komponentów od zera.

**Przykładowy kod**. Przyjrzyjmy się przykładowi wykorzystania Microsoft Agent Framework wraz z `FoundryChatClient` aby model odpowiadał na dane wejściowe użytkownika, wywołując narzędzia:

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

Ten przykład pokazuje, jak wykorzystać gotowy parser do wyodrębniania kluczowych informacji z danych wejściowych użytkownika, takich jak miejsce wylotu, miejsce docelowe i data w zapytaniu o rezerwację lotu. Takie modułowe podejście pozwala skupić się na logice wysokiego poziomu.

### Wykorzystuj narzędzia do współpracy

Platformy takie jak Microsoft Agent Framework ułatwiają tworzenie wielu agentów, którzy mogą współpracować.

**Jak mogą z nich korzystać zespoły**: Zespoły mogą projektować agentów z określonymi rolami i zadaniami, aby testować i doskonalić współpracujące przepływy pracy oraz poprawiać ogólną wydajność systemu.

**Jak to działa w praktyce**: Możesz utworzyć zespół agentów, z których każdy pełni wyspecjalizowaną funkcję, taką jak pobieranie danych, analiza lub podejmowanie decyzji. Agenci mogą komunikować się i udostępniać sobie informacje, aby osiągnąć wspólny cel, na przykład odpowiedzieć na zapytanie użytkownika lub wykonać zadanie.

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

Poprzedni kod pokazuje, jak utworzyć zadanie obejmujące współpracę wielu agentów przy analizie danych. Każdy agent wykonuje określoną funkcję, a zadanie jest realizowane przez koordynowanie agentów w celu osiągnięcia pożądanego wyniku. Tworząc wyspecjalizowanych agentów o przypisanych rolach, możesz zwiększyć wydajność i skuteczność wykonywania zadań.

### Ucz się w czasie rzeczywistym

Zaawansowane platformy zapewniają możliwości rozumienia kontekstu i dostosowywania się do niego w czasie rzeczywistym.

**Jak mogą z nich korzystać zespoły**: Zespoły mogą wdrażać pętle informacji zwrotnych, dzięki którym agenci uczą się na podstawie interakcji i dynamicznie dostosowują swoje zachowanie, co pozwala stale doskonalić ich możliwości.

**Jak to działa w praktyce**: Agenci mogą analizować opinie użytkowników, dane o otoczeniu i wyniki zadań, aby aktualizować bazę wiedzy, dostosowywać algorytmy podejmowania decyzji i z czasem poprawiać skuteczność. Ten iteracyjny proces uczenia umożliwia agentom dostosowywanie się do zmieniających się warunków i preferencji użytkowników, zwiększając ogólną efektywność systemu.

## Czym różnią się Microsoft Agent Framework i Microsoft Foundry Agent Service?

Można porównywać te podejścia na wiele sposobów, ale przyjrzyjmy się kilku kluczowym różnicom dotyczącym ich projektu, możliwości i docelowych zastosowań:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework udostępnia zestawy SDK do tworzenia agentów i przepływów pracy z udziałem wielu agentów. `FoundryChatClient` łączy aplikację z wdrożeniem modelu w projekcie Foundry; nie tworzy ani nie publikuje agenta zarządzanego przez Foundry. Kod i narzędzia działają w procesie wywołującym, a tożsamość platformy Azure zapewnia dostęp bez klucza.

**Zastosowania**: Tworzenie gotowych do wdrożenia agentów AI korzystających z narzędzi, wieloetapowych przepływów pracy i integracji korporacyjnych.

Oto kilka ważnych podstawowych pojęć związanych z Microsoft Agent Framework:

- **Agenci**. `FoundryChatClient` to klient modelu. Wywołanie `provider.as_agent()` tworzy w aplikacji agenta Agent Framework skonfigurowanego przy użyciu nazwy, instrukcji i narzędzi. Agent może:
  - **Przetwarzać wiadomości użytkowników** i generować odpowiedzi za pomocą wdrożenia modelu w projekcie Foundry.
  - **Wywoływać narzędzia** automatycznie na podstawie kontekstu rozmowy.
  - **Kontynuować rozmowę** gdy aplikacja ponownie używa tego samego wątku.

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Narzędzia**. Platforma umożliwia definiowanie narzędzi jako funkcji w języku Python, które agent może wywoływać automatycznie. Narzędzia są rejestrowane podczas tworzenia agenta:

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

- **Koordynacja wielu agentów**. Możesz tworzyć wielu agentów o różnych specjalizacjach i koordynować ich pracę:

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

- **Integracja z tożsamością platformy Azure**. Platforma używa `AzureCliCredential` (lub `DefaultAzureCredential`) do bezpiecznego uwierzytelniania bez kluczy, eliminując konieczność bezpośredniego zarządzania kluczami API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (wcześniej Azure AI Agent Service) to zarządzana platforma do tworzenia, wdrażania i skalowania agentów. Obsługuje agentów promptowych, agentów promptowych obsługujących głos oraz agentów hostowanych, a także modele i narzędzia dostępne w Microsoft Foundry.

Foundry zapewnia tożsamość, skalowanie i obserwowalność. Wybrany typ agenta określa, czy Foundry zarządza orkiestracją, czy uruchamia własny kod agenta.

Główny notes języka Python uruchamia agenta w jądrze i wysyła żądania do interfejsu Responses API projektu. Aby uruchomić agenta w Foundry, utwórz zarządzanego agenta promptowego lub wdróż kod platformy jako agenta hostowanego.

### Utwórz zarządzanego agenta promptowego

W przeciwieństwie do `provider.as_agent()`, `project.agents.create_version()` zapisuje w projekcie wersjonowaną definicję. Ten przykład wykorzystuje konfigurację z [Konfiguracja kursu](../00-course-setup/README.md). Zadaje asystentowi menu dwa pytania w ramach tej samej rozmowy, a następnie usuwa utworzoną rozmowę i jej wersję.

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

### Utwórz agenta promptowego z harness Microsoft Copilot (w wersji zapoznawczej)

Harness to opcjonalne środowisko uruchomieniowe dla **nowego agenta promptowego**, a nie kolejny typ agenta. Uruchom przykład [tworzenia i wywoływania harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) z katalogu głównego repozytorium po wykonaniu instrukcji z sekcji [Konfiguracja kursu](../00-course-setup/README.md). Korzysta z punktu końcowego projektu i wdrożenia modelu w `.env`, tworzy unikatowo nazwany agent promptowy, wywołuje go za pomocą klienta Responses przypisanego do agenta, a następnie usuwa rozmowę i agenta.

Przykład poleca harness utworzenie i odczytanie fikcyjnego planu podróży w odizolowanym obszarze roboczym. Wbudowane narzędzia obszaru roboczego są domyślnie włączone, ale dostępność modeli i narzędzi zależy od regionu projektu i zasad usługi. Projekt wymaga roli **Foundry User**, a model musi obsługiwać rozumowanie i wywoływanie narzędzi w regionie obsługującym harness. Funkcje w wersji zapoznawczej mogą się zmieniać, a Microsoft nie zaleca używania harness Foundry w wersji zapoznawczej w środowisku produkcyjnym. Harness wymaga jawnego określenia rozmowy i punktu końcowego przypisanego do agenta; nie zastępuj go punktem końcowym Responses na poziomie projektu ani `previous_response_id`.

### Wdróż agenta hostowanego

Agent hostowany uruchamia kod platformy w Foundry. W odróżnieniu od powyższego przykładu z agentem promptowym, ta metoda pakuje i wdraża kod aplikacji oraz wymaga roli **Foundry Project Manager** zgodnego modelu projektu/oraz wymagań wstępnych dla agentów hostowanych, takich jak Application Insights. Postępuj zgodnie z instrukcjami [przewodnika szybkiego startu dla agentów hostowanych](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) i skorzystaj z [przykładu Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) aby poznać aktualny kompleksowy przepływ pracy obejmujący tworzenie, wdrażanie, wywoływanie i czyszczenie zasobów.

Istniejący [host Responses LangGraph z lekcji 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) pokazuje, jak kod platformy może lokalnie obsługiwać protokół Responses; sam w sobie nie jest wdrożeniem w Foundry. Zobacz [lekcję 16](../16-deploying-scalable-agents/README.md) aby poznać wzorce wdrażania produkcyjnego.

### Podstawowe pojęcia

- **Wersja agenta**: model, instrukcje i narzędzia przechowywane w Foundry. Odwołanie do agenta według nazwy pozwala usłudze korzystać z tej definicji przy każdej turze.
- **Rozmowa**: historia po stronie usługi, wspólna dla obu wywołań. Ponowne użycie jej identyfikatora pozwala asystentowi menu zrozumieć, do czego odnosi się słowo „to”.
- **Odpowiedź**: wynik jednej tury, który może zawierać tekst i wywołania narzędzi. Odczytaj `output_text` aby uzyskać odpowiedź tekstową.

Zobacz [przewodnik szybkiego startu z agentem promptowym Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) aby poznać cykl życia usługi i przykłady w innych językach.

**Zastosowania**: Microsoft Foundry Agent Service został zaprojektowany z myślą o aplikacjach korporacyjnych wymagających bezpiecznego, skalowalnego i elastycznego wdrażania agentów AI.

## Czym różnią się te podejścia?
 
Rzeczywiście, te podejścia częściowo się pokrywają, ale różnią się pod względem projektu, możliwości i docelowych zastosowań:
 
- **Microsoft Agent Framework (MAF)**: To gotowy do użycia w środowisku produkcyjnym zestaw SDK do tworzenia agentów AI. Udostępnia uproszczony interfejs API do tworzenia agentów obsługujących wywoływanie narzędzi, zarządzanie rozmowami i integrację z tożsamością platformy Azure.
- **Microsoft Foundry Agent Service**: To platforma i usługa wdrażania agentów w Microsoft Foundry. Oferuje wbudowaną łączność z usługami takimi jak Azure OpenAI, Azure AI Search, Bing Search i wykonywanie kodu.
 
Nadal nie wiesz, które rozwiązanie wybrać?

### Zastosowania
 
Zobaczmy, czy pomożemy Ci, omawiając kilka typowych zastosowań:
 
> P: Tworzę produkcyjne aplikacje agentów AI i chcę szybko rozpocząć pracę
>

>O: Microsoft Agent Framework to świetny wybór. Udostępnia prosty, zgodny z idiomami języka Python interfejs API za pośrednictwem `FoundryChatClient` który pozwala definiować agentów wraz z narzędziami i instrukcjami za pomocą zaledwie kilku wierszy kodu.

>P: Potrzebuję wdrażania klasy korporacyjnej z integracjami platformy Azure, takimi jak Search i wykonywanie kodu
>
> A: Microsoft Foundry Agent Service będzie najlepszym wyborem. To usługa platformy, która zapewnia wbudowane możliwości korzystania z wielu modeli, Azure AI Search, Bing Search i Azure Functions. Ułatwia tworzenie agentów w Foundry Portal i wdrażanie ich na dużą skalę.
 
> P: Nadal nie rozumiem, po prostu wskaż jedną opcję
>
> A: Zacznij od Microsoft Agent Framework, aby tworzyć agentów, a następnie użyj Microsoft Foundry Agent Service, gdy będziesz potrzebować wdrożyć ich w środowisku produkcyjnym i skalować. Dzięki temu możesz szybko rozwijać logikę agentów, mając jednocześnie jasną ścieżkę do wdrożenia w przedsiębiorstwie.
 
Podsumujmy najważniejsze różnice w tabeli:

| Framework | Zastosowanie | Podstawowe pojęcia | Przypadki użycia |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Usprawniony zestaw SDK agentów z obsługą wywoływania narzędzi | Agenci, narzędzia, Azure Identity | Tworzenie agentów AI, używanie narzędzi, wieloetapowe przepływy pracy |
| Microsoft Foundry Agent Service | Elastyczne modele, zabezpieczenia dla przedsiębiorstw, generowanie kodu, wywoływanie narzędzi | Modułowość, współpraca, orkiestracja procesów | Bezpieczne, skalowalne i elastyczne wdrażanie agentów AI |

## Typy agentów Microsoft w skrócie

Microsoft klasyfikuje agentów według platformy, dlatego to samo słowo może oznaczać różne rozwiązania. Zacznij od jednego pytania: **kto odpowiada za orkiestrację i środowisko wykonawcze — Microsoft czy Ty?** Orkiestracja oznacza decydowanie o tym, co wydarzy się dalej: wywołanie modelu, użycie narzędzia czy delegowanie zadania. Środowisko wykonawcze to środowisko, które realizuje te kroki.

Nie łącz tego pytania z typami agentów opartymi na zachowaniu, omówionymi w Lekcji 01. Asystent podróżny działający w oparciu o cel może korzystać z kilku różnych platform Microsoft. Tutaj wybierasz sposób tworzenia i uruchamiania agenta, a nie zmieniasz jego celu. Najpierw zdecyduj, w jakim stopniu chcesz odpowiadać za działanie agenta, a następnie porównaj dostępne opcje platform.

### Microsoft 365 Copilot

Jeśli Twoi użytkownicy pracują w Microsoft 365 Copilot, wybierz między rozszerzeniem własnego mechanizmu Copilot a połączeniem agenta z własnym mechanizmem. Oba podejścia pozwalają udostępnić agenta w miejscu pracy użytkowników; zasadnicza różnica polega na tym, kto kontroluje jego modele i orkiestrację.

| Typ | Opis | Kto uruchamia | Narzędzia do tworzenia |
| --- | --- | --- | --- |
| Agent deklaratywny | Dodaje Twoje instrukcje, wiedzę i akcje do orkiestratora i modeli Copilot. Dziedziczy wymagania Microsoft 365 dotyczące zabezpieczeń, zgodności i odpowiedzialnej sztucznej inteligencji. | Microsoft uruchamia mechanizm w Microsoft 365. Nie wymaga dodatkowego hostingu agenta. | Agent Builder lub Copilot Studio; Work IQ Dev Tools to obecnie zalecana opcja w obsługiwanych scenariuszach programistycznych. |
| Agent z niestandardowym mechanizmem | Pozwala wybrać modele, orkiestrację, wiedzę i umiejętności w złożonych, autonomicznych scenariuszach lub scenariuszach współpracy agentów. | Wybrany przez Ciebie mechanizm działa poza wbudowaną orkiestracją Copilot. Rozwiązania niestandardowe wymagają hostingu poza Microsoft 365; Copilot Studio udostępnia opcję zarządzaną. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nie wybieraj rozwiązania wyłącznie na podstawie aplikacji, w której pojawia się agent. Korzystanie z Teams lub Outlook nie oznacza automatycznie, że jest to agent deklaratywny. Jeśli za tym środowiskiem potrzebujesz własnych modeli i orkiestracji, rozważ agenta z niestandardowym mechanizmem. W przypadku takiego agenta odpowiadasz również za zapewnienie, że Twoje rozwiązanie spełnia wymagania dotyczące zabezpieczeń, zgodności i odpowiedzialnej sztucznej inteligencji.

### Microsoft Foundry Agent Service

W Azure Foundry Agent Service oferuje podobny wybór między konfiguracją a kodem. Wybierz agenta promptowego, jeśli potrzebujesz instrukcji, modelu i narzędzi. Wybierz agenta hostowanego, jeśli aplikacja musi zapewniać framework i orkiestrację.

| Typ | Opis | Kto uruchamia | Wybierz, gdy |
| --- | --- | --- | --- |
| Agent promptowy | Wersjonowana konfiguracja modelu, instrukcji i narzędzi, wywoływana za pośrednictwem Responses API. | Foundry obsługuje orkiestrację i środowisko wykonawcze. | Potrzebujesz najszybszej ścieżki bez wdrażania kodu orkiestracji. |
| Agent promptowy z Microsoft Copilot harness (wersja zapoznawcza) | Ten sam typ agenta promptowego z opcjonalnym zarządzanym środowiskiem wykonawczym harness. | Foundry obsługuje harness i jego odizolowane środowisko robocze. | Potrzebujesz obsługi wieloetapowej pracy z plikami, narzędziami lub umiejętnościami i akceptujesz ograniczenia wersji zapoznawczej. |
| Głosowy agent promptowy | Agent głosowy działający w czasie rzeczywistym, połączony za pośrednictwem Voice Live. | Foundry zarządza orkiestracją głosu. | Potrzebujesz interakcji głosowych bez hostowania orkiestracji głosu. |
| Agent hostowany | Twój kod i framework, na przykład Microsoft Agent Framework lub LangGraph, działające w kontenerze. | Odpowiadasz za logikę agenta; Foundry udostępnia punkt końcowy, tożsamość, skalowanie i obserwowalność. | Potrzebujesz własnego frameworka, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów. To ścieżka wdrażania kodu Agent Framework używanego w kursie. |

Wywoływanie Foundry nie wymaga zapisanego agenta. Wywołaj bezpośrednio Responses API, jeśli aplikacja dostarcza model, instrukcje i narzędzia przy każdym żądaniu. Nie utożsamiaj tej opcji z zapisanym agentem promptowym: definicja agenta znajduje się w aplikacji, a nie w wersjonowanym zasobie agenta Foundry.

> [!NOTE]
> Deklaratywne przepływy pracy Foundry (wersja zapoznawcza) wycofane 1 grudnia 2026 r. Zamiast tego używaj orkiestracji opartej na kodzie z Microsoft Agent Framework. To wycofanie nie dotyczy orkiestracji opartej na kodzie w agentach hostowanych. Zobacz [wskazówki dotyczące migracji przepływów pracy](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — środowisko wykonawcze, a nie nowy typ agenta

Harness to mechanizm wokół modelu, który obsługuje pętlę agenta. Funkcja **Microsoft Copilot harness (wersja zapoznawcza)** decyduje podczas działania o kolejnym kroku, wywołuje narzędzia, stosuje umiejętności, pracuje z plikami w piaskownicy i deleguje zadania podagentom. Microsoft obsługuje tę pętlę i piaskownicę; Ty dostarczasz wiedzę, umiejętności i narzędzia.

**W Foundry (publicznej wersji zapoznawczej)**, ogłoszonej 28 października 2026 r. harness jest opcjonalnym środowiskiem wykonawczym dla agentów promptowych. Zasób nadal pozostaje agentem promptowym, a Ty nadal wywołujesz go za pośrednictwem Responses API. Wybranie tego środowiska wykonawczego nie zmienia agenta w agenta hostowanego.

Dodaje wbudowane narzędzia systemu plików, powłoki, pobierania zawartości z sieci i podagentów, a także obsługiwane narzędzia MCP i wielokrotnego użytku umiejętności spakowane jako foldery z `SKILL.md`. Każda konwersacja otrzymuje oddzielne środowisko robocze w piaskownicy. Połącz tę koncepcję z [inżynierią kontekstu w Lekcji 12](../12-context-engineering/README.md): umiejętności zapewniają agentowi wielokrotnego użytku procedury i kontekst pomocniczy do jego pracy.

**W Copilot Studio (wersja zapoznawcza)**, harness jest alternatywą dla standardowego harness. Opisz agenta językiem naturalnym, zamiast tworzyć jawne tematy konwersacji. Umiejętności zastępują narzędzia promptu, haki zastępują tematy, a interpreter kodu jest wbudowany. Pamięć (w wersji zapoznawczej) dodaje kontekst z poprzednich interakcji; zapoznaj się z [Lekcją 13](../13-agent-memory/README.md) aby poznać podstawowe pojęcia związane z pamięcią. Tworzenie, testowanie, ocenianie i używanie tych agentów może wiązać się z naliczaniem Copilot Credits w ramach rozliczeń opartych na użyciu.

Przed wyborem sprawdź ograniczenia wersji zapoznawczej. W Foundry wybierz harness dopiero podczas tworzenia agenta; nie można przełączyć istniejącego agenta, a korzystanie z własnego modelu nie jest obsługiwane. W Copilot Studio również dokonujesz wyboru podczas tworzenia, ale obecna dokumentacja obsługuje tworzenie agenta wykorzystującego harness na podstawie agenta ze standardowym harness; migracja w drugą stronę nie jest obsługiwana. Nie zakładaj, że obie platformy oferują takie same opcje migracji. Microsoft nie zaleca używania wersji zapoznawczej harness w Foundry w obciążeniach produkcyjnych.

### Które rozwiązanie wybrać?

> P: Mój agent działa w Teams lub Outlook, a ja chcę, żeby Microsoft obsługiwał wszystko.
>
> A: Wybierz agenta deklaratywnego korzystającego z mechanizmu Microsoft 365 Copilot.

> P: Chcę jak najszybciej uzyskać zarządzanego agenta w Azure.
>
> A: Zacznij od agenta promptowego Foundry.

> P: Mój agent promptowy potrzebuje wieloetapowej pracy z plikami, narzędziami i umiejętnościami, a wersja zapoznawcza mi odpowiada.
>
> A: Rozważ agenta promptowego z Microsoft Copilot harness (w wersji zapoznawczej).

> P: Potrzebuję własnego frameworka, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów.
>
> A: Wybierz agenta hostowanego Foundry.

> P: Potrzebuję własnych modeli i orkiestracji, ale użytkownicy korzystają z agenta w Microsoft 365 Copilot.
>
> A: Wybierz agenta z niestandardowym mechanizmem.

Ogólna zasada: **Chcesz, żeby Microsoft obsługiwał „mózg”? Agent deklaratywny lub promptowy. Chcesz odpowiadać za „mózg”? Agent z niestandardowym mechanizmem lub hostowany.** „Mózg” oznacza tutaj orkiestrację, a nie tylko wybór modelu.

### Sprawdź swoją wiedzę

**1. Czy Microsoft Copilot harness to nowy typ agenta?**

<details>
<summary>Odpowiedź</summary>

Nie. To wybór środowiska wykonawczego; agent promptowy Foundry nadal pozostaje agentem promptowym.
</details>

**2. Który typ agenta Foundry służy do wdrażania kodu Microsoft Agent Framework?**

<details>
<summary>Odpowiedź</summary>

Agent hostowany.
</details>

**3. Który typ agenta Microsoft 365 korzysta z własnego orkiestratora Copilot?**

<details>
<summary>Odpowiedź</summary>

Agent deklaratywny.
</details>

## Czy mogę bezpośrednio zintegrować istniejące narzędzia z ekosystemu Azure, czy potrzebuję samodzielnych rozwiązań?

Tak, istniejące narzędzia z ekosystemu Azure można zintegrować bezpośrednio, zwłaszcza z Microsoft Foundry Agent Service, który zaprojektowano z myślą o bezproblemowej współpracy z innymi usługami Azure. Można na przykład zintegrować Bing, Azure AI Search i Azure Functions. Dostępna jest również ścisła integracja z Microsoft Foundry.

Microsoft Agent Framework integruje się również z usługami Azure za pośrednictwem `FoundryChatClient` oraz Azure identity, umożliwiając bezpośrednie wywoływanie usług Azure z narzędzi agenta.

## Przykładowy kod

W przypadku notesu Foundry wykonaj [instrukcje konfiguracji kursu i testów logowania](../00-course-setup/README.md#verify-your-setup). Oddzielny notes Azure OpenAI bezpośrednio wywołuje model; pomyślne uruchomienie go nie sprawdza dostępu do projektu Foundry.

- Ćwiczenie w portalu: [Utwórz agenta w Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Utwórz i wywołaj agenta promptowego Foundry z Copilot harness (w wersji zapoznawczej)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Wdróż agenta Agent Framework jako agenta hostowanego](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Masz więcej pytań o frameworki agentów AI?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) aby spotkać się z innymi uczestnikami, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Materiały źródłowe

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Omówienie Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porównanie agentów deklaratywnych i agentów z niestandardowym mechanizmem w Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Omówienie Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenci promptowi w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Wdrażanie agenta hostowanego</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Przykład hostowanego agenta Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Używanie Microsoft Copilot harness z agentami promptowymi (wersja zapoznawcza)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Ogłoszenie Microsoft Copilot harness w Foundry (28 października 2026 r.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness w Copilot Studio (wersja zapoznawcza)</a>

## Poprzednia lekcja

[Wprowadzenie do agentów AI i przypadków ich użycia](../01-intro-to-ai-agents/README.md)

## Następna lekcja

[Poznawanie wzorców projektowania agentowego](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->