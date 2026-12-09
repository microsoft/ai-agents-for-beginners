[Pozrite si video k lekcii: Zabezpečenie agentov AI pomocou kryptografických potvrdení](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video a miniatúru k lekcii pridá obsahový tím Microsoftu po zlúčení podľa vzoru lekcií 14 / 15.)_

# Zabezpečenie agentov AI pomocou kryptografických potvrdení

## Úvod

Táto lekcia sa venuje:

- Prečo sú auditné záznamy agentov AI dôležité z hľadiska súladu s predpismi, ladenia a dôvery.
- Čo je kryptografické potvrdenie a ako sa líši od nepodpísaného riadka záznamu.
- Ako vytvoriť podpísané potvrdenie o volaní nástroja agentom v čistom Pythone.
- Ako overiť potvrdenie offline a odhaliť manipuláciu.
- Ako zreťaziť potvrdenia tak, aby odstránenie alebo zmena poradia jedného z nich narušili reťazec.
- Čo potvrdenia dokazujú a čo výslovne nedokazujú.

## Vzdelávacie ciele

Po absolvovaní tejto lekcie budete vedieť:

- Identifikovať spôsoby zlyhania, ktoré vedú k potrebe kryptograficky doložiť pôvod akcií agenta.
- Vytvoriť potvrdenie podpísané pomocou Ed25519 nad kanonickým obsahom JSON.
- Nezávisle overiť potvrdenie iba pomocou verejného kľúča podpisovateľa.
- Odhaľovať manipuláciu opätovným overením upraveného potvrdenia.
- Vytvoriť sekvenciu potvrdení zreťazených pomocou hašov a vysvetliť význam tohto reťazca.
- Rozpoznať hranicu medzi tým, čo potvrdenia dokazujú (pripísanie ku kľúču, integritu, poradie) a čo nedokazujú (správnosť akcie, správnosť pravidiel).

## Problém: auditné záznamy vášho agenta

Predstavte si, že ste nasadili agenta AI pre Contoso Travel. Agent číta požiadavky zákazníkov, volá API letov na vyhľadanie možností a v mene zákazníkov rezervuje miesta. Za posledný štvrťrok spracoval 50 000 rezervácií.

Dnes prichádza audítor. Položí jednoduchú otázku: „Ukážte mi, čo váš agent robil.“

Odovzdáte mu súbory so záznamami. Audítor sa na ne pozrie a položí náročnejšiu otázku: „Ako viem, že tieto záznamy neboli upravené?“

Toto je problém auditných záznamov. Väčšina dnešných nasadení agentov sa spolieha na:

- **Aplikačné záznamy**: zapisuje ich samotný agent a upraviť ich môže každý, kto má prístup k súborovému systému.
- **Cloudové služby zaznamenávania**: manipulácia je zistiteľná na úrovni platformy, ale iba ak audítor dôveruje jej prevádzkovateľovi.
- **Transakčné záznamy databázy**: sú vhodné na zaznamenávanie zmien v databáze, nie však ľubovoľných volaní nástrojov.

Žiadna z týchto možností nedokáže odpovedať na audítorovu otázku bez toho, aby audítor musel niekomu dôverovať (vám, poskytovateľovi cloudu alebo dodávateľovi databázy). Pri internom použití je takáto dôvera často prijateľná. Pri regulovaných činnostiach (vo financiách, zdravotníctve alebo pri čomkoľvek, na čo sa vzťahuje akt EÚ o umelej inteligencii), nie je.

Kryptografické potvrdenia zmierňujú tento problém tým, že umožňujú podpísané vyhlásenie nezávisle
overiť. Audítor stále potrebuje dôvod z externého zdroja, aby dôveroval podpisovému kľúču a
komponentu, ktorý vyhlásenie vytvoril. Priložený kľúč dokazuje vnútornú konzistentnosť,
nie totožnosť vydavateľa ani miesto, kde sa pravidlá vynucujú.

## Čo je kryptografické potvrdenie?

Potvrdenie je objekt JSON, ktorý zaznamenáva, čo agent urobil, a je opatrený digitálnym podpisom.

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

Fungovanie zabezpečujú tri vlastnosti:

1. **Podpis**. Potvrdenie podpisuje brána agenta pomocou súkromného kľúča Ed25519. Každý, kto má príslušný verejný kľúč, môže podpis overiť offline. Overujúca strana musí tento kľúč vopred pevne určiť alebo ho získať z dôveryhodného registra mimo potvrdenia. Manipulácia s ktorýmkoľvek podpísaným poľom zneplatní podpis.

