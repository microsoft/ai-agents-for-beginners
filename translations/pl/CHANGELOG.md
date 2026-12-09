# Dziennik zmian

Wszystkie istotne zmiany w **AI Agents for Beginners** kursie są udokumentowane w tym pliku.

## [Released] — 2026-12-07

### Dodano

- **Wskazówki dotyczące logowania do platformy Azure za pomocą konta osobistego** w [Konfiguracji kursu](./00-course-setup/README.md), w tym wybór dzierżawy, opcjonalne przypinanie dzierżawy, dostęp do projektu Foundry, weryfikację konfiguracji i rozwiązywanie problemów z uwierzytelnianiem.
- **Uruchamialne przykłady agenta promptowego Foundry i harnessu Copilot** w Lekcji 02, wraz ze wskazówkami porównującymi agentów promptowych, hostowanych i inne typy agentów Microsoft.
- **Opcjonalne zależności zdalnego A2A** w [Lekcji 11](./11-agentic-protocols/README.md), oddzielone od domyślnej instalacji kursu, ponieważ zawarty w tym przepływie pracy notatnik demonstruje współpracę w jednym procesie.
- **Poprawiono przykład równoległego planowania podróży w Lekcji 08** tak, aby planer działał niezależnie, każda przesyłana strumieniowo odpowiedź była oznaczona identyfikatorem wykonawcy, a przewodnik odpowiadał grafowi fan-out z notatnika i wyjaśniał, kiedy należy użyć zależności sekwencyjnej.

### Zmieniono

