[Obejrzyj nagranie lekcji: Zabezpieczanie agentów AI za pomocą podpisów kryptograficznych](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Nagranie lekcji i miniaturę doda zespół ds. treści Microsoft po scaleniu, zgodnie z lekcją 14 / 15.)_

# Zabezpieczanie agentów AI za pomocą podpisów kryptograficznych

## Wprowadzenie

W tej lekcji omówimy:

- Dlaczego ścieżki audytu agentów AI mają znaczenie dla zgodności, debugowania i zaufania.
- Czym jest podpisane kryptograficznie potwierdzenie i czym różni się od niepodpisanego wpisu w dzienniku.
- Jak utworzyć podpisane potwierdzenie wywołania narzędzia przez agenta w czystym Pythonie.
- Jak zweryfikować potwierdzenie offline i wykryć manipulacje.
- Jak łączyć potwierdzenia w łańcuch, tak aby usunięcie lub zmiana kolejności jednego z nich przerwała łańcuch.
- Co potwierdzenia dowodzą, a czego wyraźnie nie dowodzą.

## Cele nauczania

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Rozpoznawać tryby awarii, które uzasadniają kryptograficzne pochodzenie działań agenta.
- Tworzyć podpisane kluczem Ed25519 potwierdzenie dla kanonicznego ładunku JSON.
- Niezależnie weryfikować potwierdzenie, używając wyłącznie klucza publicznego podpisującego.
- Wykrywać manipulacje przez ponowne uruchomienie weryfikacji zmodyfikowanego potwierdzenia.
- Tworzyć sekwencję potwierdzeń połączonych skrótami i wyjaśniać, dlaczego ten łańcuch ma znaczenie.
- Rozpoznawać granicę między tym, co potwierdzenia dowodzą (przypisania, integralności, kolejności) a tym, czego nie dowodzą (poprawności działania, zasadności polityki).

## Problem: ścieżka audytu agenta

Wyobraź sobie, że wdrożono agenta AI dla Contoso Travel. Agent odczytuje prośby klientów, wywołuje API lotów, aby wyszukać dostępne połączenia, i rezerwuje miejsca w imieniu klientów. W ubiegłym kwartale agent obsłużył 50 000 rezerwacji.

Dziś przychodzi audytor. Zadaje proste pytanie: „Pokażcie mi, co zrobił wasz agent”.

Przekazujesz mu pliki dzienników. Audytor patrzy na nie i zadaje trudniejsze pytanie: „Skąd mam wiedzieć, że tych dzienników nie edytowano?”.

To problem ścieżki audytu. Większość wdrożeń agentów opiera się dziś na:

- **Dziennikach aplikacji**: zapisywanych przez samego agenta, które może edytować każdy mający dostęp do systemu plików.
- **Usługach rejestrowania w chmurze**: zabezpieczających przed manipulacją na poziomie platformy, ale tylko wtedy, gdy audytor ufa operatorowi platformy.
- **Dziennikach transakcji bazy danych**: dobrze nadających się do zmian w bazie danych, ale nie do dowolnych wywołań narzędzi.

Żadne z tych rozwiązań nie odpowiada na pytanie audytora bez konieczności zaufania komuś (tobie, dostawcy chmury, dostawcy bazy danych). Do użytku wewnętrznego takie zaufanie jest często akceptowalne. W przypadku regulowanych obciążeń (finansów, opieki zdrowotnej i wszystkiego, co podlega unijnemu aktowi w sprawie AI)— już nie.

Potwierdzenia kryptograficzne ograniczają ten problem, umożliwiając niezależną
weryfikację podpisanej deklaracji. Audytor nadal potrzebuje niezależnego od kanału
powodu, by ufać kluczowi podpisującemu i komponentowi, który utworzył deklarację. Wbudowany klucz dowodzi wewnętrznej spójności,
a nie tożsamości wystawcy ani miejsca egzekwowania zasad.

## Czym jest potwierdzenie kryptograficzne?

Potwierdzenie to obiekt JSON, który zapisuje, co zrobił agent, i jest podpisany podpisem cyfrowym.

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

Minimalne potwierdzenie wygląda tak:

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

Kluczowe są trzy właściwości:

1. **Podpis**. Potwierdzenie jest podpisywane przez bramę agenta przy użyciu klucza prywatnego Ed25519. Każdy, kto ma odpowiadający mu klucz publiczny, może zweryfikować podpis offline. Strona weryfikująca musi przypiąć ten klucz lub pobrać go z zaufanego rejestru poza potwierdzeniem. Manipulacja dowolnym podpisanym polem unieważnia podpis.