2. **Kanonické kódovanie**. Pred podpisom sa potvrdenie serializuje pomocou schémy JSON Canonicalization Scheme (JCS, RFC 8785). Tým sa zabezpečí, že dve implementácie vytvárajúce rovnaké logické potvrdenie vytvoria bajtovo identický výstup. Bez kanonikalizácie by rôzne serializátory JSON vytvárali pre rovnaký obsah rôzne podpisy.

3. **Reťazenie hašov**. Pole `previous_receipt_hash` spája každé potvrdenie s predchádzajúcim. Odstránenie potvrdenia alebo zmena jeho poradia naruší predloženú sekvenciu. Na odhalenie skrátenia alebo prepísania reťazca pod kontrolou podpisovateľa je potrebný aj vopred pevne určený aktuálny koncový haš reťazca, nezávisle dosvedčený kontrolný bod alebo autentifikovaný záväzok o úplnosti uzavretej množiny.

Tieto vlastnosti spolu poskytujú tri záruky:

- **Pripísanie ku kľúču**: tento kľúč podpísal tento obsah. Na určenie identity organizácie alebo osoby je potrebné dôveryhodné prepojenie s kľúčom.
- **Integrita**: obsah sa od podpísania nezmenil.
- **Poradie v rámci overenej sekvencie**: toto potvrdenie odkazuje na dané predchádzajúce potvrdenie.

## Vytvorenie potvrdenia v Pythone

Na vytvorenie potvrdenia nepotrebujete špeciálnu knižnicu. Kryptografické primitívy sú bežne dostupné a logika zaberá niekoľko desiatok riadkov Pythonu.

Praktické cvičenia v `code_samples/18-signed-receipts.ipynb` vás prevedú celým postupom. Súbor pod správou verzií `code_samples/18-signed-receipts.execution-receipt.json` zaznamenáva presný haš notebooku, prostredie Pythonu, počet buniek a kontroly z posledného čistého spustenia bez zmeny uložených výstupov lekcie. Stručná verzia:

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

To je celý postup podpisovania. Cvičenia v notebooku vás prevedú jednotlivými krokmi.

## Overenie potvrdenia a odhalenie manipulácie

Overenie je opačná operácia:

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

Táto funkcia prijíma potvrdenie a verejný kľúč vydavateľa a vracia `True` ak je podpis platný, a `False` v opačnom prípade vrátane nesprávne formovaného vstupu. Bez sieťového volania a bez overovacej služby: keď máte kľúč vydavateľa, overenie prebieha úplne lokálne a offline. Stále však potrebujete tento kľúč získaný z iného zdroja než zo samotného potvrdenia.

Na ukážku odhalenia manipulácie vás notebook prevedie týmito krokmi:

1. Vytvorenie platného potvrdenia a overenie, že je platné.
2. Zmena jedného bajtu poľa `tool_args_hash` .
3. Opätovné spustenie overenia a zistenie, že zlyhá.
4. Ďalšia manipulácia, tentoraz však s opätovným podpísaním kľúčom, ktorý vygeneroval útočník, a vložením tohto kľúča do potvrdenia.

Pri kroku 4 sa oplatí zastaviť. Toto potvrdenie je vnútorne konzistentné: jeho podpis je platný vzhľadom na obsah aj na kľúč, ktorý obsahuje, takže overenie pomocou tohto kľúča uspeje. Zlyhá až pri kontrole pomocou skutočného kľúča vydavateľa. Kroky 2 a 3 odhalia útočníka, ktorý sa neobťažoval potvrdenie znovu podpísať; krok 4 odhalí toho, ktorý to urobil.

Ide o praktickú ukážku toho, že manipulácia s potvrdeniami je zistiteľná: akákoľvek zmena podpísaného poľa zneplatní podpis, pokiaľ overujete pomocou kľúča, ktorý nedodal útočník. Samotný objekt `signature` sa nachádza mimo podpísaných bajtov, preto musí overovací kľúč pochádzať z iného zdroja než z potvrdenia.

## Reťazenie potvrdení pre viacstupňových agentov

