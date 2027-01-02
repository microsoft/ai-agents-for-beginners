[Oglejte si videoposnetek lekcije: Zaščita agentov UI z uporabo kriptografskih potrdil](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Videoposnetek lekcije in sličico bo po združitvi dodala Microsoftova vsebinska ekipa, po vzoru lekcije 14 / in 15.)_

# Zaščita agentov UI z uporabo kriptografskih potrdil

## Uvod

V tej lekciji bomo obravnavali:

- Zakaj so revizijske sledi za agente UI pomembne za skladnost, odpravljanje napak in zaupanje.
- Kaj je kriptografsko potrdilo in kako se razlikuje od nepodpisanega vnosa v dnevniku.
- Kako v čistem Pythonu ustvariti podpisano potrdilo za klic orodja agenta.
- Kako potrdilo preveriti brez povezave in zaznati nedovoljeno spreminjanje.
- Kako povezati potrdila v verigo, tako da odstranitev ali sprememba vrstnega reda katerega koli od njih prekine verigo.
- Kaj potrdila dokazujejo in česa izrecno ne dokazujejo.

## Cilji učenja

Po koncu te lekcije boste znali:

- prepoznati načine odpovedi, zaradi katerih je kriptografsko dokazovanje izvora dejanj agenta potrebno.
- ustvariti potrdilo s podpisom Ed25519 nad kanoničnim tovorom JSON.
- neodvisno preveriti potrdilo samo z javnim ključem podpisnika.
- zaznati nedovoljeno spreminjanje tako, da ponovno preverite spremenjeno potrdilo.
- ustvariti zgoščevalno povezano zaporedje potrdil in pojasniti, zakaj je veriga pomembna.
- prepoznati mejo med tem, kar potrdila dokazujejo (pripisljivost, celovitost, vrstni red) in tem, česar ne dokazujejo (pravilnost dejanja, ustreznost pravilnika).

## Težava: revizijska sled vašega agenta

Predstavljajte si, da ste za Contoso Travel uvedli agenta UI. Agent bere zahteve strank, pokliče API za lete, da poišče možnosti, in v imenu stranke rezervira sedeže. V preteklem četrtletju je agent obdelal 50.000 rezervacij.

Danes pride revizor. Zastavi preprosto vprašanje: »Pokažite mi, kaj je naredil vaš agent.«

Predate mu datoteke dnevnikov. Revizor jih pogleda in zastavi težje vprašanje: »Kako vem, da ti dnevniki niso bili urejeni?«

To je težava revizijske sledi. Večina uvedb agentov se danes zanaša na:

- **Dnevnike aplikacije**: ki jih zapiše sam agent in jih lahko ureja vsakdo z dostopom do datotečnega sistema.
- **Storitve beleženja v oblaku**: ki na ravni platforme zaznajo nedovoljeno spreminjanje, vendar le, če revizor zaupa upravljavcu platforme.
- **Dnevnike transakcij podatkovne zbirke**: ki so primerni za spremembe podatkovne zbirke, ne pa za poljubne klice orodij.

Nobena od teh možnosti ne more odgovoriti na revizorjevo vprašanje, ne da bi od njega zahtevala zaupanje v nekoga (vas, vašega ponudnika oblaka, ponudnika podatkovne zbirke). Za interno uporabo je takšno zaupanje pogosto sprejemljivo. Pri reguliranih delovnih obremenitvah (v financah, zdravstvu in vsem, za kar velja akt EU o UI)pa ni.

Kriptografska potrdila omejijo to težavo, saj ustvarijo podpisano izjavo, ki jo je mogoče neodvisno
preveriti. Revizor še vedno potrebuje razlog zunaj same izjave, da zaupa podpisnemu ključu in
komponenti, ki je izjavo ustvarila. Vdelani ključ dokazuje notranjo skladnost,
ne pa identitete izdajatelja ali mesta uveljavljanja pravil.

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

Pomembne so tri lastnosti:

1. **Podpis**. Potrdilo podpiše prehod agenta z zasebnim ključem Ed25519. Vsakdo, ki ima ustrezni javni ključ, lahko podpis preveri brez povezave. Stranka, ki se zanaša na potrdilo, mora ta ključ vnaprej določiti ali ga pridobiti iz zaupanja vrednega registra zunaj potrdila. Nedovoljena sprememba katerega koli podpisanega polja razveljavi podpis.

