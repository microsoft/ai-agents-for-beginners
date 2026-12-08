[Pogledajte video lekcije: Zaštita AI agenata kriptografskim potvrdama](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video lekcije i minijaturu dodat će Microsoftov tim za sadržaj nakon spajanja, prema obrascu lekcija 14 / 15.)_

# Zaštita AI agenata kriptografskim potvrdama

## Uvod

U ovoj ćete lekciji naučiti:

- Zašto su revizijski tragovi za AI agente važni za usklađenost, otklanjanje pogrešaka i povjerenje.
- Što je kriptografska potvrda i po čemu se razlikuje od nepotpisanog retka zapisnika.
- Kako izraditi potpisanu potvrdu za poziv alata agenta u čistom Pythonu.
- Kako izvanmrežno provjeriti potvrdu i otkriti neovlaštene izmjene.
- Kako ulančati potvrde tako da uklanjanje ili promjena redoslijeda jedne prekine lanac.
- Što potvrde dokazuju, a što izričito ne dokazuju.

## Ciljevi učenja

Po završetku ove lekcije znat ćete:

- Prepoznati načine otkazivanja zbog kojih je kriptografsko podrijetlo radnji agenata važno.
- Izraditi potvrdu potpisanu algoritmom Ed25519 nad kanonskim JSON sadržajem.
- Neovisno provjeriti potvrdu koristeći samo javni ključ potpisnika.
- Otkriti neovlaštene izmjene ponovnim pokretanjem provjere na izmijenjenoj potvrdi.
- Izraditi niz potvrda povezanih raspršivanjem i objasniti zašto je lanac važan.
- Prepoznati granicu između onoga što potvrde dokazuju (pripisivanje, cjelovitost, redoslijed) i onoga što ne dokazuju (ispravnost radnje, valjanost pravila).

## Problem: revizijski trag vašeg agenta

Zamislite da ste uveli AI agenta za Contoso Travel. Agent čita zahtjeve korisnika, poziva API za letove kako bi pronašao mogućnosti i rezervira mjesta u ime korisnika. Prošli je kvartal agent obradio 50 000 rezervacija.

Danas stiže revizor. Postavlja jednostavno pitanje: „Pokažite mi što je vaš agent radio.”

Predajete mu datoteke zapisnika. Revizor ih pregledava i postavlja teže pitanje: „Kako znam da ti zapisnici nisu uređivani?”

To je problem revizijskog traga. Većina današnjih implementacija agenata oslanja se na:

- **Zapisnike aplikacije**: zapisuje ih sam agent, a može ih uređivati svatko tko ima pristup datotečnom sustavu.
- **Usluge zapisivanja u oblaku**: na razini platforme vidljive su neovlaštene izmjene, ali samo ako revizor vjeruje operateru platforme.
- **Zapisnike transakcija baze podataka**: prikladni su za promjene baze podataka, ali ne i za proizvoljne pozive alata.

Nijedan od ovih pristupa ne može odgovoriti na pitanje revizora bez zahtjeva da revizor nekome vjeruje (vama, vašem pružatelju usluga u oblaku, dobavljaču baze podataka). Za internu upotrebu to je povjerenje često prihvatljivo. Za regulirana radna opterećenja (financije, zdravstvo, sve što podliježe Aktu EU-a o umjetnoj inteligenciji) nije.

Kriptografske potvrde sužavaju ovaj problem tako što potpisanu izjavu čine neovisno
provjerljivom. Revizoru je i dalje potreban razlog izvan samog sustava da vjeruje ključu za potpisivanje i
komponenti koja je izradila izjavu. Ugrađeni ključ dokazuje unutarnju dosljednost,
a ne identitet izdavatelja ni mjesto provođenja pravila.

## Što je kriptografska potvrda?

Potvrda je JSON objekt koji bilježi što je agent učinio, zaštićen digitalnim potpisom.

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

Minimalna potvrda izgleda ovako:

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

Tri svojstva obavljaju ključni posao:

1. **Potpis**. Potvrdu potpisuje pristupnik agenta privatnim ključem Ed25519. Svatko tko ima odgovarajući javni ključ može provjeriti potpis izvanmrežno. Strana koja se oslanja na potpis mora unaprijed registrirati taj ključ ili ga dohvatiti iz pouzdanog registra izvan potvrde. Neovlaštena izmjena bilo kojeg potpisanog polja poništava potpis.

