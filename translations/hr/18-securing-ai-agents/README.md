[Pogledajte videozapis lekcije: Osiguravanje AI agenata kriptografskim potvrdama](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Videozapis lekcije i sličicu nakon spajanja dodaje Microsoftov tim za sadržaj, prema obrascu za lekciju 14 / i lekciju 15.)_

# Osiguravanje AI agenata kriptografskim potvrdama

## Uvod

U ovoj lekciji obradit ćemo:

- Zašto su revizijski tragovi AI agenata važni za usklađenost, otklanjanje poteškoća i povjerenje.
- Što je kriptografska potvrda i po čemu se razlikuje od nepotpisanog retka zapisnika.
- Kako izraditi potpisanu potvrdu za poziv alata agenta u običnom Pythonu.
- Kako izvanmrežno provjeriti potvrdu i otkriti neovlaštene izmjene.
- Kako povezati potvrde tako da uklanjanje ili promjena redoslijeda jedne prekida lanac.
- Što potvrde dokazuju, a što izričito ne dokazuju.

## Ciljevi učenja

Po završetku ove lekcije znat ćete:

- Prepoznati načine otkazivanja koji opravdavaju kriptografsku provenijenciju radnji agenta.
- Izraditi potvrdu potpisanu ključem Ed25519 nad kanonskim JSON sadržajem.
- Neovisno provjeriti potvrdu koristeći samo javni ključ potpisnika.
- Otkriti neovlaštene izmjene ponovnim pokretanjem provjere izmijenjene potvrde.
- Izraditi lanac potvrda povezanih sažecima i objasniti zašto je lanac važan.
- Prepoznati granicu između onoga što potvrde dokazuju (pripisivanje, cjelovitost, redoslijed) i onoga što ne dokazuju (ispravnost radnje, utemeljenost pravila).

## Problem: revizijski trag vašeg agenta

Zamislite da ste uveli AI agenta za Contoso Travel. Agent čita zahtjeve korisnika, poziva API za letove da bi pronašao mogućnosti i u ime korisnika rezervira sjedala. Prošlog je tromjesečja agent obradio 50 000 rezervacija.

Danas dolazi revizor. Postavlja jednostavno pitanje: „Pokažite mi što je vaš agent učinio.”

Predajete mu svoje datoteke zapisnika. Revizor ih pogleda i postavi teže pitanje: „Kako mogu znati da ti zapisnici nisu izmijenjeni?”

To je problem revizijskog traga. Većina današnjih implementacija agenata oslanja se na:

- **Zapisnike aplikacije**: koje zapisuje sam agent i koje može uređivati svatko tko ima pristup datotečnom sustavu.
- **Usluge zapisivanja u oblaku**: zaštićene su od neovlaštenih izmjena na razini platforme, ali samo ako revizor vjeruje njezinu operateru.
- **Zapisnike transakcija baze podataka**: prikladne za promjene u bazi podataka, ali ne i za proizvoljne pozive alata.

Ništa od toga ne može odgovoriti na pitanje revizora, a da revizor ne mora vjerovati nekome (vama, vašem pružatelju usluga u oblaku, dobavljaču baze podataka). Za internu upotrebu takvo je povjerenje često prihvatljivo. Za regulirana radna opterećenja (financije, zdravstvo, sve što podliježe Aktu EU-a o umjetnoj inteligenciji), nije prihvatljivo.

Kriptografske potvrde sužavaju ovaj problem jer omogućuju da se potpisana izjava neovisno
provjeri. Revizoru je i dalje potreban razlog izvan samog sustava da bi vjerovao ključu za potpisivanje i
komponenti koja je sastavila izjavu. Ugrađeni ključ dokazuje unutarnju dosljednost,
a ne identitet izdavatelja ni mjesto provedbe.

## Što je kriptografska potvrda?

Potvrda je JSON objekt koji bilježi što je agent učinio i potpisan je digitalnim potpisom.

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

Ovako izgleda minimalna potvrda:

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

Tri su svojstva ključna:

1. **Potpis**. Potvrdu potpisuje pristupnik agenta privatnim ključem Ed25519. Svatko tko ima odgovarajući javni ključ može izvanmrežno provjeriti potpis. Strana koja se oslanja na taj ključ mora ga unaprijed odrediti ili dohvatiti iz pouzdanog registra izvan potvrde. Neovlaštena izmjena bilo kojeg potpisanog polja poništava potpis.

