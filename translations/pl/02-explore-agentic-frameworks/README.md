[![Poznajemy platformy agentów AI](../../../translated_images/pl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

# Poznaj platformy agentów AI

Platformy agentów AI to oprogramowanie zaprojektowane z myślą o uproszczeniu tworzenia, wdrażania i zarządzania agentami AI. Udostępniają programistom gotowe komponenty, abstrakcje i narzędzia, które usprawniają tworzenie złożonych systemów AI.

Platformy te pomagają programistom skupić się na unikatowych aspektach ich aplikacji, udostępniając ustandaryzowane rozwiązania typowych wyzwań związanych z tworzeniem agentów AI. Zwiększają skalowalność, dostępność i wydajność tworzenia systemów AI.

## Wprowadzenie 

W tej lekcji omówimy:

- Czym są platformy agentów AI i co umożliwiają programistom?
- Jak zespoły mogą z ich pomocą szybko tworzyć prototypy, wprowadzać zmiany i rozwijać możliwości swoich agentów?
- Czym różnią się platformy i narzędzia stworzone przez Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> oraz <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Czy mogę bezpośrednio zintegrować istniejące narzędzia z ekosystemu Azure, czy potrzebuję osobnych rozwiązań?
- Czym jest Microsoft Foundry Agent Service i jak może mi pomóc?
- Które typy agentów Microsoft odpowiadają Twoim potrzebom i jak środowisko Microsoft Copilot (wersja zapoznawcza) zmienia środowisko uruchomieniowe?

## Cele nauki

Ta lekcja pomoże Ci zrozumieć:

- Rolę platform agentów AI w tworzeniu rozwiązań AI.
- Jak wykorzystać platformy agentów AI do tworzenia inteligentnych agentów.
- Kluczowe możliwości udostępniane przez platformy agentów AI.
- Różnice między Microsoft Agent Framework a Microsoft Foundry Agent Service.
- Jak wybierać typy agentów Microsoft w zależności od tego, kto odpowiada za orkiestrację i środowisko uruchomieniowe, oraz jak odróżnić typ agenta od środowiska Microsoft Copilot (wersja zapoznawcza).

## Czym są platformy agentów AI i co umożliwiają programistom?

Tradycyjne platformy AI mogą pomóc w zintegrowaniu AI z aplikacjami i ulepszeniu ich na następujące sposoby:

- **Personalizacja**: AI może analizować zachowania i preferencje użytkowników, aby dostarczać spersonalizowane rekomendacje, treści i doświadczenia.
Przykład: Serwisy streamingowe, takie jak Netflix, wykorzystują AI do sugerowania filmów i seriali na podstawie historii oglądania, co zwiększa zaangażowanie i zadowolenie użytkowników.
- **Automatyzacja i wydajność**: AI może automatyzować powtarzalne zadania, usprawniać przepływy pracy i zwiększać wydajność operacyjną.
Przykład: Aplikacje obsługi klienta wykorzystują chatboty oparte na AI do obsługi typowych zapytań, skracając czas oczekiwania na odpowiedź i odciążając pracowników, którzy mogą zająć się bardziej złożonymi sprawami.
- **Lepsze doświadczenia użytkowników**: AI może poprawić ogólne doświadczenia użytkowników dzięki inteligentnym funkcjom, takim jak rozpoznawanie mowy, przetwarzanie języka naturalnego i tekst predykcyjny.
Przykład: Wirtualni asystenci, tacy jak Siri i Google Assistant, wykorzystują AI do rozumienia poleceń głosowych i odpowiadania na nie, ułatwiając użytkownikom obsługę urządzeń.

### Brzmi świetnie, prawda? Po co nam więc platforma agentów AI?

Platformy agentów AI oferują więcej niż same platformy AI. Zostały zaprojektowane, aby umożliwiać tworzenie inteligentnych agentów, które mogą wchodzić w interakcje z użytkownikami, innymi agentami i otoczeniem, by osiągać konkretne cele. Agenci ci mogą działać autonomicznie, podejmować decyzje i dostosowywać się do zmieniających się warunków. Przyjrzyjmy się kilku kluczowym możliwościom udostępnianym przez platformy agentów AI:

- **Współpraca i koordynacja agentów**: Umożliwiają tworzenie wielu agentów AI, które mogą współpracować, komunikować się i koordynować działania, aby rozwiązywać złożone zadania.
- **Automatyzacja i zarządzanie zadaniami**: Udostępniają mechanizmy automatyzacji wieloetapowych przepływów pracy, delegowania zadań i dynamicznego zarządzania zadaniami między agentami.
- **Rozumienie kontekstu i adaptacja**: Wyposażają agentów w możliwość rozumienia kontekstu, dostosowywania się do zmieniającego się otoczenia i podejmowania decyzji na podstawie informacji w czasie rzeczywistym.

Podsumowując, agenci pozwalają osiągać więcej, przenoszą automatyzację na wyższy poziom i umożliwiają tworzenie inteligentniejszych systemów, które potrafią dostosowywać się do otoczenia i uczyć się na jego podstawie.

## Jak szybko tworzyć prototypy, wprowadzać zmiany i rozwijać możliwości agentów?

To szybko zmieniający się obszar, ale większość platform agentów AI ma pewne wspólne elementy, które pomagają szybko tworzyć prototypy i wprowadzać zmiany, takie jak komponenty modułowe, narzędzia współpracy i uczenie się w czasie rzeczywistym. Przyjrzyjmy się im:

- **Korzystaj z komponentów modułowych**: Zestawy SDK AI oferują gotowe komponenty, takie jak łączniki AI i pamięci, wywoływanie funkcji za pomocą języka naturalnego lub wtyczek kodu, szablony promptów i wiele innych.
- **Korzystaj z narzędzi współpracy**: Projektuj agentów o określonych rolach i zadaniach, aby umożliwić im testowanie i doskonalenie współpracujących przepływów pracy.
- **Ucz się w czasie rzeczywistym**: Wdrażaj pętle informacji zwrotnej, dzięki którym agenci uczą się na podstawie interakcji i dynamicznie dostosowują swoje zachowanie.

### Korzystaj z komponentów modułowych

Zestawy SDK, takie jak Microsoft Agent Framework, oferują gotowe komponenty, takie jak łączniki AI, definicje narzędzi i funkcje zarządzania agentami.

**Jak zespoły mogą z nich korzystać**: Zespoły mogą szybko połączyć te komponenty, aby utworzyć działający prototyp bez zaczynania od zera, co pozwala na szybkie eksperymentowanie i wprowadzanie zmian.

**Jak to działa w praktyce**: Możesz użyć gotowego parsera do wyodrębniania informacji z danych wejściowych użytkownika, modułu pamięci do przechowywania i pobierania danych oraz generatora promptów do interakcji z użytkownikami — bez konieczności tworzenia tych komponentów od zera.

**Przykładowy kod**. Przyjrzyjmy się przykładowi wykorzystania Microsoft Agent Framework z `FoundryChatClient` aby model odpowiadał na dane wejściowe użytkownika, wywołując narzędzia:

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

W tym przykładzie widać, jak wykorzystać gotowy parser do wyodrębniania kluczowych informacji z danych wejściowych użytkownika, takich jak miejsce wylotu, miejsce docelowe i data w prośbie o rezerwację lotu. Takie modułowe podejście pozwala skupić się na logice wysokiego poziomu.

### Korzystaj z narzędzi współpracy

Platformy, takie jak Microsoft Agent Framework, ułatwiają tworzenie wielu agentów, które mogą współpracować.

**Jak zespoły mogą z nich korzystać**: Zespoły mogą projektować agentów o określonych rolach i zadaniach, aby testować i doskonalić współpracujące przepływy pracy oraz zwiększać ogólną wydajność systemu.

**Jak to działa w praktyce**: Możesz utworzyć zespół agentów, w którym każdy z nich pełni wyspecjalizowaną funkcję, na przykład pobiera dane, analizuje je lub podejmuje decyzje. Agenci mogą komunikować się i wymieniać informacjami, aby osiągnąć wspólny cel, taki jak udzielenie odpowiedzi na zapytanie użytkownika lub wykonanie zadania.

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

W poprzednim przykładzie widać, jak utworzyć zadanie, w którym wiele agentów współpracuje przy analizie danych. Każdy agent wykonuje określoną funkcję, a zadanie jest realizowane dzięki koordynacji agentów, która pozwala osiągnąć pożądany rezultat. Tworząc wyspecjalizowanych agentów o określonych rolach, możesz zwiększyć wydajność i skuteczność wykonywania zadań.

### Ucz się w czasie rzeczywistym

Zaawansowane platformy oferują funkcje rozumienia kontekstu i adaptacji w czasie rzeczywistym.

**Jak zespoły mogą z nich korzystać**: Zespoły mogą wdrażać pętle informacji zwrotnej, dzięki którym agenci uczą się na podstawie interakcji i dynamicznie dostosowują swoje zachowanie, co pozwala stale doskonalić i rozwijać ich możliwości.

**Jak to działa w praktyce**: Agenci mogą analizować opinie użytkowników, dane o otoczeniu i wyniki zadań, aby aktualizować bazę wiedzy, dostosowywać algorytmy podejmowania decyzji i z czasem poprawiać swoje działanie. Ten iteracyjny proces uczenia umożliwia agentom dostosowywanie się do zmieniających się warunków i preferencji użytkowników, zwiększając ogólną skuteczność systemu.

## Czym różnią się Microsoft Agent Framework i Microsoft Foundry Agent Service?

Istnieje wiele sposobów porównania tych rozwiązań, ale przyjrzyjmy się kilku kluczowym różnicom dotyczącym ich projektu, możliwości i docelowych zastosowań:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework udostępnia zestawy SDK do tworzenia agentów i przepływów pracy z udziałem wielu agentów. `FoundryChatClient` łączy aplikację z wdrożeniem modelu w projekcie Foundry; nie tworzy ani nie publikuje agenta zarządzanego przez Foundry. Kod i narzędzia działają w procesie wywołującym, a tożsamość Azure zapewnia dostęp bez klucza.

**Zastosowania**: Tworzenie gotowych do wdrożenia agentów AI, które korzystają z narzędzi, obsługują wieloetapowe przepływy pracy i integrują się z rozwiązaniami dla przedsiębiorstw.

Oto kilka ważnych podstawowych pojęć związanych z Microsoft Agent Framework:

- **Agenci**. `FoundryChatClient` jest klientem modelu. Wywołanie `provider.as_agent()` tworzy agenta Agent Framework w aplikacji i konfiguruje go za pomocą nazwy, instrukcji i narzędzi. Agent może:
  - **Przetwarzać wiadomości użytkowników** i generować odpowiedzi przy użyciu wdrożenia modelu w projekcie Foundry.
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

- **Narzędzia**. Platforma umożliwia definiowanie narzędzi jako funkcji języka Python, które agent może wywoływać automatycznie. Narzędzia są rejestrowane podczas tworzenia agenta:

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

- **Koordynacja wielu agentów**. Możesz utworzyć wielu agentów o różnych specjalizacjach i koordynować ich pracę:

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

- **Integracja z Azure Identity**. Platforma używa `AzureCliCredential` (lub `DefaultAzureCredential`) do bezpiecznego uwierzytelniania bez klucza, eliminując konieczność bezpośredniego zarządzania kluczami API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (wcześniej Azure AI Agent Service) to zarządzana platforma do tworzenia, wdrażania i skalowania agentów. Obsługuje agentów promptów, agentów promptów obsługujących głos i hostowanych agentów, a także modele i narzędzia dostępne w Microsoft Foundry.

Foundry zapewnia tożsamość, skalowanie i obserwowalność. Wybrany typ agenta określa, czy Foundry zarządza orkiestracją, czy uruchamia własny kod agenta.

Główny notebook Python uruchamia agenta w jądrze i wysyła żądania do interfejsu Responses API projektu. Aby zamiast tego uruchomić agenta w Foundry, utwórz zarządzanego agenta promptów lub wdroż kod platformy jako hostowanego agenta.

### Utwórz zarządzanego agenta promptów

W przeciwieństwie do `provider.as_agent()`, `project.agents.create_version()` zapisuje w projekcie wersjonowaną definicję. Ten przykład korzysta z konfiguracji opisanej w [Konfiguracja kursu](../00-course-setup/README.md). Zadaje asystentowi menu dwa pytania w ramach tej samej rozmowy, a następnie usuwa utworzoną rozmowę i wersję.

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

### Utwórz agenta promptów z użyciem środowiska Microsoft Copilot (wersja zapoznawcza)

Środowisko to jest opcjonalnym środowiskiem uruchomieniowym dla **nowego agenta promptów**, a nie osobnym typem agenta. Uruchom przykład tworzenia i wywoływania [środowiska](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) z katalogu głównego repozytorium po ukończeniu [Konfiguracji kursu](../00-course-setup/README.md). Korzysta z punktu końcowego projektu i wdrożenia modelu w `.env`, tworzy agenta promptów o unikatowej nazwie, wywołuje go za pomocą klienta Responses przypisanego do agenta, a następnie usuwa rozmowę i agenta.

W przykładzie środowisko tworzy fikcyjny plan podróży w odizolowanym obszarze roboczym, a następnie go odczytuje. Wbudowane narzędzia obszaru roboczego są domyślnie włączone, ale dostępność modeli i narzędzi zależy od regionu projektu i zasad usługi. Projekt wymaga roli **Użytkownik Foundry**, a model musi obsługiwać rozumowanie i wywoływanie narzędzi w regionie obsługującym to środowisko. Funkcje w wersji zapoznawczej mogą się zmieniać, a Microsoft nie zaleca używania wersji zapoznawczej środowiska Foundry w środowisku produkcyjnym. Środowisko wymaga jawnego wskazania rozmowy i punktu końcowego przypisanego do agenta; nie zastępuj go punktem końcowym Responses na poziomie projektu ani `previous_response_id`.

### Wdróż hostowanego agenta

Hostowany agent uruchamia kod platformy w Foundry. W przeciwieństwie do powyższego przykładu agenta promptów, ta ścieżka wymaga spakowania i wdrożenia kodu aplikacji oraz roli **Menedżer projektu Foundry** zgodnego projektu,/modelu oraz wymagań wstępnych dotyczących hostowanego agenta, takich jak Application Insights. Postępuj zgodnie z instrukcjami [przewodnika szybkiego wdrażania hostowanego agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) i przykładu [Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) , aby przeprowadzić cały proces tworzenia, wdrażania, wywoływania i czyszczenia.

Istniejący [host Responses LangGraph z lekcji 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) pokazuje, jak kod platformy może lokalnie obsługiwać protokół Responses; sam w sobie nie stanowi wdrożenia w Foundry. Zobacz [lekcję 16](../16-deploying-scalable-agents/README.md) poświęconą wzorcom wdrażania produkcyjnego.

### Podstawowe pojęcia

- **Wersja agenta**: model, instrukcje i narzędzia przechowywane w Foundry. Odwołanie do agenta za pomocą nazwy pozwala usłudze korzystać z tej definicji przy każdej turze.
- **Rozmowa**: historia przechowywana po stronie usługi i współdzielona przez oba wywołania. Ponowne użycie jej identyfikatora pozwala asystentowi menu zrozumieć, do czego odnosi się słowo „to”.
- **Odpowiedź**: wynik jednej tury, który może zawierać tekst i wywołania narzędzi. Odczytaj `output_text` aby uzyskać odpowiedź tekstową.

Zobacz [przewodnik szybkiego startu agenta promptów Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) zawierający informacje o cyklu życia usługi i przykłady w innych językach.

**Zastosowania**: Microsoft Foundry Agent Service jest przeznaczony do aplikacji dla przedsiębiorstw, które wymagają bezpiecznego, skalowalnego i elastycznego wdrażania agentów AI.

## Czym różnią się te rozwiązania?
 
Rzeczywiście, te rozwiązania częściowo się pokrywają, ale różnią się pod względem projektu, możliwości i docelowych zastosowań:
 
- **Microsoft Agent Framework (MAF)**: To gotowy do zastosowań produkcyjnych zestaw SDK do tworzenia agentów AI. Udostępnia uproszczone API do tworzenia agentów korzystających z narzędzi, zarządzania rozmowami i integracji z Azure Identity.
- **Microsoft Foundry Agent Service**: To platforma i usługa wdrażania agentów w Microsoft Foundry. Oferuje wbudowaną łączność z usługami takimi jak Azure OpenAI, Azure AI Search, Bing Search i wykonywanie kodu.
 
Nadal nie wiesz, które rozwiązanie wybrać?

### Zastosowania
 
Sprawdźmy, czy możemy pomóc, omawiając kilka typowych zastosowań:
 
> P: Tworzę produkcyjne aplikacje agentów AI i chcę szybko rozpocząć pracę
>

>O: Microsoft Agent Framework będzie świetnym wyborem. Udostępnia proste, idiomatyczne API dla języka Python za pośrednictwem `FoundryChatClient` którego można zdefiniować agentów z narzędziami i instrukcjami w zaledwie kilku wierszach kodu.

>P: Potrzebuję wdrażania klasy korporacyjnej z integracjami Azure, takimi jak Search i wykonywanie kodu
>
> A: Usługa Microsoft Foundry Agent Service będzie najlepszym wyborem. To usługa platformy, która zapewnia wbudowane funkcje obsługi wielu modeli, Azure AI Search, Bing Search i Azure Functions. Ułatwia tworzenie agentów w portalu Foundry i wdrażanie ich na dużą skalę.
 
> Q: Nadal nie rozumiem, po prostu podaj mi jedną opcję
>
> A: Zacznij od Microsoft Agent Framework, aby tworzyć agentów, a następnie użyj Microsoft Foundry Agent Service, gdy trzeba będzie wdrożyć ich i skalować w środowisku produkcyjnym. Dzięki temu możesz szybko iterować nad logiką agentów, mając jednocześnie jasną ścieżkę do wdrożenia w przedsiębiorstwie.
 
Podsumujmy najważniejsze różnice w tabeli:

| Platforma | Przeznaczenie | Kluczowe koncepcje | Przypadki użycia |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Usprawniony pakiet SDK agentów z wywoływaniem narzędzi | Agenci, narzędzia, Azure Identity | Tworzenie agentów AI, używanie narzędzi, wieloetapowe przepływy pracy |
| Microsoft Foundry Agent Service | Elastyczne modele, zabezpieczenia dla przedsiębiorstw, generowanie kodu, wywoływanie narzędzi | Modularność, współpraca, orkiestracja procesów | Bezpieczne, skalowalne i elastyczne wdrażanie agentów AI |

## Typy agentów Microsoft w skrócie

Microsoft klasyfikuje agentów według platformy, więc to samo słowo może opisywać różne możliwości. Zacznij od jednego pytania: **kto odpowiada za orkiestrację i środowisko uruchomieniowe — Microsoft czy Ty?** Orkiestracja oznacza decydowanie o tym, co stanie się dalej: wywołanie modelu, użycie narzędzia lub przekazanie pracy dalej. Środowisko uruchomieniowe to miejsce, które wykonuje te kroki.

Nie łącz tego pytania z typami agentów opartymi na ich zachowaniu, omówionymi w Lekcji 01. Asystent podróżniczy działający na podstawie celu może korzystać z kilku różnych platform Microsoft. Tutaj wybierasz sposób tworzenia i uruchamiania agenta, a nie zmieniasz jego celu. Najpierw zdecyduj, w jakim stopniu chcesz odpowiadać za wykonywanie zadań przez agenta, a następnie porównaj dostępne opcje platform.

### Microsoft 365 Copilot

Jeśli Twoi użytkownicy pracują w Microsoft 365 Copilot, wybierz między rozszerzeniem własnego mechanizmu Copilot a połączeniem agenta z własnym mechanizmem. Oba podejścia pozwalają udostępnić agenta w miejscu pracy użytkowników; istotna różnica polega na tym, kto kontroluje jego modele i orkiestrację.

| Typ | Co to jest | Kto go uruchamia | Twórz za pomocą |
| --- | --- | --- | --- |
| Agent deklaratywny | Dodaje Twoje instrukcje, wiedzę i działania do orkiestratora i modeli Copilot. Dziedziczy wymagania Microsoft 365 dotyczące zabezpieczeń, zgodności i odpowiedzialnej sztucznej inteligencji. | Microsoft uruchamia mechanizm w Microsoft 365. Nie wymaga dodatkowego hostingu agenta. | Agent Builder lub Copilot Studio; Work IQ Dev Tools to aktualnie zalecane rozwiązanie w obsługiwanych scenariuszach profesjonalnego programowania. |
| Agent z własnym silnikiem | Pozwala wybrać modele, orkiestrację, wiedzę i umiejętności na potrzeby złożonych, autonomicznych scenariuszy lub scenariuszy współpracy agentów. | Wybrany silnik działa poza wbudowaną orkiestracją Copilot. Rozwiązania niestandardowe wymagają hostingu poza Microsoft 365; Copilot Studio oferuje zarządzaną opcję. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nie wybieraj wyłącznie na podstawie aplikacji, w której pojawia się agent. Środowisko w Teams lub Outlook nie oznacza automatycznie, że jest to agent deklaratywny. Jeśli za tym środowiskiem potrzebujesz własnych modeli i orkiestracji, rozważ agenta z własnym silnikiem. W przypadku takiego agenta odpowiadasz również za zapewnienie, że Twoje rozwiązanie spełnia wymagania dotyczące zabezpieczeń, zgodności i odpowiedzialnej sztucznej inteligencji.

### Microsoft Foundry Agent Service

Na platformie Azure Foundry Agent Service oferuje podobny wybór między konfiguracją a kodem. Wybierz agenta promptowego, gdy wystarczą instrukcje, model i narzędzia. Wybierz agenta hostowanego, gdy aplikacja musi dostarczyć strukturę i orkiestrację.

| Typ | Co to jest | Kto go uruchamia | Wybierz go, gdy |
| --- | --- | --- | --- |
| Agent promptowy | Wersjonowana konfiguracja modelu, instrukcji i narzędzi, wywoływana za pośrednictwem interfejsu Responses API. | Foundry obsługuje orkiestrację i środowisko uruchomieniowe. | Chcesz najszybszego rozwiązania bez wdrażania kodu orkiestracji. |
| Agent promptowy z mechanizmem Microsoft Copilot (wersja zapoznawcza) | Ten sam typ agenta promptowego, z opcjonalnym zarządzanym środowiskiem uruchomieniowym mechanizmu. | Foundry obsługuje mechanizm i jego izolowane środowisko robocze. | Potrzebujesz obsługiwanej, wieloetapowej pracy z plikami, narzędziami lub umiejętnościami i akceptujesz ograniczenia wersji zapoznawczej. |
| Agent promptowy oparty na głosie | Głosowy agent działający w czasie rzeczywistym, połączony za pośrednictwem Voice Live. | Foundry zarządza orkiestracją głosową. | Potrzebujesz interakcji głosowych bez hostowania orkiestracji głosowej. |
| Agent hostowany | Twój kod i struktura, takie jak Microsoft Agent Framework lub LangGraph, działające w kontenerze. | Odpowiadasz za logikę agenta; Foundry zapewnia punkt końcowy, tożsamość, skalowanie i obserwowalność. | Potrzebujesz własnej struktury, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów. To ścieżka wdrażania kodu Agent Framework używanego w kursie. |

Wywołanie Foundry nie wymaga zapisanego agenta. Wywołaj bezpośrednio interfejs Responses API, jeśli aplikacja dostarcza model, instrukcje i narzędzia przy każdym żądaniu. Nie myl tej opcji z zapisanym agentem promptowym: definicja agenta znajduje się w aplikacji, a nie w wersjonowanym zasobie agenta Foundry.

> [!NOTE]
> Deklaratywne przepływy pracy Foundry (wersja zapoznawcza) zostały wycofane 1 grudnia 2026 r. Zamiast nich używaj orkiestracji opartej na kodzie z Microsoft Agent Framework. Wycofanie nie wpływa na orkiestrację opartą na kodzie w agentach hostowanych. Zobacz [wskazówki dotyczące migracji przepływów pracy](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Mechanizm Microsoft Copilot — środowisko uruchomieniowe, a nie nowy typ agenta

Mechanizm to silnik otaczający model, który uruchamia pętlę agenta. **Mechanizm Microsoft Copilot (wersja zapoznawcza)** decyduje w czasie wykonywania o następnym kroku, wywołuje narzędzia, stosuje umiejętności, pracuje z plikami w piaskownicy i deleguje zadania podagentom. Microsoft obsługuje tę pętlę i piaskownicę; Ty dostarczasz wiedzę, umiejętności i narzędzia.

**W Foundry (publiczna wersja zapoznawcza)**, ogłoszonej 28 października 2026 r., mechanizm jest opcjonalnym środowiskiem uruchomieniowym dla agentów promptowych. Zasób pozostaje agentem promptowym i nadal wywołujesz go za pośrednictwem interfejsu Responses API. Wybranie tego środowiska uruchomieniowego nie zmienia agenta w agenta hostowanego.

Dodaje wbudowane narzędzia systemu plików, powłoki, pobierania treści z sieci i podagentów, a także obsługiwane narzędzia MCP oraz wielokrotnego użytku umiejętności spakowane jako foldery z `SKILL.md`. Każda konwersacja otrzymuje osobne, odizolowane środowisko robocze. Powiąż tę koncepcję z [inżynierią kontekstu w Lekcji 12](../12-context-engineering/README.md): umiejętności zapewniają agentowi wielokrotnego użytku procedury i kontekst pomocniczy niezbędny do pracy.

**W Copilot Studio (wersja zapoznawcza)** mechanizm stanowi alternatywę dla mechanizmu standardowego. Opisz agenta językiem naturalnym zamiast tworzyć jawne tematy konwersacji. Umiejętności zastępują narzędzia promptów, elementy hook zastępują tematy, a interpreter kodu jest wbudowany. Pamięć (wersja zapoznawcza) dodaje kontekst z poprzednich interakcji; zapoznaj się z [Lekcją 13](../13-agent-memory/README.md), aby poznać podstawowe koncepcje dotyczące pamięci. Tworzenie, testowanie, ocenianie i używanie tych agentów może wiązać się z opłatami za Copilot Credits w modelu rozliczeń zależnym od użycia.

Przed wyborem sprawdź ograniczenia wersji zapoznawczej. W Foundry wybierz mechanizm tylko podczas tworzenia agenta; nie możesz przełączyć istniejącego agenta, a używanie własnego modelu nie jest obsługiwane. W Copilot Studio również wybierasz go podczas tworzenia, ale aktualna dokumentacja obsługuje utworzenie agenta korzystającego z mechanizmu na podstawie agenta korzystającego ze standardowego mechanizmu; powrót nie jest obsługiwany. Nie zakładaj, że obie platformy oferują identyczne opcje migracji. Microsoft nie zaleca używania wersji zapoznawczej mechanizmu Foundry w obciążeniach produkcyjnych.

### Które rozwiązanie wybrać?

> Q: Mój agent działa w Teams lub Outlook, a ja chcę, żeby Microsoft obsługiwał wszystko.
>
> A: Wybierz agenta deklaratywnego korzystającego z mechanizmu Microsoft 365 Copilot.

> Q: Chcę jak najszybciej uzyskać zarządzanego agenta na platformie Azure.
>
> A: Zacznij od agenta promptowego Foundry.

> Q: Mój agent promptowy potrzebuje wieloetapowej pracy z plikami, narzędziami i umiejętnościami, a wersja zapoznawcza mi odpowiada.
>
> A: Rozważ agenta promptowego z mechanizmem Microsoft Copilot (wersja zapoznawcza).

> Q: Potrzebuję własnej struktury, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów.
>
> A: Wybierz agenta hostowanego Foundry.

> Q: Potrzebuję własnych modeli i orkiestracji, ale użytkownicy korzystają z agenta w Microsoft 365 Copilot.
>
> A: Wybierz agenta z własnym silnikiem.

Zasada praktyczna: **Chcesz, żeby Microsoft obsługiwał „mózg”? Wybierz agenta deklaratywnego lub promptowego. Chcesz odpowiadać za „mózg”? Wybierz agenta z własnym silnikiem lub hostowanego.** „Mózg” oznacza tutaj orkiestrację, a nie tylko wybór modelu.

### Sprawdź swoją wiedzę

**1. Czy mechanizm Microsoft Copilot to nowy typ agenta?**

<details>
<summary>Odpowiedź</summary>

Nie. To wybór środowiska uruchomieniowego; agent promptowy Foundry pozostaje agentem promptowym.
</details>

**2. Który typ agenta Foundry wdraża kod Microsoft Agent Framework?**

<details>
<summary>Odpowiedź</summary>

Agent hostowany.
</details>

**3. Który typ agenta Microsoft 365 używa własnego orkiestratora Copilot?**

<details>
<summary>Odpowiedź</summary>

Agent deklaratywny.
</details>

## Czy mogę bezpośrednio integrować istniejące narzędzia z ekosystemu Azure, czy potrzebuję samodzielnych rozwiązań?

Odpowiedź brzmi: tak, możesz bezpośrednio integrować istniejące narzędzia z ekosystemu Azure, zwłaszcza z Microsoft Foundry Agent Service, ponieważ została ona zaprojektowana tak, aby bezproblemowo współpracować z innymi usługami Azure. Możesz na przykład zintegrować Bing, Azure AI Search i Azure Functions. Dostępna jest również głęboka integracja z Microsoft Foundry.

Microsoft Agent Framework integruje się również z usługami Azure za pośrednictwem `FoundryChatClient` i Azure Identity, umożliwiając bezpośrednie wywoływanie usług Azure z poziomu narzędzi agenta.

## Przykładowy kod

W przypadku notesu Foundry wykonaj [konfigurację kursu i sprawdzenia logowania](../00-course-setup/README.md#verify-your-setup). Osobny notes Azure OpenAI bezpośrednio wywołuje model; pomyślne uruchomienie go nie sprawdza dostępu do projektu Foundry.

- Ćwiczenie w portalu: [Utwórz agenta w Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Utwórz i wywołaj agenta promptowego Foundry z mechanizmem Copilot (wersja zapoznawcza)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Wdróż hostowanego agenta Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Masz więcej pytań dotyczących struktur agentów AI?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczestników kursu, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Materiały źródłowe

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Omówienie Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porównanie agentów deklaratywnych i agentów z własnym silnikiem w Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Omówienie Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenci promptowi w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Wdrażanie agenta hostowanego</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Przykład agenta hostowanego Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Używanie mechanizmu Microsoft Copilot z agentami promptowymi (wersja zapoznawcza)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Ogłoszenie mechanizmu Microsoft Copilot w Foundry (28 października 2026 r.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Mechanizm Microsoft Copilot w Copilot Studio (wersja zapoznawcza)</a>

## Poprzednia lekcja

[Wprowadzenie do agentów AI i przypadków ich użycia](../01-intro-to-ai-agents/README.md)

## Następna lekcja

[Zrozumienie wzorców projektowania agentowego](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->