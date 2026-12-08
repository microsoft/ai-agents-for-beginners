[Oglejte si videoposnetek lekcije: Zaščita agentov UI s kriptografskimi potrdili](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Videoposnetek lekcije in sličico bo po združitvi dodala Microsoftova vsebinska ekipa, po vzorcu lekcij 14 / 15.)_

# Zaščita agentov UI s kriptografskimi potrdili

## Uvod

V tej lekciji bomo obravnavali:

- Zakaj so revizijske sledi agentov UI pomembne za skladnost, odpravljanje napak in zaupanje.
- Kaj je kriptografsko potrdilo in kako se razlikuje od nepodpisane vrstice dnevnika.
- Kako v navadnem Pythonu ustvariti podpisano potrdilo za klic orodja agenta.
- Kako potrdilo preveriti brez povezave in zaznati nedovoljeno spreminjanje.
- Kako povezati potrdila, tako da odstranitev ali sprememba vrstnega reda enega prekine verigo.
- Kaj potrdila dokazujejo in česa izrecno ne dokazujejo.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Prepoznati načine odpovedi, zaradi katerih je kriptografska provenienca dejanj agentov pomembna.
- Ustvariti potrdilo, podpisano z Ed25519, za kanonični tovor JSON.
- Samostojno preveriti potrdilo samo z javnim ključem podpisnika.
- Zaznati nedovoljeno spreminjanje tako, da preverjanje znova izvedete na spremenjenem potrdilu.
- Ustvariti zaporedje potrdil, povezanih z zgoščenimi vrednostmi, in pojasniti, zakaj je veriga pomembna.
- Prepoznati mejo med tem, kar potrdila dokazujejo (pripisljivost, celovitost, vrstni red), in tem, česar ne dokazujejo (pravilnost dejanja, ustreznost pravilnika).

## Težava: revizijska sled vašega agenta

Predstavljajte si, da ste za podjetje Contoso Travel uvedli agenta UI. Agent bere zahteve strank, pokliče API letov, da poišče možnosti, in v imenu stranke rezervira sedeže. V preteklem četrtletju je agent obdelal 50,000 rezervacij.

Danes pride revizor. Zastavi preprosto vprašanje: »Pokažite mi, kaj je naredil vaš agent.«

Predate mu dnevniške datoteke. Revizor si jih ogleda in zastavi težje vprašanje: »Kako naj vem, da teh dnevnikov niso spreminjali?«

To je težava revizijske sledi. Večina današnjih uvedb agentov se zanaša na:

- **Dnevnike aplikacije**: zapisuje jih sam agent, spreminja pa jih lahko vsak, ki ima dostop do datotečnega sistema.
- **Storitve beleženja v oblaku**: na ravni platforme so odporne proti nedovoljenemu spreminjanju, vendar le, če revizor zaupa upravljavcu platforme.
- **Dnevnike transakcij zbirke podatkov**: primerni so za spremembe zbirke podatkov, ne pa za poljubne klice orodij.

Nobena od teh možnosti ne more odgovoriti na revizorjevo vprašanje, ne da bi moral revizor nekomu zaupati (vam, vašemu ponudniku oblaka, ponudniku zbirke podatkov). Za interno rabo je takšno zaupanje pogosto sprejemljivo. Pri reguliranih delovnih obremenitvah (finance, zdravstvo, vse, za kar velja Akt EU o umetni inteligenci) pa ni.

Kriptografska potrdila omejijo to težavo, saj ustvarijo podpisano izjavo, ki jo je mogoče
neodvisno preveriti. Revizor še vedno potrebuje neodvisen razlog za zaupanje podpisnemu ključu in
komponenti, ki je ustvarila izjavo. Vdelani ključ dokazuje notranjo skladnost,
ne pa identitete izdajatelja ali mesta uveljavljanja.

## Kaj je kriptografsko potrdilo?

Potrdilo je objekt JSON, ki beleži, kaj je naredil agent, in je podpisan z digitalnim podpisom.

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

Minimalno potrdilo je videti takole:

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

Bistvene so tri lastnosti:

1. **Podpis**. Potrdilo podpiše prehod agenta z zasebnim ključem Ed25519. Vsakdo z ustreznim javnim ključem lahko podpis preveri brez povezave. Zanašajoča se stranka mora ta ključ pripeti ali ga pridobiti iz zaupanja vrednega registra zunaj potrdila. Nedovoljeno spreminjanje katerega koli podpisanega polja razveljavi podpis.

