# Dziennik zmian

Wszystkie istotne zmiany w kursie **AI Agents for Beginners** zostały udokumentowane w tym pliku.

## [Released] — 2026-12-07

### Dodano

- **Instrukcje logowania do Azure za pomocą konta osobistego** w sekcji [Konfiguracja kursu](./00-course-setup/README.md), obejmujące wybór dzierżawy, opcjonalne przypięcie dzierżawy, dostęp do projektu Foundry, weryfikację konfiguracji i rozwiązywanie problemów z uwierzytelnianiem.
- **Przykłady agenta promptów Foundry i harnessu Copilot gotowe do uruchomienia** w lekcji 02, wraz ze wskazówkami porównującymi typy agentów Microsoft: promptowe, hostowane i inne.
- **Opcjonalne zdalne zależności A2A** w [lekcji 11](./11-agentic-protocols/README.md), oddzielone od domyślnej instalacji kursu, ponieważ zeszyt ćwiczeń z tego przepływu pracy demonstruje współpracę w jednym procesie.
- **Poprawiono równoległy przykład planowania podróży w lekcji 08** tak, aby planer działał niezależnie, każda przesyłana strumieniowo odpowiedź była oznaczona identyfikatorem wykonawcy, a przewodnik odpowiadał grafowi rozgałęzień zeszytu ćwiczeń i wyjaśniał, kiedy używać zależności sekwencyjnej.

### Zmieniono