- **Odświeżono przegląd kursu i wskazówki dotyczące nauki** w głównym pliku README i [Przewodniku do nauki](./STUDY_GUIDE.md), wyjaśniając ścieżki Foundry, bezpośredniej usługi Azure OpenAI i lokalnego dostawcy oraz dodając odnośniki do wymagań wstępnych lekcji.
- **Ujednolicono uwierzytelnianie w notatnikach Python Agent Framework korzystających z Foundry** oparte na poświadczeniach interfejsu wiersza poleceń platformy Azure z opcjonalnym wyborem dzierżawy i praktycznymi kontrolami wstępnymi. Nie uwzględniono żadnych aktywnych ustawień ani poświadczeń platformy Azure.
- **Zaktualizowano domyślne przypięte wersje zależności SDK** i osobno udokumentowano opcjonalne adapter A2A i SDK w `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Przeniesiono serwer MCP z Lekcji 11 na SDK MCP 2.x `MCPServer` API**, odświeżono jego bezpośredniego klienta dla `streamable_http_client`, a zestaw zależności MCP 1.x demonstracji Chainlit odizolowano. Przykład protokołu demonstruje raportowanie postępu i uzyskiwanie informacji bez przestarzałego pobierania próbek inicjowanego przez serwer ani powiadomień o rejestrowaniu.
- **Poprawiono wskazówki dotyczące autoryzacji testów dymnych** tak, aby tożsamość obciążenia korzystała z roli Foundry Agent Consumer, a nie z roli Foundry User dewelopera.

### Weryfikacja i ograniczenia

- Aktualne zestawy zależności główne i odizolowane dla Chainlit zostały pomyślnie rozwiązane z użyciem `pip install --dry-run`; indeksy opublikowanych pakietów potwierdziły aktualność przypiętych wersji Agent Framework, Azure i MCP.
- Zaliczono sześć testów magazynu zdarzeń MCP. Test integracyjny z lokalnym połączeniem zwrotnym w MCP SDK 2.3.0 wyświetlił listę narzędzi, przyjął żądanie informacji, uruchomił wszystkie trzy narzędzia serwera i otrzymał wywołania zwrotne postępu; równoległy graf planowania podróży również przeszedł testy w Agent Framework Core 1.26.0 z użyciem lokalnych agentów testowych.
- Wcześniejsza weryfikacja na żywo objęła dziesięć podstawowych notatników Python Agent Framework oraz przykłady agenta promptowego i harnessu z Lekcji 02; zaliczono też pięć ukierunkowanych testów uwierzytelniania. Weryfikacja ta poprzedza obecną aktualizację zależności i nie potwierdza, że wszystkie notatniki działają z obecnie przypiętymi wersjami.
- Opcjonalna para pakietów A2A przeszła kontrole zależności i lokalne konstruowanie klienta. Nie testowano interoperacyjności zdalnego A2A.
- Nie przeprowadzono testów na żywo logowania za pomocą konta osobistego, wykonywania zadań w hostowanym Foundry, uruchamiania notatników korzystających z platformy Azure, przepływu pracy połączenia Bing z Lekcji 08 ani wdrażania hostowanego agenta; przepływ pracy z Lekcji 08 przetestowano z lokalnymi agentami testowymi.
- Nie dodano żadnych aktywnych ustawień projektu ani poświadczeń, a pliki tłumaczeń pozostały niezmienione.

## [Released] — 2026-12-02

### Dodano

- **Przegląd typów agentów Microsoft** w [Lekcji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabele porównawcze agentów deklaratywnych Microsoft 365 Copilot/z niestandardowym silnikiem oraz agentów promptowych, głosowych promptowych i hostowanych Microsoft Foundry; harness Copilot firmy Microsoft (w wersji zapoznawczej) wskazówki dotyczące środowiska uruchomieniowego; przewodnik wyboru i trzy pytania sprawdzające wiedzę.
- **Odnośniki między lekcjami** z [Lekcji 01](./01-intro-to-ai-agents/README.md), [Lekcji 14](./14-microsoft-agent-framework/README.md)oraz [Lekcji 16](./16-deploying-scalable-agents/README.md), a także odnośniki do inżynierii kontekstu i pamięci w Lekcjach 12 i 13.

### Zmieniono

- **Wskazówki dotyczące usług w Lekcji 02** teraz odwołują się do Microsoft Foundry Agent Service (dawniej Azure AI Agent Service), usuwają ogólne stwierdzenie o publicznej wersji zapoznawczej, rozróżniają stos V2 używany w kursie od starszych przykładów SDK wątków/i uruchomień oraz zawierają odnośniki do aktualnej dokumentacji.
- **Wskazówki dotyczące hostowania w Lekcji 16** rozróżniają teraz zarządzanie orkiestracją przez hostowanego agenta od orkiestracji zarządzanej przez Foundry w agencie promptowym. Wersja zapoznawcza harnessu Microsoft Copilot nie jest zalecana w obciążeniach produkcyjnych.
- **Korekty oparte na aktualnych źródłach** obejmują wskazanie Work IQ Dev Tools jako zalecanej ścieżki pro-code dla obsługiwanych scenariuszy agentów deklaratywnych Microsoft 365 oraz opcji Copilot Studio pozwalającej utworzyć agenta z obsługą harnessu na podstawie agenta ze standardowym harnesssem.

### Uwagi i znane ograniczenia

- Deklaratywne przepływy pracy Foundry w wersji (zapoznawczej) wycofano **1 grudnia 2026 r.**; ; przegląd odsyła do orkiestracji opartej na kodzie w Microsoft Agent Framework i wskazówek dotyczących migracji.
- Źródła sprawdzono **2 grudnia 2026 r.**. Przykłady kodu, notatniki, zależności i CI pozostały bez zmian. Tłumaczenia i przetłumaczone obrazy zostawiono dla Co-op Translator po scaleniu zmian.

## [Released] — 2026-07-14

W tym wydaniu kurs przestaje korzystać z dwóch modeli, które niedawno uznano za przestarzałe, przenosi pozostałe notatniki z lekcji na stabilne API Microsoft Agent Framework i weryfikuje notatniki Python w działającym wdrożeniu Microsoft Foundry.

### Zmieniono

- **Zrezygnowano z przestarzałych modeli (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Oba `gpt-4.1` i `gpt-4.1-mini` są już przestarzałe (data opublikowanego wycofania **14 października 2026 r.**). Zastąpiono wszystkie odwołania w kursie (dokumentacji, `.env.example`notatnikach Pythona/notatnikach i przykładach .NET) nieprzestarzałym `gpt-5-mini`niewielki/kontrast, wykorzystując `gpt-5-nano` (mały) i `gpt-5-mini` (duży). Pliki dostawców zewnętrznych ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historyczny tekst GitHub Models i `azure-openai-to-responses` uwagi o możliwościach umiejętności pozostawiono celowo bez zmian.
- **Notatnik przekazania sterowania z Lekcji 14 przeniesiono na stabilne API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) teraz korzysta z `agent_framework.orchestrations.HandoffBuilder` z `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`strumieniowaniem opartym na `FoundryChatClient` (zastępując usunięte `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbole).
- **Notatnik z udziałem człowieka w pętli z Lekcji 14 przeniesiono na stabilne API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) teraz wstrzymuje działanie za pomocą `ctx.request_info(...)` + `@response_handler` (zastępując usunięte `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), kompiluje się z użyciem `WorkflowBuilder(start_executor=..., output_executors=[...])`, obsługuje ustrukturyzowane dane wyjściowe za pomocą `default_options={"response_format": ...}`i wykorzystuje zaprogramowaną odpowiedź, dzięki czemu notatnik działa bez nadzoru (bez blokowania `input()`).
- **Konfiguracja środowiska** ([.env.example](../../.env.example)): zmieniono nazwy wdrożeń modeli na `gpt-5-mini`; dodano `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routing w Lekcji 16) i wcześniej pominięty `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use z Lekcji 15).
- **Zależności** ([requirements.txt](../../requirements.txt)): przypięto wersje `agent-framework`, `agent-framework-foundry`i `agent-framework-openai` do `~=1.10.0` aby uzyskać spójny, zweryfikowany zestaw (1.11.0 wprowadza eksperymentalne zmiany niezgodne wstecznie w używanych przez te lekcje interfejsach).

### Uwagi i znane ograniczenia

- **Zweryfikowano w działającym Microsoft Foundry.** Notatniki Python uruchomiono bez interfejsu graficznego z użyciem `nbconvert` w projekcie Microsoft Foundry, wykorzystując `gpt-5-mini` (i `gpt-5-nano` do routingu w Lekcji 16). Wdróż równoważne, nieprzestarzałe modele we własnym projekcie; notatniki pobierają nazwę wdrożenia z `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Niektóre lekcje nadal wymagają dodatkowych zasobów.** Lekcja 05 wymaga Azure AI Search; przepływ pracy z ugruntowaniem w Bing w Lekcji 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) wymaga połączenia Bing i hostowanych narzędzi Microsoft Foundry Agent Service; Lekcja 13 (Cognee) i Lekcja 17 (Foundry Local) wymagają własnych środowisk uruchomieniowych.