2. **Kanonsko kodiranje**. Prije potpisivanja potvrda se serijalizira pomoću JSON Canonicalization Scheme (JCS, RFC 8785). Time se osigurava da dvije implementacije koje izrađuju istu logičku potvrdu daju izlaz koji je bajt po bajt identičan. Bez kanonizacije bi različiti JSON serijalizatori proizveli različite potpise za isti sadržaj.

3. **Ulančavanje raspršivanjem**. Polje `previous_receipt_hash` povezuje svaku potvrdu s prethodnom. Uklanjanje potvrde ili promjena njezina redoslijeda prekida prikazani niz. Otkrivanje skraćivanja ili prepravljanja koje kontrolira potpisnik zahtijeva i fiksiran trenutačni vrh lanca, neovisno posvjedočenu kontrolnu točku ili ovjerenu obvezu za zatvorenu populaciju.

Ta svojstva zajedno pružaju tri jamstva:

- **Pripisivanje ključu**: ovaj je ključ potpisao ovaj sadržaj. Za povezivanje s organizacijskim ili ljudskim identitetom potrebna je pouzdana veza s ključem.
- **Cjelovitost**: sadržaj se nije promijenio nakon potpisivanja.
- **Redoslijed unutar provjerenog niza**: ova je potvrda povezana s tom prethodnom potvrdom.

## Izrada potvrde u Pythonu

Za izradu potvrde nije vam potrebna posebna biblioteka. Kriptografski su primitivi široko dostupni, a logika obuhvaća tek nekoliko desetaka redaka Pythona.

Praktične vježbe u `code_samples/18-signed-receipts.ipynb` vode vas kroz cijeli postupak. Datoteka `code_samples/18-signed-receipts.execution-receipt.json`, čiji se izvorni kod prati u sustavu za upravljanje verzijama, bilježi točan sažetak raspršivanja bilježnice, okruženje Pythona, broj ćelija i provjere iz posljednjeg čistog izvođenja, bez promjene spremljenih izlaza lekcije. Sažetak:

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

To je cijeli postupak potpisivanja. Vježbe u bilježnici prolaze kroz svaki korak.

## Provjera potvrde i otkrivanje neovlaštenih izmjena

Provjera je inverzan postupak:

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

Ova funkcija prima potvrdu i javni ključ izdavatelja te vraća `True` ako je potpis valjan, a u suprotnom `False`, uključujući slučaj neispravnog ulaza. Nema mrežnog poziva ni usluge za provjeru: kad imate ključ izdavatelja, provjera se odvija u potpunosti lokalno i izvanmrežno. No i dalje vam je potreban taj ključ, pribavljen iz nekog drugog izvora, a ne iz same potvrde.

Kako biste vidjeli otkrivanje neovlaštenih izmjena na djelu, bilježnica prolazi kroz sljedeće korake:

1. Izrada valjane potvrde i potvrda da prolazi provjeru.
2. Izmjena jednog bajta polja `tool_args_hash`.
3. Ponovno pokretanje provjere i uočavanje njezina neuspjeha.
4. Ponovna neovlaštena izmjena, ali ovaj put potpisivanje novim ključem koji je generirao napadač i ugrađivanje tog ključa u potvrdu.

Četvrti korak vrijedi pomno razmotriti. Ta je potvrda interno dosljedna: njezin potpis valjan je za njezin sadržaj i ključ koji sadrži, pa prolazi provjeru u odnosu na ključ unutar nje. Ne prolazi provjeru samo kad se provjeri pravim ključem izdavatelja. Drugi i treći korak otkrivaju napadača koji se nije potrudio ponovno potpisati potvrdu; četvrti otkriva onoga koji jest.

Ovo je praktičan prikaz činjenice da potvrde omogućuju otkrivanje neovlaštenih izmjena: svaka promjena potpisanog polja poništava potpis, pod uvjetom da ga provjerite ključem koji nije dostavio napadač. Sam objekt `signature` nije dio potpisanih bajtova, zbog čega ključ kojim provjeravate mora doći iz nekog drugog izvora, a ne iz potvrde.

## Ulančavanje potvrda za agente s više koraka

