[Pozrite si video lekcie: Zabezpečenie agentov AI pomocou kryptografických potvrdení](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video lekcie a miniatúru po zlúčení doplní tím Microsoftu podľa vzoru lekcie 14 / a 15.)_

# Zabezpečenie agentov AI pomocou kryptografických potvrdení

## Úvod

V tejto lekcii sa dozviete:

- Prečo sú auditné záznamy agentov AI dôležité z hľadiska súladu, ladenia a dôvery.
- Čo je kryptografické potvrdenie a čím sa líši od nepodpísaného riadka denníka.
- Ako vytvoriť podpísané potvrdenie o volaní nástroja agentom v čistom jazyku Python.
- Ako overiť potvrdenie offline a odhaliť neoprávnené zmeny.
- Ako reťaziť potvrdenia tak, aby odstránenie alebo zmena poradia niektorého z nich narušili reťazec.
- Čo potvrdenia dokazujú a čo výslovne nedokazujú.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Identifikovať režimy zlyhania, ktoré odôvodňujú kryptografický pôvod akcií agenta.
- Vytvoriť potvrdenie podpísané algoritmom Ed25519 nad kanonickým dátovým obsahom JSON.
- Nezávisle overiť potvrdenie iba pomocou verejného kľúča podpisovateľa.
- Odhalením neoprávnených zmien opätovným overením upraveného potvrdenia.
- Vytvoriť sekvenciu potvrdení prepojených hashmi a vysvetliť, prečo je reťazec dôležitý.
- Rozpoznať hranicu toho, čo potvrdenia dokazujú (priradenie ku kľúču, integritu, poradie) a čo nedokazujú (správnosť akcie, opodstatnenosť pravidiel).

## Problém: auditný záznam vášho agenta

Predstavte si, že ste nasadili agenta AI pre spoločnosť Contoso Travel. Agent číta požiadavky zákazníkov, volá rozhranie API letov, aby vyhľadal možnosti, a rezervuje miesta v mene zákazníkov. Minulý štvrťrok agent spracoval 50 000 rezervácií.

Dnes príde audítor. Položí jednoduchú otázku: „Ukážte mi, čo váš agent urobil.“

Odovzdáte mu súbory denníkov. Audítor sa na ne pozrie a položí ťažšiu otázku: „Ako viem, že tieto denníky neboli upravené?“

Toto je problém auditných záznamov. Väčšina dnešných nasadení agentov sa spolieha na:

- **Denníky aplikácie**: ktoré zapisuje samotný agent a môže ich upraviť ktokoľvek s prístupom k súborovému systému.
- **Cloudové služby zaznamenávania udalostí**: odolné voči neoprávneným zmenám na úrovni platformy, ale iba vtedy, ak audítor dôveruje prevádzkovateľovi platformy.
- **Denníky databázových transakcií**: vhodné na zmeny v databáze, nie však na ľubovoľné volania nástrojov.

Žiadna z týchto možností nedokáže odpovedať na otázku audítora bez toho, aby mu vyžadovala niekomu dôverovať (vám, poskytovateľovi cloudu, dodávateľovi databázy). Na interné použitie je takáto dôvera často prijateľná. Pri regulovaných pracovných úlohách (vo financiách, zdravotníctve či v čomkoľvek, na čo sa vzťahuje akt EÚ o umelej inteligencii)to tak nie je.

Kryptografické potvrdenia zmierňujú tento problém tým, že vytvárajú podpísané vyhlásenie, ktoré možno nezávisle
overiť. Audítor stále potrebuje dôvod získaný nezávisle od samotného vyhlásenia, aby dôveroval podpisovaciemu kľúču a
komponentu, ktorý vyhlásenie vytvoril. Kľúč vložený do potvrdenia dokazuje vnútornú konzistentnosť,
nie totožnosť vydavateľa ani miesto vynucovania pravidiel.

## Čo je kryptografické potvrdenie?

Potvrdenie je objekt JSON, ktorý zaznamenáva, čo agent urobil, a je podpísaný digitálnym podpisom.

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

Minimálne potvrdenie vyzerá takto:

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

Dôležitú úlohu zohrávajú tri vlastnosti:

1. **Podpis**. Potvrdenie podpisuje brána agenta pomocou súkromného kľúča Ed25519. Podpis môže offline overiť každý, kto má zodpovedajúci verejný kľúč. Strana, ktorá sa na podpis spolieha, musí tento kľúč vopred určiť alebo ho získať z dôveryhodného registra mimo potvrdenia. Neoprávnená zmena ktoréhokoľvek podpísaného poľa zneplatní podpis.