## [Released] — 2026-07-13

To wydanie dodaje dwie nowe lekcje, które uzupełniają ścieżkę wdrażania — od skalowania agentów za pomocą Microsoft Foundry po uruchamianie ich na pojedynczej stacji roboczej — a także potok testów dymnych, odświeżoną nawigację kursu, nowe umiejętności dla osób uczących się i zaktualizowaną identyfikację wizualną.

### Dodano

- **Lekcja 16 — Wdrażanie skalowalnych agentów za pomocą Microsoft Foundry.** Nowa lekcja [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) i uruchamialny notatnik [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) tworzący produkcyjnego agenta obsługi klienta (narzędzia, RAG, pamięć, routing modeli, buforowanie odpowiedzi, zatwierdzanie przez człowieka, bramkę ewaluacyjną i śledzenie OpenTelemetry), z diagramami Mermaid przedstawiającymi środowiska/wdrożeniowe/i uruchomieniowe, sprawdzianem wiedzy, zadaniem i wyzwaniem.
- **Lekcja 17 — Tworzenie lokalnych agentów AI za pomocą Foundry Local i Qwen.** Nowa lekcja [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) i notatnik [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) tworzący w pełni lokalnego asystenta inżynierskiego (wywoływanie funkcji Qwen przez Foundry Local, narzędzia plikowe w piaskownicy, lokalne RAG z Chroma, opcjonalny lokalny MCP), z diagramami dostępnymi wyłącznie lokalnie / lokalnego RAG / i wywoływania narzędzi, sprawdzianem wiedzy, zadaniem i wyzwaniem.
- **Potok testów dymnych.** Nowy przepływ pracy [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) przepływ pracy [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) oraz katalogi dla poszczególnych lekcji w [tests/](./tests/README.md) dla agentów możliwych do wdrożenia z Lekcji 01, 04, 05 i 16, wraz z plikiem README zawierającym indeks, który przypisuje każdy katalog do odpowiedniej lekcji i nazwy hostowanego agenta. W Lekcji 16 dodano sekcję „Weryfikowanie wdrożonego agenta za pomocą testów dymnych”; lekcje 01/04/i 05 zyskały opcjonalne odwołanie do testów dymnych.
- **Umiejętności dla osób uczących się.** Nowe umiejętności agentów w `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (ujmujące wskazówki z Lekcji 16 i 17 w formie pakietu)oraz [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (opisującą weryfikację przykładów z notatników w działającym Microsoft Foundry / konfiguracji Azure OpenAI).
- **Narzędzie do weryfikacji notatników.** Nowy skrypt [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) który uruchamia każdy notatnik Python bez interfejsu graficznego z użyciem `nbconvert` i wyświetla macierz wyników PASS/FAIL (oraz `results.json`)automatycznie wykrywa katalog główny repozytorium i Pythona, wyklucza notatniki niezwiązane z kursem (`.venv`, `site-packages`, `translations`, zasoby szablonów umiejętności) i `.NET` domyślnie, a także obsługuje `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`oraz `-Python`.
- **Nawigacja kursu.** Dodano odnośniki do poprzedniej/i następnej lekcji dla Lekcji 11–15 (których wcześniej brakowało) dzięki czemu cały kurs tworzy ciąg od 00 do 18 w obu kierunkach.
- **Nowe miniatury.** Miniatury Lekcji 16 i 17 oraz odświeżony obraz repozytorium używany w mediach społecznościowych [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (teraz promujący dwie nowe lekcje i `aka.ms/ai-agents-beginners` adres URL).
- **Zależności** ([requirements.txt](../../requirements.txt)): dodano `foundry-local-sdk` i `chromadb` na potrzeby Lekcji 17.

### Zmieniono

- **Główny [README.md](./README.md)** tabela lekcji: Lekcje 16 i 17 zawierają teraz odnośniki do swoich materiałów (wcześniej oznaczonych jako „Wkrótce”); zaktualizowano obraz repozytorium do wersji `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: dodano Lekcje 16 i 17 do przewodnika po poszczególnych lekcjach i ścieżkach nauki oraz sekcję „Weryfikowanie wdrożonych agentów za pomocą testów dymnych”.
- **[AGENTS.md](./AGENTS.md)**: zaktualizowano liczbę lekcji/opis (00–18), dodano sekcję o weryfikacji za pomocą testów dymnych oraz przykłady nazewnictwa dla próbek z Lekcji 16/i 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Poprzednia lekcja” wskazuje teraz na Lekcję 17 (wcześniej była to Lekcja 15), zamykając cały ciąg.
- **Ustandaryzowano odwołania do modeli, zastępując modele wycofywane z użycia.** Zastąpiono wszystkie `gpt-4o` / `gpt-4o-mini` odwołania w całym kursie (dokumentacji, `.env.example`, notatnikach Python/i .NET oraz przykładach) wersjami `gpt-4.1-mini` — `gpt-4o` (wszystkie wersje) zostaną wycofane w 2026 r. Przykład routingu modeli z lekcji 16 zachowuje niewielki/kontrast z dużym modelem, wykorzystując `gpt-4.1-mini` (mały) i `gpt-4.1` (duży). Notatniki Python wybierają teraz model na podstawie zmiennych środowiskowych (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) zamiast wpisywać nazwę modelu na stałe.