2. **Kanonsko kodiranje**. Prije potpisivanja potvrda se serijalizira primjenom sheme JSON Canonicalization Scheme (JCS, RFC 8785). Time se osigurava da dvije implementacije koje izrađuju istu logičku potvrdu daju identičan izlaz na razini bajtova. Bez kanonizacije različiti JSON serijalizatori proizveli bi različite potpise za isti sadržaj.

3. **Povezivanje sažecima**. Polje `previous_receipt_hash` povezuje svaku potvrdu s prethodnom. Uklanjanje potvrde ili promjena njezina redoslijeda prekida prikazani niz. Otkrivanje skraćivanja ili preinake koju je izvršio potpisnik zahtijeva i unaprijed određenu glavu trenutačnog lanca, neovisno svjedočenu kontrolnu točku ili autentificiranu obvezu za zatvorenu populaciju.

Zajedno ta svojstva pružaju tri jamstva:

- **Pripisivanje ključu**: ovaj je ključ potpisao ovaj sadržaj. Za povezivanje s organizacijskim ili ljudskim identitetom potrebno je pouzdano povezivanje s ključem.
- **Cjelovitost**: sadržaj nije promijenjen nakon potpisivanja.
- **Redoslijed unutar provjerenog niza**: ova je potvrda povezana s tom prethodnom potvrdom.

## Izrada potvrde u Pythonu

Za izradu potvrde nije vam potrebna posebna biblioteka. Kriptografske primitive široko su dostupne, a logika obuhvaća tek nekoliko desetaka redaka Pythona.

Praktične vježbe u `code_samples/18-signed-receipts.ipynb` prolaze kroz cijeli postupak. Bilježnica s praćenjem izvornog koda `code_samples/18-signed-receipts.execution-receipt.json` bilježi točan sažetak bilježnice, okruženje Pythona, broj ćelija i provjere iz posljednjeg čistog izvođenja, bez mijenjanja spremljenih izlaza lekcije. Sažeta verzija:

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

Provjera je obrnuti postupak:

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

Ova funkcija prima potvrdu i javni ključ izdavatelja te vraća `True` ako je potpis valjan, a `False` u suprotnom, uključujući slučaj neispravno oblikovanog ulaza. Nema mrežnog poziva ni usluge provjere: kad imate ključ izdavatelja, provjera je u potpunosti lokalna i izvanmrežna. I dalje vam je potreban taj ključ, pribavljen iz nekog izvora koji nije sama potvrda.

Da bi se pokazalo otkrivanje neovlaštenih izmjena, bilježnica prolazi kroz sljedeće:

1. Izrada valjane potvrde i potvrda da prolazi provjeru.
2. Izmjena jednog bajta polja `tool_args_hash` .
3. Ponovno pokretanje provjere i uočavanje njezina neuspjeha.
4. Ponovna neovlaštena izmjena, ali ovaj put potpisivanje novim ključem koji je napadač generirao i ugrađivanje tog ključa u potvrdu.

Četvrti je korak vrijedan posebnog razmatranja. Ta je potvrda interno dosljedna: njezin je potpis valjan za njezin sadržaj i ključ koji sadrži, pa prolazi provjeru u odnosu na ključ unutar nje. Ne prolazi jedino kad je provjerite stvarnim ključem izdavatelja. Drugi i treći korak otkrivaju napadača koji se nije potrudio ponovno potpisati; četvrti otkriva onoga koji jest.

Ovo je praktičan prikaz toga da su potvrde vidljivo zaštićene od neovlaštenih izmjena: svaka promjena potpisanog polja narušava potpis, pod uvjetom da provjeru obavite ključem koji nije dostavio napadač. Sam `signature` objekt nalazi se izvan potpisanih bajtova, zbog čega ključ kojim provjeravate mora potjecati iz izvora koji nije sama potvrda.

## Povezivanje potvrda za višekoračne agente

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

Svaka potvrda bilježi sažetak prethodne potvrde. Da bi neprimjetno uklonio potvrdu 2, napadač bi morao učiniti jedno od sljedećeg:

- Izmijeniti polje `previous_receipt_hash` potvrde 3 (čime bi se poništio potpis potvrde 3), ILI
- Izraditi novi potpis za izmijenjenu potvrdu 3 (za to je potreban privatni ključ agenta).

Ako se privatni ključ nalazi u hardverskom trezoru ključeva, a provjeravatelji svaku potvrdu provjeravaju javnim ključem izdavatelja, pribavljenim neovisno (iz objavljenog skupa JWK-ova ili unaprijed određene konfiguracijske vrijednosti), nijedan od napada ne može se izvesti bez otkrivanja. Nije dovoljno objaviti ključ unutar svake potvrde: napadač može ponovno potpisati vlastitim ključem i umjesto njega ugraditi taj ključ, što je upravo ono što pokazuje fixture `04_resigned_receipt.json`.

Bilježnica prolazi kroz sljedeće:

1. Izradu lanca od tri potvrde.
2. Provjeru da se polje svake potvrde `previous_receipt_hash` podudara sa stvarnim sažetkom prethodne potvrde.
3. Neovlaštenu izmjenu potvrde u sredini i uočavanje prekida lanca upravo na tom mjestu.

Tako izrađujete revizijski trag koji vanjski revizor može provjeriti koristeći vlastite
unaprijed određene ključeve izdavatelja i kontrolne točke lanca, bez povjerenja u vašu promjenjivu pohranu zapisnika.

## Щo potvrde dokazuju (i što ne dokazuju)

Ovo je najvažniji odjeljak ove lekcije. Potvrde su moćne, ali njihova je moć ograničena.

**Potvrde dokazuju tri stvari:**

1. **Pripisivanje**: određeni je ključ potpisao određeni sadržaj.
2. **Cjelovitost**: sadržaj nije promijenjen nakon potpisivanja.
3. **Redoslijed unutar prikazanog, provjerenog niza**: ova je potvrda povezana s tom prethodnom potvrdom.

**Potvrde NE dokazuju:**

1. **Ispravnost**: da je radnja agenta bila ispravna. Potvrda se može jednako lako potpisati za pogrešan odgovor kao i za točan.
2. **Usklađenost s pravilima**: da je pravilo navedeno u `policy_id` doista procijenjeno ili da bi dopustilo ovu radnju da je provjereno. Potvrda bilježi ono što se tvrdi, a ne ono što je provedeno.
3. **Identitet izvan samog ključa**: potvrda kaže „ovaj je ključ potpisao ovaj sadržaj”. Ne kaže „ova je osoba to odobrila”. Za povezivanje ključa s osobom ili organizacijom potrebna je zasebna infrastruktura identiteta (kao što su direktorij, registar javnih ključeva itd.).
4. **Istinitost ulaznih podataka**: ako agent primi manipulirani upit i postupi prema njemu, potvrda vjerno bilježi radnju. Potvrde nastaju nakon provjere ulaznih podataka i nisu njezina zamjena.
5. **Izvršenje ili učinak u stvarnom svijetu**: potvrda nakon poziva bilježi ono za što njezin izdavatelj tvrdi da se dogodilo. Za dokazivanje prihvaćanja ili usklađivanje vanjskog učinka potrebni su dokazi sa stvarne granice izvršitelja ili pružatelja usluge.
6. **Potpunost**: odsutna potvrda može značiti da je radnja blokirana, izostavljena, izgubljena ili da nije zabilježena. Odsutnost postaje dokaz samo unutar autentificirane zatvorene populacije.
7. **Pouzdano vrijeme**: potpisana vremenska oznaka dokazuje da je potpisnik naveo tu vrijednost, a ne da je ona točna. Pouzdano vrijeme zahtijeva zaseban vremenski autoritet ili svjedočenu kontrolnu točku.

**Ključ u potvrdi nije ključ kojim provjeravate.** To proizlazi iz treće točke i jedino je mjesto gdje ta razlika mora promijeniti vaš kod, a ne samo vaše razumijevanje. Polje `public_key` u gornjem primjeru služi tome da primjer bude samostalno razumljiv. Provjeravatelj mu nikad ne smije vjerovati. Svatko može uzeti potvrdu, izmijeniti je, potpisati ključem koji je sam generirao i ugraditi taj ključ; takav rezultat savršeno prolazi provjeru u odnosu na samoga sebe. To je fixture `04_resigned_receipt.json` u `sample_receipts/`, i zato `verify_receipt` iznad prima ključ kao argument umjesto da ga čita iz potvrde. Neovisno pribavite ključ izdavatelja iz skupa JWK-ova u nastavku kontrolnog popisa za produkciju ili iz nekog drugog unaprijed određenog pouzdanog izvora te provjeru obavite tim ključem. Potpis provjeren ključem koji je stigao u istoj omotnici dokazuje samo da je omotnica interno dosljedna.