Jedna potpisana potvrda štiti jednu radnju. Lanac potvrda štiti niz radnji.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Svaka potvrda bilježi sažetak raspršivanja prethodne potvrde. Da bi tiho uklonio potvrdu 2, napadač bi morao učiniti jedno od sljedećeg:

- Izmijeniti polje `previous_receipt_hash` potvrde 3 (čime se poništava potpis potvrde 3) ILI
- Krivotvoriti novi potpis izmijenjene potvrde 3 (za što je potreban privatni ključ agenta).

Ako je privatni ključ pohranjen u hardverskom trezoru ključeva, a provjeravatelji svaku potvrdu provjeravaju javnim ključem izdavatelja, pribavljenim neovisno (iz objavljenog skupa JWK ili fiksirane konfiguracijske vrijednosti), nijedan napad nije izvediv bez otkrivanja. Objavljivanje ključa unutar svake potvrde nije dovoljno: napadač može ponovno potpisati potvrdu vlastitim ključem i umjesto njega ugraditi taj ključ, što je testni slučaj `04_resigned_receipt.json`.

Bilježnica prolazi kroz sljedeće korake:

1. Izrada lanca od tri potvrde.
2. Provjera podudara li se `previous_receipt_hash` svake potvrde sa stvarnim sažetkom raspršivanja prethodne potvrde.
3. Neovlaštena izmjena potvrde u sredini i uočavanje prekida lanca upravo na tom mjestu.

Ovako izrađujete revizijski trag koji vanjski revizor može provjeriti koristeći vlastite
unaprijed fiksirane ključeve izdavatelja i kontrolne točke lanca, bez povjerenja u vaše promjenjivo spremište zapisnika.

## Što potvrde dokazuju (a što ne)

Ovo je najvažniji odjeljak ove lekcije. Potvrde su moćne, ali njihova je moć ograničena.

**Potvrde dokazuju tri stvari:**

1. **Pripisivanje**: određeni je ključ potpisao određeni sadržaj.
2. **Cjelovitost**: sadržaj se nije promijenio nakon potpisivanja.
3. **Redoslijed unutar prikazanog i provjerenog niza**: ova je potvrda povezana s tom prethodnom potvrdom.

**Potvrde NE dokazuju:**

1. **Ispravnost**: da je radnja agenta bila ispravna. Potvrda se može potpisati za pogrešan odgovor jednako lako kao i za točan.
2. **Usklađenost s pravilima**: da su pravila navedena u `policy_id` doista procijenjena ili da bi dopustila ovu radnju da su provjerena. Potvrda bilježi što se tvrdi, a ne što je provedeno.
3. **Identitet izvan samog ključa**: potvrda kaže „ovaj je ključ potpisao ovaj sadržaj”. Ne kaže „ovaj je čovjek odobrio ovo”. Povezivanje ključa s osobom ili organizacijom zahtijeva zasebnu infrastrukturu identiteta (direktorij, registar javnih ključeva itd.).
4. **Istinitost ulaza**: ako agent primi manipulirani upit i postupi prema njemu, potvrda vjerno bilježi tu radnju. Potvrde dolaze nakon provjere ulaza; ne zamjenjuju je.
5. **Izvršenje ili učinak u stvarnom svijetu**: potvrda nakon poziva bilježi ono što njezin izdavatelj tvrdi da se dogodilo. Dokazivanje prihvaćanja ili usklađivanje vanjskog učinka zahtijeva dokaze sa stvarne granice izvršitelja ili pružatelja usluge.
6. **Potpunost**: nedostatak potvrde može značiti da je radnja blokirana, izostavljena, izgubljena ili da nije bila instrumentirana. Odsutnost je dokaz samo unutar ovjerene zatvorene populacije.
7. **Pouzdano vrijeme**: potpisana vremenska oznaka dokazuje da je potpisnik naveo tu vrijednost, a ne da je vrijednost bila točna. Pouzdano vrijeme zahtijeva zasebni autoritet za vrijeme ili posvjedočenu kontrolnu točku.