### Uwagi i znane ograniczenia

- **Testy poprawności autoryzacji.** Skonfiguruj sekrety Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) i przypisz tożsamość obciążenia roboczego z rolą **Foundry Agent Consumer** dla każdego docelowego agenta albo na poziomie projektu podczas testowania wielu agentów. Tożsamość przepływu pracy nie potrzebuje roli **Foundry User** . Zobacz [README z testami/README.md](./tests/README.md).
- **Lekcja 17 działa tylko lokalnie.** Nie ma punktu końcowego Foundry Responses, więc akcja testu poprawności nie ma zastosowania; sprawdź działanie, uruchamiając notatnik na swoim komputerze.

## [Released] — 2026-07-06

To wydanie przenosi kurs na **Azure OpenAI Responses API**, ujednolica nazewnictwo produktów, stosując nazwę **Microsoft Foundry** oraz **Microsoft Agent Framework (MAF)**, wycofuje GitHub Models, aktualizuje wersje SDK i dodaje nowe treści dotyczące modeli lokalnych oraz hostowania innych platform w Foundry.

### Dodano

- **Umiejętność migracji** — Zainstalowano [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (z repozytorium [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) w katalogu `.agents/skills/`, wraz z materiałami referencyjnymi i skryptem skanującym.
- **Foundry Local (uruchamianie modeli na urządzeniu)** — Nowa sekcja „Alternatywny dostawca: Foundry Local” w pliku [00-course-setup/README.md](./00-course-setup/README.md) obejmująca instalację (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`oraz konfigurację połączenia `FoundryLocalManager` z Microsoft Agent Framework za pośrednictwem `OpenAIChatClient`.
- **Hostowanie agentów LangChain / i LangGraph w Microsoft Foundry** — Nowa sekcja w pliku [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) oraz gotowy do uruchomienia przykład [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) wykorzystujący `langchain-azure-ai[hosting]` oraz `ResponsesHostServer` (protokół `/responses` protokół), oparty na [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nowa sekcja „Przykład z życia: Microsoft Project Opal” w pliku [15-browser-use/README.md](./15-browser-use/README.md) przedstawiająca Opal jako korporacyjnego agenta do obsługi komputera i łącząca go z pojęciami omawianymi w kursie (człowiek w pętli, zaufanie/bezpieczeństwo, planowanie, umiejętności).
- **Drugi przykład w Pythonie do lekcji 02** — Dodano [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (zobacz sekcję „Zmieniono” — przeniesiono go ze starego notatnika Semantic Kernel) i dodano do niego odnośnik w pliku README lekcji.
- **sekcję Modele i dostawcy** dodano do pliku [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Zmieniono

- **Chat Completions → Responses API (w Pythonie).** Przykłady wywołujące model bezpośrednio przeniesiono z Chat Completions do Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), używając klienta `OpenAI` dla stabilnego punktu końcowego Azure OpenAI `/openai/v1/` punktu końcowego (bez `api_version`). Dotyczy to między innymi przykładów:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — pełny przewodnik po wywoływaniu funkcji (schemat narzędzia przekształcono do formatu Responses, a wyniki narzędzi są zwracane jako `function_call_output`, `max_output_tokens`, itp.).
- **GitHub Models → Azure OpenAI.** GitHub Models jest wycofywane (i zostanie wyłączone w **lipcu 2026 r.**) i nie obsługuje Responses API. Wszystkie ścieżki kodu korzystające z GitHub Models przeniesiono do Azure OpenAI / i Microsoft Foundry we wszystkich przykładach w Pythonie i .NET:
  - Python: notatniki przepływów pracy z lekcji 08 (`01`–`03`), lekcja 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` oraz towarzyszące `.md` dokumenty i notatniki przepływów pracy dotNET z lekcji 08/`.md` (`01`–`03`) korzystają teraz z `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` z `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Poprzedni przykład `02-semantic-kernel.ipynb` przepisano, aby korzystał z Microsoft Agent Framework i Azure OpenAI (Responses API) oraz zmieniono jego nazwę na `02-python-agent-framework-azure-openai.ipynb`.
- **Ujednolicenie nazewnictwa `FoundryChatClient` + `as_agent`.** W plikach README i kodzie notatników odwołania do `AzureAIProjectAgentProvider` zastąpiono kanonicznym wzorcem używanym w lekcji 01 i własnych przykładach platformy: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` za pomocą `provider.as_agent(...)`. Zaktualizowano w plikach README i notatnikach z lekcji 02–14 (np. pamięć z lekcji 13 oraz wszystkie notatniki z lekcji 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nazewnictwo produktów.** Zmieniono w całej angielskiej treści:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Bez zmian: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” oraz nazwy zmiennych środowiskowych.)
- **Zależności** ([requirements.txt](../../requirements.txt)):
  - Przypięto wersję `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Przypięto wersję `openai>=1.108.1` (minimalną wymaganą przez Responses API).
  - Usunięto `azure-ai-inference` (był używany wyłącznie przez zmigrowane przykłady GitHub Models).
- **Konfiguracja środowiska** ([.env.example](../../.env.example)): usunięto zmienne GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); dodano `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`oraz opcjonalne `AZURE_OPENAI_API_KEY`; zaktualizowano nazewnictwo na Microsoft Foundry.
- **Dokumentacja** — Zaktualizowano [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)oraz [STUDY_GUIDE.md](./STUDY_GUIDE.md) pod kątem powyższych zmian (zmiennych środowiskowych konfiguracji, fragmentu weryfikacyjnego, wskazówek dotyczących dostawców i nazewnictwa).

### Usunięto

- kroki konfiguracji GitHub Models i zmienne środowiskowe z dokumentacji konfiguracji (zastąpione przez Azure OpenAI / i Microsoft Foundry).

### Bezpieczeństwo / Prywatność (porządki związane z udostępnianiem publicznym)

- Usunięto z wyników wykonania notatników Jupyter dane ujawniające rzeczywisty **identyfikator subskrypcji Azure**, nazwy grup zasobów / nazwy zasobów i identyfikator połączenia Bing, a także lokalne ścieżki plików programistów **i nazwy użytkowników**, z:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Potwierdzono, że w śledzonej angielskiej treści nie pozostały klucze API, tokeny, identyfikatory subskrypcji ani prywatne ścieżki (jedynymi `GITHUB_TOKEN` pozostałymi odwołaniami są token GitHub Actions w przepływach pracy i PAT serwera GitHub MCP w konfiguracji lekcji 11 — oba są uzasadnione i niezwiązane z GitHub Models).

### Uwagi i znane ograniczenia

- **Nie uruchomiono/ani nie skompilowano.** To przykłady edukacyjne zaktualizowane pod kątem poprawności API/i nazewnictwa; nie uruchomiono ich w połączeniu z aktywnymi zasobami Azure, a przykładów .NET nie skompilowano w tym środowisku. Zweryfikuj je we własnym środowisku Microsoft Foundry / lub w ramach wdrożenia Azure OpenAI.
- **Wdrożony model musi obsługiwać Responses API.** Użyj wdrożenia opartego na modelu takim jak `gpt-4.1-mini`, `gpt-4.1`, albo `gpt-5.x` modelu. Starsze modele obsługują podstawowe funkcje Responses, ale nie wszystkie możliwości.
- **Wersja platformy agentów.** Przykłady są przeznaczone dla najnowszej wersji MAF (`>=1.10.0`). Kanoniczne wywołanie tworzące agenta to `client.as_agent(...)`; dostępność API zweryfikowano na podstawie opublikowanej dokumentacji platformy i zainstalowanej kompilacji. Jeśli przypniesz inną wersję, sprawdź dostępność metod (`as_agent` w porównaniu z `create_agent`).
- **notatnikiem 04 dotyczącym przepływu pracy z lekcji 08** celowo zachowuje `AzureAIAgentClient` (z `agent-framework-azure-ai`) ponieważ korzysta z narzędzi hostowanych przez Microsoft Foundry Agent Service (groundingu Bing i interpretera kodu); już korzysta z Responses API.
- **.Domyślne wdrożenie .NET.** Dwa przykłady przepływów pracy dotNET z lekcji 08 miały wcześniej na stałe wpisany konkretny model; teraz domyślnie używają `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jeśli przykład korzysta z wielomodalnego/obrazu, ustaw `AZURE_OPENAI_DEPLOYMENT` na odpowiedni model.
- **Foundry Local** udostępnia zgodny z OpenAI punkt końcowy **Chat Completions** i jest przeznaczony do programowania lokalnego; użyj Azure OpenAI / lub Microsoft Foundry, aby uzyskać pełny zestaw funkcji Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->