2. **Kanonické kódovanie**. Pred podpisom sa potvrdenie serializuje pomocou schémy kanonikalizácie JSON (JCS, RFC 8785). Vďaka tomu vytvoria dve implementácie, ktoré vytvoria rovnaké logické potvrdenie, identický výstup bajt po bajte. Bez kanonikalizácie by rôzne serializátory JSON vytvorili pre rovnaký obsah rôzne podpisy.

3. **Reťazenie hashov**. Pole `previous_receipt_hash` prepája každé potvrdenie s predchádzajúcim. Odstránenie alebo zmena poradia potvrdenia naruší predloženú sekvenciu. Odhalenie skrátenia reťazca alebo jeho prepísania pod kontrolou podpisovateľa si však vyžaduje aj vopred určenú aktuálnu hlavu reťazca, nezávisle dosvedčený kontrolný bod alebo autentifikovaný záväzok zahŕňajúci celý súbor.

Tieto vlastnosti spolu poskytujú tri záruky:

- **Priradenie ku kľúču**: tento kľúč podpísal tento obsah. Priradenie ku konkrétnej organizácii alebo osobe si vyžaduje dôveryhodné prepojenie s kľúčom.
- **Integrita**: obsah sa od podpísania nezmenil.
- **Poradie v rámci overenej sekvencie**: toto potvrdenie odkazuje na predchádzajúce.

## Vytvorenie potvrdenia v jazyku Python

Na vytvorenie potvrdenia nepotrebujete špeciálnu knižnicu. Kryptografické primitíva sú široko dostupné a logika zaberie len niekoľko desiatok riadkov kódu Python.

Praktické cvičenia v `code_samples/18-signed-receipts.ipynb` vás prevedú celým postupom. Zdrojovo spravovaný `code_samples/18-signed-receipts.execution-receipt.json` zaznamenáva presný hash notebooku, prostredie Pythonu, počet buniek a kontroly z posledného čistého spustenia bez zmeny uložených výstupov lekcie. Stručné zhrnutie:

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

To je celý proces podpisovania. Cvičenia v notebooku vás prevedú každým krokom.

## Overenie potvrdenia a odhalenie neoprávnených zmien

Overovanie je opačný postup:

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

Táto funkcia prijme potvrdenie a verejný kľúč vydavateľa a vráti `True` ak je podpis platný, a `False` v opačnom prípade, aj keď je vstup v nesprávnom formáte. Netreba volať sieť ani overovaciu službu: keď máte kľúč vydavateľa, overenie prebieha celé lokálne a offline. Stále však potrebujete tento kľúč, ktorý musíte získať odinakiaľ než zo samotného potvrdenia.

Ak si chcete vyskúšať odhaľovanie neoprávnených zmien, notebook vás prevedie týmito krokmi:

1. Vytvorenie platného potvrdenia a overenie, že prejde kontrolou.
2. Zmena jedného bajtu poľa `tool_args_hash` .
3. Opätovné overenie a zistenie, že zlyhalo.
4. Opätovná neoprávnená zmena, tentoraz však s novým podpisom vytvoreným útočníkom a s vložením jeho kľúča do potvrdenia.

Pri štvrtom kroku sa oplatí zastaviť a zamyslieť sa. Toto potvrdenie je vnútorne konzistentné: jeho podpis je platný pre jeho obsah aj pre kľúč, ktorý obsahuje, takže pri overení pomocou kľúča vloženého doň prejde. Zlyhá iba pri kontrole skutočným kľúčom vydavateľa. Kroky 2 a 3 odhalia útočníka, ktorý sa neunúval podpis obnoviť; krok 4 odhalí toho, ktorý to urobil.

Toto je praktická ukážka toho, že potvrdenia umožňujú odhaliť neoprávnené zmeny: každá zmena podpísaného poľa poruší podpis, ak overujete pomocou kľúča, ktorý útočník nedodal. Samotný `signature` objekt je mimo podpísaných bajtov, a preto musí kľúč, pomocou ktorého overujete, pochádzať odinakiaľ než zo samotného potvrdenia.

## Reťazenie potvrdení pre viackrokových agentov