2. **Kodowanie kanoniczne**. Przed podpisaniem potwierdzenie jest serializowane zgodnie ze schematem kanonikalizacji JSON (JCS, RFC 8785). Dzięki temu dwie implementacje tworzące to samo logiczne potwierdzenie generują identyczne bajty. Bez kanonikalizacji różne serializatory JSON tworzyłyby różne podpisy dla tej samej treści.

3. **Łańcuchowanie skrótów**. Pole `previous_receipt_hash` łączy każde potwierdzenie z poprzednim. Usunięcie lub zmiana kolejności potwierdzenia przerywa przedstawioną sekwencję. Wykrycie obcięcia sekwencji lub zmiany dokonanej przez podpisującego wymaga również przypiętego bieżącego nagłówka łańcucha, niezależnie poświadczonego punktu kontrolnego albo uwierzytelnionego zobowiązania obejmującego zamknięty zbiór.

Łącznie te właściwości zapewniają trzy gwarancje:

- **Przypisanie do klucza**: ten klucz podpisał tę treść. Ustalenie tożsamości organizacyjnej lub ludzkiej wymaga zaufanego powiązania z kluczem.
- **Integralność**: treść nie zmieniła się od chwili podpisania.
- **Kolejność w zweryfikowanej sekwencji**: to potwierdzenie wskazuje poprzednie.

## Tworzenie potwierdzenia w Pythonie

Do utworzenia potwierdzenia nie potrzebujesz specjalnej biblioteki. Prymitywy kryptograficzne są powszechnie dostępne, a logika zajmuje zaledwie kilkadziesiąt wierszy Pythona.

Praktyczne ćwiczenia w `code_samples/18-signed-receipts.ipynb` pokazują cały proces. Kontrolowany w systemie kontroli wersji `code_samples/18-signed-receipts.execution-receipt.json` zapisuje dokładny skrót notatnika, środowisko Pythona, liczbę komórek i wyniki kontroli z ostatniego czystego uruchomienia, nie zmieniając zapisanych wyników lekcji. Oto skrót:

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

To cały proces podpisywania. Ćwiczenia w notatniku omawiają każdy krok.

## Weryfikowanie potwierdzenia i wykrywanie manipulacji

Weryfikacja jest operacją odwrotną:

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

Ta funkcja przyjmuje potwierdzenie i klucz publiczny wystawcy, a następnie zwraca `True` jeśli podpis jest prawidłowy, oraz `False` w przeciwnym razie, również wtedy, gdy dane wejściowe są nieprawidłowe. Bez połączenia sieciowego i bez usługi weryfikacyjnej: gdy masz już klucz wystawcy, weryfikacja odbywa się całkowicie lokalnie i offline. Nadal wymaga jednak tego klucza, uzyskanego z miejsca innego niż samo potwierdzenie.

Aby zobaczyć wykrywanie manipulacji w praktyce, w notatniku przedstawiono następujące kroki:

1. Utworzenie prawidłowego potwierdzenia i sprawdzenie, czy przechodzi weryfikację.
2. Zmiana jednego bajtu w polu `tool_args_hash` .
3. Ponowne uruchomienie weryfikacji i sprawdzenie, że kończy się niepowodzeniem.
4. Ponowna manipulacja, tym razem jednak z ponownym podpisaniem przy użyciu klucza wygenerowanego przez atakującego i umieszczeniem tego klucza w potwierdzeniu.

Warto zatrzymać się przy kroku 4. To potwierdzenie jest wewnętrznie spójne: jego podpis jest autentyczny w odniesieniu do jego treści i zawartego w nim klucza, więc przechodzi weryfikację przy użyciu tego klucza. Weryfikacja kończy się niepowodzeniem dopiero wtedy, gdy użyje się rzeczywistego klucza wystawcy. Kroki 2 i 3 wykrywają atakującego, który nie zadał sobie trudu, by ponownie podpisać potwierdzenie; krok 4 wykrywa tego, który to zrobił.

To praktyczna demonstracja, że potwierdzenia pozwalają wykrywać manipulacje: każda zmiana podpisanego pola unieważnia podpis, o ile weryfikacja odbywa się przy użyciu klucza, którego atakujący nie dostarczył. Sam `signature` obiekt nie należy do podpisanych bajtów, dlatego klucz użyty do weryfikacji musi pochodzić z miejsca innego niż samo potwierdzenie.

## Łączenie potwierdzeń w łańcuch dla agentów wieloetapowych

Pojedyncze podpisane potwierdzenie zabezpiecza jedno działanie. Łańcuch potwierdzeń zabezpiecza sekwencję działań.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Każde potwierdzenie zapisuje skrót poprzedniego. Aby po cichu usunąć potwierdzenie 2, atakujący musiałby:

- Zmodyfikować pole `previous_receipt_hash` potwierdzenia 3 (— co unieważniłoby podpis potwierdzenia 3), LUB
- Podrobić nowy podpis zmodyfikowanego potwierdzenia 3 (— co wymagałoby klucza prywatnego agenta).

Jeśli klucz prywatny znajduje się w sprzętowym sejfie kluczy, a weryfikatorzy sprawdzają każde potwierdzenie przy użyciu klucza publicznego wystawcy uzyskanego niezależnie (na przykład z opublikowanego JWK Set lub przypiętej wartości konfiguracji), żaden z tych ataków nie jest możliwy bez wykrycia. Samo opublikowanie klucza wewnątrz każdego potwierdzenia nie wystarczy: atakujący może ponownie podpisać potwierdzenie własnym kluczem i umieścić w nim ten klucz; to właśnie pokazuje zestaw testowy `04_resigned_receipt.json`.

W notatniku omówiono:

1. Tworzenie łańcucha trzech potwierdzeń.
2. Sprawdzanie, czy `previous_receipt_hash` każdego potwierdzenia odpowiada rzeczywistemu skrótowi poprzedniego potwierdzenia.
3. Manipulowanie jednym potwierdzeniem w środku łańcucha i obserwowanie, że łańcuch zostaje przerwany dokładnie w tym miejscu.

W ten sposób tworzysz ścieżkę audytu, którą zewnętrzny audytor może zweryfikować przy użyciu
własnych przypiętych kluczy wystawców i punktów kontrolnych łańcucha, bez zaufania do twojego zmiennego magazynu dzienników.

## Co potwierdzenia dowodzą (a czego nie dowodzą)

To najważniejsza część tej lekcji. Potwierdzenia są skuteczne, ale ich możliwości mają swoje granice.

**Potwierdzenia dowodzą trzech rzeczy:**

1. **Przypisanie**: określony klucz podpisał określony ładunek.
2. **Integralność**: ładunek nie zmienił się od chwili podpisania.
3. **Kolejność w przedstawionej, zweryfikowanej sekwencji**: to potwierdzenie wskazuje poprzednie.

**Potwierdzenia NIE dowodzą:**

1. **Poprawność**: że działanie agenta było właściwe. Potwierdzenie może być podpisane równie poprawnie dla błędnej odpowiedzi, jak dla prawidłowej.
2. **Zgodność z polityką**: polityka, do której odwołuje się `policy_id` została rzeczywiście sprawdzona ani że zezwoliłaby na to działanie, gdyby ją sprawdzono. Potwierdzenie zapisuje deklarację, a nie to, co wyegzekwowano.
3. **Tożsamość wykraczająca poza klucz**: potwierdzenie mówi: „ten klucz podpisał tę treść”. Nie mówi: „ten człowiek wyraził na to zgodę”. Powiązanie klucza z osobą lub organizacją wymaga odrębnej infrastruktury tożsamości (takiej jak katalog, rejestr kluczy publicznych itp.).
4. **Prawdziwość danych wejściowych**: jeśli agent otrzyma zmanipulowany prompt i na jego podstawie zadziała, potwierdzenie wiernie zapisze to działanie. Potwierdzenia są tworzone po walidacji danych wejściowych i jej nie zastępują.
5. **Wykonanie ani skutek w świecie rzeczywistym**: potwierdzenie utworzone po wywołaniu zapisuje deklarację wystawcy dotyczącą tego, co się wydarzyło. Udowodnienie przyjęcia działania lub uzgodnienie skutku zewnętrznego wymaga dowodów z rzeczywistego wykonawcy lub granicy dostawcy.
6. **Kompletność**: brak potwierdzenia może oznaczać, że działanie zablokowano, pominięto, utracono lub nie objęto instrumentacją. Brak staje się dowodem wyłącznie w ramach uwierzytelnionego, zamkniętego zbioru.
7. **Zaufany czas**: podpisany znacznik czasu dowodzi, że podpisujący podał tę wartość, a nie że była ona prawidłowa. Zaufany czas wymaga odrębnego urzędu czasu lub poświadczonego punktu kontrolnego.

