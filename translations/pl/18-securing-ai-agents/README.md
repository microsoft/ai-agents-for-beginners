[Obejrzyj wideo z lekcją: Zabezpieczanie agentów AI za pomocą podpisanych kryptograficznie potwierdzeń](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Wideo z lekcją i miniaturę doda zespół Microsoft ds. treści po scaleniu, zgodnie ze schematem lekcji 14 / 15.)_

# Zabezpieczanie agentów AI za pomocą podpisanych kryptograficznie potwierdzeń

## Wprowadzenie

Ta lekcja obejmuje:

- Dlaczego ścieżki audytu agentów AI mają znaczenie z punktu widzenia zgodności, debugowania i zaufania.
- Czym jest kryptograficzne potwierdzenie i czym różni się od niepodpisanego wpisu w dzienniku.
- Jak wygenerować podpisane potwierdzenie wywołania narzędzia przez agenta w czystym Pythonie.
- Jak zweryfikować potwierdzenie offline i wykryć manipulację.
- Jak łączyć potwierdzenia w łańcuch, aby usunięcie lub zmiana kolejności któregoś z nich przerwały łańcuch.
- Co potwierdzenia dowodzą, a czego jednoznacznie nie dowodzą.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Rozpoznać tryby awarii, które uzasadniają kryptograficzne potwierdzanie pochodzenia działań agenta.
- Wygenerować potwierdzenie podpisane kluczem Ed25519 dla kanonicznego ładunku JSON.
- Niezależnie zweryfikować potwierdzenie, używając wyłącznie klucza publicznego podpisującego.
- Wykryć manipulację, ponownie weryfikując zmodyfikowane potwierdzenie.
- Utworzyć sekwencję potwierdzeń połączonych haszami i wyjaśnić, dlaczego ten łańcuch ma znaczenie.
- Rozpoznać granicę między tym, co potwierdzenia dowodzą (przypisanie, integralność, kolejność), a tym, czego nie dowodzą (poprawność działania, zasadność polityki).

## Problem: ścieżka audytu agenta

Wyobraź sobie, że wdrożono agenta AI dla Contoso Travel. Agent odczytuje prośby klientów, wywołuje interfejs API lotów, aby znaleźć dostępne opcje, i rezerwuje miejsca w imieniu klienta. W zeszłym kwartale agent obsłużył 50 000 rezerwacji.

Dziś pojawia się audytor. Zadaje proste pytanie: „Pokażcie mi, co zrobił wasz agent”.

Przekazujesz mu pliki dzienników. Audytor patrzy na nie i zadaje trudniejsze pytanie: „Skąd mam wiedzieć, że te dzienniki nie zostały edytowane?”.

Na tym polega problem ścieżki audytu. Większość wdrożeń agentów opiera się obecnie na:

- **Dziennikach aplikacji**: zapisywanych przez samego agenta, możliwych do edycji przez każdego, kto ma dostęp do systemu plików.
- **Usługach rejestrowania w chmurze**: zabezpieczonych przed niezauważoną manipulacją na poziomie platformy, ale tylko wtedy, gdy audytor ufa operatorowi platformy.
- **Dziennikach transakcji bazy danych**: dobrze sprawdzających się przy zmianach w bazie danych, ale nie przy dowolnych wywołaniach narzędzi.

Żadne z tych rozwiązań nie odpowiada na pytanie audytora bez konieczności zaufania komuś (tobie, dostawcy chmury lub dostawcy bazy danych). Do użytku wewnętrznego takie zaufanie jest często akceptowalne. W przypadku obciążeń podlegających regulacjom (finanse, opieka zdrowotna, wszystko, co podlega unijnemu aktowi w sprawie sztucznej inteligencji) — nie.

Potwierdzenia kryptograficzne ograniczają ten problem, umożliwiając niezależną weryfikację
podpisanego oświadczenia. Audytor nadal potrzebuje uzasadnienia spoza tego kanału, by zaufać kluczowi podpisującemu i
komponentowi, który utworzył oświadczenie. Osadzony klucz dowodzi wewnętrznej spójności,
a nie tożsamości wystawcy ani miejsca egzekwowania.

## Czym jest kryptograficzne potwierdzenie?

Potwierdzenie to obiekt JSON rejestrujący działanie agenta, podpisany podpisem cyfrowym.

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

1. **Podpis**. Potwierdzenie jest podpisywane przez bramę agenta przy użyciu klucza prywatnego Ed25519. Każdy, kto ma odpowiadający mu klucz publiczny, może zweryfikować podpis offline. Strona polegająca na tym potwierdzeniu musi przypiąć ten klucz lub pobrać go z zaufanego rejestru poza potwierdzeniem. Manipulacja dowolnym podpisanym polem unieważnia podpis.