- **Odświeżono przegląd kursu i wskazówki dotyczące nauki** w głównym pliku README i [Przewodniku do nauki](./STUDY_GUIDE.md), wyjaśniając ścieżki Foundry, bezpośredniego Azure OpenAI i dostawców lokalnych oraz dodając odnośniki do wymagań wstępnych lekcji.
- **Ujednolicono uwierzytelnianie w zeszytach ćwiczeń Python Agent Framework korzystających z Foundry** — teraz wykorzystują poświadczenia interfejsu wiersza polecenia Azure z opcjonalnym wyborem dzierżawy i przydatnymi kontrolami wstępnymi. Nie dołączono żadnych aktywnych ustawień ani poświadczeń Azure.
- **Zaktualizowano domyślne przypięte wersje zależności SDK** oraz osobno udokumentowano opcjonalny adapter A2A i SDK w `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Przeniesiono serwer MCP z lekcji 11 do SDK MCP 2.x `MCPServer` API**, odświeżono jego bezpośredniego klienta dla `streamable_http_client`, a zestaw zależności MCP 1.x demonstracji Chainlit odizolowano. Przykład protokołu demonstruje postęp i zbieranie dodatkowych informacji bez przestarzałego próbkowania inicjowanego przez serwer ani powiadomień o rejestrowaniu.
- **Poprawiono wskazówki dotyczące autoryzacji testów dymnych** tak, aby tożsamość obciążenia korzystała z roli Foundry Agent Consumer, a nie z roli dewelopera Foundry User.

### Weryfikacja i ograniczenia

- Bieżące zestawy zależności główne i odizolowany zestaw Chainlit rozwiązały się pomyślnie za pomocą `pip install --dry-run`; indeksy opublikowanych pakietów potwierdziły, że przypięte wersje Agent Framework, Azure i MCP są aktualne.
- Zaliczyło sześć testów magazynu zdarzeń MCP. Test integracyjny z pętlą zwrotną w MCP SDK 2.3.0 wyświetlił narzędzia, przyjął dodatkowe informacje, uruchomił wszystkie trzy narzędzia serwera i otrzymał wywołania zwrotne postępu; równoległy graf podróży również przeszedł testy w Agent Framework Core 1.26.0 z użyciem lokalnych agentów testowych.
- Wcześniejsza walidacja na żywo objęła dziesięć podstawowych zeszytów ćwiczeń Python Agent Framework oraz przykłady agenta promptów i harnessu z lekcji 02; zaliczyło ją także pięć ukierunkowanych testów uwierzytelniania. Walidację przeprowadzono przed aktualnym odświeżeniem zależności i nie potwierdza ona, że wszystkie zeszyty ćwiczeń działają z obecnie przypiętymi wersjami.
- Opcjonalna para pakietów A2A przeszła kontrole zależności i lokalne tworzenie klienta. Nie testowano współdziałania zdalnego A2A.
- Nie przeprowadzono testów na żywo logowania za pomocą konta osobistego, wykonywania agentów hostowanych w Foundry, uruchamiania zeszytów ćwiczeń z użyciem Azure, przepływu pracy połączenia Bing z lekcji 08 ani wdrażania agenta hostowanego; przepływ pracy z lekcji 08 sprawdzono z lokalnymi agentami testowymi.
- Nie dodano żadnych aktywnych ustawień projektu ani poświadczeń, a pliki tłumaczeń nie zostały zmienione.

## [Released] — 2026-12-02

### Dodano

- **Przegląd typów agentów Microsoft** w [lekcji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabele porównawcze deklaratywnych agentów Microsoft 365 Copilot/z niestandardowym silnikiem oraz agentów promptowych, głosowych i hostowanych Microsoft Foundry; harness Microsoft Copilot (w wersji zapoznawczej) wskazówki dotyczące środowiska uruchomieniowego; przewodnik wyboru i trzy pytania sprawdzające wiedzę.
- **Odsyłacze wzajemne** z [lekcji 01](./01-intro-to-ai-agents/README.md), [lekcji 14](./14-microsoft-agent-framework/README.md)oraz [lekcji 16](./16-deploying-scalable-agents/README.md), a także odnośniki do inżynierii kontekstu i pamięci w lekcjach 12 i 13.

### Zmieniono

- **Wskazówki dotyczące usług w lekcji 02** teraz odnoszą się do Microsoft Foundry Agent Service (wcześniej Azure AI Agent Service), usunięto ogólne stwierdzenie o publicznej wersji zapoznawczej, rozróżniono stos V2 kursu od przykładów SDK wątków/uruchomień starszej wersji oraz dodano odnośniki do aktualnej dokumentacji.
- **Wskazówki dotyczące hostingu w lekcji 16** teraz rozróżniają samodzielne zarządzanie orkiestracją w agencie hostowanym od orkiestracji zarządzanej przez Foundry w agencie promptowym. Nie zaleca się używania wersji zapoznawczej harnessu Microsoft Copilot w obciążeniach produkcyjnych.
- **Korekty na podstawie aktualnych źródeł** obejmują zalecenie używania Work IQ Dev Tools jako ścieżki pro-code w obsługiwanych scenariuszach deklaratywnych agentów Microsoft 365 oraz wskazanie, że Copilot Studio umożliwia utworzenie agenta opartego na harnessie ze standardowego agenta harnessu.

### Uwagi i znane ograniczenia

- Deklaratywne przepływy pracy Foundry (w wersji zapoznawczej) wycofano **1 grudnia 2026 r.**; w przeglądzie wskazano kodową orkiestrację Microsoft Agent Framework i wskazówki dotyczące migracji.
- Źródła sprawdzono **2 grudnia 2026 r.**. Przykłady kodu, zeszyty ćwiczeń, zależności i CI pozostały bez zmian. Tłumaczenia i przetłumaczone obrazy pozostawiono Co-op Translator po scaleniu.

## [Released] — 2026-07-14

W tym wydaniu kurs odchodzi od dwóch właśnie uznanych za przestarzałe modeli, przenosi pozostałe zeszyty ćwiczeń z lekcji do stabilnego API Microsoft Agent Framework oraz weryfikuje zeszyty Python względem aktywnego wdrożenia Microsoft Foundry.

### Zmieniono

- **Odejście od przestarzałych modeli (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Oba modele `gpt-4.1` i `gpt-4.1-mini` są teraz przestarzałe (opublikowana data wycofania **14 października 2026 r.**). Zastąpiono wszystkie odwołania w kursie (dokumentacji, `.env.example`zeszytach ćwiczeń i przykładach Python/i .NET) wersjami, które nie są przestarzałe `gpt-5-mini`. Przykład routingu modeli z lekcji 16 nadal zawiera niewielkie porównanie/małego i `gpt-5-nano` (małego) oraz `gpt-5-mini` (dużego). Pliki zewnętrzne innych firm ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historyczny tekst GitHub Models i `azure-openai-to-responses` notatki o możliwościach umiejętności celowo pozostawiono bez zmian.
- **Zeszyt przekazania sterowania z lekcji 14 przeniesiono do stabilnego API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) teraz korzysta z `agent_framework.orchestrations.HandoffBuilder` i `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`przesyłania strumieniowego opartego na, a także `FoundryChatClient` (zastępując usunięte symbole sprzed wersji 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symboli).
- **Zeszyt z udziałem człowieka w pętli z lekcji 14 przeniesiono do stabilnego API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) teraz wstrzymuje działanie za pomocą `ctx.request_info(...)` + `@response_handler` (zastępując usunięte `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), kompiluje się z `WorkflowBuilder(start_executor=..., output_executors=[...])`, obsługuje ustrukturyzowane dane wyjściowe za pomocą `default_options={"response_format": ...}`i używa skryptowanej odpowiedzi, dzięki czemu zeszyt ćwiczeń działa bez nadzoru (bez blokującego `input()`).
- **Konfiguracja środowiska** ([.env.example](../../.env.example)): zmieniono nazwy wdrożeń modeli na `gpt-5-mini`; dodano `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routing z lekcji 16) oraz wcześniej brakujące `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use z lekcji 15).
- **Zależności** ([requirements.txt](../../requirements.txt)): przypięto wersje `agent-framework`, `agent-framework-foundry`oraz `agent-framework-openai` do `~=1.10.0` aby uzyskać spójny i zweryfikowany zestaw (Wersja 1.11.0 wprowadza eksperymentalne, niezgodne wstecz zmiany w interfejsach używanych przez te lekcje).