2. **Kanonično kodiranje**. Pred podpisom se potrdilo serializira po shemi JSON Canonicalization Scheme (JCS, RFC 8785). Tako zagotovimo, da dve implementaciji, ki ustvarita enako logično potrdilo, ustvarita tudi povsem enak izhod v bajtih. Brez kanonizacije bi različni serializatorji JSON ustvarili različna podpisa za isto vsebino.

3. **Povezovanje zgoščenih vrednosti**. Polje `previous_receipt_hash` povezuje vsako potrdilo s predhodnim. Odstranitev ali sprememba vrstnega reda potrdila prekine predstavljeno zaporedje. Zaznavanje skrajšanja ali spremembe, ki jo izvede podpisnik, zahteva tudi pripeto trenutno glavo verige, neodvisno potrjeno kontrolno točko ali overjeno zavezo za zaprto množico.

Te lastnosti skupaj zagotavljajo tri jamstva:

- **Pripisljivost ključu**: ta ključ je podpisal to vsebino. Organizacijska ali človeška identiteta zahteva zaupanja vredno povezavo s ključem.
- **Celovitost**: vsebina se od podpisa ni spremenila.
- **Vrstni red znotraj preverjenega zaporedja**: to potrdilo je povezano s tem predhodnim potrdilom.

## Ustvarjanje potrdila v Pythonu

Za ustvarjanje potrdila ne potrebujete posebne knjižnice. Kriptografski primitivni elementi so široko dostopni, logika pa obsega le nekaj deset vrstic kode Python.

Praktične vaje v `code_samples/18-signed-receipts.ipynb` prikazujejo celoten potek. Datoteka `code_samples/18-signed-receipts.execution-receipt.json`, ki je pod nadzorom izvorne kode, beleži natančno zgoščeno vrednost zvezka, okolje Python, število celic in rezultate preverjanj pri zadnjem čistem izvajanju, ne da bi spreminjala shranjene rezultate lekcije. Povzetek:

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

To je celoten postopek podpisovanja. Vaje v zvezku podrobno obravnavajo vsak korak.

## Preverjanje potrdila in zaznavanje nedovoljenega spreminjanja

Preverjanje je obratni postopek:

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

Ta funkcija prejme potrdilo in javni ključ izdajatelja ter vrne `True`, če je podpis veljaven, sicer pa `False`, tudi kadar vhod ni pravilno oblikovan. Brez omrežnega klica in brez storitve za preverjanje: ko imate ključ izdajatelja, lahko preverjanje v celoti opravite lokalno in brez povezave. Še vedno pa potrebujete ta ključ, ki ga morate pridobiti iz drugega vira, ne iz potrdila samega.

Za prikaz zaznavanja nedovoljenega spreminjanja zvezek obravnava:

1. Ustvarjanje veljavnega potrdila in potrditev, da prestane preverjanje.
2. Spreminjanje enega bajta polja `tool_args_hash`.
3. Ponovno izvajanje preverjanja in opazovanje, kako ne uspe.
4. Ponovno nedovoljeno spreminjanje, tokrat pa še vnovično podpisovanje s ključem, ki ga je ustvaril napadalec, in vdelava tega ključa v potrdilo.

Pri četrtem koraku se velja ustaviti. Potrdilo je notranje skladno: njegov podpis je pristen glede na njegovo vsebino in ključ, ki ga vsebuje, zato uspešno prestane preverjanje s ključem, ki je v njem. Ne uspe le, ko ga preverimo z dejanskim ključem izdajatelja. Drugi in tretji korak odkrijeta napadalca, ki se ni potrudil s ponovnim podpisovanjem; četrti pa tistega, ki se je.

To je praktični prikaz, da so potrdila odporna proti nedovoljenemu spreminjanju: vsaka sprememba podpisanega polja prekine podpis, če preverjate s ključem, ki ga ni priskrbel napadalec. Sam objekt `signature` ni del podpisanih bajtov, zato mora ključ, ki ga uporabite za preverjanje, izvirati iz drugega vira, ne iz potrdila.

## Povezovanje potrdil za večstopenjske agente