**Ključ u potvrdi nije ključ kojim provjeravate potpis.** To proizlazi iz treće točke i jedini je slučaj u kojem ta razlika mora promijeniti vaš kod, a ne samo vaše razumijevanje. `public_key` u gornjem primjeru služi tome da primjer bude samodostatan. Provjeravatelj mu nikad ne smije vjerovati. Svatko može uzeti potvrdu, izmijeniti je, potpisati ključem koji je sam generirao i ugraditi taj ključ; rezultat se savršeno provjerava u odnosu na samog sebe. To je testni slučaj `04_resigned_receipt.json` u `sample_receipts/`, zbog čega `verify_receipt` prima ključ kao argument umjesto da ga čita iz potvrde. Ključ izdavatelja pribavite neovisno, iz skupa JWK u kontrolnom popisu za produkciju u nastavku ili iz drugog sidra koje ste unaprijed fiksirali, pa njime provjerite potpis. Potpis provjeren ključem koji je stigao u istoj omotnici dokazuje samo da je omotnica interno dosljedna.

Ova je granica važna iz dva razloga:

- Govori vam za što su potvrde korisne: za to da ponašanje agenta može podlijegati reviziji i da se neovlaštene izmjene mogu otkriti, čak i preko organizacijskih granica.
- Govori vam koji su vam dodatni slojevi i dalje potrebni: provjera ulaza (lekcija 6), provođenje pravila (ukratko obrađeno u nastavku) i infrastruktura identiteta (izvan opsega ove lekcije).

Česta je pogreška pretpostaviti da „imamo potvrde” znači „našim se sustavom upravlja”. Nije tako. Potvrde su temelj. Upravljanje je sustav koji gradite na tom temelju.

## Vezivanje potpisa odobravatelja uz točnu radnju

Treća točka iznad zaslužuje vlastiti odjeljak: potvrda radnje kaže „ovaj je ključ potpisao ovaj sadržaj”, nikad „čovjek je ovo odobrio”. Za visokorizične radnje (povrate novca, brisanja, bankovne transfere) zaseban potpis odobravatelja može se vezati uz točnu radnju. Povezivanje tog ključa s čovjekom i provjera ljudske prisutnosti ostaju zasebne odgovornosti.

Sljedeća bilježnica `code_samples/human-authorization-receipts.ipynb` dodaje drugu vrstu potvrde, `human.approval.v1`, u istom obliku omotnice kao i potvrde u lekciji (tipizirani sadržaj koji je potpisao Ed25519 nad svojim kanonskim JCS bajtovima, pri čemu je objekt `signature` izvan potpisanih bajtova). Ključ odobravatelja potpisuje **cijelu kanonsku radnju i njezin sažetak raspršivanja**; ključ agenta potpisuje tvrdnju koja sadrži **isti sažetak raspršivanja radnje** i `parent_approval_ref`, `receipt_hash` odobrenja, prema istoj konvenciji kao `previous_receipt_hash` u lancu koji ste izradili iznad. Jedan `verify_chain` prolazi kroz oba artefakta koristeći **zasebne registre fiksiranih ključeva** (ključeve odobravatelja nasuprot ključevima agenta), pa je put koda zajednički, ali ovlasti nikad nisu.

Svojstvo koje time dobivamo, pažljivo formulirano: *fiksirani ključ odobravatelja potpisao je ovu točno određenu
radnju, a ključ agenta kasnije je potpisao izjavu koja sadrži isti sažetak raspršivanja radnje.*
To je koristan dokaz, ali samo po sebi nije dokaz da je radnja izvršena. Za
kontrolu izvršenja, točno odobrenje mora se i rezervirati i iskoristiti jednom na
stvarnoj granici izvršitelja; nepoznati ishodi pružatelja usluge moraju ostati nepoznati, a ne biti
slijepo ponovno pokušani. Testni slučajevi odbijanja u bilježnici provjeravaju sloj lanca potvrda:

- neovlaštene izmjene, zamjena ovlasti, krivotvoreni ključevi na bilo kojoj strani i neispravan ulaz;
- **zastarjela ovlast**: potpis se i dalje može provjeriti, ali se svejedno odbija jer se promijenila verzija pravila, ključ odobravatelja uklonjen je iz fiksiranog registra ili je odobrenje isteklo prije zadane provjere vremena;
- **zamjena sažetka raspršivanja**: valjano potpisana potvrda radnje upućuje na *stvarno* odobrenje koje veže *drugačiju* kanonsku radnju.

