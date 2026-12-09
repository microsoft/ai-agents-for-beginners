# Przykład serwera Github MCP

## Opis

To demo zostało stworzone na potrzeby hackathonu AI Agents organizowanego przez Microsoft Reactor.

Narzędzia służą do rekomendowania projektów hackathonowych na podstawie repozytoriów GitHub użytkownika.
Odbywa się to w następujący sposób:

1. **Agent GitHub** - Korzysta z serwera Github MCP, aby pobierać repozytoria i informacje na ich temat.
2. **Agent hackathonowy** - Pobiera dane od agenta GitHub i opracowuje kreatywne pomysły na projekty hackathonowe na podstawie projektów, języków używanych przez użytkownika i ścieżek tematycznych hackathonu AI Agents.
3. **Agent wydarzeń** - Na podstawie sugestii agenta hackathonowego agent wydarzeń poleca odpowiednie wydarzenia z serii AI Agent Hackathon.
## Uruchamianie kodu 

### Instalowanie zależności

Ten opcjonalny interfejs Chainlit UI korzysta z wbudowanej integracji MCP Chainlit. Chainlit
2.12.0 obecnie wymaga `mcp<2`, podczas gdy inne przykłady MCP z kursu korzystają z
MCP SDK 2.3.0. Uruchamiaj to demo we własnym środowisku wirtualnym:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Zmienne środowiskowe

To demo korzysta z Microsoft Agent Framework, Azure OpenAI Service, serwera Github MCP i Azure AI Search.

Upewnij się, że ustawiono odpowiednie zmienne środowiskowe, aby korzystać z tych narzędzi:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Uruchamianie serwera Chainlit

Aby połączyć się z serwerem MCP, to demo korzysta z Chainlit jako interfejsu czatu. 

Aby uruchomić serwer, użyj w terminalu następującego polecenia:

```bash
chainlit run app.py -w
```

Spowoduje to uruchomienie serwera Chainlit pod adresem `localhost:8000` oraz wypełnienie indeksu Azure AI Search zawartością `event-descriptions.md`. 

## Łączenie się z serwerem MCP

Aby połączyć się z serwerem Github MCP, kliknij ikonę „wtyczki” pod polem czatu „Wpisz tutaj wiadomość..”:

![Połączenie MCP](../../../../../translated_images/pl/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Następnie możesz kliknąć „Połącz z MCP”, aby dodać polecenie łączenia się z serwerem Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Zastąp „[YOUR PERSONAL ACCESS TOKEN]” swoim rzeczywistym tokenem dostępu osobistego. 

Po połączeniu obok ikony wtyczki powinna pojawić się liczba (1), potwierdzająca nawiązanie połączenia. Jeśli tak się nie stanie, spróbuj ponownie uruchomić serwer Chainlit za pomocą `chainlit run app.py -w`.

## Korzystanie z demo 

Aby rozpocząć przepływ pracy agentów polecających projekty hackathonowe, możesz wpisać wiadomość, taką jak: 

„Poleć projekty hackathonowe dla użytkownika GitHub koreyspace”

Agent routera przeanalizuje Twoje zapytanie i ustali, która kombinacja agentów (GitHub, hackathonowy i wydarzeń) najlepiej się nim zajmie. Agenci współpracują ze sobą, aby przedstawić kompleksowe rekomendacje oparte na analizie repozytoriów GitHub, tworzeniu pomysłów na projekty i odpowiednich wydarzeniach technologicznych.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->