2. **Kodowanie kanoniczne**. Przed podpisaniem potwierdzenie jest serializowane przy użyciu schematu kanonikalizacji JSON (JCS, RFC 8785). Dzięki temu dwie implementacje tworzące to samo logiczne potwierdzenie generują identyczny ciąg bajtów. Bez kanonikalizacji różne serializatory JSON wygenerowałyby różne podpisy dla tej samej treści.

3. **Łańcuchowanie haszami**. Pole `previous_receipt_hash` łączy każde potwierdzenie z poprzednim. Usunięcie lub zmiana kolejności potwierdzenia przerywa prezentowaną sekwencję. Wykrycie ucięcia lub zmiany kolejności przez podpisującego wymaga również przypiętego aktualnego końca łańcucha, niezależnie poświadczonego punktu kontrolnego albo uwierzytelnionego zobowiązania obejmującego zamknięty zbiór.

Łącznie te właściwości zapewniają trzy gwarancje:

- **Przypisanie do klucza**: ten klucz podpisał tę treść. Ustalenie tożsamości organizacji lub osoby wymaga zaufanego powiązania z kluczem.
- **Integralność**: treść nie uległa zmianie od momentu podpisania.
- **Kolejność w zweryfikowanej sekwencji**: to potwierdzenie jest połączone z tym poprzednikiem.

## Tworzenie potwierdzenia w Pythonie

Do utworzenia potwierdzenia nie potrzebujesz specjalnej biblioteki. Primitives kryptograficzne są powszechnie dostępne, a logika wymaga zaledwie kilkudziesięciu wierszy Pythona.

Ćwiczenia praktyczne w `code_samples/18-signed-receipts.ipynb` przedstawiają cały przebieg. Kontrolowany źródłowo plik `code_samples/18-signed-receipts.execution-receipt.json` zapisuje dokładny skrót notatnika, środowisko Pythona, liczbę komórek i wyniki kontroli z ostatniego poprawnego wykonania, nie zmieniając zapisanych wyników lekcji. Wersja skrócona:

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

Ta funkcja przyjmuje potwierdzenie i klucz publiczny wystawcy, a następnie zwraca `True`, jeśli podpis jest prawidłowy, a w przeciwnym razie `False`, również w przypadku nieprawidłowego wejścia. Nie wymaga wywołania sieciowego ani usługi weryfikacyjnej: gdy masz już klucz wystawcy, weryfikacja odbywa się całkowicie lokalnie i offline. Nadal potrzebujesz jednak tego klucza, uzyskanego z innego źródła niż samo potwierdzenie.

Aby zobaczyć wykrywanie manipulacji w praktyce, notatnik omawia:

1. Utworzenie prawidłowego potwierdzenia i sprawdzenie, czy przechodzi weryfikację.
2. Zmianę jednego bajtu pola `tool_args_hash`.
3. Ponowne uruchomienie weryfikacji i zaobserwowanie, że się nie powiedzie.
4. Ponowną manipulację, tym razem jednak z ponownym podpisaniem przy użyciu klucza wygenerowanego przez atakującego i osadzeniem tego klucza w potwierdzeniu.

Warto zatrzymać się przy kroku 4. To potwierdzenie jest wewnętrznie spójne: jego podpis jest prawidłowy dla jego treści i zawartego w nim klucza, więc przechodzi weryfikację przy użyciu klucza osadzonego w potwierdzeniu. Weryfikacja nie powiedzie się dopiero po sprawdzeniu przy użyciu prawdziwego klucza wystawcy. Kroki 2 i 3 wykrywają atakującego, który nie zadał sobie trudu ponownego podpisania; krok 4 wykrywa tego, który to zrobił.

To praktyczny pokaz tego, że potwierdzenia pozwalają wykryć manipulację: każda zmiana podpisanego pola powoduje, że podpis staje się nieprawidłowy, o ile weryfikujesz go przy użyciu klucza, którego atakujący nie dostarczył. Sam obiekt `signature` znajduje się poza podpisanymi bajtami, dlatego klucz używany do weryfikacji musi pochodzić z innego źródła niż samo potwierdzenie.

## Łączenie potwierdzeń w łańcuch dla agentów wieloetapowych

Pojedyncze podpisane potwierdzenie zabezpiecza jedno działanie. Łańcuch potwierdzeń zabezpiecza sekwencję.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Każde potwierdzenie zapisuje skrót poprzedniego potwierdzenia. Aby po cichu usunąć potwierdzenie 2, atakujący musiałby:

- Zmodyfikować pole `previous_receipt_hash` w potwierdzeniu 3 (co unieważnia podpis potwierdzenia 3), LUB
- Sfałszować nowy podpis zmodyfikowanego potwierdzenia 3 (co wymaga klucza prywatnego agenta).

Jeśli klucz prywatny znajduje się w sprzętowym sejfie na klucze, a weryfikatorzy sprawdzają każde potwierdzenie przy użyciu klucza publicznego wystawcy uzyskanego niezależnie (z opublikowanego zestawu JWK lub przypiętej wartości konfiguracyjnej), żaden z tych ataków nie jest możliwy bez wykrycia. Publikowanie klucza w każdym potwierdzeniu nie wystarczy: atakujący może ponownie podpisać je własnym kluczem i osadzić zamiast niego ten klucz; właśnie to pokazuje przykład `04_resigned_receipt.json`.

Notatnik omawia:

1. Budowanie łańcucha z trzech potwierdzeń.
2. Weryfikowanie, czy każde pole `previous_receipt_hash` potwierdzenia odpowiada rzeczywistemu skrótowi poprzedniego potwierdzenia.
3. Manipulację jednym potwierdzeniem w środku i obserwowanie, jak łańcuch przerywa się dokładnie w tym miejscu.

W ten sposób tworzysz ścieżkę audytu, którą zewnętrzny audytor może zweryfikować przy użyciu
własnych przypiętych kluczy wystawcy i punktów kontrolnych łańcucha, bez zaufania do twojego modyfikowalnego magazynu dzienników.

## Co potwierdzenia dowodzą (a czego nie dowodzą)

To najważniejsza część tej lekcji. Potwierdzenia są przydatne, ale ich możliwości są ograniczone.

**Potwierdzenia dowodzą trzech rzeczy:**

1. **Przypisania**: określony klucz podpisał określony ładunek.
2. **Integralności**: ładunek nie uległ zmianie od momentu podpisania.
3. **Kolejności w przedstawionej, zweryfikowanej sekwencji**: to potwierdzenie jest połączone z tym poprzednikiem.

**Potwierdzenia NIE dowodzą:**

1. **Poprawności**: że działanie agenta było właściwe. Potwierdzenie może być podpisane dla błędnej odpowiedzi tak samo łatwo, jak dla poprawnej.
2. **Zgodności z polityką**: że polityka, do której odwołuje się `policy_id`, została faktycznie sprawdzona ani że zezwoliłaby na to działanie, gdyby ją sprawdzono. Potwierdzenie rejestruje to, co zadeklarowano, a nie to, co wyegzekwowano.
3. **Tożsamości wykraczającej poza klucz**: potwierdzenie mówi „ten klucz podpisał tę treść”. Nie mówi „ta osoba wyraziła na to zgodę”. Powiązanie klucza z osobą lub organizacją wymaga oddzielnej infrastruktury tożsamości (katalogu, rejestru kluczy publicznych itp.).
4. **Prawdziwości danych wejściowych**: jeśli agent otrzyma zmanipulowany prompt i na jego podstawie podejmie działanie, potwierdzenie wiernie je zarejestruje. Potwierdzenia dotyczą etapu po walidacji danych wejściowych, a nie zastępują jej.
5. **Wykonania ani skutku w świecie rzeczywistym**: potwierdzenie wystawione po wywołaniu rejestruje to, co — według deklaracji wystawcy — się wydarzyło. Dowiedzenie przyjęcia żądania lub uzgodnienie skutku zewnętrznego wymaga dowodów z rzeczywistego komponentu wykonującego lub granicy dostawcy.
6. **Kompletności**: brak potwierdzenia może oznaczać, że działanie zostało zablokowane, pominięte, utracone albo nieobjęte rejestrowaniem. Brak staje się dowodem tylko w ramach uwierzytelnionego, zamkniętego zbioru.
7. **Zaufanego czasu**: podpisany znacznik czasu dowodzi, że podpisujący umieścił tę wartość, a nie że była ona prawidłowa. Zaufany czas wymaga oddzielnego urzędu czasu lub poświadczonego punktu kontrolnego.