Jedno podpísané potvrdenie chráni jednu akciu. Reťazec potvrdení chráni sekvenciu akcií.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Každé potvrdenie zaznamenáva hash predchádzajúceho potvrdenia. Ak chce útočník potichu odstrániť potvrdenie 2, musí buď:

- upraviť pole `previous_receipt_hash` v potvrdení 3 (čím sa zneplatní podpis potvrdenia 3), ALEBO
- sfalšovať nový podpis upraveného potvrdenia 3 (čo si vyžaduje súkromný kľúč agenta).

Ak je súkromný kľúč v hardvérovom trezore kľúčov a overovatelia kontrolujú každé potvrdenie pomocou verejného kľúča vydavateľa, ktorý získali nezávisle (napríklad zo zverejnenej množiny JWK alebo z vopred určeného konfiguračného údaja), žiadny z týchto útokov nemožno vykonať bez odhalenia. Zverejniť kľúč v každom potvrdení nestačí: útočník môže potvrdenie znovu podpísať vlastným kľúčom a vložiť namiesto neho ten, čo je súčasťou testovacej fixtúry `04_resigned_receipt.json`.

Notebook vás prevedie týmito krokmi:

1. Vytvorenie reťazca troch potvrdení.
2. Overenie, že hash každého potvrdenia v poli `previous_receipt_hash` zodpovedá skutočnému hashu predchádzajúceho potvrdenia.
3. Neoprávnená zmena jedného potvrdenia uprostred a pozorovanie, že reťazec sa naruší presne v tomto bode.

Takto vytvoríte auditný záznam, ktorý môže externý audítor overiť pomocou svojich
vlastných vopred určených kľúčov vydavateľa a kontrolných bodov reťazca, bez dôvery v vaše meniteľné úložisko denníkov.

## Čo potvrdenia dokazujú (a čo nedokazujú)

Toto je najdôležitejšia časť tejto lekcie. Potvrdenia sú užitočné, ale ich možnosti majú svoje hranice.

**Potvrdenia dokazujú tri veci:**

1. **Priradenie ku kľúču**: konkrétny kľúč podpísal konkrétny dátový obsah.
2. **Integritu**: dátový obsah sa od podpísania nezmenil.
3. **Poradie v predloženej a overenej sekvencii**: toto potvrdenie odkazuje na predchádzajúce.

**Potvrdenia NEdokazujú:**

1. **Správnosť**: že akcia agenta bola správna. Potvrdenie možno podpísať rovnako jednoducho pre nesprávnu odpoveď ako pre správnu.
2. **Súlad s pravidlami**: že pravidlá uvedené v `policy_id` boli skutočne vyhodnotené alebo že by túto akciu povolili, keby sa kontrolovali. Potvrdenie zaznamenáva to, čo sa tvrdilo, nie to, čo sa vynucovalo.
3. **Totožnosť nad rámec kľúča**: potvrdenie hovorí: „Tento kľúč podpísal tento obsah.“ Nehovorí: „Tento človek to schválil.“ Prepojenie kľúča s osobou alebo organizáciou si vyžaduje samostatnú infraštruktúru na správu identít (napríklad adresár, register verejných kľúčov a podobne.).
4. **Pravdivosť vstupov**: ak agent dostane zmanipulovaný pokyn a koná na jeho základe, potvrdenie verne zaznamená túto akciu. Potvrdenia nasledujú až po overení vstupov, nenahrádzajú ho.
5. **Vykonanie alebo účinok v reálnom svete**: potvrdenie vytvorené po volaní zaznamenáva tvrdenie svojho vydavateľa o tom, čo sa stalo. Dôkaz o prijatí alebo zosúladenie externého účinku si vyžaduje dôkazy od skutočného vykonávateľa alebo na hranici poskytovateľa.
6. **Úplnosť**: chýbajúce potvrdenie môže znamenať, že akcia bola zablokovaná, vynechaná, stratená alebo sa pre ňu nevytváral záznam. Neprítomnosť potvrdenia sa stáva dôkazom iba v rámci autentifikovaného uzavretého súboru.
7. **Dôveryhodný čas**: podpísaná časová značka dokazuje, že podpisovateľ uviedol danú hodnotu, nie že bola správna. Dôveryhodný čas si vyžaduje samostatnú časovú autoritu alebo dosvedčený kontrolný bod.