**Klucz w potwierdzeniu nie jest kluczem używanym do weryfikacji.** Wynika to z punktu 3 i jest to kwestia, w której to rozróżnienie musi wpłynąć na kod, a nie tylko na sposób rozumienia. Pole `public_key` w powyższym przykładzie sprawia, że przykład jest samowystarczalny. Weryfikator nigdy nie może mu ufać. Każdy może wziąć potwierdzenie, zmienić je, podpisać kluczem, który sam wygenerował, i umieścić ten klucz w potwierdzeniu; taki wynik pomyślnie przejdzie weryfikację względem samego siebie. Zestaw testowy `04_resigned_receipt.json` w `sample_receipts/`pokazuje `verify_receipt` powyżej przyjmuje klucz jako argument zamiast odczytywać go z potwierdzenia. Uzyskaj klucz wystawcy niezależnie, z JWK Set w poniższej liście kontrolnej do wdrożenia produkcyjnego lub z innego wcześniej przypiętego źródła zaufania, i przeprowadź weryfikację przy jego użyciu. Podpis sprawdzony kluczem dostarczonym w tej samej kopercie dowodzi jedynie, że koperta jest wewnętrznie spójna.

Ta granica ma znaczenie z dwóch powodów:

- Wskazuje, do czego przydają się potwierdzenia: umożliwiają audyt zachowania agenta i wykrywanie manipulacji, również między organizacjami.
- Wskazuje, jakich dodatkowych warstw nadal potrzebujesz: walidacji danych wejściowych (lekcja 6), egzekwowania polityki (omówionego krótko poniżej)oraz infrastruktury tożsamości (wykraczającej poza zakres tej lekcji).

Częstym błędem jest założenie, że „mamy potwierdzenia” oznacza „podlegamy nadzorowi”. Tak nie jest. Potwierdzenia stanowią fundament. Nadzór to system, który budujesz na tym fundamencie.

## Powiązanie podpisu osoby zatwierdzającej z dokładnym działaniem

Punkt 3 powyżej zasługuje na osobną sekcję: potwierdzenie działania mówi „ten klucz podpisał tę treść”, nigdy zaś „człowiek wyraził na to zgodę”. W przypadku działań wysokiego ryzyka (takich jak zwroty pieniędzy, usuwanie danych czy przelewy bankowe), osobny podpis osoby zatwierdzającej może powiązać zgodę z dokładnym działaniem. Powiązanie tego klucza z człowiekiem i sprawdzenie, czy człowiek był obecny, to odrębne obowiązki.

Dodatkowy notatnik `code_samples/human-authorization-receipts.ipynb` wprowadza drugi rodzaj potwierdzenia, `human.approval.v1`, o takim samym kształcie koperty jak potwierdzenia z lekcji (typowany ładunek podpisany kluczem Ed25519 na podstawie jego kanonicznych bajtów JCS, z obiektem `signature` poza podpisanymi bajtami). Klucz osoby zatwierdzającej podpisuje **pełne kanoniczne działanie i jego skrót**; , a klucz agenta podpisuje deklarację zawierającą **ten sam skrót działania** oraz `parent_approval_ref`, `receipt_hash` zatwierdzenia, według tej samej konwencji co `previous_receipt_hash` w utworzonym wcześniej łańcuchu. Jedna ścieżka `verify_chain` weryfikuje oba artefakty przy użyciu **oddzielnych przypiętych rejestrów kluczy** (klucze osób zatwierdzających i klucze agentów), więc ścieżka kodu jest wspólna, ale uprawnienia nigdy się nie mieszają.

Ostrożnie sformułowana gwarancja jest następująca: *przypięty klucz osoby zatwierdzającej podpisał dokładnie to
działanie, a klucz agenta podpisał później oświadczenie zawierające ten sam skrót działania.*
To przydatny dowód, ale samo w sobie nie dowodzi, że działanie zostało wykonane. Aby
kontrolować wykonanie, dokładna zgoda musi być również zarezerwowana i wykorzystana jeden raz na
granicy rzeczywistego wykonawcy; nieznane wyniki dostawcy muszą pozostać nieznane, zamiast być
bezmyślnie ponawiane. Przykłady odmowy w notatniku testują warstwę łańcucha potwierdzeń:

- manipulacje, ataki typu confused deputy, fałszywe klucze po obu stronach i nieprawidłowe dane wejściowe;
- **nieaktualne uprawnienia**: podpis, który nadal przechodzi weryfikację, ale mimo to zostaje odrzucony, ponieważ zmieniła się wersja polityki, klucz osoby zatwierdzającej usunięto z przypiętego rejestru albo zgoda wygasła przed podanym czasem weryfikacji;
- **podstawienie skrótu**: prawidłowo podpisane potwierdzenie działania wskazujące na *prawdziwe* potwierdzenie zgody, które wiąże się z *innym* działaniem kanonicznym.