Eno podpisano potrdilo ščiti eno dejanje. Veriga potrdil ščiti zaporedje.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Vsako potrdilo beleži zgoščeno vrednost predhodnega potrdila. Če bi napadalec želel neopazno odstraniti potrdilo 2, bi moral:

- Spremeniti polje `previous_receipt_hash` v potrdilu 3 (s tem bi prekinil podpis potrdila 3) ALI
- Ponarediti nov podpis za spremenjeno potrdilo 3 (za to bi potreboval zasebni ključ agenta).

Če je zasebni ključ v strojnem trezorju ključev in preverjevalci vsako potrdilo preverijo z javnim ključem izdajatelja, pridobljenim neodvisno (iz objavljenega nabora JWK ali pripete konfiguracijske vrednosti), nobenega od napadov ni mogoče izvesti brez zaznave. Objaviti ključ v vsakem potrdilu ni dovolj: napadalec lahko znova podpiše z lastnim ključem in namesto njega vdelá tega, kar je primer `04_resigned_receipt.json`.

Zvezek prikazuje:

1. Ustvarjanje verige treh potrdil.
2. Preverjanje, da se `previous_receipt_hash` vsakega potrdila ujema z dejansko zgoščeno vrednostjo predhodnega potrdila.
3. Nedovoljeno spreminjanje potrdila na sredini in opazovanje, kako se veriga prekine prav na tej točki.

Tako ustvarite revizijsko sled, ki jo lahko zunanji revizor preveri z uporabo svojih
pripetih ključev izdajatelja in kontrolnih točk verige, ne da bi zaupal vaši spremenljivi shrambi dnevnikov.

## Kaj potrdila dokazujejo (in česa ne)

To je najpomembnejši razdelek te lekcije. Potrdila so zmogljiva, vendar je njihova moč omejena.

**Potrdila dokazujejo tri stvari:**

1. **Pripisljivost**: določen ključ je podpisal določen tovor.
2. **Celovitost**: tovor se od podpisa ni spremenil.
3. **Vrstni red znotraj predstavljenega, preverjenega zaporedja**: to potrdilo je povezano s tem predhodnim potrdilom.

**Potrdila NE dokazujejo:**

1. **Pravilnosti**: da je bilo dejanje agenta pravo dejanje. Potrdilo je mogoče enako brezhibno podpisati za napačen odgovor kot za pravilnega.
2. **Skladnosti s pravilnikom**: da je bil pravilnik, naveden v `policy_id`, dejansko ovrednoten ali da bi to dejanje dovolil, če bi ga preverili. Potrdilo beleži, kaj je bilo zatrjevano, ne pa, kaj je bilo uveljavljeno.
3. **Identitete, ki presega ključ**: potrdilo pravi »ta ključ je podpisal to vsebino«. Ne pravi pa »to je odobril ta človek«. Povezava ključa z osebo ali organizacijo zahteva ločeno infrastrukturo identitet (imenik, register javnih ključev itd.).
4. **Resničnosti vhodnih podatkov**: če agent prejme spremenjen poziv in se nanj odzove, potrdilo zvesto zabeleži dejanje. Potrdila so nadaljnji korak po preverjanju vhodnih podatkov, ne pa njegova zamenjava.
5. **Izvedbe ali učinka v resničnem svetu**: potrdilo po klicu zabeleži, kaj naj bi se po navedbah izdajatelja zgodilo. Dokaz, da je bila zahteva sprejeta, ali uskladitev zunanjega učinka zahtevata dokaze dejanskega izvajalca ali ponudniške meje.
6. **Popolnosti**: odsotnost potrdila lahko pomeni, da je bilo dejanje blokirano, izpuščeno, izgubljeno ali da zanj ni bilo vzpostavljeno beleženje. Odsotnost postane dokaz le znotraj overjene zaprte množice.
7. **Zaupanja vrednega časa**: podpisan časovni žig dokazuje, da je podpisnik navedel to vrednost, ne pa, da je bila pravilna. Zaupanja vreden čas zahteva ločen časovni organ ali potrjeno kontrolno točko.