**Klucz zawarty w potwierdzeniu nie jest kluczem używanym do weryfikacji.** Wynika to z punktu 3 i jest to jedyne miejsce, w którym to rozróżnienie musi zmienić twój kod, a nie tylko sposób rozumienia. Pole `public_key` w powyższym przykładzie służy temu, by przykład był samowystarczalny. Weryfikator nigdy nie może mu ufać. Każdy może wziąć potwierdzenie, zmienić je, podpisać wygenerowanym przez siebie kluczem i osadzić ten klucz; taki wynik przejdzie weryfikację względem samego siebie. To właśnie pokazuje przykład `04_resigned_receipt.json` w `sample_receipts/` i dlatego funkcja `verify_receipt` powyżej przyjmuje klucz jako argument, zamiast odczytywać go z potwierdzenia. Uzyskaj klucz wystawcy niezależnie — z zestawu JWK w poniższej liście kontrolnej produkcyjnej lub z innego wcześniej przypiętego źródła zaufania — i weryfikuj za jego pomocą. Podpis sprawdzony kluczem dostarczonym w tej samej kopercie dowodzi jedynie wewnętrznej spójności koperty.

To rozróżnienie ma znaczenie z dwóch powodów:

- Wskazuje, do czego przydają się potwierdzenia: do zapewniania audytowalności zachowania agenta i możliwości wykrycia manipulacji, nawet ponad granicami organizacyjnymi.
- Wskazuje, jakich dodatkowych warstw nadal potrzebujesz: walidacji danych wejściowych (lekcja 6), egzekwowania polityki (krótko omówionego poniżej) i infrastruktury tożsamości (poza zakresem tej lekcji).

Częstym błędem jest założenie, że „mamy potwierdzenia” oznacza „działamy zgodnie z zasadami”. Tak nie jest. Potwierdzenia są fundamentem. Nadzór to system, który budujesz na tym fundamencie.

## Powiązanie podpisu osoby zatwierdzającej z dokładnym działaniem

Punkt 3 powyżej zasługuje na osobną sekcję: potwierdzenie działania mówi „ten klucz podpisał tę treść”, nigdy zaś „człowiek wyraził na to zgodę”. W przypadku działań wysokiego ryzyka (zwroty środków, usuwanie danych, przelewy bankowe) oddzielny podpis osoby zatwierdzającej może powiązać dokładnie określone działanie. Powiązanie tego klucza z człowiekiem i sprawdzanie obecności człowieka pozostają odrębnymi obowiązkami.

Kolejny notatnik `code_samples/human-authorization-receipts.ipynb` dodaje drugi rodzaj potwierdzenia, `human.approval.v1`, o takim samym formacie koperty jak potwierdzenia z lekcji (typowany ładunek podpisany kluczem Ed25519 nad jego kanoniczną reprezentacją JCS, z obiektem `signature` poza podpisanymi bajtami). Klucz osoby zatwierdzającej podpisuje **pełne kanoniczne działanie i jego skrót**; klucz agenta podpisuje deklarację zawierającą **ten sam skrót działania** oraz `parent_approval_ref`, czyli `receipt_hash` zatwierdzenia, zgodnie z tą samą konwencją co `previous_receipt_hash` w zbudowanym powyżej łańcuchu. Jedno `verify_chain` weryfikuje oba artefakty przy użyciu **oddzielnych przypiętych rejestrów kluczy** (klucze osób zatwierdzających i klucze agentów), więc ścieżka kodu jest wspólna, ale uprawnienia nigdy się nie pokrywają.

Ostrożnie sformułowana właściwość, którą to zapewnia: *przypięty klucz osoby zatwierdzającej podpisał dokładnie to
działanie, a klucz agenta podpisał później oświadczenie zawierające ten sam skrót działania.*
To przydatny dowód, ale sam w sobie nie dowodzi, że działanie zostało wykonane. Aby
kontrolować wykonanie, dokładne zatwierdzenie musi też zostać zarezerwowane i wykorzystane tylko raz na
rzeczywistej granicy komponentu wykonującego; nieznane wyniki dostawcy muszą pozostać nieznane, a nie być
ślepo ponawiane. Testy odmów w notatniku sprawdzają warstwę łańcucha potwierdzeń:

- manipulację, błędnie przypisanego pełnomocnika, sfałszowane klucze po obu stronach i nieprawidłowe dane wejściowe;
- **nieaktualne uprawnienia**: podpis, który nadal przechodzi weryfikację, ale mimo to zostaje odrzucony, ponieważ zmieniła się wersja polityki, klucz osoby zatwierdzającej został usunięty z przypiętego rejestru lub zatwierdzenie wygasło przed podanym czasem weryfikacji;
- **podmianę skrótu**: prawidłowo podpisane potwierdzenie działania wskazujące na *rzeczywiste* zatwierdzenie, które wiąże *inne* kanoniczne działanie.