Svaki se neuspjeh odbija s posebnim razlogom, pa revizor koji čita odbijenicu može utvrditi je li ovlast zastarjela ili se tvrdnja o radnji promijenila. Provjera je samo za čitanje i može se ponavljati: ne troši odobrenje niti poziva pružatelja usluge. Zasebnom izvršitelju potrebni su trajna, atomska zaštita od ponavljanja te izričiti ishodi uspjeha, neuspjeha i neodređenog stanja. Potvrda ljudskog odobrenja obrazovna je kompozicija definirana ovom lekcijom, a ne vrsta potvrde definirana u `draft-farley-acta-signed-receipts`.

## Reference za produkciju

Pythonov kod u ovoj lekciji namjerno je minimalan kako biste mogli pročitati svaki redak i točno razumjeti što se događa. U produkciji imate dvije mogućnosti:

1. **Izravno gradite na kriptografskim primitivima.** Pedeset redaka koje ste vidjeli iznad dovoljno je za mnoge slučajeve upotrebe. PyNaCl (Ed25519) i paket `jcs` (kanonski JSON) dobro su održavane i revidirane biblioteke.

2. **Upotrijebite produkcijsku biblioteku za potvrde.** Nekoliko projekata otvorenog koda implementira isti obrazac s dodatnim značajkama (rotacija ključeva, grupna provjera, distribucija skupova JWK, integracija s mehanizmima pravila):
   - Cjevovod za potpisivanje upotrebljava konvencije JCS-a i opsega potpisa iz neovisnog internetskog nacrta IETF-a ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revizija 02). Ova lekcija koristi jednostavnu edukativnu potvrdu koja se razlikuje od omotača `{payload, signature}` u nacrtu i ne predstavlja se kao sukladna implementacija. Nacrt objavljuje zajednički skup testova sukladnosti ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) za implementacije namijenjene njegovu formatu na žici.
   - Microsoft Agent Governance Toolkit sastavlja potvrde s odlukama pravila temeljenima na Cedaru; primjer od početka do kraja potražite u Tutorial 33 u tom repozitoriju.
   - Paketi `protect-mcp` (npm) i `@veritasacta/verify` (npm) pružaju implementaciju potpisivanja potvrda i izvanmrežne provjere u Nodeu, namijenjenu omatanju bilo kojeg MCP poslužitelja revizijskim tragom otpornim na neovlaštene izmjene, uključujući tijek rada na čekanju za supotpisivanje, u kojem pauzirana radnja emitira potvrdu odobrenja povezanu sa sažetkom radnje (u tijeku rada za stolna računala potpomognuto WebAuthnom), što je isti obrazac potvrde odobrenja kao u gornjoj bilježnici o ljudskom odobrenju.
   - Python SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) pruža isti obrazac potpisivanja Ed25519 + JCS u Pythonu s integracijama za LangChain i CrewAI, uključujući objavljene testne vektore za unakrsnu provjeru valjanosti i mapiranje usklađenosti koje je doprinijelo [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** pruža komplementarni sloj provedbe za točne radnje: potvrde odobrenja koje se mogu provjeriti izvan mreže, autoritet s unaprijed utvrđenim WebAuthnom ili kvorumom, jednokratnu potrošnju na granici izvršitelja i izričit put za neodređene ishode. Njegovi prilagodnici okvira smatraju potvrdu nužnim dokazom, a ne dokazom da je došlo do vanjskog učinka.

Odluka o tome hoćete li sami izraditi rješenje ili upotrijebiti biblioteku nalik je odluci o tome hoćete li napisati vlastitu biblioteku JWT-a ili upotrijebiti provjerenu: obje su mogućnosti razborite; biblioteka štedi vrijeme i smanjuje opseg revizije; pristup od nule prisiljava vas da razumijete svaki primitiv. Ova lekcija podučava pristupu od nule kako biste imali temelje za obje mogućnosti.

## Provjera znanja

Provjerite svoje razumijevanje prije nego što prijeđete na praktičnu vježbu.

**1. Potvrda je potpisana agentovim privatnim ključem Ed25519. Revizor ima samo javni ključ. Može li revizor potvrdu provjeriti izvan mreže?**

<details>
<summary>Odgovor</summary>

Da, za kriptografsku provjeru potrebni su samo javni ključ i potpisani bajtovi. Revizor
ipak mora neovisno o potvrdi pribaviti i unaprijed utvrditi prihvaćeni javni ključ.
Nakon što se uspostavi ta konfiguracija povjerenja, mrežni poziv nije potreban.
</details>

**2. Napadač mijenja polje `policy_id` potvrde kako bi ustvrdio da se na nju primjenjivalo popustljivije pravilo. Potpis je izračunat nad izvornim sadržajem. Što se događa tijekom provjere?**

<details>
<summary>Odgovor</summary>

Provjera ne uspijeva. Potpis je izračunat nad kanonskim bajtovima izvornog sadržaja; mijenjanjem bilo kojeg polja sadržaja mijenjaju se ti bajtovi, zbog čega potpis postaje nevaljan. Napadaču bi za izradu novog valjanog potpisa trebao privatni ključ, koji nema.
</details>

**3. Zašto potvrda sadrži `tool_args_hash` i `result_hash` umjesto neobrađenih argumenata i rezultata?**

<details>
<summary>Odgovor</summary>

Dva su razloga. Prvo, potvrdu će možda trebati arhivirati ili prenositi u okruženjima u kojima je problem otkrivanje neobrađenog sadržaja (osobnih podataka ili poslovnih podataka). Sažimanje zadržava malu veličinu potvrde i privatnost sadržaja; revizor provjerava podudara li se sažetak s zasebno pohranjenom kopijom stvarnog sadržaja. Drugo, sažeci imaju fiksnu veličinu; veličina potvrde sa sažecima ograničena je bez obzira na veličinu ulaznih i izlaznih podataka.
</details>

**4. Polje `previous_receipt_hash` povezuje svaku potvrdu s prethodnom. Ako napadač neprimjetno izbriše jednu potvrdu iz sredine lanca, što postaje nevaljano?**

<details>
<summary>Odgovor</summary>

Svaka potvrda koja slijedi nakon izbrisane. Njihova polja `previous_receipt_hash` više se ne podudaraju sa stvarnim lancem (jer potvrda na koju su upućivala više ne postoji ili lanac sada upućuje na drugu prethodnu potvrdu). Kako bi prikrio brisanje, napadač bi morao ponovno potpisati svaku kasniju potvrdu, što zahtijeva privatni ključ izdavatelja. Ponovno potpisivanje bilo kojim drugim ključem neće proći provjeru s ključem izdavatelja.
</details>

**5. Potvrda je uspješno provjerena. Dokazuje li to da je agentova radnja bila ispravna, utemeljena ili u skladu s pravilima?**

<details>
<summary>Odgovor</summary>

Ne. Uz unaprijed utvrđen ključ i kontekst lanca, valjana potvrda dokazuje pripisivanje potpisa,
cjelovitost sadržaja i poveznicu s predočenom prethodnom potvrdom. NE dokazuje da je
radnja bila ispravna ili izvršena, da su pravila procijenjena, da je vremenska oznaka
pouzdana ni da je skup zapisa potpun. To je najvažnije ograničenje u ovoj lekciji.
</details>

## Praktična vježba

Otvorite `code_samples/18-signed-receipts.ipynb` i dovršite sva četiri odjeljka:

1. **Odjeljak 1**: Potpišite svoju prvu potvrdu i provjerite je.
2. **Odjeljak 2**: Neovlašteno izmijenite potvrdu i provjerite je li provjera neuspješna.
3. **Odjeljak 3**: Izradite lanac od tri potvrde i provjerite cjelovitost lanca.
4. **Odjeljak 4**: Primijenite obrazac na agenta izrađenog pomoću Microsoft Agent Frameworka: omotajte poziv alata potpisivanjem potvrde, a zatim neovisno provjerite potvrdu.

**Dodatni izazov 1:** proširite shemu potvrde dodatnim poljem po vlastitom izboru (na primjer, ID-jem zahtjeva za praćenje), ažurirajte logiku kanonskog potpisivanja tako da ga uključi i potvrdite da se potvrda i dalje može provjeriti nakon kružnog pretvaranja. Zatim izmijenite polje nakon potpisivanja i potvrdite da provjera ne uspijeva. Tako ćete morati razumjeti kako svaki bajt kanonskog kodiranja doprinosi potpisu.

**Dodatni izazov 2:** izračunajte SHA-256 sažetak dviju svojih potvrda (nadovežite njihove kanonske bajtove determinističkim redoslijedom) i ugradite dobiveni sažetak kao novo polje u treću potvrdu prije njezina potpisivanja. Provjerite mogu li se sve tri potvrde i dalje provjeriti nakon kružnog pretvaranja. Upravo ste izradili dokaz uključenosti u jednom koraku: svatko tko ima treću potvrdu može dokazati da su prve dvije postojale u trenutku njezina potpisivanja, a da pritom ne mora otkriti njihov sadržaj. To je obrazac koji potvrde sa selektivnim otkrivanjem upotrebljavaju u velikom opsegu (Merkleove obveze, RFC 6962).

## Zaključak

Kriptografske potvrde agentima umjetne inteligencije pružaju revizijski trag koji je:

- **Neovisno provjerljiv uz unaprijed utvrđeno povjerenje**: strana koja ima prihvaćene javne ključeve i potpisane bajtove može provesti provjeru bez ovisnosti o usluzi.
- **Otporan na neovlaštene izmjene**: svaka izmjena poništava potpis.
- **Prenosiv**: potvrda je mala JSON datoteka; može se arhivirati, prenositi i provjeravati bilo gdje.
- **Usklađen sa standardima**: temelji se na Ed25519 (RFC 8032), JCS-u (RFC 8785) i SHA-256, primitivima koji su svi široko primijenjeni.

One ne zamjenjuju provjeru valjanosti ulaznih podataka, provedbu pravila, prihvaćanje izvršitelja,
dokaze o ishodu, kontrole potpunosti ni infrastrukturu identiteta. One su temelj
za te slojeve. U reguliranim tijekovima rada ili tijekovima rada s više organizacija potvrde omogućuju neovisnu provjeru konkretnih
izjava izdavatelja u skladu s vlastitom konfiguracijom povjerenja revizora.

Najvažnija pouka: potvrde dokazuju da je određeni ključ potpisao određeni
sadržaj. Priložena vremenska oznaka tvrdnja je potpisnika, osim ako nije zasebno ovjerena vremenom. Potvrda
ne dokazuje da je njezin sadržaj istinit, da je radnja izvršena ni da je
skup zapisa potpun. Te razlike uvijek imajte na umu.

## Kontrolni popis za produkciju

Kad budete spremni prijeći s ove lekcije na uvođenje agenata koji potpisuju potvrde u stvarnom okruženju:

- [ ] **Premjestite ključ za potpisivanje s prijenosnog računala razvojnog programera.** Upotrijebite Azure Key Vault, AWS KMS ili hardverski sigurnosni modul. Privatni ključ kojim potpisujete potvrde nikada ne smije biti u sustavu za upravljanje izvornim kodom ni u otvorenom tekstu na aplikacijskim računalima.
- [ ] **Uspostavite povjerenje u ključeve za provjeru.** Objavite ključeve putem skupa JWK ili registra, a zatim neka strane koje se na njih oslanjaju unaprijed utvrde prihvaćeni identitet izdavatelja, skup ključeva i pravila rotacije izvan pojedinačnih potvrda. Sam ključ ugrađen u potvrdu nije sidro povjerenja.
- [ ] **Usidrite lanac izvana.** Povremeno zapišite sažetak najnovijeg vrha lanca u zapisnik transparentnosti (Sigstore Rekor, tijelo za vremenske oznake RFC 3161 ili drugi interni sustav) kako bi vanjska strana mogla potvrditi da je „ovaj lanac postojao u to vrijeme”.
- [ ] **Pohranite potvrde nepromjenjivo.** Pohrana blobova samo s dodavanjem (Azure Storage s pravilima nepromjenjivosti, AWS S3 Object Lock) sprječava insajdera da prepravi povijest na razini pohrane.
- [ ] **Odlučite o roku čuvanja.** Mnogi režimi usklađenosti zahtijevaju čuvanje podataka tijekom više godina. Planirajte rast broja potvrda (svaka potvrda ima oko 500 bajtova; agent koji obavlja 10 tisuća poziva dnevno proizvede oko 1,8 GB godišnje).
- [ ] **Dokumentirajte što potvrde ne obuhvaćaju.** Potvrde dokazuju pripisivanje, cjelovitost i redoslijed. Vaš operativni priručnik trebao bi izričito navesti koje se dodatne kontrole (provjera valjanosti ulaznih podataka, provedba pravila, ograničavanje stope zahtjeva, infrastruktura identiteta) primjenjuju uz potvrde u vašem pristupu upravljanju.

### Imate još pitanja o zaštiti AI agenata?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) kako biste upoznali druge polaznike, sudjelovali u otvorenim uredskim satima i dobili odgovore na pitanja o AI agentima.

## Nakon ove lekcije

Ova lekcija obrađuje potpisivanje pojedinačnih potvrda i nizove povezane sažecima. Isti se primitivi mogu sastaviti u nekoliko naprednijih obrazaca na koje biste mogli naići kako vaš pristup upravljanju bude sazrijevao:

- **Selektivno otkrivanje.** Kad su polja potvrde zasebno obuhvaćena obvezama (Merkleovo stablo u stilu RFC-a 6962), možete otkriti određena polja određenim revizorima i dokazati da ostala polja nisu izmijenjena, a da ih ne otkrijete. Korisno kad ista potvrda mora zadovoljiti i sveobuhvatnu reviziju (koja zahtijeva potpunost) i propise o smanjenju količine podataka, kao što je GDPR (koji zahtijeva da revizor vidi samo ono što je nužno).
- **Opoziv potvrda.** Ako je ključ za potpisivanje kompromitiran, potreban vam je način da sve potvrde potpisane tim ključem označite kao nepouzdane od određenog trenutka nadalje. Standardni obrasci: kratkotrajni ključevi za potpisivanje uz objavljeni popis opoziva ili zapisnik transparentnosti sa zapisima o opozivu.
- **Bilateralne potvrde / potvrde s podijeljenim potpisom.** Neke implementacije dijele potpisani sadržaj na polovice prije izvršavanja (`authorization_*`) i nakon izvršavanja (`result_*`), uz neovisne potpise; to je korisno kad odluku o autorizaciji i uočeni rezultat donose različiti akteri ili u različito vrijeme. Ovaj se obrazac nadovezuje na format potvrde koji se podučava u ovoj lekciji.
- **Sastavljanje sadržaja.** Potvrda pečati sve bajtove koje stavite u `result_hash`. Sadržaji iz stvarnog svijeta često su bogatiji od rezultata jednog poziva alata: zaključivanje prije donošenja odluke (predviđanje modela, razmotrene mogućnosti, dokazi i njihova potpunost, procjena rizika, lanac odgovornosti, ishod kontrolne točke) može biti unutar sadržaja i zapečaćeno jednom potvrdom. Tako format potvrde ostaje minimalan, a sheme sadržaja mogu se razvijati za svaku domenu zasebno.
- **Sukladnost među implementacijama.** Više neovisnih implementacija istog formata potvrde (Python, TypeScript, Rust, Go) međusobno se provjerava pomoću zajedničkih testnih vektora. Ako izradite vlastitu implementaciju, provjerom prema objavljenim vektorima potvrđujete kompatibilnost formata na žici.
- **Migracija nakon pojave kvantnih računala.** Ed25519 se danas široko primjenjuje, ali nije otporan na kvantna računala. Sama oznaka `alg` ne znači migraciju: profil mora definirati kodiranje ključeva ML-DSA, kanonske potpisane bajtove, provjeru, pravila za strane koje se oslanjaju na njih, otpornost na vraćanje na slabiju verziju i semantiku prijelaza. Isplanirajte i testirajte prijelaz s dvostrukim potpisom prema zajedničkim vektorima prije nego što iznesete tvrdnje o kompatibilnosti.

## Dodatni resursi

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internetski nacrt IETF-a: Potpisane potvrde odluka za kontrolu pristupa između strojeva</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odgovorna umjetna inteligencija za Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritam digitalnog potpisa na Edwardsovoj krivulji (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Shema kanonikalizacije JSON-a (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparentnost certifikata</a> (konstrukcija Merkleova stabla koju upotrebljavaju potvrde sa selektivnim otkrivanjem)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Potvrde odluka provjerljive izvan mreže</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testni vektori sukladnosti među implementacijama</a> za format potvrde koji se upotrebljava u ovoj lekciji (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentacija za PyNaCl</a> (Ed25519 u Pythonu)

## Prethodna lekcija

[Izrada lokalnih AI agenata](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->