### Uwagi i znane ograniczenia

- **Zweryfikowano z aktywnym Microsoft Foundry.** Zeszyty ćwiczeń Python uruchomiono bez interfejsu graficznego za pomocą `nbconvert` w projekcie Microsoft Foundry, używając `gpt-5-mini` (i `gpt-5-nano` do routingu z lekcji 16). Wdróż równoważne modele, które nie są przestarzałe, we własnym projekcie; zeszyty ćwiczeń odczytują nazwę wdrożenia z `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Niektóre lekcje nadal wymagają dodatkowych zasobów.** Lekcja 05 wymaga Azure AI Search; przepływ pracy uziemiania w Bing z lekcji 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) wymaga połączenia Bing i hostowanych narzędzi Microsoft Foundry Agent Service; lekcja 13 (Cognee) i lekcja 17 (Foundry Local) wymagają własnych środowisk uruchomieniowych.

## [Released] — 2026-07-13

To wydanie dodaje dwie nowe lekcje, które dopełniają ścieżkę wdrażania — skalowanie agentów do Microsoft Foundry i uruchamianie ich na pojedynczej stacji roboczej — a także potok testów dymnych, odświeżoną nawigację po kursie, nowe umiejętności dla uczących się i zaktualizowaną identyfikację wizualną.

### Dodano

- **Lekcja 16 — Wdrażanie skalowalnych agentów w Microsoft Foundry.** Nowa lekcja [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) oraz uruchamialny zeszyt ćwiczeń [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) pokazujący budowę produkcyjnego agenta obsługi klienta (z narzędziami, RAG, pamięcią, routingiem modeli, buforowaniem odpowiedzi, zatwierdzaniem przez człowieka, bramką ewaluacyjną i śledzeniem OpenTelemetry), z diagramami Mermaid środowiska programistycznego/wdrożenia/i środowiska uruchomieniowego, sprawdzianem wiedzy, zadaniem i wyzwaniem.
- **Lekcja 17 — Tworzenie lokalnych agentów AI za pomocą Foundry Local i Qwen.** Nowa lekcja [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) oraz zeszyt ćwiczeń [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) pokazujący budowę w pełni lokalnego asystenta inżynieryjnego (z wywoływaniem funkcji Qwen za pomocą Foundry Local, narzędziami plikowymi w piaskownicy, lokalnym RAG z Chroma i opcjonalnym lokalnym MCP), z diagramami wyłącznie lokalnego / lokalnego RAG / i wywoływania narzędzi, sprawdzianem wiedzy, zadaniem i wyzwaniem.
- **Potok testów dymnych.** Nowy [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) przepływ pracy [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) oraz katalogi dla poszczególnych lekcji w [tests/](./tests/README.md) dla agentów możliwych do wdrożenia z lekcji 01, 04, 05 i 16, wraz z plikiem README z indeksem mapującym każdy katalog na lekcję i nazwę hostowanego agenta. W lekcji 16 dodano sekcję „Weryfikowanie wdrożonego agenta za pomocą testów dymnych”; lekcje 01/04/i 05 zyskały opcjonalne odnośniki do testów dymnych.
- **Umiejętności dla uczących się.** Nowe umiejętności Agent Skills w `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (zawierające wytyczne z lekcji 16 i 17), a także [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (dotyczące weryfikowania przykładów z zeszytów ćwiczeń względem aktywnego Microsoft Foundry / i konfiguracji Azure OpenAI).
- **Program do weryfikacji zeszytów ćwiczeń.** Nowy [skrypt/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) uruchamiający bez interfejsu graficznego każdy zeszyt ćwiczeń Python za pomocą `nbconvert` i wyświetlający zestawienie PASS/lub FAIL (oraz `results.json`). Automatycznie wykrywa katalog główny repozytorium i interpreter Python, domyślnie pomija zeszyty ćwiczeń spoza kursu (`.venv`, `site-packages`, `translations`oraz zasoby szablonów umiejętności) i `.NET` zeszyty ćwiczeń; obsługuje też `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, a także `-Python`.
- **Nawigacja po kursie.** Dodano odnośniki do poprzedniej/i następnej lekcji w lekcjach 11–15 (których wcześniej brakowało) dzięki czemu cały kurs tworzy łańcuch od 00 do 18 w obu kierunkach.
- **Nowe miniatury.** Miniatury lekcji 16 i 17 oraz odświeżony obraz społecznościowy repozytorium [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (teraz promujący dwie nowe lekcje oraz `aka.ms/ai-agents-beginners` adres URL).
- **Zależności** ([requirements.txt](../../requirements.txt)): dodano `foundry-local-sdk` i `chromadb` na potrzeby lekcji 17.

### Zmieniono

- **Główny [README.md](./README.md)** tabela lekcji: lekcje 16 i 17 zawierają teraz odnośniki do swoich materiałów (wcześniej oznaczone jako „Wkrótce”); zaktualizowano obraz repozytorium do `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: dodano lekcje 16 i 17 do przewodnika omawiającego każdą lekcję oraz ścieżek nauki, a także sekcję „Weryfikowanie wdrożonych agentów za pomocą testów dymnych”.
- **[AGENTS.md](./AGENTS.md)**: zaktualizowano liczbę lekcji/i opis (00–18), dodano sekcję dotyczącą weryfikacji za pomocą testów dymnych oraz przykłady nazewnictwa próbek dla lekcji 16/i 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "odnośnik „Poprzednia lekcja” wskazuje teraz lekcję 17 (wcześniej wskazywał lekcję 15), zamykając łańcuch.
- **Ustandaryzowano odwołania do modeli, zastępując przestarzałe modele.** Zastąpiono wszystkie `gpt-4o` / `gpt-4o-mini` odwołania w całym kursie (dokumentacji, `.env.example`, notatnikach Python/i przykładach .NET) za pomocą `gpt-4.1-mini` — `gpt-4o` (wszystkie wersje) zostanie wycofany w 2026 r. Przykład routingu modeli z lekcji 16 zachowuje niewielki/duży kontrast, używając `gpt-4.1-mini` (small) i `gpt-4.1` (large). Notatniki Python wybierają teraz model na podstawie zmiennych środowiskowych (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) zamiast wpisywać nazwę modelu na stałe.

### Uwagi i znane ograniczenia

- **Test autoryzacji.** Skonfiguruj sekrety Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) i przypisz tożsamość obciążenia **Foundry Agent Consumer** do każdego docelowego agenta lub na poziomie projektu podczas testowania wielu agentów. Tożsamość przepływu pracy nie wymaga roli dewelopera **Foundry User** . Zobacz [README/testów](./tests/README.md).
- **Lekcja 17 działa wyłącznie lokalnie.** Nie ma punktu końcowego Foundry Responses, więc akcja testu autoryzacji nie ma zastosowania; sprawdź działanie, uruchamiając notatnik na swoim komputerze.