2. **Kanonično kodiranje**. Pred podpisom je potrdilo serializirano z uporabo sheme kanonikalizacije JSON (JCS, RFC 8785). Tako zagotovimo, da dve izvedbi, ki ustvarita isto logično potrdilo, ustvarita enak izhod po bajtih. Brez kanonikalizacije bi različni serializatorji JSON ustvarili različna podpisa za isto vsebino.

3. **Zgoščevalno povezovanje**. Polje `previous_receipt_hash` poveže vsako potrdilo s predhodnim. Odstranitev ali sprememba vrstnega reda potrdila prekine predloženo zaporedje. Zaznavanje skrajšanja ali preoblikovanja, ki ga nadzoruje podpisnik, zahteva tudi vnaprej določen trenutni vrh verige, neodvisno overjeno kontrolno točko ali overjeno zavezo za zaprto množico.

Te lastnosti skupaj zagotavljajo tri jamstva:

- **Pripisljivost ključu**: ta ključ je podpisal to vsebino. Organizacijska ali človeška identiteta zahteva zaupanja vredno povezavo s ključem.
- **Celovitost**: vsebina se od podpisa ni spremenila.
- **Vrstni red v preverjenem zaporedju**: to potrdilo se povezuje s tem predhodnikom.

## Ustvarjanje potrdila v Pythonu

Za ustvarjanje potrdila ne potrebujete posebne knjižnice. Kriptografski primitivi so široko dostopni, logika pa obsega le nekaj deset vrstic kode Python.

Praktične vaje v `code_samples/18-signed-receipts.ipynb` vas vodijo skozi celoten postopek. Z izvorno kodo nadzorovani `code_samples/18-signed-receipts.execution-receipt.json` zapis beleži natančno zgoščeno vrednost zvezka, okolje Python, število celic in preverjanja iz zadnjega čistega izvajanja, ne da bi spremenil shranjene rezultate lekcije. Povzetek:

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

To je celoten postopek podpisovanja. Vaje v zvezku vas vodijo skozi vsak korak.

## Preverjanje potrdila in zaznavanje nedovoljenih sprememb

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

Ta funkcija prejme potrdilo in javni ključ izdajatelja ter vrne `True` če je podpis veljaven, in `False` sicer, tudi če je vhod nepravilen. Ne potrebuje omrežnega klica ali storitve za preverjanje: ko imate ključ izdajatelja, preverjanje poteka v celoti lokalno in brez povezave. Vendar še vedno potrebujete ta ključ, pridobljen od drugod in ne iz samega potrdila.

Za prikaz zaznavanja nedovoljenih sprememb zvezek vodi skozi naslednje korake:

1. Ustvarjanje veljavnega potrdila in potrditev, da ga je mogoče preveriti.
2. Sprememba enega bajta polja `tool_args_hash` .
3. Ponovno preverjanje, pri katerem preverjanje spodleti.
4. Ponovno nedovoljeno spreminjanje, tokrat pa tudi ponovni podpis s ključem, ki ga je ustvaril napadalec, in vdelava tega ključa v potrdilo.

Pri četrtem koraku se je vredno ustaviti. Potrdilo je notranje skladno: njegov podpis je pristen za njegovo vsebino in ključ, ki ga vsebuje, zato ga je mogoče preveriti s ključem, ki je v njem. Preverjanje spodleti le, če ga preverimo z dejanskim ključem izdajatelja. Drugi in tretji korak odkrijeta napadalca, ki se ni potrudil znova podpisati; četrti korak odkrije tistega, ki se je.

To je praktičen prikaz, da je pri potrdilih mogoče zaznati nedovoljene spremembe: vsaka sprememba podpisanega polja prekine podpis, če preverjanje opravite s ključem, ki ga napadalec ni priskrbel. Sam objekt `signature` je zunaj podpisanih bajtov, zato mora ključ, s katerim preverjate, izvirati od drugod in ne iz potrdila.

## Povezovanje potrdil pri agentih z več koraki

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

Vsako potrdilo beleži zgoščeno vrednost predhodnega potrdila. Da bi napadalec neopazno odstranil potrdilo 2, bi moral:

- spremeniti polje `previous_receipt_hash` v potrdilu 3 (in s tem prekiniti podpis potrdila 3)ALI
- ustvariti nov podpis za spremenjeno potrdilo 3 (za kar bi potreboval zasebni ključ agenta).

Če je zasebni ključ v strojnem trezorju ključev in preverjevalci vsako potrdilo preverijo z javnim ključem izdajatelja, ki so ga pridobili neodvisno (na primer iz objavljenega nabora JWK ali iz vnaprej določenega konfiguracijskega parametra), nobenega od napadov ni mogoče izvesti brez zaznave. Objava ključa v vsakem potrdilu ne zadostuje: napadalec lahko znova podpiše z lastnim ključem in namesto tega vdelá tega; v tem primeru gre za ponaredek `04_resigned_receipt.json`.

Zvezek vodi skozi naslednje korake:

1. Ustvarjanje verige treh potrdil.
2. Preverjanje, da se zgoščena vrednost vsakega potrdila `previous_receipt_hash` ujema z dejansko zgoščeno vrednostjo predhodnega potrdila.
3. Nedovoljeno spreminjanje potrdila na sredini in opazovanje, kako se veriga prekine prav na tej točki.

Tako ustvarite revizijsko sled, ki jo lahko zunanji revizor preveri z uporabo svojih
vnaprej določenih ključev izdajateljev in kontrolnih točk verige, ne da bi zaupal vašemu spremenljivemu skladišču dnevnikov.

## Kaj potrdila dokazujejo (in česa ne dokazujejo)

To je najpomembnejši razdelek te lekcije. Potrdila so zmogljiva, vendar imajo omejen doseg.

**Potrdila dokazujejo tri stvari:**

1. **Pripisljivost**: določen ključ je podpisal določen tovor.
2. **Celovitost**: tovor se od podpisa ni spremenil.
3. **Vrstni red v predloženem preverjenem zaporedju**: to potrdilo se povezuje s tem predhodnikom.

**Potrdila NE dokazujejo:**

1. **Pravilnosti**: da je bilo dejanje agenta pravilno. Potrdilo je mogoče enako brezhibno podpisati za napačen kot za pravilen odgovor.
2. **Skladnosti s pravilnikom**: da je bil pravilnik, naveden v `policy_id` dejansko ovrednoten ali da bi to dejanje dovolil, če bi ga preverili. Potrdilo beleži, kaj je bilo zatrjevano, ne pa tega, kaj je bilo uveljavljeno.
3. **Identitete, ki presega ključ**: potrdilo pravi »ta ključ je podpisal to vsebino«. Ne pravi pa »ta človek je to odobril«. Povezava ključa z osebo ali organizacijo zahteva ločeno infrastrukturo identitet (na primer imenik, register javnih ključev itd.).
4. **Resničnosti vhodnih podatkov**: če agent prejme spremenjen poziv in na njegovi podlagi ukrepa, potrdilo zvesto zabeleži dejanje. Potrdila so odvisna od preverjanja vhodnih podatkov, ne nadomeščajo ga.
5. **Izvedbe ali učinka v resničnem svetu**: potrdilo po klicu beleži, kaj njegov izdajatelj trdi, da se je zgodilo. Dokazovanje sprejema ali uskladitev zunanjega učinka zahteva dokaze dejanskega izvajalca ali ponudnika.
6. **Popolnosti**: odsotno potrdilo lahko pomeni, da je bilo dejanje blokirano, izpuščeno, izgubljeno ali da beleženje ni bilo uvedeno. Odsotnost postane dokaz le znotraj overjene zaprte množice.
7. **Zaupanja vrednega časa**: podpisan časovni žig dokazuje, da je podpisnik navedel to vrednost, ne pa, da je bila pravilna. Zaupanja vreden čas zahteva ločen časovni organ ali overjeno kontrolno točko.

