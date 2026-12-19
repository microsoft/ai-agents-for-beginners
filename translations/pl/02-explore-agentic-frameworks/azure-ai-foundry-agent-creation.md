# Tworzenie agenta w Microsoft Foundry

W tym ćwiczeniu utworzysz agenta promptowego w projekcie Microsoft Foundry i przetestujesz go, korzystając z fikcyjnych informacji o lotach. Foundry przechowuje wersję modelu, instrukcje i narzędzia, a następnie uruchamia pętlę agenta promptowego po jego wywołaniu. To ćwiczenie nie łączy się z prawdziwą linią lotniczą ani nie rezerwuje lotów.

## Wymagania wstępne

- Subskrypcja platformy Azure i projekt Microsoft Foundry z wdrożonym modelem czatu.
- Rola **Foundry User** w projekcie. Postępuj zgodnie z instrukcjami w [Konfiguracja kursu](../00-course-setup/README.md) , aby się zalogować i sprawdzić dostęp.
- Wdrożenie modelu dostępne w regionie projektu. Wywołania modelu mogą wiązać się z opłatami.

## Tworzenie agenta promptowego

1. Otwórz [Microsoft Foundry](https://ai.azure.com) i wybierz swój projekt.
2. Na stronie głównej projektu, w sekcji **Tworzenie agenta**, wybierz **Utwórz agenta**.
3. Wprowadź unikatową nazwę agenta, na przykład `flight-assistant-demo`.
4. Wybierz wdrożony model.
5. Dodaj instrukcje, na przykład:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Wybierz **Utwórz** , aby otworzyć plac zabaw agenta. Przejrzyj i zapisz definicję agenta, jeśli pojawi się odpowiedni monit.

## Testowanie konwersacji wieloetapowej

1. Zapytaj: `What time does Northstar 204 depart?`
2. Zadaj pytanie uzupełniające: `Which cities does it connect?`
3. Sprawdź, czy agent odpowiada na podstawie fikcyjnych instrukcji i rozumie pytanie uzupełniające w ramach tej samej konwersacji.

Agent nie ma dostępu do aktualnych danych o lotach. Jego odpowiedzi pokazują działanie agenta promptowego opartego na instrukcjach; nie są informacjami dotyczącymi podróży.

## Wypróbuj wersję zapoznawczą środowiska Microsoft Copilot harness

Microsoft Copilot harness to opcjonalne środowisko uruchomieniowe dla **nowego agenta promptowego**, a nie odrębny typ agenta. Aby wypróbować je w portalu, utwórz kolejnego agenta promptowego i podczas tworzenia wybierz **Użyj Microsoft Copilot harness** . W obecnej wersji zapoznawczej nie można przełączyć istniejącego agenta na to środowisko uruchomieniowe.

Projekt musi znajdować się w obsługiwanym regionie i zawierać model obsługujący rozumowanie oraz wywoływanie narzędzi. W wersji zapoznawczej domyślnie włączone są izolowane narzędzia obszaru roboczego, z zastrzeżeniem zasad usługi i organizacji. Testuj na fikcyjnych danych, sprawdź ograniczenia wersji zapoznawczej w [przewodniku po Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)i nie używaj tej wersji zapoznawczej w obciążeniach produkcyjnych.

Informacje o korzystaniu z zestawu SDK znajdziesz w gotowym do uruchomienia przykładzie [harness agenta promptowego](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Tworzy on agenta o unikatowej nazwie, wywołuje go za pośrednictwem punktu końcowego Responses przypisanego do agenta oraz usuwa konwersację i agenta.

## Wybierz agenta hostowanego, gdy potrzebujesz własnego kodu

Agent hostowany to odrębna ścieżka wdrażania: dostarczasz kod aplikacji i framework, a Foundry uruchamia wynikową usługę. Wdrożenie wymaga dodatkowych uprawnień projektu i konfiguracji usługi; definicja agenta promptowego lub lokalny `ResponsesHostServer` samodzielnie nie wdraża kodu.

Skorzystaj z aktualnego [przewodnika Szybki start dla agentów hostowanych](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) i przykładu [Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Opisano w nim uprawnienia projektu, wymagania wstępne dotyczące modelu i śledzenia, wdrażanie, wywoływanie oraz czyszczenie. Informacje o różnicach między lokalnymi agentami frameworka a wdrożonymi agentami znajdziesz w [Lekcji 16](../16-deploying-scalable-agents/README.md).

## Czyszczenie zasobów

Usuń tylko utworzonego agenta demonstracyjnego, jeśli nie jest już potrzebny. Zachowaj współdzielony projekt i wdrożenie modelu, jeśli korzystają z nich inne lekcje lub uczestnicy. Przykład SDK harness automatycznie usuwa utworzoną przez siebie wersję i konwersację.

## Dalsza lektura

- [Tworzenie agenta promptowego](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenci promptowi w Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Korzystanie z Microsoft Copilot harness z agentami promptowymi (wersja zapoznawcza)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Wdrażanie agenta hostowanego](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kontrola dostępu oparta na rolach w Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->