**Ključ v potrdilu ni ključ, s katerim preverjate.** To izhaja iz tretje točke in je tisti primer, ko mora ta razlika spremeniti vašo kodo, ne le vaše razumevanje. `public_key` v zgornjem vzorcu je tam zato, da je primer samostojen. Preverjevalec mu nikoli ne sme zaupati. Vsakdo lahko vzame potrdilo, ga spremeni, podpiše s ključem, ki ga je sam ustvaril, in ta ključ vdelá vanj; rezultat bo povsem uspešno prestal preverjanje glede na samega sebe. To je primer `04_resigned_receipt.json` v `sample_receipts/` in zato `verify_receipt` zgoraj prejme ključ kot argument, namesto da bi ga prebral iz potrdila. Ključ izdajatelja pridobite neodvisno, iz nabora JWK na spodnjem produkcijskem kontrolnem seznamu ali iz drugega sidra, ki ste ga vnaprej pripeli, in preverite z njim. Podpis, preverjen s ključem, ki je prispel v istem ovoju, dokazuje le, da je ovoj notranje skladen.

Ta meja je pomembna iz dveh razlogov:

- Pove vam, za kaj so potrdila uporabna: vedenje agentov postane mogoče revidirati in odporno proti nedovoljenemu spreminjanju, tudi prek organizacijskih meja.
- Pove vam, katere dodatne plasti še potrebujete: preverjanje vhodnih podatkov (lekcija 6), uveljavljanje pravilnikov (na kratko obravnavano spodaj) in infrastrukturo identitet (ni v obsegu te lekcije).

Pogosta napaka je domneva, da »imamo potrdila« pomeni »naše upravljanje je urejeno«. To ne drži. Potrdila so temelj. Upravljanje je sistem, ki ga zgradite na tem temelju.

## Povezovanje podpisa odobritelja z natančnim dejanjem

Tretja točka zgoraj si zasluži svoj razdelek: potrdilo o dejanju pravi »ta ključ je podpisal to vsebino«, nikoli pa »to je odobril človek«. Pri dejanjih z visokim tveganjem (vračila denarja, brisanja, bančna nakazila) lahko ločen podpis odobritelja poveže natančno dejanje. Povezava tega ključa s človekom in preverjanje človekove prisotnosti ostajata ločeni odgovornosti.

Nadaljevalni zvezek `code_samples/human-authorization-receipts.ipynb` doda drugo vrsto potrdila, `human.approval.v1`, v enaki obliki ovoja kot potrdila v tej lekciji (tipiziran tovor, podpisan z Ed25519 na podlagi svojih kanoničnih bajtov JCS, pri čemer je objekt `signature` zunaj podpisanih bajtov). Ključ odobritelja podpiše **celotno kanonično dejanje in njegovo zgoščeno vrednost**; ključ agenta podpiše trditev, ki vsebuje **isto zgoščeno vrednost dejanja** in `parent_approval_ref`, `receipt_hash` odobritve, po enakem dogovoru kot `previous_receipt_hash` v verigi, ki ste jo ustvarili zgoraj. En sam `verify_chain` preveri oba artefakta z uporabo **ločenih pripetih registrov ključev** (ključi odobriteljev proti ključem agentov), zato je pot kode skupna, pristojnosti pa nikoli niso združene.

Lastnost, ki jo to zagotavlja, natančno opisana: *pripeti ključ odobritelja je podpisal točno to
dejanje, ključ agenta pa je pozneje podpisal izjavo z isto zgoščeno vrednostjo dejanja.*
To je koristen dokaz, vendar samo po sebi ne dokazuje, da je bilo dejanje izvedeno. Za
nadzor nad izvedbo je treba natančno odobritev tudi rezervirati in porabiti natanko enkrat na
dejanski meji izvajalca; neznani izidi pri ponudniku morajo ostati neznani, namesto da bi se
slepo znova poskusili. Preizkusne zavrnitve v zvezku preverjajo plast verige potrdil:

- nedovoljeno spreminjanje, zmedeni namestnik, ponarejeni ključi na kateri koli strani in napačno oblikovan vhod;
- **zastarela pristojnost**: podpis, ki je še vedno veljaven, a je vseeno zavrnjen, ker se je različica pravilnika spremenila, je bil ključ odobritelja odstranjen iz pripetega registra ali pa je odobritev potekla pred navedenim časom preverjanja;
- **zamenjava zgoščene vrednosti**: veljavno podpisano potrdilo o dejanju, ki se sklicuje na *resnično* odobritev, vendar ta odobritev zavezuje k *drugemu* kanoničnemu dejanju.