**Ključ v potrdilu ni ključ, s katerim preverjate.** To izhaja iz 3. točke in je eno mesto, kjer mora ta razlika spremeniti vašo kodo, ne le vašega razumevanja. Vzorec `public_key` zgoraj vsebuje ključ, da je primer samozadosten. Preverjevalnik mu nikoli ne sme zaupati. Vsakdo lahko vzame potrdilo, ga spremeni, podpiše s ključem, ki ga je sam ustvaril, in vanj vdelá ta ključ; rezultat se bo z njim popolnoma pravilno preveril. To je ponaredek `04_resigned_receipt.json` v `sample_receipts/`in zato `verify_receipt` zgoraj kot argument prejme ključ, namesto da bi ga prebral iz potrdila. Ključ izdajatelja pridobite neodvisno, iz nabora JWK na spodnjem produkcijskem kontrolnem seznamu ali iz drugega zaupanja vrednega vira, ki ste ga določili vnaprej, in preverjanje opravite z njim. Podpis, preverjen s ključem, ki je prispel v isti ovojnici, dokazuje le, da je ovojnica notranje skladna.

Ta meja je pomembna iz dveh razlogov:

- Pokaže vam, za kaj so potrdila uporabna: za preverljivost vedenja agenta in zaznavanje nedovoljenih sprememb, tudi prek organizacijskih meja.
- Pokaže vam, katere dodatne plasti še potrebujete: preverjanje vhodnih podatkov (lekcija 6), uveljavljanje pravilnikov (na kratko obravnavano spodaj)in infrastrukturo identitet (zunaj obsega te lekcije).

Pogosta napaka je domneva, da »imamo potrdila« pomeni »naše delovanje je upravljano«. To ne drži. Potrdila so temelj. Upravljanje je sistem, ki ga zgradite na njem.

## Povezovanje podpisa odobritelja z natančnim dejanjem

Zasluži si, da 3. točko obravnavamo v svojem razdelku: potrdilo o dejanju pravi »ta ključ je podpisal to vsebino«, nikoli pa »človek je to odobril«. Pri dejanjih z visokim tveganjem (vračilih denarja, brisanjih, bančnih nakazilih), lahko ločen podpis odobritelja poveže natančno dejanje z odobritvijo. Povezava tega ključa s človekom in preverjanje njegove prisotnosti sta ločeni odgovornosti.

Nadaljevalni zvezek `code_samples/human-authorization-receipts.ipynb` doda drugo vrsto potrdila, `human.approval.v1`, v enaki obliki ovojnice kot potrdila v lekciji (tipiziran tovor, podpisan z Ed25519 nad njegovimi kanoničnimi bajti JCS, pri čemer je objekt `signature` zunaj podpisanih bajtov). Ključ odobritelja podpiše **celotno kanonično dejanje in njegovo zgoščeno vrednost**; ključ agenta podpiše trditev, ki vsebuje **isto zgoščeno vrednost dejanja** in `parent_approval_ref`, pri čemer je `receipt_hash` odobritve enak kot pri `previous_receipt_hash` v verigi, ki ste jo ustvarili zgoraj. En `verify_chain` preveri oba artefakta z uporabo **ločeno vnaprej določenih registrov ključev** (ključev odobriteljev v primerjavi s ključi agentov), zato je pot kode skupna, pristojnosti pa nikoli niso združene.

Skrbno opisana lastnost, ki jo to zagotavlja: *vnaprej določeni ključ odobritelja je podpisal točno to
dejanje, ključ agenta pa je pozneje podpisal izjavo z isto zgoščeno vrednostjo dejanja.*
To je uporaben dokaz, vendar samo po sebi ne dokazuje, da je bilo dejanje izvedeno. Za
nadzor izvedbe je treba natančno odobritev tudi rezervirati in porabiti samo enkrat na
meji dejanskega izvajalca; neznani izidi ponudnika morajo ostati neznani in se ne smejo
slepo znova poskusiti. Preskusni primeri zavrnitev v zvezku preverjajo plast verige potrdil:

- nedovoljeno spreminjanje, zamenjavo vlog posrednika, ponarejene ključe na obeh straneh in nepravilen vhod;
- **zastarela pristojnost**: podpis, ki se še vedno uspešno preveri, vendar je kljub temu zavrnjen, ker se je spremenila različica pravilnika, ker je bil ključ odobritelja odstranjen iz vnaprej določenega registra ali ker je odobritev potekla pred navedenim časom preverjanja;
- **zamenjava zgoščene vrednosti**: veljavno podpisano potrdilo o dejanju, ki kaže na *resnično* odobritev, ki pa velja za *drugačno* kanonično dejanje.