Jedno podpísané potvrdenie chráni jednu akciu. Reťazec potvrdení chráni sekvenciu.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Každé potvrdenie obsahuje haš predchádzajúceho potvrdenia. Ak by chcel útočník nepozorovane odstrániť potvrdenie 2, musel by buď:

- Upraviť pole `previous_receipt_hash` v potvrdení 3 (tým zneplatní podpis potvrdenia 3), ALEBO
- Sfalšovať nový podpis upraveného potvrdenia 3 (na to je potrebný súkromný kľúč agenta).

Ak je súkromný kľúč uložený v hardvérovom úložisku kľúčov a overovatelia kontrolujú každé potvrdenie pomocou nezávisle získaného verejného kľúča vydavateľa (zo zverejnenej sady JWK Set alebo vopred pevne určenej konfiguračnej hodnoty), ani jeden útok nie je možný bez odhalenia. Zverejniť kľúč v každom potvrdení nestačí: útočník môže potvrdenie znovu podpísať vlastným kľúčom a vložiť ho namiesto pôvodného, čo ukazuje testovací prípad `04_resigned_receipt.json`.

Notebook vás prevedie týmito krokmi:

1. Vytvorenie reťazca troch potvrdení.
2. Overenie, že hodnota `previous_receipt_hash` každého potvrdenia zodpovedá skutočnému hašu predchádzajúceho potvrdenia.
3. Manipulácia s jedným potvrdením uprostred reťazca a pozorovanie, ako sa reťazec naruší presne v tomto bode.

Takto vytvoríte auditné záznamy, ktoré môže externý audítor overiť pomocou
vlastných vopred pevne určených kľúčov vydavateľa a kontrolných bodov reťazca bez toho, aby dôveroval vášmu meniteľnému úložisku záznamov.

## Čo potvrdenia dokazujú (a čo nedokazujú)

Toto je najdôležitejšia časť lekcie. Potvrdenia sú účinné, ale ich možnosti sú obmedzené.

**Potvrdenia dokazujú tri veci:**

1. **Pripísanie ku kľúču**: konkrétny kľúč podpísal konkrétny obsah.
2. **Integrita**: obsah sa od podpísania nezmenil.
3. **Poradie v rámci predloženej overenej sekvencie**: toto potvrdenie odkazuje na dané predchádzajúce potvrdenie.

**Potvrdenia NEDOKAZUJÚ:**

1. **Správnosť**: že akcia agenta bola správna. Potvrdenie možno rovnako bez problémov podpísať pre nesprávnu aj správnu odpoveď.
2. **Súlad s pravidlami**: že pravidlá uvedené v `policy_id` boli skutočne vyhodnotené alebo že by túto akciu pri kontrole povolili. Potvrdenie zaznamenáva, čo bolo deklarované, nie čo bolo vynútené.
3. **Identitu nad rámec kľúča**: potvrdenie hovorí „tento kľúč podpísal tento obsah“. Nehovorí „tento človek to schválil“. Prepojenie kľúča s osobou alebo organizáciou vyžaduje samostatnú infraštruktúru identity (adresár, register verejných kľúčov atď.).
4. **Pravdivosť vstupov**: ak agent dostane zmanipulovaný prompt a vykoná podľa neho akciu, potvrdenie túto akciu verne zaznamená. Potvrdenia nasledujú po validácii vstupov, nie sú jej náhradou.
5. **Vykonanie alebo účinok v reálnom svete**: potvrdenie po volaní zaznamenáva, čo podľa tvrdenia jeho vydavateľa nastalo. Preukázanie prijatia akcie alebo zosúladenie externého účinku vyžaduje dôkazy zo skutočného rozhrania vykonávateľa alebo poskytovateľa.
6. **Úplnosť**: chýbajúce potvrdenie môže znamenať, že akcia bola zablokovaná, vynechaná, stratená alebo nebola monitorovaná. Neprítomnosť je dôkazom iba v rámci autentifikovanej uzavretej množiny.
7. **Dôveryhodný čas**: podpísaná časová pečiatka dokazuje, že podpisovateľ uviedol danú hodnotu, nie že bola správna. Dôveryhodný čas vyžaduje samostatnú časovú autoritu alebo dosvedčený kontrolný bod.