Ova je granica važna iz dva razloga:

- Pokazuje vam za što su potvrde korisne: za omogućavanje revizije ponašanja agenta i zaštitu od neovlaštenih izmjena, čak i preko organizacijskih granica.
- Pokazuje vam koje su dodatne slojeve još potrebne: provjeru ulaznih podataka (lekcija 6), provedbu pravila (ukratko obrađenu u nastavku)i infrastrukturu identiteta (izvan opsega ove lekcije).

Česta je pogreška pretpostaviti da „imamo potvrde” znači „pod našim smo upravljanjem”. To nije točno. Potvrde su temelj. Upravljanje je sustav koji gradite na njemu.

## Povezivanje potpisa odobravatelja s točno određenom radnjom

Treća točka iznad zaslužuje zaseban odjeljak: potvrda radnje kaže „ovaj je ključ potpisao ovaj sadržaj”, a nikad „neka je osoba to odobrila”. Za radnje visokog rizika (povrati novca, brisanja, bankovni prijenosi), zaseban potpis odobravatelja može se povezati s točno određenom radnjom. Povezivanje tog ključa s osobom i provjera njezine prisutnosti ostaju zasebne odgovornosti.

Dopunska bilježnica `code_samples/human-authorization-receipts.ipynb` dodaje drugu vrstu potvrde, `human.approval.v1`, u istom obliku omotnice kao i potvrde iz lekcije (tipizirani sadržaj koji je potpisan ključem Ed25519 nad njegovim kanonskim bajtovima JCS-a, pri čemu je objekt `signature` izvan potpisanih bajtova). Ključ odobravatelja potpisuje **cjelokupnu kanonsku radnju i njezin sažetak**; ključ agenta potpisuje tvrdnju koja sadržava **isti sažetak radnje** i `parent_approval_ref`, `receipt_hash` odobrenja, prema istoj konvenciji kao `previous_receipt_hash` u lancu koji ste izradili iznad. Jedna `verify_chain` provjera oba artefakta uz korištenje **zasebnih unaprijed određenih registara ključeva** (ključevi odobravatelja nasuprot ključevima agenta), pa je putanja koda zajednička, ali ovlasti nikad nisu.

Svojstvo koje se time postiže, pažljivo sročeno: *unaprijed određeni ključ odobravatelja potpisao je upravo tu
radnju, a ključ agenta kasnije je potpisao izjavu koja sadržava isti sažetak radnje.*
To je koristan dokaz, ali samo po sebi ne dokazuje da je radnja izvršena. Da biste
kontrolirali izvršenje, točno određeno odobrenje mora se također rezervirati i iskoristiti jednom na
stvarnoj granici izvršitelja; nepoznati ishodi kod pružatelja usluge moraju ostati nepoznati, a ne biti
naslijepo ponovno pokušani. Testni slučajevi odbijanja u bilježnici provjeravaju sloj lanca potvrda:

- neovlaštene izmjene, zbunjeni zastupnik, krivotvoreni ključevi na obje strane i neispravno oblikovani ulazni podaci;
- **zastarjele ovlasti**: potpis koji se i dalje može provjeriti ipak se odbija jer se verzija pravila promijenila, ključ odobravatelja uklonjen je iz unaprijed određenog registra ili je odobrenje isteklo prije navedenog vremena provjere;
- **zamjena sažetka**: valjano potpisana potvrda radnje koja upućuje na *stvarno* odobrenje kojim se odobrava *drugačija* kanonska radnja.

Svaka pogreška dovodi do odbijanja s posebnim razlogom, pa revizor iz zapisa o odbijanju može utvrditi jesu li ovlasti zastarjele ili se tvrdnja o radnji promijenila. Provjera je samo za čitanje i može se ponavljati: ne troši odobrenje niti poziva pružatelja usluge. Zaseban izvršitelj mora imati trajnu, atomsku zaštitu od ponovne reprodukcije te izričite ishode uspjeha, neuspjeha i neodređenog ishoda. Potvrda ljudskog odobrenja edukativna je kombinacija definirana ovom lekcijom, a ne vrsta potvrde definirana u `draft-farley-acta-signed-receipts`.