Każdy przypadek niepowodzenia powoduje odmowę z odrębnym uzasadnieniem, dzięki czemu audytor czytający odmowę może ustalić, czy uprawnienia straciły ważność, czy zmieniło się deklarowane działanie. Weryfikacja jest tylko do odczytu i można ją powtarzać: nie wykorzystuje zatwierdzenia ani nie wywołuje dostawcy. Oddzielny komponent wykonujący potrzebuje trwałej, atomowej ochrony przed ponownym odtwarzaniem oraz jawnych stanów powodzenia, niepowodzenia i niejednoznacznego wyniku. Potwierdzenie zgody człowieka to edukacyjna kompozycja zdefiniowana w tej lekcji, a nie typ potwierdzenia zdefiniowany przez `draft-farley-acta-signed-receipts`.

## Materiały źródłowe do wdrożeń produkcyjnych

Kod Python w tej lekcji jest celowo minimalistyczny, aby można było przeczytać każdą linię i dokładnie zrozumieć, co się dzieje. W środowisku produkcyjnym masz dwie możliwości:

1. **Buduj bezpośrednio na prymitywach kryptograficznych.** 50 wierszy, które widziałeś powyżej, wystarcza w wielu zastosowaniach. PyNaCl (Ed25519) i pakiet `jcs` (kanoniczny JSON) to dobrze utrzymywane i poddane audytom biblioteki.