**Kľúč v potvrdení nie je kľúč, ktorým overujete.** Vyplýva to z bodu 3 a práve tu sa tento rozdiel musí premietnuť do kódu, nielen do vášho porozumenia. Položka `public_key` vo vyššie uvedenej ukážke slúži na to, aby bol príklad samostatný. Overovateľ jej nikdy nesmie dôverovať. Ktokoľvek môže potvrdenie upraviť, podpísať vlastným vygenerovaným kľúčom a tento kľúč doň vložiť; výsledok sa potom voči sebe samému bez problémov overí. To je testovací prípad `04_resigned_receipt.json` v `sample_receipts/`, a preto `verify_receipt` vyššie prijíma kľúč ako argument namiesto toho, aby ho čítala z potvrdenia. Kľúč vydavateľa získajte nezávisle zo sady JWK Set v kontrolnom zozname pre produkciu nižšie alebo z inej vopred pevne určenej dôveryhodnej kotvy a overujte pomocou neho. Podpis overený kľúčom doručeným v tej istej obálke dokazuje iba to, že obálka je vnútorne konzistentná.

Táto hranica je dôležitá z dvoch dôvodov:

- Hovorí vám, na čo sú potvrdenia užitočné: umožňujú auditovať správanie agenta a odhaliť manipuláciu aj naprieč hranicami organizácií.
- Hovorí vám, aké ďalšie vrstvy ešte potrebujete: validáciu vstupov (lekcia 6), vynucovanie pravidiel (stručne opísané nižšie)a infraštruktúru identity (mimo rozsahu tejto lekcie).

Častou chybou je predpokladať, že „máme potvrdenia“ znamená „máme zavedené riadenie“. Neznamená. Potvrdenia sú základom. Riadenie je systém, ktorý na ňom vybudujete.

## Prepojenie podpisu schvaľovateľa s presnou akciou

Bod 3 vyššie si zaslúži samostatnú časť: potvrdenie akcie hovorí „tento kľúč podpísal tento obsah“, nikdy nie „človek to schválil“. Pri vysokorizikových akciách (vrátenie peňazí, mazanie, bankové prevody)môže samostatný podpis schvaľovateľa potvrdiť presnú akciu. Prepojenie tohto kľúča s človekom a kontrola jeho prítomnosti zostávajú samostatnými úlohami.

Nadväzujúci notebook `code_samples/human-authorization-receipts.ipynb` pridáva druhý typ potvrdenia, `human.approval.v1`, s rovnakým tvarom obálky ako potvrdenia v tejto lekcii (typovaný obsah podpísaný pomocou Ed25519 nad jeho kanonickými bajtmi JCS, pričom objekt `signature` je mimo podpísaných bajtov). Kľúč schvaľovateľa podpisuje **úplnú kanonickú akciu a jej haš**; kľúč agenta podpisuje vyhlásenie obsahujúce **rovnaký haš akcie** a `parent_approval_ref`, teda `receipt_hash` schválenia, podľa rovnakej konvencie ako `previous_receipt_hash` v reťazci vytvorenom vyššie. Jedna funkcia `verify_chain` prechádza oba artefakty s použitím **samostatných registrov vopred pevne určených kľúčov** (kľúče schvaľovateľov a kľúče agentov), takže sa používa rovnaká cesta kódu, ale autority zostávajú vždy oddelené.

Vlastnosť, ktorú to poskytuje, presne povedané: *vopred pevne určený kľúč schvaľovateľa podpísal túto presnú
akciu a kľúč agenta neskôr podpísal vyhlásenie obsahujúce rovnaký haš akcie.*
Je to užitočný dôkaz, ale sám osebe nedokazuje, že sa akcia vykonala. Na
riadenie vykonania musí byť presné schválenie aj rezervované a jednorazovo spotrebované na
rozhraní skutočného vykonávateľa; neznáme výsledky poskytovateľa musia zostať neznáme a nesmú sa
naslepo opakovať. Testovacie prípady odmietnutia v notebooku testujú vrstvu reťazca potvrdení:

- manipuláciu, zneužitie právomoci sprostredkovateľa, sfalšované kľúče na ktorejkoľvek strane a nesprávne formovaný vstup;
- **neaktuálna autorita**: podpis, ktorý sa stále úspešne overí, je napriek tomu odmietnutý, pretože sa zmenila verzia pravidiel, kľúč schvaľovateľa bol vyradený z registra vopred pevne určených kľúčov alebo platnosť schválenia uplynula pred zadaným časom overenia;
- **zámena hašu**: platne podpísané potvrdenie akcie odkazujúce na *skutočné* schválenie, ktoré sa však vzťahuje na *inú* kanonickú akciu.