## Reference za produkciju

Pythonov kod u ovoj je lekciji namjerno minimalan kako biste mogli pročitati svaki redak i točno razumjeti što se događa. U produkciji imate dvije mogućnosti:

1. **Izravno se osloniti na kriptografske primitive.** Gore prikazanih 50 redaka dovoljno je za mnoge slučajeve upotrebe. PyNaCl (Ed25519) i paket `jcs` za kanonski JSON (kanonski JSON) dobro su održavane i revidirane biblioteke.

2. **Upotrijebiti produkcijsku biblioteku za potvrde.** Nekoliko projekata otvorenog koda implementira isti obrazac s dodatnim značajkama (rotacija ključeva, skupna provjera, distribucija skupa JWK i integracija s mehanizmima za pravila):
   - Cjevovod za potpisivanje upotrebljava konvencije JCS-a i opsega potpisa iz neovisnog internetskog nacrta IETF-a ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revizija 02). Ova lekcija koristi jednostavnu edukativnu potvrdu, koja se razlikuje od omotnice iz nacrta `{payload, signature}` i ne predstavlja se kao implementacija usklađena s nacrtom. Nacrt objavljuje zajednički skup testova sukladnosti ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) za implementacije namijenjene njegovu žičnom formatu.
   - Microsoft Agent Governance Toolkit povezuje potvrde s odlukama o pravilima temeljenima na Cedaru; pogledajte Tutorial 33 u tom repozitoriju za primjer od početka do kraja.
   - Paketi `protect-mcp` (npm) i `@veritasacta/verify` (npm) pružaju implementaciju potpisivanja potvrda i izvanmrežne provjere temeljenu na Nodeu, namijenjenu omatanju bilo kojeg MCP poslužitelja revizijskim tragom otpornim na neovlaštene izmjene, uključujući tijek suglasnosti s odgodom u kojem pauzirana radnja izdaje potvrdu odobrenja povezanu s sažetkom radnje (koju u tijeku na stolnom računalu podržava WebAuthn), isti obrazac potvrde odobrenja kao u gornjoj bilježnici o ljudskom odobrenju.
   - SDK **[nobulex](https://github.com/arian-gogani/nobulex)** za Python (`pip install nobulex`) pruža isti obrazac potpisivanja Ed25519 + JCS u Pythonu, s integracijama za LangChain i CrewAI, uključujući objavljene testne vektore za unakrsnu provjeru i mapiranje usklađenosti koje je pridoneseno putem [zahtjeva za povlačenje OWASP-a #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protokol EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** pruža komplementarni sloj za provedbu točno određene radnje: izvanmrežno provjerljive potvrde odobrenja, ovlasti WebAuthn ili kvoruma s unaprijed postavljenim povjerenjem, jednokratnu potrošnju na granici izvršitelja i izričit put za neodređeni ishod. Njegovi adapteri za radne okvire tretiraju potvrdu kao nužan dokaz, a ne kao dokaz da je došlo do vanjskog učinka.

Odluka o tome hoćete li sve izraditi sami ili upotrijebiti biblioteku nalik je odluci o tome hoćete li napisati vlastitu biblioteku JWT ili upotrijebiti provjerenu: oba su pristupa razumna; biblioteka štedi vrijeme i smanjuje opseg revizije; pristup od nule prisiljava vas da razumijete svaki primitiv. Ova lekcija poučava pristupu od nule kako biste stekli temelje za obje mogućnosti.

## Provjera znanja

Provjerite svoje razumijevanje prije nego što prijeđete na praktičnu vježbu.

**1. Potvrda je potpisana agentovim privatnim ključem Ed25519. Revizor ima samo javni ključ. Može li revizor izvanmrežno provjeriti potvrdu?**

<details>
<summary>Odgovor</summary>

Da, za kriptografsku provjeru potrebni su samo javni ključ i potpisani bajtovi. Revizor
i dalje mora pribaviti i unaprijed postaviti prihvaćeni javni ključ neovisno o potvrdi.
Nakon uspostave te konfiguracije povjerenja nije potreban mrežni poziv.
</details>

**2. Napadač mijenja polje `policy_id` u potvrdi kako bi tvrdio da je nad njom primijenjeno permisivnije pravilo. Potpis je izračunan nad izvornim sadržajem. Što se događa tijekom provjere?**

<details>
<summary>Odgovor</summary>

Provjera ne uspijeva. Potpis je izračunan nad kanonskim bajtovima izvornog sadržaja; izmjena bilo kojeg polja u sadržaju mijenja te bajtove, čime potpis postaje nevaljan. Napadaču bi za izradu novog valjanog potpisa trebao privatni ključ, koji nema.
</details>

**3. Zašto potvrda sadrži sažetak `tool_args_hash` i sažetak `result_hash` umjesto neobrađenih argumenata i rezultata?**

<details>
<summary>Odgovor</summary>

Dva su razloga. Prvo, potvrdu će možda trebati arhivirati ili prenositi u okruženjima u kojima je otkrivanje neobrađenog sadržaja (osobnih podataka ili poslovnih podataka) problem. Sažimanje čuva malu veličinu potvrde i privatnost sadržaja; revizor provjerava podudara li se sažetak sa zasebno pohranjenom kopijom stvarnog sadržaja. Drugo, sažeci imaju fiksnu veličinu; veličina potvrde sa sažecima ograničena je bez obzira na veličinu ulaza i izlaza.
</details>

**4. Polje `previous_receipt_hash` u potvrdi povezuje svaku potvrdu s prethodnom. Ako napadač neprimjetno izbriše potvrdu iz sredine lanca, što postaje nevaljano?**

<details>
<summary>Odgovor</summary>

Svaka potvrda koja slijedi nakon izbrisane. Njihova polja `previous_receipt_hash` više se ne podudaraju sa stvarnim lancem (jer potvrda na koju su se pozivale više ne postoji ili lanac sada upućuje na drugu prethodnu potvrdu). Kako bi prikrio brisanje, napadač bi morao ponovno potpisati svaku kasniju potvrdu, a za to mu je potreban privatni ključ izdavatelja. Ponovno potpisivanje bilo kojim drugim ključem neće proći provjeru ključem izdavatelja.
</details>

**5. Potvrda je uspješno provjerena. Dokazuje li to da je agentova radnja bila ispravna, valjana ili usklađena s pravilima?**

<details>
<summary>Odgovor</summary>

Ne. Uz unaprijed postavljen ključ i kontekst lanca, valjana potvrda dokazuje pripisivanje potpisa,
cjelovitost sadržaja i povezanost s predočenom prethodnom potvrdom. Ona NE dokazuje da je
radnja bila ispravna ili izvršena, da su pravila procijenjena, da je vremenska oznaka
pouzdana ni da je skup zapisa potpun. To je najvažnije ograničenje ove lekcije.
</details>

## Praktična vježba

Otvorite `code_samples/18-signed-receipts.ipynb` i dovršite sva četiri odjeljka:

1. **Odjeljak 1**: Potpišite svoju prvu potvrdu i provjerite je.
2. **Odjeljak 2**: Neovlašteno izmijenite potvrdu i uočite neuspjelu provjeru.
3. **Odjeljak 3**: Izradite lanac od triju potvrda i provjerite cjelovitost lanca.
4. **Odjeljak 4**: Primijenite obrazac na agenta izrađenog s Microsoft Agent Frameworkom: omotajte poziv alata potpisivanjem potvrde, a zatim neovisno provjerite potvrdu.

**Dodatni izazov 1:** proširite shemu potvrde dodatnim poljem po vlastitom izboru (na primjer, ID-jem zahtjeva za praćenje), ažurirajte kanonsku logiku potpisivanja tako da ga uključi i provjerite može li se potvrda i dalje uspješno provjeriti nakon ponovne serijalizacije i deserijalizacije. Zatim izmijenite polje nakon potpisivanja i provjerite neuspjeh provjere. Tako ćete razumjeti kako svaki bajt kanonskog kodiranja pridonosi potpisu.

**Dodatni izazov 2:** izračunajte SHA-256 sažetak dviju svojih potvrda zajedno (spojite njihove kanonske bajtove determinističkim redoslijedom) i ugradite dobiveni sažetak kao novo polje u treću potvrdu prije njezina potpisivanja. Provjerite mogu li se sve tri potvrde i dalje uspješno provjeriti nakon ponovne serijalizacije i deserijalizacije. Upravo ste izradili dokaz uključenosti u jednom koraku: svatko tko posjeduje treću potvrdu može dokazati da su prve dvije postojale u trenutku njezina potpisivanja, bez otkrivanja njihova sadržaja. To je obrazac koji potvrde sa selektivnim otkrivanjem primjenjuju u velikom opsegu (Merkleove obveze, RFC 6962).

## Zaključak

Kriptografske potvrde agentima umjetne inteligencije pružaju revizijski trag koji je:

- **Neovisno provjerljiv uz unaprijed postavljeno povjerenje**: strana koja posjeduje prihvaćene javne ključeve i potpisane bajtove može provjeriti potvrdu bez ovisnosti o usluzi.
- **Otporan na neovlaštene izmjene**: svaka izmjena poništava potpis.
- **Prijenosan**: potvrda je mala JSON datoteka; može se arhivirati, prenositi i provjeravati bilo gdje.
- **Usklađen sa standardima**: temelji se na Ed25519 (RFC 8032), JCS-u (RFC 8785)i SHA-256, sve su to široko primijenjeni primitivni elementi.

One nisu zamjena za provjeru valjanosti ulaza, provedbu pravila, prihvat izvršitelja,
dokaze o ishodu, kontrole potpunosti ni infrastrukturu identiteta. One su temelj
za te slojeve. U reguliranim tijekovima rada ili tijekovima rada koji uključuju više organizacija potvrde omogućuju neovisnu provjeru konkretnih izjava
izdavatelja prema vlastitoj konfiguraciji povjerenja revizora.

Najvažnija pouka: potvrde dokazuju da je određeni ključ potpisao određeni
sadržaj. Prenesena vremenska oznaka izjava je potpisnika, osim ako nije zasebno potvrđena pouzdanim vremenom. Potvrda
ne dokazuje da je njezin sadržaj istinit, da je radnja izvršena ni da je
skup zapisa potpun. Pomno čuvajte te razlike.

## Kontrolni popis za produkciju

Kad budete spremni prijeći s ove lekcije na uvođenje agenata koji potpisuju potvrde u stvarnom okruženju:

- [ ] **Premjestite ključ za potpisivanje s prijenosnog računala razvojnog inženjera.** Upotrijebite Azure Key Vault, AWS KMS ili hardverski sigurnosni modul. Privatni ključ kojim potpisujete potvrde nikada ne smije biti u sustavu za kontrolu izvornog koda ni pohranjen u običnom tekstu na aplikacijskim računalima.
- [ ] **Uspostavite povjerenje u ključeve za provjeru.** Objavite ključeve putem skupa JWK ili registra, a zatim neka se strane koje se na njih oslanjaju oslanjaju na unaprijed postavljeni identitet prihvaćenog izdavatelja, skup ključeva i pravila rotacije izvan pojedinačnih potvrda. Sam ključ ugrađen u potvrdu nije sidro povjerenja.
- [ ] **Usidrite lanac izvana.** Povremeno zapišite sažetak najnovijeg vrha lanca u zapisnik transparentnosti (Sigstore Rekor, tijelo za vremenske oznake RFC 3161 ili drugi interni sustav) kako bi vanjska strana mogla potvrditi „da je ovaj lanac postojao u to vrijeme”.
- [ ] **Pohranite potvrde na nepromjenjiv način.** Pohrana blobova samo za dodavanje (Azure Storage s pravilima nepromjenjivosti, AWS S3 Object Lock) sprječava insajdera da prepiše povijest na razini pohrane.
- [ ] **Odredite razdoblje zadržavanja.** Mnogi propisi o usklađenosti zahtijevaju višegodišnje zadržavanje. Planirajte rast broja potvrda (svaka potvrda ima ~500 bajtova; agent koji obavlja 10K poziva dnevno stvara ~1,8 GB godišnje).
- [ ] **Dokumentirajte što potvrde ne obuhvaćaju.** Potvrde dokazuju pripisivanje, cjelovitost i redoslijed. Vaš operativni priručnik trebao bi izričito navesti koje se dodatne kontrole (provjera valjanosti ulaza, provedba pravila, ograničavanje brzine, infrastruktura identiteta) primjenjuju uz potvrde u vašem okviru upravljanja.

### Imate još pitanja o zaštiti AI agenata?

Pridružite se poslužitelju Discorda za [Microsoft Foundry](https://aka.ms/ai-agents/discord) kako biste upoznali druge polaznike, sudjelovali u konzultacijama i dobili odgovore na pitanja o AI agentima.

## Nakon ove lekcije

Ova lekcija obrađuje potpisivanje pojedinačnih potvrda i nizove povezane sažecima. Isti primitivni elementi mogu se povezati u nekoliko naprednijih obrazaca na koje biste mogli naići kako vaš okvir upravljanja bude sazrijevao:

- **Selektivno otkrivanje.** Kad se polja potvrde zasebno obvežu (Merkleovim stablom u stilu RFC-a 6962), možete otkriti određena polja pojedinim revizorima i dokazati da ostatak nije izmijenjen, a da ga pritom ne izložite. To je korisno kad ista potvrda mora zadovoljiti i sveobuhvatnu reviziju (kojoj je potrebna potpunost) i propise o smanjenju količine podataka, kao što je GDPR, (koji zahtijevaju da revizor vidi što je manje moguće).
- **Opoziv potvrda.** Ako je ključ za potpisivanje kompromitiran, potreban vam je način da sve potvrde potpisane tim ključem označite kao nepouzdane od određenog trenutka nadalje. Uobičajeni obrasci: kratkotrajni ključevi za potpisivanje uz objavljeni popis opoziva ili zapisnik transparentnosti sa zapisima o opozivu.
- **Bilateralne / potvrde s podijeljenim potpisom.** Neke implementacije dijele potpisani sadržaj na dijelove prije izvršenja (`authorization_*`) i nakon izvršenja (`result_*`) s neovisnim potpisima, što je korisno kad odluku o odobrenju i opaženi rezultat stvaraju različiti akteri ili u različito vrijeme. To se nadograđuje na format potvrde iz ove lekcije.
- **Sastavljanje sadržaja.** Potvrda zapečaćuje koje god bajtove u nju stavite `result_hash`. Sadržaji iz stvarnog svijeta često su bogatiji od rezultata jednog poziva alata: zaključivanje prije odluke (predviđanje modela, razmotrene mogućnosti, dokazi i njihova potpunost, procjena rizika, lanac odgovornosti, ishod kontrolne točke) sve to može biti unutar sadržaja, zapečaćeno jednom potvrdom. Tako format potvrde ostaje minimalan, a sheme sadržaja mogu se razvijati za svaku domenu zasebno.
- **Usklađenost među implementacijama.** Više neovisnih implementacija istog formata potvrde (Python, TypeScript, Rust, Go) unakrsno se provjerava pomoću zajedničkih testnih vektora. Ako izradite vlastitu implementaciju, provjera prema objavljenim vektorima potvrđuje kompatibilnost žičnog formata.
- **Prijelaz na postkvantnu kriptografiju.** Ed25519 je danas široko primijenjen, ali nije otporan na kvantna računala. Sama oznaka `alg` ne predstavlja prijelaz: profil mora definirati kodiranje ključeva ML-DSA, kanonske potpisane bajtove, provjeru, pravila za strane koje se oslanjaju na potpis, otpornost na vraćanje na slabiju zaštitu i semantiku prijelaza. Isplanirajte i testirajte prijelaz s dvostrukim potpisom prema zajedničkim vektorima prije nego što ustvrdite da je kompatibilan.

## Dodatni resursi

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internetski nacrt IETF-a: Potpisane potvrde odluka za kontrolu pristupa između strojeva</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odgovorna umjetna inteligencija za Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritam digitalnog potpisa s krivuljom Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Shema kanonizacije JSON-a (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparentnost certifikata</a> (Konstrukcija Merkleova stabla koja se upotrebljava u potvrdama sa selektivnim otkrivanjem)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Izvanmrežno provjerljive potvrde odluka</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testni vektori za provjeru usklađenosti među implementacijama</a> za format potvrde upotrijebljen u ovoj lekciji (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentacija za PyNaCl</a> (Ed25519 u Pythonu)

## Prethodna lekcija

[Izrada lokalnih AI agenata](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->