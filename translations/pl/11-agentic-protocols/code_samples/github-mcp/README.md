# Przykład serwera MCP Github

## Opis

To demo zostało stworzone na potrzeby hackathonu AI Agents organizowanego przez Microsoft Reactor.

To narzędzie służy do rekomendowania projektów hackathonowych na podstawie repozytoriów Github użytkownika.
Odbywa się to w następujący sposób:

1. **Agent Github** - Korzysta z serwera MCP Github, aby pobrać repozytoria i informacje na ich temat.
2. **Agent hackathonowy** - Pobiera dane od agenta Github i opracowuje kreatywne pomysły na projekty hackathonowe na podstawie projektów, używanych przez użytkownika języków oraz ścieżek tematycznych hackathonu AI Agents.
3. **Agent wydarzeń** - Na podstawie sugestii agenta hackathonowego agent wydarzeń rekomenduje odpowiednie wydarzenia z serii AI Agent Hackathon.
## Uruchamianie kodu 

### Instalowanie zależności

Ten opcjonalny interfejs Chainlit korzysta z wbudowanej integracji MCP Chainlit. Chainlit
w wersji 2.12.0 wymaga obecnie `mcp<2`, podczas gdy pozostałe przykłady MCP w kursie korzystają z
MCP SDK 2.3.0. Uruchamiaj to demo we własnym środowisku wirtualnym:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Zmienne środowiskowe

To demo korzysta z Microsoft Agent Framework, Azure OpenAI Service, serwera MCP Github i Azure AI Search.

Upewnij się, że ustawiono odpowiednie zmienne środowiskowe, aby korzystać z tych narzędzi:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Uruchamianie serwera Chainlit

Aby połączyć się z serwerem MCP, to demo używa Chainlit jako interfejsu czatu. 

Aby uruchomić serwer, użyj w terminalu następującego polecenia:

```bash
chainlit run app.py -w
```

Spowoduje to uruchomienie serwera Chainlit pod adresem `localhost:8000` oraz wypełnienie indeksu Azure AI Search `event-descriptions.md` treścią. 

## Łączenie z serwerem MCP

Aby połączyć się z serwerem MCP Github, wybierz ikonę „wtyczki” pod polem czatu „Wpisz tutaj wiadomość..”:

![Połącz z MCP](../../../../../translated_images/pl/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Następnie możesz kliknąć „Połącz z MCP”, aby dodać polecenie łączenia z serwerem MCP Github:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Zastąp „[YOUR PERSONAL ACCESS TOKEN]” własnym tokenem dostępu osobistego. 

Po nawiązaniu połączenia obok ikony wtyczki powinien pojawić się znak (1) potwierdzający połączenie. Jeśli go nie ma, spróbuj ponownie uruchomić serwer chainlit za pomocą `chainlit run app.py -w`.

## Korzystanie z demo 

Aby rozpocząć przepływ pracy agentów rekomendujących projekty hackathonowe, możesz wpisać wiadomość taką jak: 

„Poleć projekty hackathonowe dla użytkownika Github koreyspace”

Agent Router przeanalizuje Twoje zapytanie i określi, która kombinacja agentów (GitHub, hackathon i wydarzenia) najlepiej nadaje się do obsługi Twojego zapytania. Agenci współpracują, aby przedstawić kompleksowe rekomendacje na podstawie analizy repozytoriów GitHub, pomysłów na projekty i odpowiednich wydarzeń technologicznych.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->