Každé zlyhanie vedie k odmietnutiu s odlišným dôvodom, takže audítor z neho zistí, či autorita prestala byť aktuálna alebo sa deklarovaná akcia zmenila. Overenie je iba na čítanie a možno ho opakovať: nespotrebuje schválenie ani nevolá poskytovateľa. Samostatný vykonávateľ potrebuje trvalú atomickú ochranu proti opakovanému použitiu a explicitné rozlíšenie úspechu, zlyhania a neurčitého výsledku. Potvrdenie ľudského schválenia je výučbová konštrukcia definovaná touto lekciou, nie typ potvrdenia definovaný v `draft-farley-acta-signed-receipts`.

## Referenčné materiály pre produkciu

Kód v jazyku Python v tejto lekcii je zámerne minimalistický, aby ste si mohli prečítať každý riadok a presne pochopiť, čo sa deje. V produkčnom prostredí máte dve možnosti:

1. **Stavajte priamo na kryptografických primitívach.** Tých 50 riadkov, ktoré ste videli vyššie, postačuje na mnohé prípady použitia. PyNaCl (Ed25519) a balík `jcs` (kanonický JSON) sú dobre udržiavané a auditované knižnice.

2. **Použite produkčnú knižnicu pre potvrdenia.** Niekoľko projektov s otvoreným zdrojovým kódom implementuje rovnaký vzor s ďalšími funkciami (rotácia kľúčov, dávkové overovanie, distribúcia JWK Set, integrácia s nástrojmi na správu politík):
   - Podpisovací proces využíva konvencie JCS a rozsahu podpisu z nezávislého internetového návrhu IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revízia 02). Ploché vzdelávacie potvrdenie v tejto lekcii sa líši od obálky `{payload, signature}` v návrhu a nie je prezentované ako implementácia, ktorá je s ním v súlade. Návrh zverejňuje spoločnú testovaciu súpravu zhody ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) pre implementácie zamerané na jeho formát na úrovni prenosu.
   - Microsoft Agent Governance Toolkit kombinuje potvrdenia s rozhodnutiami o politike založenými na Cedar; pozrite si Tutorial 33 v tomto úložisku, kde nájdete príklad od začiatku do konca.
   - Balíky `protect-mcp` (npm) a `@veritasacta/verify` (npm) poskytujú implementáciu podpisovania potvrdení a offline overovania založenú na Node.js, určenú na obalenie ľubovoľného servera MCP auditnou stopou odolnou voči neoprávneným zmenám vrátane procesu čakania na spolupodpis, v ktorom pozastavená akcia vytvorí potvrdenie o schválení naviazané na digest akcie (v desktopovom procese podložené WebAuthn), podľa rovnakého vzoru potvrdenia o schválení ako v notebooku o autorizácii človekom vyššie.
   - Python SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) poskytuje rovnaký vzor podpisovania Ed25519 + JCS v jazyku Python s integráciami pre LangChain a CrewAI vrátane zverejnených testovacích vektorov na krížovú validáciu a mapovania zhody vytvoreného prostredníctvom [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** poskytuje doplnkovú vrstvu vynucovania presnej akcie: offline overiteľné potvrdenia o schválení, pripnutú autoritu WebAuthn alebo kvóra, jednorazové použitie na hranici vykonávateľa a explicitnú cestu pre neurčitý výsledok. Jeho adaptéry pre frameworky považujú potvrdenie za nevyhnutný dôkaz, nie za dôkaz, že došlo k externému účinku.

Rozhodnutie, či si vytvoriť vlastné riešenie alebo použiť knižnicu, je podobné rozhodnutiu medzi napísaním vlastnej knižnice JWT a použitím otestovanej knižnice: obe možnosti sú rozumné; knižnica šetrí čas a znižuje rozsah auditu; prístup od nuly vás núti pochopiť každý primitív. Táto lekcia vás učí prístupu od nuly, aby ste mali základ pre ktorúkoľvek z možností.

## Overenie vedomostí

Pred pokračovaním k praktickému cvičeniu si otestujte, čo ste sa naučili.

**1. Potvrdenie je podpísané súkromným kľúčom agenta Ed25519. Audítor má k dispozícii iba verejný kľúč. Môže audítor overiť potvrdenie offline?**

<details>
<summary>Odpoveď</summary>

Áno, kryptografické overenie vyžaduje iba verejný kľúč a podpísané bajty. Audítor
musí stále nezávisle od potvrdenia získať a pripnúť akceptovaný verejný kľúč.
Po nastavení tejto konfigurácie dôveryhodnosti nie je potrebné žiadne sieťové volanie.
</details>

**2. Útočník upraví pole `policy_id` potvrdenia, aby tvrdil, že sa naň vzťahovala zhovievavejšia politika. Podpis bol vytvorený nad pôvodným obsahom. Čo sa stane počas overovania?**

<details>
<summary>Odpoveď</summary>

Overenie zlyhá. Podpis bol vypočítaný nad kanonickými bajtmi pôvodného obsahu; úpravou ľubovoľného poľa obsahu sa tieto bajty zmenia, čím sa podpis stane neplatným. Útočník by na vytvorenie nového platného podpisu potreboval súkromný kľúč, ktorý nemá.
</details>

**3. Prečo potvrdenie obsahuje `tool_args_hash` a `result_hash` namiesto nespracovaných argumentov a výsledku?**

<details>
<summary>Odpoveď</summary>

Sú na to dva dôvody. Po prvé, potvrdenie môže byť potrebné archivovať alebo prenášať v prostredí, kde je problémom únik nespracovaného obsahu (osobné údaje, obchodné údaje). Hašovanie udržiava potvrdenie malé a obsah súkromný; audítor overí, že hash zodpovedá samostatne uloženému kópii skutočného obsahu. Po druhé, hashe majú pevnú veľkosť; veľkosť potvrdenia s hashmi je obmedzená bez ohľadu na veľkosť vstupov a výstupov.
</details>

**4. Pole `previous_receipt_hash` prepája každé potvrdenie s jeho predchodcom. Ak útočník potichu odstráni jedno potvrdenie zo stredu reťazca, čo sa stane neplatným?**

<details>
<summary>Odpoveď</summary>

Každé potvrdenie, ktoré nasledovalo po odstránenom potvrdení. Ich polia `previous_receipt_hash` už nezodpovedajú skutočnému reťazcu (pretože odkazované potvrdenie už neexistuje alebo reťazec teraz ukazuje na iného predchodcu). Aby útočník odstránenie skryl, musel by znova podpísať každé nasledujúce potvrdenie, čo si vyžaduje súkromný kľúč vydavateľa. Opätovný podpis akýmkoľvek iným kľúčom pri kontrole pomocou kľúča vydavateľa zlyhá.
</details>

**5. Potvrdenie sa úspešne overí. Dokazuje to, že akcia agenta bola správna, opodstatnená alebo v súlade s politikou?**

<details>
<summary>Odpoveď</summary>

Nie. Pri pripnutom kľúči a kontexte reťazca platné potvrdenie dokazuje priradenie podpisu,
integritu obsahu a prepojenie na predloženého predchodcu. NEDOKAZUJE, že akcia bola správna alebo
vykonaná, že bola vyhodnotená politika, že je časová značka dôveryhodná ani že je súbor
záznamov úplný. Toto je najdôležitejšie obmedzenie, na ktoré treba v tejto lekcii pamätať.
</details>

## Praktické cvičenie

Otvorte `code_samples/18-signed-receipts.ipynb` a dokončite všetky štyri časti:

1. **Časť 1**: Podpíšte svoje prvé potvrdenie a overte ho.
2. **Časť 2**: Pozmeňte potvrdenie a sledujte, ako overenie zlyhá.
3. **Časť 3**: Vytvorte reťazec troch potvrdení a overte jeho integritu.
4. **Časť 4**: Použite tento vzor na agenta vytvoreného pomocou Microsoft Agent Framework: obaľte volanie nástroja podpisovaním potvrdenia a potom potvrdenie nezávisle overte.

**Rozširujúca výzva 1:** rozšírte schému potvrdenia o ďalšie pole podľa vlastného výberu (napríklad ID požiadavky na sledovanie), upravte kanonickú logiku podpisovania tak, aby ho zahŕňala, a overte, že potvrdenie sa pri overovaní stále správne spracuje v oboch smeroch. Potom po podpísaní pole upravte a overte, že overenie zlyhá. Pomôže vám to pochopiť, ako každý bajt kanonického kódovania prispieva k podpisu.

**Rozširujúca výzva 2:** vypočítajte SHA-256 hash dvoch svojich potvrdení (zreťazte ich kanonické bajty v deterministickom poradí) a pred podpísaním vložte výsledný digest ako nové pole do tretieho potvrdenia. Overte, že všetky tri potvrdenia sa stále správne spracujú v oboch smeroch. Práve ste vytvorili jednokrokový dôkaz zahrnutia: ktokoľvek, kto má tretie potvrdenie, môže dokázať, že prvé dve v čase jeho podpísania existovali, bez toho, aby musel odhaliť ich obsah. Tento vzor používajú potvrdenia so selektívnym zverejňovaním vo veľkom meradle (záväzky Merkle, RFC 6962).

## Záver

Kryptografické potvrdenia poskytujú agentom AI auditnú stopu, ktorá je:

- **Nezávisle overiteľná pri pripnutej dôveryhodnosti**: strana s akceptovanými verejnými kľúčmi a podpísanými bajtmi môže vykonať overenie bez závislosti od služby.
- **Odolná voči neoprávneným zmenám**: každá úprava zneplatní podpis.
- **Prenositeľná**: potvrdenie je malý súbor JSON; možno ho archivovať, prenášať a overovať kdekoľvek.
- **V súlade so štandardmi**: postavená na Ed25519 (RFC 8032), JCS (RFC 8785) a SHA-256, široko nasadzovaných primitívach.

Nenahrádzajú validáciu vstupov, vynucovanie politík, prijímanie vykonávateľom,
dôkazy o výsledku, kontroly úplnosti ani infraštruktúru identít. Sú základom
pre tieto vrstvy. V regulovaných pracovných postupoch alebo postupoch naprieč viacerými organizáciami umožňujú potvrdenia
nezávisle overiť konkrétne tvrdenia vydavateľa podľa vlastnej konfigurácie dôveryhodnosti audítora.

Najdôležitejšie ponaučenie: potvrdenia dokazujú, že konkrétny kľúč podpísal konkrétny
obsah. Prenesená časová značka je tvrdením podpisovateľa, pokiaľ nie je osobitne časovo
overená. Potvrdenie nedokazuje, že jeho obsah bol pravdivý, že sa akcia vykonala ani že je
súbor záznamov úplný. Tieto rozdiely majte jasne na pamäti.

## Kontrolný zoznam pre produkčné nasadenie

Keď budete pripravení posunúť sa od tejto lekcie k nasadeniu agentov podpisujúcich potvrdenia v reálnom prostredí:

- [ ] **Presuňte podpisovací kľúč mimo vývojárskeho notebooku.** Použite Azure Key Vault, AWS KMS alebo hardvérový bezpečnostný modul. Súkromný kľúč, ktorým podpisujete potvrdenia, nikdy nesmie byť uložený v správe zdrojového kódu ani v nezašifrovanej podobe na aplikačných počítačoch.
- [ ] **Nastavte dôveryhodnosť kľúčov overovateľa.** Zverejnite kľúče prostredníctvom JWK Set alebo registra a potom nechajte spoliehajúce sa strany pripnúť akceptovanú identitu vydavateľa, súbor kľúčov a politiku rotácie mimo jednotlivých potvrdení. Samotný vložený kľúč nie je koreňom dôvery.
- [ ] **Ukotvite reťazec externe.** Pravidelne zapisujte hash aktuálnej hlavy reťazca do transparentného protokolu (Sigstore Rekor, autorita časových pečiatok RFC 3161 alebo druhý interný systém), aby externá strana mohla potvrdiť, že „tento reťazec v danom čase existoval“.
- [ ] **Ukladajte potvrdenia nemenným spôsobom.** Úložisko objektov s režimom iba na pridávanie (Azure Storage s politikami nemennosti, AWS S3 Object Lock) zabraňuje zasvätenej osobe prepisovať históriu na úrovni úložiska.
- [ ] **Rozhodnite o dobe uchovávania.** Mnohé režimy súladu vyžadujú uchovávanie na niekoľko rokov. Plánujte rast objemu potvrdení (každé potvrdenie má približne 500 bajtov; agent, ktorý vykoná 10K volaní denne, vytvorí približne 1,8 GB ročne).
- [ ] **Zdokumentujte, na čo sa potvrdenia nevzťahujú.** Potvrdenia dokazujú priradenie, integritu a poradie. V prevádzkovej príručke výslovne uveďte, ktoré ďalšie kontroly (validácia vstupov, vynucovanie politík, obmedzovanie miery požiadaviek, infraštruktúra identít) dopĺňajú potvrdenia vo vašom rámci riadenia.

### Máte ďalšie otázky o zabezpečení agentov AI?

Pridajte sa na [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord), stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch AI.

## Po tejto lekcii

Táto lekcia sa venuje podpisovaniu jednotlivých potvrdení a sekvenciám prepojeným hashmi. Rovnaké primitívy možno kombinovať do niekoľkých pokročilejších vzorov, s ktorými sa môžete stretnúť pri dozrievaní vášho rámca riadenia:

- **Selektívne zverejňovanie.** Keď sú polia potvrdenia nezávisle zaťažené záväzkami (strom Merkle v štýle RFC 6962), môžete konkrétnym audítorom sprístupniť konkrétne polia a dokázať, že ostatné sa nezmenili, bez toho, aby ste ich odhalili. Je to užitočné, keď to isté potvrdenie musí spĺňať požiadavky komplexného auditu (ktorý vyžaduje úplnosť) aj nariadení o minimalizácii údajov, ako je GDPR (ktoré vyžadujú, aby audítor videl len nevyhnutné minimum).
- **Odvolanie potvrdení.** Ak dôjde ku kompromitácii podpisovacieho kľúča, potrebujete spôsob, ako označiť všetky potvrdenia podpísané týmto kľúčom za nedôveryhodné od určitého okamihu. Štandardné vzory: krátkodobé podpisovacie kľúče spolu so zverejneným zoznamom odvolaní alebo transparentný protokol so záznamami o odvolaní.
- **Bilaterálne potvrdenia / potvrdenia s rozdeleným podpisom.** Niektoré implementácie rozdeľujú podpísaný obsah na polovicu pred vykonaním (`authorization_*`) a po vykonaní (`result_*`) s nezávislými podpismi; je to užitočné, keď rozhodnutie o autorizácii a pozorovaný výsledok vytvárajú rôzni aktéri alebo vznikajú v rôznom čase. Tento vzor možno aditívne nadviazať na formát potvrdenia, ktorý sa vyučuje v tejto lekcii.
- **Zloženie obsahu.** Potvrdenie zapečatí ľubovoľné bajty, ktoré vložíte do `result_hash`. Obsah v reálnom svete býva často bohatší než výsledok jediného volania nástroja: zdôvodnenie pred rozhodnutím (predikcia modelu, zvažované možnosti, dôkazy a ich úplnosť, stav rizika, reťazec zodpovednosti, výsledok kontrolnej brány) môže byť celé súčasťou obsahu zapečateného jediným potvrdením. Formát potvrdenia tak zostáva minimalistický a schémy obsahu sa môžu vyvíjať podľa jednotlivých domén.
- **Zhoda medzi implementáciami.** Viaceré nezávislé implementácie rovnakého formátu potvrdenia (Python, TypeScript, Rust, Go) sa navzájom overujú pomocou spoločných testovacích vektorov. Ak vytvoríte vlastnú implementáciu, jej validácia voči zverejneným vektorom potvrdí kompatibilitu formátu na úrovni prenosu.
- **Migrácia po nástupe kvantových počítačov.** Ed25519 je dnes široko nasadený, ale nie je odolný voči kvantovým počítačom. Samotné označenie `alg` nie je migrácia: profil musí definovať kódovanie kľúčov ML-DSA, kanonické podpísané bajty, overovanie, politiku spoliehajúcich sa strán, odolnosť voči návratu k slabšej verzii a sémantiku prechodu. Pred tvrdeniami o kompatibilite naplánujte a otestujte prechod s dvojitým podpisom na základe spoločných vektorov.

## Ďalšie zdroje

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internetový návrh IETF: Podpísané potvrdenia rozhodnutí pre riadenie prístupu medzi strojmi</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Zodpovedná AI pre Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmus digitálneho podpisu Edwardsovej krivky (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Schéma kanonikalizácie JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparentnosť certifikátov</a> (konštrukcia stromu Merkle použitá potvrdeniami so selektívnym zverejňovaním)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline overiteľné potvrdenia rozhodnutí</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testovacie vektory zhody medzi implementáciami</a> pre formát potvrdenia použitý v tejto lekcii (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentácia PyNaCl</a> (Ed25519 v jazyku Python)

## Predchádzajúca lekcia

[Vytváranie lokálnych AI agentov](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->