Vsaka napaka povzroči zavrnitev z različnim razlogom, zato lahko revizor iz zavrnitve razbere, ali je pristojnost zastarela ali se je zatrjevano dejanje spremenilo. Preverjanje je samo za branje in ga je mogoče ponavljati: odobritve ne porabi in ne pokliče ponudnika. Ločen izvajalec potrebuje trajno, atomsko zaščito pred ponovitvami ter izrecne izide za uspeh, neuspeh in nedoločen rezultat. Potrdilo o človeški odobritvi je poučna kombinacija, opredeljena v tej lekciji, ne pa vrsta potrdila, določena v `draft-farley-acta-signed-receipts`.

## Produkcijski viri

Koda Python v tej lekciji je namenoma zelo kratka, da lahko preberete vsako vrstico in natančno razumete, kaj se dogaja. V produkciji imate dve možnosti:

1. **Gradite neposredno na kriptografskih primitivih.** Zgornjih 50 vrstic zadostuje za številne primere uporabe. PyNaCl (Ed25519) in `jcs` paket (kanonični JSON) sta dobro vzdrževani in revidirani knjižnici.

2. **Uporabite produkcijsko knjižnico za potrdila.** Več odprtokodnih projektov izvaja isti vzorec z dodatnimi funkcijami (rotacija ključev, paketno preverjanje, distribucija JWK Set, integracija z mehanizmi pravilnikov):
   - Cevovod za podpisovanje uporablja konvencije JCS in obsega podpisa iz neodvisnega osnutka IETF za internet ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revizija 02). Izobraževalno potrdilo v tej lekciji ima preprosto strukturo in se razlikuje od ovojnice v osnutku; ne predstavljamo ga kot skladne izvedbe. Osnutek objavlja skupni nabor testov skladnosti `{payload, signature}` ter ni predstavljena kot skladna izvedba. Osnutek objavlja skupni nabor testov skladnosti ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) za izvedbe, ki ciljajo na njegov žični format.
   - Microsoft Agent Governance Toolkit povezuje potrdila z odločitvami pravilnikov, ki temeljijo na Cedarju; za primer od začetka do konca glejte Tutorial 33 v tem repozitoriju.
   - Paket `protect-mcp` (npm) in `@veritasacta/verify` (npm) zagotavljata izvedbo podpisovanja potrdil in preverjanja brez povezave na osnovi Node.js, namenjeno ovijanju poljubnega strežnika MCP s sledjo revizije, odporno proti nedovoljenim spremembam, vključno s potekom, ki čaka na sopodpis, pri katerem začasno zaustavljeno dejanje odda potrdilo o odobritvi, vezano na zgoščeno vrednost dejanja (v namiznem poteku, podprtem z WebAuthn), kar je enak vzorec potrdila o odobritvi kot v zgornjem zvezku o človeški avtorizaciji.
   - SDK **[nobulex](https://github.com/arian-gogani/nobulex)** za Python (`pip install nobulex`) zagotavlja enak vzorec podpisovanja Ed25519 + JCS v Pythonu z integracijami LangChain in CrewAI, vključno z objavljenimi testnimi vektorji za navzkrižno preverjanje in preslikavo skladnosti, prispevano prek [zahteve za vključitev v OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protokol EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** zagotavlja dopolnilno plast uveljavljanja za natančno določena dejanja: potrdila o odobritvi, ki jih je mogoče preveriti brez povezave, pripeto avtoriteto WebAuthn ali kvoruma, enkratno porabo na meji izvrševalnika in izrecno pot za nedoločen izid. Njegovi adapterji za ogrodja potrdilo obravnavajo kot nujen dokaz, ne pa kot dokaz, da je prišlo do zunanjega učinka.

Odločitev med lastno izdelavo in uporabo knjižnice je podobna odločitvi med pisanjem lastne knjižnice JWT in uporabo preizkušene: oboje je smiselno; knjižnica prihrani čas in zmanjša obseg revizije, pristop od začetka pa vas prisili, da razumete vsak primitiv. Ta lekcija uči pristop od začetka, da boste imeli temelje za katero koli možnost.

## Preverjanje znanja

Pred praktično vajo preverite svoje razumevanje.

**1. Potrdilo je podpisano z agentovim zasebnim ključem Ed25519. Revizor ima samo javni ključ. Ali lahko revizor potrdilo preveri brez povezave?**

<details>
<summary>Odgovor</summary>

Da, za kriptografsko preverjanje potrebujete le javni ključ in podpisane bajte. Revizor
mora še vedno pridobiti in pripeti sprejeti javni ključ neodvisno od potrdila.
Ko je ta konfiguracija zaupanja vzpostavljena, omrežni klic ni potreben.
</details>

**2. Napadalec spremeni polje `policy_id` potrdila, da bi trdil, da zanj velja pravilnik z manj omejitvami. Podpis je bil izračunan nad prvotnim koristnim tovorom. Kaj se zgodi med preverjanjem?**

<details>
<summary>Odgovor</summary>

Preverjanje ne uspe. Podpis je bil izračunan nad kanoničnimi bajti prvotnega koristnega tovora; vsaka sprememba polja koristnega tovora te bajte spremeni, zato podpis postane neveljaven. Napadalec bi za nov veljaven podpis potreboval zasebni ključ, ki pa ga nima.
</details>

**3. Zakaj potrdilo vsebuje polji `tool_args_hash` in `result_hash` namesto surovih argumentov in rezultata?**

<details>
<summary>Odgovor</summary>

Dva razloga. Prvič, potrdilo bo morda treba arhivirati ali posredovati v okoljih, kjer razkritje surove vsebine (osebni podatki, poslovni podatki) predstavlja težavo. Zgoščevanje ohranja majhnost potrdila in zasebnost vsebine; revizor preveri, ali se zgoščena vrednost ujema z ločeno shranjeno kopijo dejanske vsebine. Drugič, zgoščene vrednosti imajo določeno dolžino, zato je velikost potrdila z zgoščenimi vrednostmi omejena ne glede na velikost vhodov in izhodov.
</details>

**4. Polje `previous_receipt_hash` poveže vsako potrdilo z njegovim predhodnikom. Če napadalec neopazno izbriše potrdilo iz sredine verige, kaj postane neveljavno?**

<details>
<summary>Odgovor</summary>

Vsako potrdilo, izdano po izbrisanem. Njihova polja `previous_receipt_hash` se ne ujemajo več z dejansko verigo (ker potrdilo, na katero so se sklicevala, ne obstaja več ali ker veriga zdaj kaže na drugega predhodnika). Da bi prikril izbris, bi moral napadalec znova podpisati vsa poznejša potrdila, za kar bi potreboval zasebni ključ izdajatelja. Ponovni podpis s katerim koli drugim ključem pri preverjanju z izdajateljevim ključem ne uspe.
</details>

**5. Potrdilo je uspešno preverjeno. Ali to dokazuje, da je bilo agentovo dejanje pravilno, utemeljeno ali skladno s pravilnikom?**

<details>
<summary>Odgovor</summary>

Ne. Ob pripetem ključu in kontekstu verige veljavno potrdilo dokazuje pripis podpisa,
celovitost vsebine in povezavo s predloženim predhodnikom. NE dokazuje pa, da je bilo
dejanje pravilno ali izvedeno, da je bil pravilnik ovrednoten, da je časovni žig
zaupanja vreden ali da je nabor zapisov popoln. To je najpomembnejša omejitev v tej lekciji.
</details>

## Praktična vaja

Odprite `code_samples/18-signed-receipts.ipynb` in dokončajte vse štiri razdelke:

1. **Razdelek 1**: Podpišite svoje prvo potrdilo in ga preverite.
2. **Razdelek 2**: Spremenite potrdilo in opazujte, kako preverjanje ne uspe.
3. **Razdelek 3**: Sestavite verigo treh potrdil in preverite njeno celovitost.
4. **Razdelek 4**: Uporabite vzorec za agenta, zgrajenega z Microsoft Agent Framework: ovijte klic orodja v podpisovanje potrdila, nato pa potrdilo preverite neodvisno.

**Izziv za dodatno vajo 1:** razširite shemo potrdila z dodatnim poljem po lastni izbiri (na primer z ID-jem zahteve za sledenje), posodobite logiko kanoničnega podpisovanja, da ga vključuje, in potrdite, da je potrdilo še vedno mogoče izmenično kodirati in preveriti. Nato po podpisu spremenite polje in potrdite, da preverjanje ne uspe. Tako boste morali razumeti, kako vsak bajt kanoničnega kodiranja prispeva k podpisu.

**Izziv za dodatno vajo 2:** izračunajte zgoščeno vrednost SHA-256 za dve svoji potrdili skupaj (njune kanonične bajte združite v determinističnem vrstnem redu) in dobljeno zgoščeno vrednost vdelajte kot novo polje v tretje potrdilo, preden ga podpišete. Preverite, ali je vsa tri potrdila še vedno mogoče izmenično kodirati in preveriti. Pravkar ste izdelali enostopenjski dokaz vključitve: vsakdo, ki ima tretje potrdilo, lahko dokaže, da sta prvi dve obstajali ob njegovem podpisu, ne da bi moral razkriti njuno vsebino. To je vzorec, ki ga potrdila z selektivnim razkritjem uporabljajo v velikem obsegu (Merklejeve zaveze, RFC 6962).

## Zaključek

Kriptografska potrdila agentom UI zagotavljajo revizijsko sled, ki je:

- **Neodvisno preverljiva ob pripetem zaupanju**: stranka s sprejetimi javnimi ključi in podpisanimi bajti lahko preverjanje izvede brez odvisnosti od storitve.
- **Odporna proti nedovoljenim spremembam**: vsaka sprememba razveljavi podpis.
- **Prenosljiva**: potrdilo je majhna datoteka JSON; arhivirate jo lahko, pošljete in preverite kjer koli.
- **Usklajena s standardi**: temelji na Ed25519 (RFC 8032), JCS (RFC 8785)in SHA-256, ki so vsi široko uporabljani primitivni elementi.

Niso nadomestilo za preverjanje veljavnosti vhodov, uveljavljanje pravilnikov, odobritev izvrševalnika,
dokaze o izidu, nadzor popolnosti ali infrastrukturo identitet. So temelj
za te plasti. V reguliranih potekih dela ali potekih med več organizacijami potrdila omogočajo neodvisno preverjanje konkretnih
trditev izdajatelja v skladu z revizorjevo lastno konfiguracijo zaupanja.

Najpomembnejše sporočilo: potrdila dokazujejo, da je določen ključ podpisal določeno
vsebino. Časovni žig v potrdilu je trditev podpisnika, razen če je čas neodvisno potrjen. Potrdilo
ne dokazuje, da je bila njegova vsebina resnična, da je bilo dejanje izvedeno ali da je
nabor zapisov popoln. Te razlike jasno upoštevajte.

## Kontrolni seznam za produkcijo

Ko boste pripravljeni to lekcijo nadgraditi z uvajanjem agentov, ki podpisujejo potrdila, v resničnem okolju:

- [ ] **Umaknite podpisni ključ z razvijalčevega prenosnika.** Uporabite Azure Key Vault, AWS KMS ali strojni varnostni modul. Zasebni ključ za podpisovanje potrdil ne sme biti nikoli shranjen v sistemu za nadzor različic ali v odprtem besedilu na računalnikih z aplikacijo.
- [ ] **Vzpostavite zaupanje v ključe za preverjanje.** Objavite ključe prek JWK Set ali registra, nato pa naj odvisne stranke pripnejo sprejeto identiteto izdajatelja, nabor ključev in pravilnik rotacije zunaj posameznih potrdil. Sam vdelani ključ ni sidro zaupanja.
- [ ] **Zasidrajte verigo navzven.** Občasno zapišite zgoščeno vrednost glave najnovejše verige v dnevnik preglednosti (Sigstore Rekor, časovni žig RFC 3161 ali drugi notranji sistem) da lahko zunanja stranka potrdi: »Ta veriga je obstajala ob tem času.«
- [ ] **Potrdila shranjujte nespremenljivo.** Shramba blobov, v katero je mogoče samo dodajati (Azure Storage s pravilniki nespremenljivosti, AWS S3 Object Lock) preprečuje notranjemu uporabniku prepisovanje zgodovine na ravni shrambe.
- [ ] **Določite obdobje hrambe.** Številni režimi skladnosti zahtevajo večletno hrambo. Načrtujte rast števila potrdil (vsako potrdilo je veliko ~500 bajtov; agent, ki izvede 10K klicev na dan, ustvari ~1.8 GB na leto).
- [ ] **Dokumentirajte, česa potrdila ne pokrivajo.** Potrdila dokazujejo pripis, celovitost in vrstni red. V svojem priročniku za postopke morate izrecno navesti, kateri dodatni nadzori (preverjanje veljavnosti vhodov, uveljavljanje pravilnikov, omejevanje hitrosti, infrastruktura identitet) so poleg potrdil del vašega pristopa k upravljanju.

### Imate še vprašanja o varovanju agentov UI?

Pridružite se strežniku [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) in spoznajte druge udeležence, udeležite se uradnih ur ter dobite odgovore na vprašanja o agentih UI.

## Po tej lekciji

Ta lekcija obravnava podpisovanje posameznih potrdil in zaporedja, povezana z zgoščenimi vrednostmi. Isti primitivni elementi se združujejo v več naprednejših vzorcev, na katere lahko naletite, ko bo vaš pristop k upravljanju dozoreval:

- **Selektivno razkritje.** Ko so polja potrdila neodvisno potrjena z zavezami (Merklejevo drevo v slogu RFC 6962), lahko določenim revizorjem razkrijete izbrana polja in dokažete, da so ostala nespremenjena, ne da bi jih razkrili. To je uporabno, kadar mora isto potrdilo zadostiti tako celoviti reviziji (ki zahteva popolnost) kot predpisom o minimizaciji podatkov, na primer GDPR (ki zahtevajo, da revizor vidi le toliko, kolikor je potrebno).
- **Preklic potrdil.** Če je podpisni ključ ogrožen, potrebujete način, da vsa potrdila, podpisana s tem ključem, od določenega trenutka naprej označite kot nezaupanja vredna. Standardni vzorci: kratkoživi podpisni ključi in objavljen seznam preklicev ali dnevnik preglednosti z vnosi o preklicih.
- **Dvostranska / potrdila z deljenim podpisom.** Nekatere izvedbe razdelijo podpisani koristni tovor na del pred izvedbo (`authorization_*`) in del po izvedbi (`result_*`) z neodvisnima podpisoma; to je uporabno, kadar odločitve o avtorizaciji in opaženi rezultat ustvarijo različni akterji ali ob različnih časih. Ta pristop je mogoče dodati na vrh oblike potrdila, predstavljene v tej lekciji.
- **Sestavljanje koristnega tovora.** Potrdilo zapečati poljubne bajte, ki jih vanj vključite `result_hash`. Koristni tovori iz resničnega sveta so pogosto obsežnejši od rezultata enega samega klica orodja: sklepanje pred odločitvijo (napoved modela, obravnavane možnosti, dokazi in njihova popolnost, stopnja tveganja, veriga odgovornosti, izid preverjanja) so lahko vsi del koristnega tovora, ki ga zapečati eno samo potrdilo. Tako oblika potrdila ostane preprosta, sheme koristnega tovora pa se lahko razvijajo za vsako področje posebej.
- **Skladnost med izvedbami.** Več neodvisnih izvedb enake oblike potrdila (Python, TypeScript, Rust, Go) se navzkrižno preverja z uporabo skupnih testnih vektorjev. Če izdelate lastno izvedbo, preverjanje z objavljenimi vektorji potrdi združljivost žičnega formata.
- **Prehod na postkvantno kriptografijo.** Ed25519 je danes široko uporabljen, vendar ni odporen proti kvantnim napadom. Sama oznaka `alg` ne pomeni prehoda: profil mora določiti kodiranje ključev ML-DSA, kanonične podpisane bajte, preverjanje, pravilnik odvisnih strank, odpornost proti znižanju ravni in semantiko prehoda. Pred trditvami o združljivosti načrtujte in preizkusite prehod z dvojnim podpisom glede na skupne vektorje.

## Dodatni viri

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Osnutek IETF za internet: Signed Decision Receipts for Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odgovorna UI za Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: algoritem digitalnega podpisa na krivulji Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: shema kanonikalizacije JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: preglednost potrdil</a> (Konstrukcija Merklovega drevesa, uporabljena pri potrdilih s selektivnim razkritjem)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: potrdila odločitev, preverljiva brez povezave</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testni vektorji za preverjanje skladnosti med izvedbami</a> za obliko potrdila, uporabljeno v tej lekciji (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentacija PyNaCl</a> (Ed25519 v Pythonu)

## Prejšnja lekcija

[Ustvarjanje lokalnih agentov umetne inteligence](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->