Każda odmowa ma odrębny powód, więc audytor czytający odmowę może ustalić, czy uprawnienia się zdezaktualizowały, czy też zmieniło się deklarowane działanie. Weryfikacja jest tylko do odczytu i można ją powtarzać: nie wykorzystuje zgody ani nie wywołuje dostawcy. Osobny wykonawca wymaga trwałej, atomowej ochrony przed ponownym odtworzeniem oraz jawnego określania wyników: powodzenia, niepowodzenia i niepewności. Potwierdzenie zgody człowieka to edukacyjna kompozycja zdefiniowana w tej lekcji, a nie typ potwierdzenia określony przez `draft-farley-acta-signed-receipts`.

## Materiały referencyjne do wdrożenia produkcyjnego

Kod Python w tej lekcji jest celowo minimalny, aby można było przeczytać każdy wiersz i dokładnie zrozumieć, co się dzieje. W środowisku produkcyjnym masz dwie możliwości:

1. **Oprzeć się bezpośrednio na prymitywach kryptograficznych.** Pokazane wyżej 50 wierszy wystarcza w wielu zastosowaniach. PyNaCl (Ed25519) oraz `jcs` pakiet (kanonicznego JSON-a) to dobrze utrzymywane i audytowane biblioteki.

2. **Użyć produkcyjnej biblioteki do potwierdzeń.** Kilka projektów open source implementuje ten sam wzorzec z dodatkowymi funkcjami (rotacją kluczy, weryfikacją wsadową, dystrybucją JWK Set i integracją z silnikami polityk):
   - Potok podpisywania wykorzystuje konwencje JCS i zakresu podpisu z niezależnego projektu dokumentu internetowego IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), wersja 02). Płaskie, edukacyjne potwierdzenie z tej lekcji różni się od koperty opisanej w projekcie `{payload, signature}` i nie jest przedstawiane jako implementacja zgodna z tym dokumentem. Projekt udostępnia wspólny zestaw testów zgodności ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) dla implementacji obsługujących jego format przewodowy.
   - Microsoft Agent Governance Toolkit łączy potwierdzenia z decyzjami polityk opartymi na Cedar; przykład kompleksowego zastosowania znajdziesz w samouczku 33 w tym repozytorium.
   - Pakiety `protect-mcp` (npm) i `@veritasacta/verify` (npm) udostępniają implementację podpisywania potwierdzeń i weryfikacji offline opartą na Node, przeznaczoną do opakowywania dowolnego serwera MCP w odporny na manipulacje ślad audytowy, w tym przepływu oczekującego na współpodpisanie, w którym wstrzymana akcja emituje potwierdzenie zatwierdzenia powiązane z skrótem akcji (obsługiwane przez WebAuthn w przepływie na komputerze), ten sam wzorzec potwierdzenia zatwierdzenia co w omówionym wyżej notatniku dotyczącym autoryzacji przez człowieka.
   - Pakiet **[nobulex](https://github.com/arian-gogani/nobulex)** SDK dla Pythona (`pip install nobulex`) udostępnia ten sam wzorzec podpisywania Ed25519 + JCS w Pythonie, wraz z integracjami LangChain i CrewAI, opublikowanymi wektorami testowymi do walidacji krzyżowej oraz mapowaniem zgodności wniesionym przez [PR OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protokół EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** zapewnia uzupełniającą warstwę egzekwowania dokładnych akcji: weryfikowalne offline potwierdzenia zatwierdzenia, przypisane klucze WebAuthn lub uprawnienia kworum, jednorazowe wykorzystanie na granicy wykonawcy oraz jawną ścieżkę nieokreślonego wyniku. Adaptery dla frameworków traktują potwierdzenie jako niezbędny dowód, a nie dowód, że wystąpił efekt zewnętrzny.

Wybór między samodzielnym opracowaniem a użyciem biblioteki przypomina decyzję między napisaniem własnej biblioteki JWT a użyciem przetestowanej: oba rozwiązania są rozsądne; biblioteka oszczędza czas i zmniejsza zakres audytu; podejście od podstaw zmusza do zrozumienia każdego prymitywu. Ta lekcja przedstawia podejście od podstaw, aby zapewnić podstawy do obu wyborów.

## Sprawdzenie wiedzy

Sprawdź swoją wiedzę, zanim przejdziesz do ćwiczenia praktycznego.

**1. Potwierdzenie jest podpisane prywatnym kluczem Ed25519 agenta. Audytor ma tylko klucz publiczny. Czy audytor może zweryfikować potwierdzenie offline?**

<details>
<summary>Odpowiedź</summary>

Tak, weryfikacja kryptograficzna wymaga jedynie klucza publicznego i podpisanych bajtów. Audytor
musi jednak niezależnie od potwierdzenia uzyskać i przypiąć zaakceptowany klucz publiczny.
Po skonfigurowaniu zaufania nie jest wymagane połączenie sieciowe.
</details>

**2. Atakujący modyfikuje pole `policy_id` potwierdzenia, aby twierdzić, że podlegało ono bardziej liberalnej polityce. Podpis został złożony nad oryginalnym ładunkiem. Co się stanie podczas weryfikacji?**

<details>
<summary>Odpowiedź</summary>

Weryfikacja zakończy się niepowodzeniem. Podpis obliczono na podstawie kanonicznych bajtów oryginalnego ładunku; modyfikacja dowolnego pola ładunku zmienia te bajty, przez co podpis staje się nieprawidłowy. Atakujący musiałby mieć klucz prywatny, aby utworzyć nowy, prawidłowy podpis, ale go nie ma.
</details>

**3. Dlaczego potwierdzenie zawiera `tool_args_hash` oraz `result_hash` zamiast surowych argumentów i wyniku?**

<details>
<summary>Odpowiedź</summary>

Z dwóch powodów. Po pierwsze, potwierdzenie może wymagać archiwizacji lub przesłania w środowiskach, w których ujawnienie surowej treści (danych osobowych, danych biznesowych) stanowi problem. Haszowanie pozwala zachować niewielki rozmiar potwierdzenia i poufność treści; audytor sprawdza, czy skrót odpowiada osobno przechowywanej kopii rzeczywistej treści. Po drugie, skróty mają stały rozmiar; rozmiar potwierdzenia zawierającego skróty jest ograniczony niezależnie od wielkości danych wejściowych i wyjściowych.
</details>

**4. Pole `previous_receipt_hash` łączy każde potwierdzenie z poprzedzającym je potwierdzeniem. Jeśli atakujący po cichu usunie jedno potwierdzenie ze środka łańcucha, co stanie się nieprawidłowe?**

<details>
<summary>Odpowiedź</summary>

Każde potwierdzenie utworzone po usuniętym. Ich pola `previous_receipt_hash` nie będą już zgodne z rzeczywistym łańcuchem (ponieważ wskazane przez nie potwierdzenie już nie istnieje albo łańcuch wskazuje teraz innego poprzednika). Aby ukryć usunięcie, atakujący musiałby ponownie podpisać każde późniejsze potwierdzenie, co wymaga prywatnego klucza wystawcy. Podpis złożony innym kluczem nie przejdzie weryfikacji przy użyciu klucza wystawcy.
</details>

**5. Potwierdzenie przechodzi weryfikację. Czy dowodzi to, że działanie agenta było prawidłowe, uzasadnione lub zgodne z polityką?**

<details>
<summary>Odpowiedź</summary>

Nie. Przy przypiętym kluczu i kontekście łańcucha prawidłowe potwierdzenie dowodzi przypisania podpisu,
integralności treści i powiązania z przedstawionym poprzednikiem. NIE dowodzi, że
działanie było prawidłowe lub zostało wykonane, że oceniono politykę, że znacznik czasu jest
zaufany ani że zbiór rekordów jest kompletny. To najważniejsza granica opisana w tej lekcji.
</details>

## Ćwiczenie praktyczne

Otwórz `code_samples/18-signed-receipts.ipynb` i wykonaj wszystkie cztery sekcje:

1. **Sekcja 1**: Podpisz swoje pierwsze potwierdzenie i zweryfikuj je.
2. **Sekcja 2**: Zmodyfikuj potwierdzenie i zobacz, że weryfikacja kończy się niepowodzeniem.
3. **Sekcja 3**: Utwórz łańcuch z trzech potwierdzeń i zweryfikuj jego integralność.
4. **Sekcja 4**: Zastosuj ten wzorzec do agenta utworzonego za pomocą Microsoft Agent Framework: opakuj wywołanie narzędzia w podpisywanie potwierdzenia, a następnie niezależnie zweryfikuj potwierdzenie.

**Dodatkowe wyzwanie 1:** rozszerz schemat potwierdzenia o dodatkowe, wybrane przez siebie pole (na przykład identyfikator żądania do śledzenia), zaktualizuj logikę podpisywania kanonicznego, aby uwzględniała to pole, i sprawdź, czy potwierdzenie nadal przechodzi weryfikację po ponownym odczytaniu. Następnie zmodyfikuj pole po podpisaniu i sprawdź, czy weryfikacja kończy się niepowodzeniem. Dzięki temu zrozumiesz, jak każdy bajt kanonicznego kodowania wpływa na podpis.

**Dodatkowe wyzwanie 2:** oblicz skróty SHA-256 dwóch swoich potwierdzeń (łącząc ich kanoniczne bajty w deterministycznej kolejności) i umieść wynikowy skrót jako nowe pole w trzecim potwierdzeniu przed jego podpisaniem. Sprawdź, czy wszystkie trzy potwierdzenia nadal przechodzą weryfikację po ponownym odczytaniu. Właśnie utworzyłeś jednostopniowy dowód przynależności: każdy, kto ma trzecie potwierdzenie, może udowodnić, że dwa pierwsze istniały w chwili jego podpisania, bez ujawniania ich treści. Tego wzorca używają na dużą skalę potwierdzenia z selektywnym ujawnianiem (zobowiązania Merkle’a, RFC 6962).

## Podsumowanie

Potwierdzenia kryptograficzne zapewniają agentom AI ślad audytowy, który jest:

- **Niezależnie weryfikowalny przy przypiętym zaufaniu**: strona dysponująca zaakceptowanymi kluczami publicznymi i podpisanymi bajtami może przeprowadzić weryfikację bez zależności od usługi.
- **Odporny na manipulacje**: każda modyfikacja unieważnia podpis.
- **Przenośny**: potwierdzenie to niewielki plik JSON; można je archiwizować, przesyłać i weryfikować w dowolnym miejscu.
- **Zgodny ze standardami**: oparty na Ed25519 (RFC 8032), JCS (RFC 8785)i SHA-256, czyli powszechnie stosowanych prymitywach.

Nie zastępują one walidacji danych wejściowych, egzekwowania polityk, dopuszczania przez wykonawcę,
dowodów wyniku, mechanizmów kontroli kompletności ani infrastruktury tożsamości. Stanowią podstawę
dla tych warstw. W regulowanych przepływach pracy lub przepływach obejmujących wiele organizacji potwierdzenia umożliwiają niezależne sprawdzenie konkretnych
deklaracji wystawcy zgodnie z własną konfiguracją zaufania audytora.

Najważniejszy wniosek: potwierdzenia dowodzą, że określony klucz podpisał określoną
treść. Dołączony znacznik czasu jest deklaracją podpisującego, chyba że został osobno poświadczony czasowo. Potwierdzenie
nie dowodzi, że jego treść jest prawdziwa, że wykonano działanie ani że
zbiór rekordów jest kompletny. Należy ściśle rozróżniać te kwestie.

## Lista kontrolna dla środowiska produkcyjnego

Gdy zechcesz przejść od tej lekcji do wdrażania agentów podpisujących potwierdzenia w rzeczywistym środowisku:

- [ ] **Przenieś klucz podpisujący poza komputer deweloperski.** Użyj Azure Key Vault, AWS KMS lub sprzętowego modułu bezpieczeństwa. Prywatny klucz używany do podpisywania potwierdzeń nigdy nie może znajdować się w systemie kontroli wersji ani w postaci jawnej na maszynach aplikacyjnych.
- [ ] **Skonfiguruj zaufanie do kluczy weryfikujących.** Publikuj klucze za pomocą JWK Set lub rejestru, a następnie niech strony polegające na tych kluczach przypinają zaakceptowaną tożsamość wystawcy, zestaw kluczy i politykę rotacji poza poszczególnymi potwierdzeniami. Sam klucz dołączony do potwierdzenia nie jest kotwicą zaufania.
- [ ] **Zakotwicz łańcuch zewnętrznie.** Okresowo zapisuj skrót głowy łańcucha (w dzienniku przejrzystości) Sigstore Rekor, urzędzie znaczników czasu RFC 3161 lub drugim systemie wewnętrznym
- [ ] **tak, aby strona zewnętrzna mogła potwierdzić: „ten łańcuch istniał w tym czasie”..** Przechowuj potwierdzenia w niezmienny sposób (Magazyn obiektów tylko do dopisywania) Azure Storage z zasadami niezmienności, AWS S3 Object Lock
- [ ] **zapobiega przepisywaniu historii przez osobę z dostępem wewnętrznym na poziomie magazynu..** Określ zasady przechowywania (Wiele systemów zgodności wymaga przechowywania danych przez wiele lat. Zaplanuj wzrost liczby potwierdzeń ~każde potwierdzenie ma ~500 bajtów; agent wykonujący 10 tys. wywołań dziennie generuje).
- [ ] **1,8 GB rocznie.** Udokumentuj, czego potwierdzenia nie obejmują (Potwierdzenia dowodzą przypisania, integralności i kolejności. Procedura operacyjna powinna jawnie wymieniać dodatkowe mechanizmy kontroli) walidacja danych wejściowych, egzekwowanie polityk, ograniczanie liczby żądań, infrastruktura tożsamości

### uzupełniające potwierdzenia w ramach podejścia do zarządzania.

Masz więcej pytań o zabezpieczanie agentów AI? [Dołącz do](https://aka.ms/ai-agents/discord) serwera Microsoft Foundry na Discordzie

## aby spotkać innych uczących się, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

Poza tą lekcją

- **Ta lekcja omawia podpisywanie pojedynczych potwierdzeń i sekwencje połączone skrótami. Te same prymitywy można łączyć w kilka bardziej zaawansowanych wzorców, które możesz napotkać wraz z rozwojem podejścia do zarządzania:.** Ujawnianie selektywne (Gdy pola potwierdzenia są niezależnie objęte zobowiązaniami za pomocą)drzewa Merkle’a w stylu RFC 6962 (, możesz ujawnić wybrane pola konkretnym audytorom i udowodnić, że pozostałe nie uległy zmianie, nie ujawniając ich. Przydatne, gdy to samo potwierdzenie musi spełniać wymogi zarówno kompleksowego audytu) wymagającego kompletności (jak i przepisów o minimalizacji danych, takich jak RODO).
- **które wymagają, by audytor widział jak najmniej.** Unieważnianie potwierdzeń
- **Jeśli klucz podpisujący zostanie naruszony, potrzebujesz sposobu oznaczenia wszystkich potwierdzeń podpisanych tym kluczem jako niezaufanych od określonego momentu. Standardowe wzorce: krótkotrwałe klucze podpisujące i opublikowana lista unieważnionych kluczy albo dziennik przejrzystości z wpisami o unieważnieniach. / Dwustronne.** potwierdzenia z podzielonym podpisem (`authorization_*`) Niektóre implementacje dzielą podpisany ładunek na część przed wykonaniem (`result_*`) i po wykonaniu
- **z niezależnymi podpisami; przydaje się to, gdy decyzję autoryzacyjną i zaobserwowany wynik generują różni aktorzy lub powstają w różnym czasie. Ten wzorzec można dodatkowo łączyć z formatem potwierdzenia omawianym w tej lekcji..** Kompozycja ładunku `result_hash`Potwierdzenie zabezpiecza dowolne umieszczone w nim bajty (. Rzeczywiste ładunki często zawierają więcej niż tylko wynik pojedynczego wywołania narzędzia: rozumowanie przed podjęciem decyzji) predykcję modelu, rozważane opcje, dowody i ich kompletność, profil ryzyka, łańcuch odpowiedzialności, wynik kontroli
- **można umieścić w ładunku i zabezpieczyć jednym potwierdzeniem. Dzięki temu format potwierdzenia pozostaje minimalny, a schematy ładunków mogą ewoluować w poszczególnych dziedzinach..** Zgodność między implementacjami (Wiele niezależnych implementacji tego samego formatu potwierdzeń) Python, TypeScript, Rust, Go
- **może wzajemnie weryfikować wyniki na podstawie wspólnych wektorów testowych. Jeśli tworzysz własną implementację, sprawdzenie jej przy użyciu opublikowanych wektorów potwierdza zgodność formatu przewodowego..** Migracja postkwantowa `alg` Ed25519 jest dziś powszechnie stosowany, ale nie jest odporny na ataki kwantowe. Sama etykieta

## nie oznacza migracji: profil musi określać kodowanie kluczy ML-DSA, kanoniczne podpisane bajty, weryfikację, politykę stron polegających na kluczach, odporność na obniżenie poziomu zabezpieczeń i semantykę przejścia. Zaplanuj i przetestuj przejście z podwójnym podpisem przy użyciu wspólnych wektorów przed zgłaszaniem zgodności.

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Dodatkowe zasoby</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Projekt dokumentu internetowego IETF: Signed Decision Receipts for Machine-to-Machine Access Control</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">Responsible AI dla Microsoft Foundry (RFC 8032: algorytm podpisu cyfrowego oparty na krzywych Edwardsa)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">EdDSA (RFC 8785: schemat kanonikalizacji JSON)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">JCS</a> (RFC 6962: Certificate Transparency)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Konstrukcja drzewa Merkle’a używana przez potwierdzenia z selektywnym ujawnianiem</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Microsoft Agent Governance Toolkit, samouczek 33: weryfikowalne offline potwierdzenia decyzji</a> Wektory testowe zgodności między implementacjami (dla formatu potwierdzenia używanego w tej lekcji)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Apache-2.0</a> (Dokumentacja PyNaCl)

## Ed25519 w Pythonie

[Tworzenie lokalnych agentów AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->