2. **Użyj produkcyjnej biblioteki do poświadczeń.** Kilka projektów open source implementuje ten sam wzorzec z dodatkowymi funkcjami (rotacja kluczy, weryfikacja wsadowa, dystrybucja JWK Set, integracja z silnikami zasad):
   - Potok podpisywania korzysta z konwencji JCS i zakresu podpisu z niezależnego dokumentu roboczego IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), wersja 02). Płaskie poświadczenie edukacyjne z tej lekcji różni się od obwiedni `{payload, signature}` opisanej w dokumencie i nie jest przedstawiane jako implementacja zgodna z nim. Dokument udostępnia wspólny zestaw testów zgodności ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) dla implementacji obsługujących jego format przewodowy.
   - Microsoft Agent Governance Toolkit łączy poświadczenia z decyzjami dotyczącymi zasad opartymi na Cedar; przykład kompleksowego rozwiązania znajdziesz w samouczku 33 w tym repozytorium.
   - Pakiety `protect-mcp` (npm) i `@veritasacta/verify` (npm) zapewniają opartą na Node implementację podpisywania poświadczeń i weryfikacji offline, przeznaczoną do opakowywania dowolnego serwera MCP w odporny na manipulacje ślad audytowy, w tym przepływ wstrzymania do współpodpisania, w którym wstrzymane działanie emituje poświadczenie zatwierdzenia powiązane z podsumowaniem działania (w przepływie na komputerze stacjonarnym zabezpieczone przez WebAuthn) — ten sam wzorzec poświadczeń zatwierdzenia, co w omówionym powyżej notatniku autoryzacji przez człowieka.
   - Python SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) zapewnia ten sam wzorzec podpisywania Ed25519 + JCS w Pythonie oraz integracje z LangChain i CrewAI, w tym opublikowane wektory testowe do walidacji krzyżowej i mapowanie zgodności wniesione przez [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** zapewnia uzupełniającą warstwę egzekwowania dokładnego działania: weryfikowalne offline poświadczenia zatwierdzenia, przypięty WebAuthn lub autorytet kworum, jednorazowe wykorzystanie na granicy wykonawcy oraz jawną ścieżkę nieokreślonego wyniku. Adaptery platformowe traktują poświadczenie jako niezbędny dowód, a nie dowód na to, że nastąpił skutek zewnętrzny.

Decyzja między samodzielnym tworzeniem a użyciem biblioteki przypomina decyzję między napisaniem własnej biblioteki JWT a użyciem przetestowanej: obie opcje są uzasadnione; biblioteka oszczędza czas i zmniejsza zakres audytu; podejście od podstaw zmusza do zrozumienia każdego prymitywu. Ta lekcja uczy podejścia od podstaw, aby zapewnić fundament do obu możliwości.

## Sprawdzenie wiedzy

Sprawdź swoją wiedzę przed przejściem do ćwiczenia praktycznego.

**1. Poświadczenie jest podpisane prywatnym kluczem Ed25519 agenta. Audytor ma tylko klucz publiczny. Czy audytor może zweryfikować poświadczenie offline?**

<details>
<summary>Odpowiedź</summary>

Tak, weryfikacja kryptograficzna wymaga jedynie klucza publicznego i podpisanych bajtów. Audytor
musi jednak niezależnie od poświadczenia uzyskać zaakceptowany klucz publiczny i go przypiąć.
Po ustanowieniu tej konfiguracji zaufania nie jest wymagane połączenie sieciowe.
</details>

**2. Atakujący modyfikuje pole `policy_id` poświadczenia, aby twierdzić, że podlegało ono bardziej liberalnym zasadom. Podpis dotyczył oryginalnego ładunku. Co się stanie podczas weryfikacji?**

<details>
<summary>Odpowiedź</summary>

Weryfikacja zakończy się niepowodzeniem. Podpis obliczono na podstawie kanonicznych bajtów oryginalnego ładunku; modyfikacja dowolnego pola ładunku zmienia te bajty, unieważniając podpis. Atakujący musiałby mieć klucz prywatny, aby utworzyć nowy, prawidłowy podpis, a go nie ma.
</details>

**3. Dlaczego poświadczenie zawiera `tool_args_hash` i `result_hash` zamiast surowych argumentów i wyniku?**

<details>
<summary>Odpowiedź</summary>

Są dwa powody. Po pierwsze, poświadczenie może wymagać archiwizacji lub przesłania w środowiskach, w których ujawnienie surowej zawartości (danych osobowych, danych biznesowych) stanowi problem. Haszowanie sprawia, że poświadczenie jest małe, a zawartość pozostaje prywatna; audytor sprawdza, czy skrót jest zgodny z osobno przechowywaną kopią rzeczywistej zawartości. Po drugie, skróty mają stały rozmiar; rozmiar poświadczenia zawierającego skróty jest ograniczony, niezależnie od wielkości danych wejściowych i wyjściowych.
</details>

**4. Pole `previous_receipt_hash` łączy każde poświadczenie z poprzednim. Jeśli atakujący po cichu usunie jedno poświadczenie ze środka łańcucha, co stanie się nieprawidłowe?**

<details>
<summary>Odpowiedź</summary>

Każde poświadczenie utworzone po usuniętym. Ich pola `previous_receipt_hash` nie będą już zgodne z rzeczywistym łańcuchem (ponieważ poświadczenie, do którego się odwoływały, już nie istnieje albo łańcuch wskazuje teraz na innego poprzednika). Aby ukryć usunięcie, atakujący musiałby ponownie podpisać każde późniejsze poświadczenie, co wymaga prywatnego klucza wystawcy. Podpis z użyciem dowolnego innego klucza nie przejdzie weryfikacji z kluczem wystawcy.
</details>

**5. Poświadczenie przechodzi weryfikację. Czy to dowodzi, że działanie agenta było prawidłowe, uzasadnione lub zgodne z zasadami?**

<details>
<summary>Odpowiedź</summary>

Nie. Przy przypiętym kluczu i kontekście łańcucha prawidłowe poświadczenie dowodzi przypisania podpisu,
integralności zawartości oraz powiązania z przedstawionym poprzednikiem. NIE dowodzi, że
działanie było prawidłowe lub zostało wykonane, że oceniono zasady, że znacznik czasu jest
zaufany ani że zestaw rekordów jest kompletny. To najważniejsza granica tej lekcji.
</details>

## Ćwiczenie praktyczne

Otwórz `code_samples/18-signed-receipts.ipynb` i wykonaj wszystkie cztery sekcje:

1. **Sekcja 1**: Podpisz swoje pierwsze poświadczenie i zweryfikuj je.
2. **Sekcja 2**: Zmanipuluj poświadczenie i sprawdź, czy weryfikacja się nie powiedzie.
3. **Sekcja 3**: Utwórz łańcuch trzech poświadczeń i zweryfikuj jego integralność.
4. **Sekcja 4**: Zastosuj ten wzorzec do agenta utworzonego za pomocą Microsoft Agent Framework: opakuj wywołanie narzędzia w podpisywanie poświadczenia, a następnie niezależnie zweryfikuj poświadczenie.

**Wyzwanie dodatkowe 1:** rozszerz schemat poświadczenia o dodatkowe pole wybrane przez siebie (na przykład identyfikator żądania do śledzenia), zaktualizuj kanoniczną logikę podpisywania, aby je uwzględnić, i potwierdź, że poświadczenie nadal przechodzi pełną serializację i weryfikację. Następnie zmodyfikuj pole po podpisaniu i potwierdź, że weryfikacja się nie powiedzie. Dzięki temu zrozumiesz, jak każdy bajt kanonicznego kodowania wpływa na podpis.

**Wyzwanie dodatkowe 2:** oblicz skrót SHA-256 dla dwóch swoich poświadczeń (łącząc ich kanoniczne bajty w deterministycznej kolejności) i osadź wynikowy skrót jako nowe pole w trzecim poświadczeniu przed jego podpisaniem. Sprawdź, czy wszystkie trzy poświadczenia nadal przechodzą pełną serializację i weryfikację. Właśnie utworzyłeś jednostopniowy dowód zawarcia: każdy, kto ma trzecie poświadczenie, może dowieść, że dwa pierwsze istniały w chwili jego podpisania, bez ujawniania ich zawartości. To wzorzec stosowany na dużą skalę w poświadczeniach z selektywnym ujawnianiem (zobowiązania Merkle’a, RFC 6962).

## Podsumowanie

Poświadczenia kryptograficzne zapewniają agentom AI ślad audytowy, który jest:

- **Niezależnie weryfikowalny przy przypiętym zaufaniu**: strona dysponująca zaakceptowanymi kluczami publicznymi i podpisanymi bajtami może przeprowadzić weryfikację bez zależności od usługi.
- **Odporny na manipulacje**: każda modyfikacja unieważnia podpis.
- **Przenośny**: poświadczenie to niewielki plik JSON; można je archiwizować, przesyłać i weryfikować w dowolnym miejscu.
- **Zgodny ze standardami**: oparty na Ed25519 (RFC 8032), JCS (RFC 8785) i SHA-256 — powszechnie używanych prymitywach.

Nie zastępują walidacji danych wejściowych, egzekwowania zasad, dopuszczania przez wykonawcę,
dowodów wyniku, mechanizmów kontroli kompletności ani infrastruktury tożsamości. Stanowią fundament
dla tych warstw. W regulowanych przepływach pracy lub obejmujących wiele organizacji poświadczenia pozwalają
niezależnie weryfikować konkretne oświadczenia wystawcy w oparciu o własną konfigurację zaufania audytora.

Najważniejszy wniosek: poświadczenia dowodzą, że określony klucz podpisał określoną
zawartość. Przenoszony znacznik czasu jest oświadczeniem podpisującego, chyba że zostanie osobno potwierdzony przez zaufaną usługę czasu. Poświadczenie
nie dowodzi, że jego zawartość była prawdziwa, że działanie zostało wykonane ani że
zestaw rekordów jest kompletny. Zawsze pamiętaj o tych rozróżnieniach.

## Lista kontrolna dla środowiska produkcyjnego

Gdy będziesz gotowy, by przejść od tej lekcji do wdrażania agentów podpisujących poświadczenia w rzeczywistym środowisku:

- [ ] **Przenieś klucz podpisujący poza laptop deweloperski.** Użyj Azure Key Vault, AWS KMS lub sprzętowego modułu bezpieczeństwa. Klucz prywatny podpisujący poświadczenia nigdy nie może znajdować się w systemie kontroli wersji ani w postaci jawnego tekstu na komputerach aplikacyjnych.
- [ ] **Ustanów zaufanie do klucza weryfikującego.** Opublikuj klucze za pośrednictwem JWK Set lub rejestru, a następnie skonfiguruj u stron ufających przypięcie zaakceptowanej tożsamości wystawcy, zestawu kluczy i zasad rotacji poza poszczególnymi poświadczeniami. Sam klucz umieszczony w treści nie jest kotwicą zaufania.
- [ ] **Zakotwicz łańcuch zewnętrznie.** Okresowo zapisuj skrót głowy łańcucha w dzienniku przejrzystości (Sigstore Rekor, urząd znaczników czasu RFC 3161 lub drugi system wewnętrzny), aby strona zewnętrzna mogła potwierdzić: „ten łańcuch istniał w tym czasie”.
- [ ] **Przechowuj poświadczenia w sposób niezmienny.** Pamięć obiektowa z dozwolonym wyłącznie dopisywaniem (Azure Storage z zasadami niezmienności, AWS S3 Object Lock) uniemożliwia osobie z wewnątrz firmy zmianę historii na poziomie pamięci masowej.
- [ ] **Określ okres przechowywania.** Wiele systemów zgodności wymaga wieloletniego przechowywania. Zaplanuj wzrost liczby poświadczeń (każde ma około 500 bajtów; agent wykonujący 10 tys. wywołań dziennie generuje około 1,8 GB rocznie).
- [ ] **Udokumentuj, czego poświadczenia nie obejmują.** Poświadczenia dowodzą przypisania, integralności i kolejności. Instrukcja operacyjna powinna wyraźnie wymieniać dodatkowe mechanizmy kontroli (walidację danych wejściowych, egzekwowanie zasad, ograniczanie liczby żądań, infrastrukturę tożsamości), które uzupełniają poświadczenia w przyjętym modelu zarządzania.

### Masz więcej pytań o zabezpieczanie agentów AI?

Dołącz do [serwera Microsoft Foundry na Discordzie](https://aka.ms/ai-agents/discord), aby poznać innych uczestników, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Co dalej po tej lekcji

Ta lekcja omawia podpisywanie pojedynczych poświadczeń i sekwencje połączone łańcuchem skrótów. Te same prymitywy można łączyć w kilka bardziej zaawansowanych wzorców, z którymi możesz się zetknąć w miarę dojrzewania przyjętego modelu zarządzania:

- **Selektywne ujawnianie.** Gdy pola poświadczenia są niezależnie uwierzytelnione (drzewo Merkle’a w stylu RFC 6962), można ujawnić wybrane pola konkretnym audytorom i dowieść, że pozostałe się nie zmieniły, nie ujawniając ich. Przydatne, gdy to samo poświadczenie musi spełniać wymagania zarówno kompleksowego audytu (który wymaga kompletności), jak i przepisów dotyczących minimalizacji danych, takich jak RODO (które wymagają, by audytor widział tylko to, co konieczne).
- **Unieważnianie poświadczeń.** Jeśli klucz podpisujący zostanie naruszony, potrzebujesz sposobu na oznaczenie wszystkich poświadczeń podpisanych tym kluczem jako niezaufanych od określonego momentu. Standardowe wzorce: krótkotrwałe klucze podpisujące oraz opublikowana lista unieważnionych kluczy albo dziennik przejrzystości z wpisami o unieważnieniach.
- **Poświadczenia dwustronne / z podzielonym podpisem.** Niektóre implementacje dzielą podpisywany ładunek na część przed wykonaniem (`authorization_*`) i po wykonaniu (`result_*`), podpisywane niezależnie. Jest to przydatne, gdy decyzję autoryzacyjną i zaobserwowany wynik tworzą różne podmioty lub powstają w różnym czasie. Ten wzorzec można dodatkowo zastosować do formatu poświadczenia omawianego w tej lekcji.
- **Kompozycja ładunku.** Poświadczenie zabezpiecza dowolne bajty umieszczone w `result_hash`. Rzeczywiste ładunki są często bardziej rozbudowane niż wynik pojedynczego wywołania narzędzia: rozumowanie przed podjęciem decyzji (predykcja modelu, rozważane możliwości, dowody i ich kompletność, poziom ryzyka, łańcuch odpowiedzialności, wynik oceny) może w całości znaleźć się w ładunku, zabezpieczonym jednym poświadczeniem. Dzięki temu format poświadczenia pozostaje minimalistyczny, a schematy ładunku mogą ewoluować osobno dla każdej dziedziny.
- **Zgodność między implementacjami.** Wiele niezależnych implementacji tego samego formatu poświadczenia (Python, TypeScript, Rust, Go) wzajemnie weryfikuje wyniki z użyciem wspólnych wektorów testowych. Jeśli tworzysz własną implementację, sprawdzenie jej względem opublikowanych wektorów potwierdza zgodność formatu przewodowego.
- **Migracja postkwantowa.** Ed25519 jest dziś szeroko stosowany, ale nie jest odporny na ataki kwantowe. Sama etykieta `alg` nie oznacza migracji: profil musi określać kodowanie klucza ML-DSA, kanoniczne podpisywane bajty, weryfikację, zasady dla stron ufających, odporność na obniżenie poziomu zabezpieczeń i semantykę przejścia. Zanim zaczniesz deklarować zgodność, zaplanuj i przetestuj przejście z dwoma podpisami, korzystając ze wspólnych wektorów.

## Dodatkowe zasoby

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Dokument roboczy IETF: Podpisane poświadczenia decyzji dla kontroli dostępu między maszynami</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odpowiedzialna sztuczna inteligencja w Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algorytm podpisu cyfrowego na krzywych Edwardsa (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Schemat kanonikalizacji JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Przejrzystość certyfikatów</a> (konstrukcja drzewa Merkle’a stosowana w poświadczeniach z selektywnym ujawnianiem)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, samouczek 33: Weryfikowalne offline poświadczenia decyzji</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Wektory testowe zgodności między implementacjami</a> dla formatu poświadczeń używanego w tej lekcji (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentacja PyNaCl</a> (Ed25519 w Pythonie)

## Poprzednia lekcja

[Tworzenie lokalnych agentów AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->