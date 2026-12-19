# Przewodnik integracji serwera MCP

## Wymagania wstępne
- Zainstalowany Node.js (w wersji 14 lub nowszej)
- Menedżer pakietów npm
- Środowisko Python z wymaganymi zależnościami

## Etapy konfiguracji

1. **Zainstaluj pakiet serwera MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Uruchom serwer MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Serwer powinien się uruchomić i wyświetlić adres URL połączenia.

3. **Sprawdź połączenie**
   - Poszukaj ikony wtyczki (🔌) w interfejsie Chainlit
   - Liczba (1) powinna pojawić się obok ikony wtyczki, wskazując na pomyślne połączenie
   - W konsoli powinien pojawić się komunikat: „Konfiguracja wtyczki GitHub zakończona pomyślnie” (oraz dodatkowe wiersze ze stanem)

## Rozwiązywanie problemów

### Częste problemy

1. **Konflikt portów**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Rozwiązanie: zmień port za pomocą:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemy z uwierzytelnianiem**
   - Upewnij się, że dane uwierzytelniające GitHub są prawidłowo skonfigurowane
   - Sprawdź, czy plik .env zawiera wymagane tokeny
   - Zweryfikuj dostęp do interfejsu API GitHub

3. **Nie udało się nawiązać połączenia**
   - Upewnij się, że serwer działa na oczekiwanym porcie
   - Sprawdź ustawienia zapory sieciowej
   - Upewnij się, że środowisko Python zawiera wymagane pakiety

## Weryfikacja połączenia

Serwer MCP jest prawidłowo połączony, gdy:
1. W konsoli pojawia się komunikat „Konfiguracja wtyczki GitHub zakończona pomyślnie”
2. W logach połączenia pojawia się komunikat „✓ Stan połączenia MCP: Aktywne”
3. Polecenia GitHub działają w interfejsie czatu

## Zmienne środowiskowe

Wymagane w pliku .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testowanie połączenia

Wyślij tę wiadomość testową na czacie:
```
Show me the repositories for username: [GitHub Username]
```
Pomyślna odpowiedź zawiera informacje o repozytorium.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->