**Kľúč v potvrdení nie je kľúč, ktorým overujete.** Z toho vyplýva tretí bod a práve v tomto prípade musí tento rozdiel ovplyvniť váš kód, nielen vaše chápanie. Pole `public_key` v ukážke vyššie slúži na to, aby bol príklad samostatný. Overovateľ mu nikdy nesmie dôverovať. Ktokoľvek môže vziať potvrdenie, upraviť ho, podpísať vlastným vygenerovaným kľúčom a tento kľúč vložiť do potvrdenia; výsledok sa pri overení voči nemu bezchybne overí. To je ukážka v `04_resigned_receipt.json` ukážke `sample_receipts/`a preto `verify_receipt` vyššie prijíma kľúč ako argument namiesto toho, aby ho čítala z potvrdenia. Kľúč vydavateľa získajte nezávisle, napríklad z množiny JWK uvedenej v produkčnom kontrolnom zozname nižšie alebo z iného vopred určeného dôveryhodného zdroja, a overujte pomocou neho. Podpis overený kľúčom, ktorý prišiel v tej istej obálke, dokazuje iba jej vnútornú konzistentnosť.

Táto hranica je dôležitá z dvoch dôvodov:

- Ukazuje, na čo sú potvrdenia užitočné: na to, aby sa správanie agenta dalo auditovať a aby sa neoprávnené zmeny dali odhaliť aj naprieč organizačnými hranicami.
- Ukazuje, ktoré ďalšie vrstvy stále potrebujete: overovanie vstupov (lekcia 6), vynucovanie pravidiel (stručne opísané nižšie)a infraštruktúru na správu identít (mimo rozsahu tejto lekcie).

Častou chybou je predpoklad, že „máme potvrdenia“ znamená „máme zavedené riadenie“. Nie je to tak. Potvrdenia sú základom. Riadenie je systém, ktorý na nich vybudujete.

## Prepojenie podpisu schvaľovateľa s presnou akciou

Bod 3 vyššie si zaslúži vlastnú časť: potvrdenie akcie hovorí „tento kľúč podpísal tento obsah“, nikdy nie „človek túto akciu schválil“. Pri vysokorizikových akciách (vrátení platieb, odstraňovaní, bankových prevodoch)môže samostatný podpis schvaľovateľa prepojiť presnú akciu. Prepojenie tohto kľúča s človekom a overenie jeho prítomnosti sú samostatné povinnosti.

Nadväzujúci notebook `code_samples/human-authorization-receipts.ipynb` pridáva druhý typ potvrdenia, `human.approval.v1`v rovnakom tvare obálky ako potvrdenia z lekcie (typovaný dátový obsah podpísaný algoritmom Ed25519 nad jeho kanonickými bajtmi JCS, pričom objekt `signature` je mimo podpísaných bajtov). Kľúč schvaľovateľa podpisuje **celú kanonickú akciu a jej súhrn**; kľúč agenta podpisuje tvrdenie obsahujúce **rovnaký súhrn akcie** a `parent_approval_ref`, teda `receipt_hash` schválenia, podľa rovnakej konvencie ako `previous_receipt_hash` v reťazci, ktorý ste vytvorili vyššie. Jeden `verify_chain` overuje oba artefakty pomocou **samostatných vopred určených registrov kľúčov** (kľúčov schvaľovateľov oproti kľúčom agentov), takže cesta vykonávania kódu je spoločná, ale právomoci sa nikdy nemiešajú.

Vlastnosť, ktorú tým získate, možno presne opísať takto: *vopred určený kľúč schvaľovateľa podpísal túto presnú
akciu a kľúč agenta neskôr podpísal vyhlásenie obsahujúce rovnaký súhrn akcie.*
Je to užitočný dôkaz, ale sám osebe nedokazuje, že sa akcia vykonala. Ak chcete
kontrolovať vykonanie, presné schválenie sa musí rezervovať a spotrebovať iba raz na
hranici skutočného vykonávateľa; neznáme výsledky u poskytovateľa musia zostať neznáme, nie sa
naslepo opakovať. Testovacie prípady odmietnutia v notebooku testujú vrstvu reťazenia potvrdení:

- neoprávnené zmeny, zámenu právomocí, sfalšované kľúče na oboch stranách a nesprávne formátované vstupy;
- **zastarané oprávnenie**: podpis sa stále overí, no napriek tomu sa odmietne, pretože sa zmenila verzia pravidiel, kľúč schvaľovateľa bol vyradený z vopred určeného registra alebo schválenie predložený čas overenia už vypršalo;
- **zámena súhrnu**: platne podpísané potvrdenie akcie odkazuje na *skutočné* schválenie, ktoré sa vzťahuje na *inú* kanonickú akciu.