## [Released] — 2026-07-06

To wydanie przenosi kurs na **Azure OpenAI Responses API**, ujednolica nazewnictwo produktów, stosując nazwę **Microsoft Foundry** oraz **Microsoft Agent Framework (MAF)**, wycofuje GitHub Models, aktualizuje wersje SDK i dodaje nowe treści dotyczące modeli lokalnych oraz hostowania innych frameworków w Foundry.

### Dodano

- **Umiejętność migracji** — Zainstalowano [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (z repozytorium [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) w katalogu `.agents/skills/`, wraz z materiałami referencyjnymi i skryptem skanera.
- **Foundry Local (uruchamianie modeli na urządzeniu)** — Nowa sekcja „Alternatywny dostawca: Foundry Local” w pliku [00-course-setup/README.md](./00-course-setup/README.md) omawiająca instalację (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`oraz podłączenie `FoundryLocalManager` do Microsoft Agent Framework za pomocą `OpenAIChatClient`.
- **Hostowanie agentów LangChain / i LangGraph w Microsoft Foundry** — Nowa sekcja w pliku [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) oraz gotowy do uruchomienia przykład [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) korzystający z `langchain-azure-ai[hosting]` i `ResponsesHostServer` (protokołu `/responses` oraz), na podstawie [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nowa sekcja „Przykład z rzeczywistego świata: Microsoft Project Opal” w pliku [15-browser-use/README.md](./15-browser-use/README.md) przedstawiająca Opal jako korporacyjnego agenta do obsługi komputera i odnosząca go do zagadnień omawianych w kursie (człowiek w pętli, zaufanie/bezpieczeństwo, planowanie, umiejętności).
- **Drugi przykład w Pythonie do lekcji 02** — Dodano plik [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (zobacz sekcję „Zmieniono” — przeniesiono go z wcześniejszego notatnika Semantic Kernel) i dodano do README lekcji.
- **Modele i dostawcy** sekcję dodano do pliku [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Zmieniono

- **Chat Completions → Responses API (Python).** Przykłady bezpośrednio wywołujące model przeniesiono z Chat Completions do Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), używając klienta `OpenAI` z użyciem stabilnego punktu końcowego Azure OpenAI `/openai/v1/` punkt końcowy (nie `api_version`). Dotyczy to między innymi następujących przykładów:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — pełny opis wywoływania funkcji (schemat narzędzia uproszczono do formatu Responses, a wyniki narzędzi zwracane są jako `function_call_output`, `max_output_tokens`itd.).
- **GitHub Models → Azure OpenAI.** GitHub Models jest przestarzałe (zostanie wycofane **w lipcu 2026 r.**) i nie obsługuje Responses API. Wszystkie ścieżki kodu korzystające z GitHub Models przepisano na Azure OpenAI / i Microsoft Foundry w przykładach Python i .NET:
  - Python: notatniki przepływu pracy z lekcji 08 (`01`–`03`), lekcja 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` oraz towarzyszące im `.md` dokumentacja i notatniki przepływu pracy dotNET z lekcji 08/`.md` (`01`–`03`) korzystają teraz z `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` za pomocą `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Dotychczasowy `02-semantic-kernel.ipynb` przepisano tak, aby korzystał z Microsoft Agent Framework i Azure OpenAI (Responses API) oraz przemianowano na `02-python-agent-framework-azure-openai.ipynb`.
- **Ujednolicenie nazewnictwa `FoundryChatClient` + `as_agent`.** pliki README i kod notatników odwołujące się do `AzureAIProjectAgentProvider` ujednolicono, stosując kanoniczny wzorzec używany w lekcji 01 i własnych przykładach frameworka: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` z `provider.as_agent(...)`. Zaktualizowano w plikach README i notatnikach z lekcji 02–14 (np. pamięć z lekcji 13, wszystkie notatniki z lekcji 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nazewnictwo produktów.** Zmieniono w całej anglojęzycznej zawartości:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Bez zmian: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” oraz nazwy zmiennych środowiskowych.)
- **Zależności** ([requirements.txt](../../requirements.txt)):
  - Przypięto `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Przypięto `openai>=1.108.1` (do minimalnej wersji wymaganej przez Responses API).
  - Usunięto `azure-ai-inference` (był używany wyłącznie w przeniesionych przykładach GitHub Models).
- **Konfiguracja środowiska** ([.env.example](../../.env.example)): usunięto zmienne GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)dodano `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`oraz opcjonalne `AZURE_OPENAI_API_KEY`; zaktualizowano nazewnictwo, aby używało Microsoft Foundry.
- **Dokumentacja** — Zaktualizowano [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)oraz [STUDY_GUIDE.md](./STUDY_GUIDE.md) w związku z powyższymi zmianami (zmienne środowiskowe konfiguracji, fragment kodu weryfikujący, wskazówki dotyczące dostawców i nazewnictwo).

### Usunięto

- z dokumentacji konfiguracji instrukcje wdrażania GitHub Models i zmienne środowiskowe (zastąpione przez Azure OpenAI / i Microsoft Foundry).

### Bezpieczeństwo / Prywatność (usuwanie danych z udostępnionych materiałów)

- Usunięto z wyników wykonania notatników Jupyter ujawnione dane: prawdziwy **identyfikator subskrypcji Azure**, nazwy grup zasobów / nazwy zasobów i identyfikator połączenia Bing, a także **lokalne ścieżki plików i nazwy użytkowników deweloperów**, z plików:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Zweryfikowano, że w śledzonej anglojęzycznej zawartości nie pozostały klucze API, tokeny, identyfikatory subskrypcji ani prywatne ścieżki (pozostałe `GITHUB_TOKEN` odwołania dotyczą tokenu GitHub Actions w przepływach pracy i tokenu PAT serwera GitHub MCP w konfiguracji lekcji 11 — oba są prawidłowe i niezwiązane z GitHub Models).

### Uwagi i znane ograniczenia

- **Nie uruchamiano/ani nie kompilowano.** To przykłady edukacyjne zaktualizowane pod kątem poprawności nazw interfejsów API/; nie uruchomiono ich z użyciem aktywnych zasobów Azure, a przykładów .NET nie skompilowano w tym środowisku. Sprawdź je we własnym środowisku Microsoft Foundry / i wdrożeniu Azure OpenAI.
- **Wdrożony model musi obsługiwać Responses API.** Użyj wdrożenia, takiego jak `gpt-4.1-mini`, `gpt-4.1`lub `gpt-5.x` model. Starsze modele obsługują podstawowe funkcje Responses, ale nie wszystkie dostępne możliwości.
- **Wersja frameworka agentów.** Przykłady są zgodne z najnowszą wersją MAF (`>=1.10.0`). Kanoniczne wywołanie tworzące agenta to `client.as_agent(...)`; dostępność interfejsów API sprawdzono na podstawie opublikowanej dokumentacji frameworka i zainstalowanej kompilacji. Jeśli przypniesz inną wersję, sprawdź dostępność metod (`as_agent` w porównaniu z `create_agent`).
- **notatnik przepływu pracy 04 z lekcji 08** celowo zachowuje `AzureAIAgentClient` (z `agent-framework-azure-ai`) ponieważ korzysta z narzędzi hostowanych przez Microsoft Foundry Agent Service (groundingu Bing i interpretera kodu); już korzysta z Responses.
- **.Domyślne wdrożenie .NET.** Dwa przykłady przepływów pracy dotNET z lekcji 08 miały wcześniej na stałe wpisany konkretny model; teraz domyślnie używają `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jeśli przykład korzysta z multimodalnego/wejścia wizualnego, ustaw `AZURE_OPENAI_DEPLOYMENT` na odpowiedni model.
- **Foundry Local** udostępnia zgodny z OpenAI punkt końcowy **Chat Completions** i jest przeznaczone do lokalnego programowania; do pełnego zestawu funkcji Responses API użyj Azure OpenAI / lub Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->