Vsaka napaka povzroči zavrnitev z drugačnim razlogom, zato lahko revizor ob branju zavrnitve ugotovi, ali je pristojnost zastarela ali se je navedeno dejanje spremenilo. Preverjanje je samo za branje in ga je mogoče ponavljati: ne porabi odobritve in ne pokliče ponudnika. Ločen izvajalec potrebuje trajno, atomsko zaščito pred ponovitvijo ter izrecne izide za uspeh, neuspeh in nedoločen izid. Potrdilo o človeški odobritvi je izobraževalna sestava, opredeljena v tej lekciji, ne pa vrsta potrdila, ki jo določa `draft-farley-acta-signed-receipts`.

## Produkcijski viri

Koda Python v tej lekciji je namenoma zelo kratka, da lahko preberete vsako vrstico in natančno razumete, kaj se dogaja. V produkciji imate dve možnosti:

1. **Gradite neposredno na kriptografskih primitivih.** Zgornjih 50 vrstic zadostuje za številne primere uporabe. PyNaCl (Ed25519) in paket `jcs` (kanonični JSON) sta dobro vzdrževani in revidirani knjižnici.

2. **Uporabite produkcijsko knjižnico za potrdila.** Več odprtokodnih projektov uporablja enak vzorec z dodatnimi funkcijami (rotacija ključev, paketno preverjanje, distribucija JWK Set, integracija z mehanizmi pravilnikov):
   - Cevovod podpisovanja uporablja dogovore JCS in signature-scope iz neodvisnega osnutka IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revizija 02). Plosko izobraževalno potrdilo v tej lekciji se razlikuje od ovojnice `{payload, signature}` v osnutku in ni predstavljeno kot skladna implementacija. Osnutek objavlja skupni nabor preizkusov skladnosti ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) za implementacije, ki uporabljajo njegovo žično obliko.
   - Microsoft Agent Governance Toolkit sestavlja potrdila z odločitvami o pravilnikih, ki temeljijo na Cedarju; za primer od začetka do konca si oglejte Tutorial 33 v tem repozitoriju.
   - Paketa `protect-mcp` (npm) in `@veritasacta/verify` (npm) zagotavljata implementacijo podpisovanja potrdil in preverjanja brez povezave, ki temelji na Node.js. Namenjena sta ovijanju katerega koli strežnika MCP z revizijsko sledjo, pri kateri so posegi zaznavni, vključno s potekom, zadržanim za sopodpis, pri katerem začasno ustavljeno dejanje ustvari potrdilo o odobritvi, vezano na izvleček dejanja (v namiznem poteku je podprto z WebAuthn), po enakem vzorcu potrdila o odobritvi kot v zgornjem zvezku o odobritvi s strani človeka.
   - SDK za Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) zagotavlja enak vzorec podpisovanja Ed25519 + JCS v Pythonu z integracijami za LangChain in CrewAI, vključno z objavljenimi testnimi vektorji za navzkrižno preverjanje in preslikavo skladnosti, prispevano prek [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** zagotavlja dopolnilno plast za uveljavljanje natančnega dejanja: potrdila o odobritvi, ki jih je mogoče preveriti brez povezave, vnaprej določeno pooblastilo WebAuthn ali kvoruma, enkratno porabo na meji izvajalnika in izrecno pot za nedoločen izid. Njegovi prilagojevalniki ogrodij obravnavajo potrdilo kot nujen dokaz, ne pa kot dokaz, da je prišlo do zunanjega učinka.

Odločitev med lastno implementacijo in uporabo knjižnice je podobna odločitvi med pisanjem lastne knjižnice JWT in uporabo preizkušene knjižnice: oboje je smiselno; knjižnica prihrani čas in zmanjša obseg revizije; pristop od začetka pa vas prisili, da razumete vsak primitiv. Ta lekcija uči pristop od začetka, da boste imeli podlago za obe možnosti.

## Preverjanje znanja

Preden nadaljujete s praktično vajo, preverite svoje razumevanje.

**1. Potrdilo je podpisano z agentovim zasebnim ključem Ed25519. Revizor ima samo javni ključ. Ali lahko revizor potrdilo preveri brez povezave?**

<details>
<summary>Odgovor</summary>

Da, za kriptografsko preverjanje sta potrebna le javni ključ in podpisani bajti. Revizor
mora še vedno pridobiti in določiti sprejeti javni ključ neodvisno od potrdila.
Ko je ta konfiguracija zaupanja vzpostavljena, omrežni klic ni potreben.
</details>

**2. Napadalec spremeni polje `policy_id` v potrdilu, da bi trdil, da je zanj veljal bolj permisiven pravilnik. Podpis je bil ustvarjen nad izvirnim vsebnikom. Kaj se zgodi med preverjanjem?**

<details>
<summary>Odgovor</summary>

Preverjanje ne uspe. Podpis je bil izračunan nad kanoničnimi bajti izvirnega vsebnika; sprememba katerega koli polja vsebnika te bajte spremeni, zaradi česar podpis ni veljaven. Napadalec bi moral za ustvarjanje novega veljavnega podpisa imeti zasebni ključ, ki pa ga nima.
</details>

**3. Zakaj potrdilo vključuje `tool_args_hash` in `result_hash`, namesto surovih argumentov in rezultata?**

<details>
<summary>Odgovor</summary>

Dva razloga. Prvič, potrdilo bo morda treba arhivirati ali prenašati v okoljih, kjer je uhajanje surove vsebine (osebno določljivi podatki, poslovni podatki) težava. Zgoščevanje ohrani potrdilo majhno, vsebina pa ostane zasebna; revizor preveri, ali se izvleček ujema z ločeno shranjeno kopijo dejanske vsebine. Drugič, izvlečki imajo določeno velikost; velikost potrdila z izvlečki je omejena ne glede na velikost vhodov in izhodov.
</details>

**4. Polje `previous_receipt_hash` poveže vsako potrdilo z njegovim predhodnikom. Če napadalec tiho izbriše potrdilo iz sredine verige, kaj postane neveljavno?**

<details>
<summary>Odgovor</summary>

Vsako potrdilo, ki je sledilo izbrisanemu. Njihova polja `previous_receipt_hash` se ne ujemajo več z dejansko verigo (ker potrdilo, na katero so se sklicevala, ne obstaja več ali pa veriga zdaj kaže na drugega predhodnika). Da bi prikril izbris, bi moral napadalec znova podpisati vsa poznejša potrdila, za kar potrebuje zasebni ključ izdajatelja. Ponovni podpis s katerim koli drugim ključem ne uspe pri preverjanju z uporabo ključa izdajatelja.
</details>

**5. Potrdilo se uspešno preveri. Ali to dokazuje, da je bilo agentovo dejanje pravilno, utemeljeno ali skladno s pravilnikom?**

<details>
<summary>Odgovor</summary>

Ne. Ob vnaprej določenem ključu in kontekstu verige veljavno potrdilo dokazuje pripisljivost podpisa,
celovitost vsebine in povezavo s predstavljenim predhodnikom. NE dokazuje, da je bilo
dejanje pravilno ali izvedeno, da je bil pravilnik ovrednoten, da je časovni žig
zaupanja vreden ali da je nabor zapisov popoln. To je najpomembnejša omejitev v tej lekciji.
</details>

## Praktična vaja

Odprite `code_samples/18-signed-receipts.ipynb` in dokončajte vse štiri razdelke:

1. **Razdelek 1**: Podpišite svoje prvo potrdilo in ga preverite.
2. **Razdelek 2**: Spremenite potrdilo in opazujte, kako preverjanje ne uspe.
3. **Razdelek 3**: Sestavite verigo treh potrdil in preverite celovitost verige.
4. **Razdelek 4**: Uporabite vzorec za agenta, zgrajenega z Microsoft Agent Framework: ovijte klic orodja v podpisovanje potrdil, nato pa potrdilo preverite neodvisno.

**Dodatni izziv 1:** razširite shemo potrdila z dodatnim poljem po lastni izbiri (na primer ID-jem zahteve za sledenje), posodobite kanonično logiko podpisovanja, da ga bo vključevala, in preverite, ali je potrdilo še vedno mogoče pravilno serializirati in preveriti. Nato po podpisu spremenite polje in preverite, ali preverjanje ne uspe. Tako boste bolje razumeli, kako vsak bajt kanoničnega kodiranja prispeva k podpisu.

**Dodatni izziv 2:** združite izvlečka SHA-256 dveh svojih potrdil (njuna kanonična bajta združite v determinističnem vrstnem redu) in dobljeni izvleček pred podpisom vdelajte kot novo polje v tretje potrdilo. Preverite, ali je vsa tri potrdila še vedno mogoče pravilno serializirati in preveriti. Pravkar ste izdelali dokaz vključitve v enem koraku: vsak, ki ima tretje potrdilo, lahko dokaže, da sta prvi dve potrdili obstajali v času njegovega podpisa, ne da bi razkril njuno vsebino. To je vzorec, ki ga v večjem obsegu uporabljajo potrdila s selektivnim razkritjem (zaveze Merkle, RFC 6962).

## Zaključek

Kriptografska potrdila AI-agentom zagotavljajo revizijsko sled, ki je:

- **Neodvisno preverljiva ob vnaprej določenem zaupanju**: stranka s sprejetimi javnimi ključi in podpisanimi bajti lahko potrdilo preveri brez odvisnosti od storitve.
- **Zaznavno spremenjena**: vsaka sprememba razveljavi podpis.
- **Prenosljiva**: potrdilo je majhna datoteka JSON; mogoče ga je arhivirati, prenašati in preverjati kjer koli.
- **Usklajena s standardi**: temelji na Ed25519 (RFC 8032), JCS (RFC 8785) in SHA-256, široko uporabljenih primitivih.

Niso nadomestilo za preverjanje vhodnih podatkov, uveljavljanje pravilnikov, sprejemanje pri izvajalniku,
dokaze o izidu, nadzor popolnosti ali infrastrukturo identitete. So temelj
za te plasti. V reguliranih potekih dela ali potekih dela med več organizacijami potrdila omogočajo
neodvisno preverjanje konkretnih izjav izdajatelja v skladu z revizorjevo lastno konfiguracijo zaupanja.

Najpomembnejše sporočilo: potrdila dokazujejo, da je določen ključ podpisal določeno
vsebino. Priložen časovni žig je izjava podpisnika, razen če je čas posebej potrjen. Potrdilo
ne dokazuje, da je bila njegova vsebina resnična, da je bilo dejanje izvedeno ali da je
nabor zapisov popoln. Te razlike imejte vedno jasno v mislih.

## Kontrolni seznam za produkcijo

Ko boste pripravljeni, da od te lekcije preidete k uvajanju agentov, ki podpisujejo potrdila, v resničnem okolju:

- [ ] **Premaknite ključ za podpisovanje z razvijalčevega prenosnika.** Uporabite Azure Key Vault, AWS KMS ali strojni varnostni modul. Zasebni ključ, s katerim podpisujete potrdila, ne sme nikoli biti v sistemu za nadzor različic ali v navadnem besedilu na aplikacijskih računalnikih.
- [ ] **Vzpostavite zaupanje v ključe za preverjanje.** Objavite ključe prek JWK Set ali registra, nato pa naj odvisne stranke določijo sprejeto identiteto izdajatelja, nabor ključev in pravilnik rotacije zunaj posameznih potrdil. Sam ključ, vdelan v potrdilo, ni sidro zaupanja.
- [ ] **Zasidrajte verigo zunaj sistema.** Občasno zapišite najnovejši izvleček glave verige v dnevnik preglednosti (Sigstore Rekor, časovni žigovni organ RFC 3161 ali drug interni sistem), da lahko zunanja stranka potrdi »ta veriga je obstajala ob tem času«.
- [ ] **Potrdila shranjujte nespremenljivo.** Shranjevanje objektov samo z dodajanjem (Azure Storage s pravilniki nespremenljivosti, AWS S3 Object Lock) preprečuje, da bi notranji uporabnik prepisal zgodovino na ravni shrambe.
- [ ] **Določite obdobje hranjenja.** Številni režimi skladnosti zahtevajo večletno hranjenje. Načrtujte rast števila potrdil (vsako potrdilo je veliko približno 500 bajtov; agent, ki izvede 10K klicev na dan, ustvari približno 1.8 GB na leto).
- [ ] **Dokumentirajte, česa potrdila ne pokrivajo.** Potrdila dokazujejo pripisljivost, celovitost in vrstni red. Vaš operativni priročnik mora izrecno navesti, kateri dodatni nadzorni ukrepi (preverjanje vhodnih podatkov, uveljavljanje pravilnikov, omejevanje hitrosti, infrastruktura identitete) so del vašega pristopa k upravljanju poleg potrdil.

### Imate še vprašanja o zaščiti AI-agentov?

Pridružite se strežniku [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord), spoznajte druge udeležence, udeležite se uradnih ur in dobite odgovore na vprašanja o AI-agentih.

## Kaj sledi tej lekciji

Ta lekcija obravnava podpisovanje posameznega potrdila in zaporedja, povezana z izvlečki. Isti primitivi se sestavljajo v več naprednejših vzorcev, na katere lahko naletite, ko vaš pristop k upravljanju dozori:

- **Selektivno razkritje.** Ko so polja potrdila zavezana neodvisno (drevo Merkle v slogu RFC 6962), lahko posamezna polja razkrijete določenim revizorjem in dokažete, da so ostala nespremenjena, ne da bi jih razkrili. Uporabno, kadar mora isto potrdilo zadostiti celoviti reviziji (ki zahteva popolnost) in predpisom o zmanjševanju količine podatkov, kot je GDPR (po katerih mora revizor videti čim manj podatkov).
- **Preklic potrdila.** Če je ključ za podpisovanje ogrožen, potrebujete način, da vsa potrdila, podpisana s tem ključem, od določenega trenutka naprej označite kot nezaupanja vredna. Običajni vzorci: kratkotrajni ključi za podpisovanje in objavljen seznam preklicanih ključev ali dnevnik preglednosti z vnosi o preklicih.
- **Dvostranska potrdila / potrdila z deljenim podpisom.** Nekatere implementacije razdelijo podpisani vsebnik na polovici pred izvedbo (`authorization_*`) in po izvedbi (`result_*`) z neodvisnima podpisoma. To je uporabno, kadar odločitev o pooblastilu in opaženi rezultat ustvarijo različni akterji ali ob različnem času. Ta vzorec se aditivno nadgradi na obliko potrdila, predstavljeno v tej lekciji.
- **Sestavljanje vsebnika.** Potrdilo zapečati poljubne bajte, ki jih vstavite v `result_hash`. Vsebniki v resničnem svetu so pogosto bogatejši od rezultata posameznega klica orodja: predhodno razmišljanje pred odločitvijo (napoved modela, obravnavane možnosti, dokazi in njihova popolnost, profil tveganja, veriga odgovornosti, izid preverjanja) je lahko v celoti vključeno v vsebnik in zapečateno z enim potrdilom. Tako oblika potrdila ostane minimalistična, sheme vsebnikov pa se lahko razvijajo za posamezne domene.
- **Skladnost med implementacijami.** Več neodvisnih implementacij iste oblike potrdila (Python, TypeScript, Rust, Go) se navzkrižno preverja z uporabo skupnih testnih vektorjev. Če izdelate lastno implementacijo, preverjanje glede na objavljene vektorje potrdi združljivost žične oblike.
- **Prehod na postkvantno kriptografijo.** Ed25519 se danes široko uporablja, vendar ni odporen proti kvantnim računalnikom. Sama oznaka `alg` ne pomeni prehoda: profil mora določiti kodiranje ključev ML-DSA, kanonične podpisane bajte, preverjanje, pravilnik za odvisne stranke, odpornost proti znižanju ravni varnosti in semantiko prehoda. Pred trditvami o združljivosti načrtujte in preizkusite prehod z dvojnim podpisom glede na skupne testne vektorje.

## Dodatni viri

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Osnutek IETF Internet-Draft: Podpisana potrdila o odločitvah za nadzor dostopa med računalniki</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odgovorna umetna inteligenca za Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: algoritem digitalnega podpisa Edwards-Curve (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: shema kanonikalizacije JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: preglednost potrdil</a> (konstrukcija drevesa Merkle, ki jo uporabljajo potrdila s selektivnim razkritjem)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Potrdila o odločitvah, preverljiva brez povezave</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testni vektorji za preverjanje skladnosti med implementacijami</a> za obliko potrdila, uporabljeno v tej lekciji (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentacija PyNaCl</a> (Ed25519 v Pythonu)

## Prejšnja lekcija

[Ustvarjanje lokalnih agentov umetne inteligence](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->