Každé zlyhanie sa odmietne z odlišného dôvodu, takže audítor pri čítaní odmietnutia dokáže rozlíšiť, či oprávnenie zastaralo, alebo sa zmenila deklarovaná akcia. Overovanie je iba na čítanie a možno ho opakovať: nespotrebuje schválenie ani nezavolá poskytovateľa. Samostatný vykonávateľ potrebuje trvalú, atomickú ochranu pred opakovaným použitím a výslovné výsledky úspechu, zlyhania a neurčitého stavu. Potvrdenie o ľudskom schválení je vzdelávacia kompozícia definovaná touto lekciou, nie typ potvrdenia definovaný v `draft-farley-acta-signed-receipts`.

## Produkčné referencie

Kód Pythonu v tejto lekcii je zámerne čo najjednoduchší, aby ste si mohli prečítať každý riadok a presne pochopiť, čo sa deje. V produkčnom prostredí máte dve možnosti:

1. **Postaviť riešenie priamo na kryptografických primitívach.** Vyššie uvedených 50 riadkov stačí na mnohé prípady použitia. PyNaCl (Ed25519) a balík `jcs` pre kanonický JSON (kanonický JSON) sú dobre udržiavané a auditované knižnice.

2. **Použiť produkčnú knižnicu na potvrdenia.** Niekoľko projektov s otvoreným zdrojovým kódom implementuje rovnaký vzor s ďalšími funkciami (rotácia kľúčov, dávkové overovanie, distribúcia JWK Set, integrácia s nástrojmi na tvorbu politík):
   - Podpisový proces využíva konvencie JCS a rozsahu podpisu z nezávislého internetového návrhu IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revízia 02). Vzdelávacie potvrdenie tejto lekcie v jednoduchom formáte sa líši od obálky návrhu `{payload, signature}` a nie je prezentované ako implementácia vyhovujúca návrhu. Návrh zverejňuje spoločnú sadu testov zhody ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) pre implementácie, ktoré používajú jeho formát na prenos údajov.
   - Microsoft Agent Governance Toolkit spája potvrdenia s rozhodnutiami o politikách založenými na Cedar; príklad od začiatku do konca nájdete v návode 33 v tomto úložisku.
   - Balíky `protect-mcp` (npm) a `@veritasacta/verify` (npm) poskytujú implementáciu podpisovania potvrdení a offline overovania založenú na Node, určenú na obalenie ľubovoľného servera MCP auditnou stopou odolnou voči neoprávnenej manipulácii. Zahŕňajú aj postup, pri ktorom sa akcia pozastaví a čaká na spolupodpis a vygeneruje potvrdenie o schválení viazané na súhrn akcie (s podporou WebAuthn v desktopovom postupe), teda rovnaký vzor potvrdenia o schválení ako vo vyššie uvedenom notebooku o autorizácii človekom.
   - Súprava **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) poskytuje rovnaký vzor podpisovania Ed25519 + JCS v jazyku Python s integráciami pre LangChain a CrewAI vrátane zverejnených testovacích vektorov na krížovú validáciu a mapovania súladu, ku ktorému prispel [PR OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** poskytuje doplnkovú vrstvu vynucovania presných akcií: offline overiteľné potvrdenia o schválení, pripnutú autoritu WebAuthn alebo kvóra, jednorazové použitie na hranici vykonávateľa a explicitné spracovanie neurčitého výsledku. Jeho adaptéry pre frameworky považujú potvrdenie za nevyhnutný dôkaz, nie za dôkaz, že došlo k externému účinku.

Rozhodnutie, či si vytvoriť vlastné riešenie alebo použiť knižnicu, sa podobá rozhodnutiu, či napísať vlastnú knižnicu JWT alebo použiť otestovanú: obe možnosti sú rozumné; knižnica šetrí čas a zmenšuje rozsah auditu; postup od nuly vás núti pochopiť každý primitív. Táto lekcia učí postup od nuly, aby ste mali základy pre obe možnosti.

## Overenie znalostí

Pred praktickým cvičením si overte, či ste látke porozumeli.

**1. Potvrdenie je podpísané súkromným kľúčom Ed25519 agenta. Audítor má iba verejný kľúč. Môže audítor overiť potvrdenie offline?**

<details>
<summary>Odpoveď</summary>

Áno, na kryptografické overenie stačí verejný kľúč a podpísané bajty. Audítor
však musí získať a pripnúť prijatý verejný kľúč nezávisle od potvrdenia.
Po nastavení tejto dôvery už nie je potrebné žiadne sieťové volanie.
</details>

**2. Útočník upraví pole `policy_id` potvrdenia a tvrdí, že sa naň vzťahovala benevolentnejšia politika. Podpis bol vytvorený nad pôvodným obsahom. Čo sa stane pri overovaní?**

<details>
<summary>Odpoveď</summary>

Overenie zlyhá. Podpis bol vypočítaný nad kanonickými bajtmi pôvodného obsahu; úpravou ktoréhokoľvek poľa obsahu sa tieto bajty zmenia a podpis sa tým stane neplatným. Útočník by na vytvorenie nového platného podpisu potreboval súkromný kľúč, ktorý nemá.
</details>

**3. Prečo potvrdenie obsahuje `tool_args_hash` a `result_hash` namiesto nespracovaných argumentov a výsledku?**

<details>
<summary>Odpoveď</summary>

Dva dôvody. Po prvé, potvrdenie môže byť potrebné archivovať alebo prenášať v prostrediach, kde únik nespracovaného obsahu ((osobné údaje, obchodné údaje)) predstavuje problém. Hašovanie udržiava potvrdenie malé a obsah súkromný; audítor overí, či sa hash zhoduje so samostatne uloženou kópiou skutočného obsahu. Po druhé, hashe majú pevnú veľkosť; veľkosť potvrdenia s hashmi je obmedzená bez ohľadu na veľkosť vstupov a výstupov.
</details>

**4. Pole `previous_receipt_hash` prepája každé potvrdenie s jeho predchodcom. Ak útočník potichu odstráni jedno potvrdenie zo stredu reťazca, čo sa stane neplatným?**

<details>
<summary>Odpoveď</summary>

Každé potvrdenie vytvorené po odstránenom potvrdení. Ich polia `previous_receipt_hash` už nezodpovedajú skutočnému reťazcu (pretože potvrdenie, na ktoré odkazovali, už neexistuje alebo reťazec teraz ukazuje na iného predchodcu). Ak by útočník chcel odstránenie zatajiť, musel by znova podpísať každé neskoršie potvrdenie, čo vyžaduje súkromný kľúč vydavateľa. Opätovné podpísanie iným kľúčom pri overení pomocou kľúča vydavateľa zlyhá.
</details>

**5. Potvrdenie sa úspešne overí. Dokazuje to, že akcia agenta bola správna, opodstatnená alebo v súlade s politikou?**

<details>
<summary>Odpoveď</summary>

Nie. Pri pripnutom kľúči a kontexte reťazca platné potvrdenie dokazuje priradenie podpisu,
integritu obsahu a prepojenie na predloženého predchodcu. NEDOKAZUJE, že
akcia bola správna alebo vykonaná, že bola vyhodnotená politika, že časová pečiatka je
dôveryhodná ani že je súbor záznamov úplný. Toto je najdôležitejšie obmedzenie v tejto lekcii.
</details>

## Praktické cvičenie

Otvorte `code_samples/18-signed-receipts.ipynb` a dokončite všetky štyri časti:

1. **Časť 1**: Podpíšte svoje prvé potvrdenie a overte ho.
2. **Časť 2**: Pozmeňte potvrdenie a sledujte, ako overenie zlyhá.
3. **Časť 3**: Vytvorte reťazec troch potvrdení a overte jeho integritu.
4. **Časť 4**: Použite tento vzor na agenta vytvoreného pomocou Microsoft Agent Framework: obaľte volanie nástroja podpisovaním potvrdenia a potom potvrdenie nezávisle overte.

**Rozširujúca výzva 1:** rozšírte schému potvrdenia o ďalšie pole podľa vlastného výberu (napríklad ID požiadavky na sledovanie), aktualizujte kanonickú logiku podpisovania tak, aby ho zahŕňala, a overte, že potvrdenie sa naďalej správne serializuje a spätne overuje. Potom po podpise pole upravte a skontrolujte, že overenie zlyhá. Takto si osvojíte, ako každý bajt kanonického kódovania prispieva k podpisu.

**Rozširujúca výzva 2:** Vypočítajte SHA-256 hash dvoch svojich potvrdení dohromady (zreťazte ich kanonické bajty v deterministickom poradí) a pred podpisom vložte výsledný digest ako nové pole do tretieho potvrdenia. Overte, že sa všetky tri potvrdenia naďalej správne serializujú a spätne overujú. Práve ste vytvorili jednokrokový dôkaz zahrnutia: každý, kto má tretie potvrdenie, môže dokázať, že prvé dve existovali v čase jeho podpisu, bez toho, aby musel odhaliť ich obsah. Takto vo veľkom fungujú potvrdenia so selektívnym sprístupnením (záväzky Merkleho stromu, RFC 6962).

## Záver

Kryptografické potvrdenia poskytujú AI agentom auditnú stopu, ktorá je:

- **Nezávisle overiteľná na základe pripnutej dôvery**: strana s prijatými verejnými kľúčmi a podpísanými bajtmi ju môže overiť bez závislosti od služby.
- **Odolná voči neoprávnenej manipulácii**: každá zmena zneplatní podpis.
- **Prenositeľná**: potvrdenie je malý súbor JSON; možno ho archivovať, prenášať a overovať kdekoľvek.
- **V súlade so štandardmi**: postavená na Ed25519 (RFC 8032), JCS (RFC 8785)a SHA-256, čo sú široko používané primitíva.

Nenahrádzajú validáciu vstupov, vynucovanie politík, schvaľovanie vykonávateľom,
dôkazy o výsledkoch, kontroly úplnosti ani infraštruktúru identít. Tvoria základ
pre tieto vrstvy. V regulovaných pracovných postupoch alebo postupoch zahŕňajúcich viacero organizácií umožňujú potvrdenia nezávisle overovať konkrétne
tvrdenia vydavateľa na základe vlastného nastavenia dôvery audítora.

Najdôležitejšie ponaučenie: potvrdenia dokazujú, že konkrétny kľúč podpísal konkrétny
obsah. Časová pečiatka v potvrdení je tvrdením podpisovateľa, pokiaľ nie je osobitne potvrdená časovou autoritou. Potvrdenie
nedokazuje, že jeho obsah je pravdivý, že sa akcia vykonala ani že je súbor
záznamov úplný. Tieto rozdiely majte jasne na pamäti.

## Produkčný kontrolný zoznam

Keď budete pripravení prejsť od tejto lekcie k nasadeniu agentov podpisujúcich potvrdenia v skutočnom prostredí:

- [ ] **Presuňte podpisový kľúč mimo vývojárskeho počítača.** Použite Azure Key Vault, AWS KMS alebo hardvérový bezpečnostný modul. Súkromný kľúč, ktorým podpisujete potvrdenia, sa nikdy nesmie nachádzať v správe zdrojového kódu ani v nešifrovanom stave na aplikačných počítačoch.
- [ ] **Nastavte dôveru v kľúče overovateľov.** Zverejnite kľúče prostredníctvom JWK Set alebo registra a potom nech si spoliehajúce sa strany pripnú prijatú identitu vydavateľa, sadu kľúčov a pravidlá rotácie nezávisle od jednotlivých potvrdení. Samotný vložený kľúč nie je kotvou dôvery.
- [ ] **Ukotvite reťazec externe.** Pravidelne zapisujte hash hlavy aktuálneho reťazca do transparentného protokolu (napríklad Sigstore Rekor, časovej autorite RFC 3161 alebo druhému internému systému) aby externá strana mohla potvrdiť, že „tento reťazec v danom čase existoval“.
- [ ] **Ukladajte potvrdenia nemenným spôsobom.** Úložisko objektov, do ktorého možno iba pridávať (napríklad Azure Storage s pravidlami nemennosti alebo AWS S3 Object Lock) zabraňuje zasvätenej osobe spätne prepísať históriu na úrovni úložiska.
- [ ] **Určite dobu uchovávania.** Mnohé režimy súladu vyžadujú uchovávanie počas viacerých rokov. Naplánujte rast objemu potvrdení (každé potvrdenie má ~500 bajtov; agent, ktorý vykoná 10K volaní denne, vytvorí ~1,8 GB ročne).
- [ ] **Zdokumentujte, na čo sa potvrdenia nevzťahujú.** Potvrdenia dokazujú priradenie, integritu a poradie. V prevádzkovom postupe by ste mali výslovne uviesť, ktoré ďalšie kontroly (validácia vstupov, vynucovanie politík, obmedzovanie frekvencie, infraštruktúra identít) sú súčasťou vášho rámca správy popri potvrdeniach.

### Máte ďalšie otázky o zabezpečení agentov AI?

Pridajte sa na [Discord Microsoft Foundry](https://aka.ms/ai-agents/discord) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch AI.

## Po tejto lekcii

Táto lekcia sa venuje podpisovaniu jednotlivých potvrdení a sekvencií prepojených hashmi. Rovnaké primitíva možno skladať do niekoľkých pokročilejších vzorov, s ktorými sa môžete stretnúť pri rozvoji svojho rámca správy:

- **Selektívne sprístupnenie.** Keď sú polia potvrdenia nezávisle zaviazané pomocou (Merkleho stromu v štýle RFC 6962), môžete konkrétnym audítorom sprístupniť vybrané polia a dokázať, že ostatné zostali nezmenené, bez toho, aby ste ich odhalili. Užitočné, keď to isté potvrdenie musí spĺňať požiadavky komplexného auditu (ktorý vyžaduje úplnosť) aj predpisov o minimalizácii údajov, ako je GDPR (ktoré vyžadujú, aby audítor videl čo najmenej nevyhnutných údajov).
- **Odvolanie potvrdenia.** Ak dôjde ku kompromitácii podpisového kľúča, potrebujete spôsob, ako označiť všetky potvrdenia podpísané týmto kľúčom od určitého okamihu za nedôveryhodné. Štandardné postupy: krátkodobé podpisové kľúče spolu so zverejneným zoznamom odvolaných kľúčov alebo transparentný protokol so záznamami o odvolaní.
- **Bilaterálne / potvrdenia s rozdeleným podpisom.** Niektoré implementácie rozdeľujú podpísaný obsah na časť pred vykonaním (`authorization_*`) a časť po vykonaní (`result_*`) s nezávislými podpismi, čo je užitočné, keď rozhodnutie o autorizácii a pozorovaný výsledok vytvárajú rôzne subjekty alebo vznikajú v rôznom čase. Tento postup možno pridať k formátu potvrdenia z tejto lekcie.
- **Zloženie obsahu.** Potvrdenie zapečatí ľubovoľné bajty, ktoré doň vložíte `result_hash`. Obsah v reálnom svete býva často bohatší než výsledok jediného volania nástroja: uvažovanie pred rozhodnutím (predikcia modelu, zvažované možnosti, dôkazy a ich úplnosť, miera rizika, reťazec zodpovednosti, výsledok kontroly) to všetko môže byť súčasťou obsahu a zapečatené jediným potvrdením. Formát potvrdenia tak zostane minimálny, zatiaľ čo schémy obsahu sa môžu vyvíjať podľa jednotlivých oblastí.
- **Súlad medzi implementáciami.** Viaceré nezávislé implementácie rovnakého formátu potvrdenia (Python, TypeScript, Rust, Go) sa navzájom overujú pomocou spoločných testovacích vektorov. Ak vytvoríte vlastnú implementáciu, validácia voči zverejneným vektorom potvrdí kompatibilitu formátu prenosu.
- **Migrácia na postkvantovú kryptografiu.** Ed25519 sa dnes široko používa, no nie je odolný voči kvantovým počítačom. Samotné označenie `alg` neznamená migráciu: profil musí definovať kódovanie kľúča ML-DSA, kanonické podpísané bajty, overovanie, pravidlá pre spoliehajúce sa strany, odolnosť voči zníženiu úrovne zabezpečenia a sémantiku prechodu. Pred tvrdeniami o kompatibilite naplánujte a otestujte prechod s dvojitým podpisom na základe spoločných vektorov.

## Ďalšie zdroje

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internetový návrh IETF: podpísané potvrdenia rozhodnutí pre riadenie prístupu medzi strojmi</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Zodpovedná AI pre Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: algoritmus digitálneho podpisu na eliptických krivkách Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: schéma kanonikalizácie JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: transparentnosť certifikátov</a> (Konštrukcia Merkleho stromu používaná v potvrdeniach so selektívnym sprístupnením)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, návod 33: offline overiteľné potvrdenia rozhodnutí</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testovacie vektory zhody medzi implementáciami</a> pre formát potvrdenia používaný v tejto lekcii (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentácia PyNaCl</a> (Ed25519 v Pythone)

## Predchádzajúca lekcia

[Vytváranie lokálnych agentov AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->