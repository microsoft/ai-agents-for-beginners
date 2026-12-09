[Podívejte se na video lekce: Zabezpečení agentů AI pomocí kryptografických potvrzení](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video lekce a miniaturu po sloučení doplní tým Microsoft Content v souladu se vzorem lekcí 14 / 15.)_

# Zabezpečení agentů AI pomocí kryptografických potvrzení

## Úvod

Tato lekce se bude věnovat:

- Proč jsou auditní záznamy agentů AI důležité pro dodržování předpisů, ladění a důvěru.
- Co je kryptografické potvrzení a jak se liší od nepodepsaného řádku protokolu.
- Jak v běžném Pythonu vytvořit podepsané potvrzení volání nástroje agentem.
- Jak potvrzení ověřit offline a odhalit manipulaci.
- Jak potvrzení řetězit, aby odstranění nebo změna pořadí některého z nich řetězec porušily.
- Co potvrzení dokazují a co výslovně nedokazují.

## Cíle učení

Po dokončení této lekce budete vědět, jak:

- Určit režimy selhání, které vedou k potřebě kryptografického doložení původu akcí agenta.
- Vytvořit potvrzení podepsané algoritmem Ed25519 nad kanonickou datovou částí JSON.
- Nezávisle ověřit potvrzení pouze pomocí veřejného klíče podepisujícího.
- Odhalit manipulaci opětovným ověřením upraveného potvrzení.
- Vytvořit posloupnost potvrzení propojenou hashi a vysvětlit, proč na řetězci záleží.
- Rozpoznat hranici mezi tím, co potvrzení dokazují (přiřazení původu, integritu, pořadí), a tím, co nedokazují (správnost akce, řádnost zásad).

## Problém: auditní záznamy vašeho agenta

Představte si, že jste nasadili agenta AI pro společnost Contoso Travel. Agent čte požadavky zákazníků, volá rozhraní API pro lety, aby vyhledal možnosti, a jménem zákazníků rezervuje místa. V minulém čtvrtletí agent zpracoval 50 000 rezervací.

Dnes přichází auditor. Položí jednoduchou otázku: „Ukažte mi, co váš agent dělal.“

Předáte mu soubory protokolů. Auditor si je prohlédne a položí obtížnější otázku: „Jak vím, že tyto protokoly nebyly upraveny?“

To je problém auditních záznamů. Většina dnešních nasazení agentů spoléhá na:

- **Protokoly aplikace**: zapisuje je samotný agent a může je upravit kdokoli s přístupem k souborovému systému.
- **Cloudové služby pro protokolování**: na úrovni platformy jsou odolné vůči manipulaci, ale pouze pokud auditor důvěřuje provozovateli platformy.
- **Protokoly databázových transakcí**: hodí se pro změny v databázi, ale ne pro libovolná volání nástrojů.

Nic z toho nedokáže odpovědět na auditorovu otázku, aniž by auditor musel někomu důvěřovat (vám, vašemu poskytovateli cloudu, dodavateli databáze). Pro interní použití je taková důvěra často přijatelná. U regulovaných úloh (finance, zdravotnictví, cokoli, na co se vztahuje nařízení EU o AI) to přijatelné není.

Kryptografická potvrzení tento problém zmírňují tím, že podepsané prohlášení lze nezávisle
ověřit. Auditor stále potřebuje nezávislý důvod k důvěře v podpisový klíč a
komponentu, která prohlášení vytvořila. Vložený klíč dokazuje vnitřní konzistenci,
nikoli identitu vydavatele ani místo vynucování.

## Co je kryptografické potvrzení?

Potvrzení je objekt JSON, který zaznamenává, co agent udělal, a je podepsán digitálním podpisem.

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

Minimální potvrzení vypadá takto:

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

Zásadní jsou tři vlastnosti:

1. **Podpis**. Potvrzení podepisuje brána agenta pomocí soukromého klíče Ed25519. Kdokoli s odpovídajícím veřejným klíčem může podpis ověřit offline. Spoléhající se strana musí tento klíč připnout nebo jej získat z důvěryhodného registru mimo samotné potvrzení. Manipulace s libovolným podepsaným polem podpis zneplatní.

2. **Kanonické kódování**. Před podpisem se potvrzení serializuje pomocí schématu JSON Canonicalization Scheme (JCS, RFC 8785). Tím se zajistí, že dvě implementace vytvářející stejné logické potvrzení vytvoří výstup totožný po bajtech. Bez kanonizace by různé serializátory JSON vytvářely pro stejný obsah různé podpisy.

3. **Řetězení hashů**. Pole `previous_receipt_hash` propojuje každé potvrzení s předchozím. Odstranění nebo změna pořadí potvrzení přeruší předloženou posloupnost. Odhalení zkrácení nebo přepisu provedeného podepisujícím však vyžaduje také připnutou aktuální hlavu řetězce, nezávisle dosvědčený kontrolní bod nebo ověřený závazek vůči uzavřené množině.

Tyto vlastnosti společně poskytují tři záruky:

- **Přiřazení ke klíči**: tento klíč podepsal tento obsah. Přiřazení k organizaci nebo osobě vyžaduje důvěryhodné propojení s klíčem.
- **Integrita**: obsah se od podpisu nezměnil.
- **Pořadí v rámci ověřené posloupnosti**: toto potvrzení odkazuje na dané předchozí potvrzení.

## Vytvoření potvrzení v Pythonu

K vytvoření potvrzení nepotřebujete speciální knihovnu. Kryptografické primitivy jsou široce dostupné a logika zabere jen několik desítek řádků Pythonu.

Praktická cvičení v `code_samples/18-signed-receipts.ipynb` vás provedou celým postupem. Soubor `code_samples/18-signed-receipts.execution-receipt.json` spravovaný ve zdrojové kódové základně zaznamenává přesný hash notebooku, prostředí Pythonu, počet buněk a výsledky kontrol z posledního čistého spuštění, aniž by měnil uložené výstupy lekce. Stručné shrnutí:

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

To je celý proces podepisování. Cvičení v notebooku vás provedou každým krokem.

## Ověření potvrzení a odhalení manipulace

Ověření je opačný postup:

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

Tato funkce přijímá potvrzení a veřejný klíč vydavatele a vrací `True`, pokud je podpis platný, jinak `False`, a to i v případě, že je vstup poškozený. Nepotřebuje síťové volání ani ověřovací službu: jakmile máte klíč vydavatele, ověření probíhá zcela lokálně a offline. Stále však potřebujete tento klíč a musíte jej získat odjinud než ze samotného potvrzení.

Notebook názorně ukazuje odhalení manipulace:

1. Vytvoří platné potvrzení a ověří, že projde ověřením.
2. Upraví jeden bajt pole `tool_args_hash`.
3. Znovu spustí ověření a zjistí, že selže.
4. Znovu provede manipulaci, tentokrát ale znovu podepíše potvrzení klíčem, který útočník vytvořil, a vloží tento klíč do potvrzení.

U čtvrtého kroku stojí za to se zastavit. Toto potvrzení je vnitřně konzistentní: jeho podpis je platný vzhledem k jeho obsahu i klíči, který obsahuje, takže při ověření pomocí klíče z něj projde. Selže až při kontrole pomocí skutečného klíče vydavatele. Kroky 2 a 3 odhalí útočníka, který se neobtěžoval s novým podpisem; krok 4 odhalí toho, kdo to udělal.

Jde o praktickou ukázku toho, že potvrzení odhalují manipulaci: jakákoli změna podepsaného pole podpis poruší, pokud ověřujete pomocí klíče, který útočník nedodal. Samotný objekt `signature` nepatří mezi podepsané bajty, a proto musí ověřovací klíč pocházet odjinud než z potvrzení.

## Řetězení potvrzení u agentů s více kroky

Jediné podepsané potvrzení chrání jednu akci. Řetězec potvrzení chrání posloupnost.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Každé potvrzení zaznamenává hash předchozího potvrzení. Aby útočník mohl bez povšimnutí odstranit potvrzení 2, musel by:

- Upravit pole `previous_receipt_hash` potvrzení 3 (čímž poruší podpis potvrzení 3), NEBO
- Vytvořit nový podpis upraveného potvrzení 3 (k čemuž potřebuje soukromý klíč agenta).

Pokud je soukromý klíč uložen v hardwarovém trezoru klíčů a ověřovatelé kontrolují každé potvrzení pomocí veřejného klíče vydavatele získaného nezávisle (zveřejněná sada JWK nebo připnutá hodnota konfigurace), nelze žádný z těchto útoků provést bez odhalení. Zveřejnění klíče uvnitř každého potvrzení nestačí: útočník může potvrzení znovu podepsat vlastním klíčem a vložit místo něj ten, což je fixture `04_resigned_receipt.json`.

Notebook vás provede těmito kroky:

1. Vytvoření řetězce tří potvrzení.
2. Ověření, že `previous_receipt_hash` každého potvrzení odpovídá skutečnému hashi předchozího potvrzení.
3. Úprava jednoho potvrzení uprostřed řetězce a sledování, jak se řetězec přeruší přesně v daném místě.

Takto vytvoříte auditní záznam, který může externí auditor ověřit pomocí vlastních
připnutých klíčů vydavatele a kontrolních bodů řetězce, aniž by musel důvěřovat vašemu proměnlivému úložišti protokolů.

## Co potvrzení dokazují (a co ne)

Toto je nejdůležitější část této lekce. Potvrzení jsou mocná, ale jejich možnosti mají své hranice.

**Potvrzení dokazují tři věci:**

1. **Přiřazení původu**: konkrétní klíč podepsal konkrétní datovou část.
2. **Integritu**: datová část se od podpisu nezměnila.
3. **Pořadí v předložené ověřené posloupnosti**: toto potvrzení odkazuje na dané předchozí potvrzení.

**Potvrzení NEDOKAZUJÍ:**

1. **Správnost**: že akce agenta byla správnou akcí. Potvrzení lze stejně snadno podepsat pro nesprávnou odpověď jako pro správnou.
2. **Dodržení zásad**: že zásady uvedené v `policy_id` byly skutečně vyhodnoceny nebo že by tuto akci povolily, kdyby byly ověřeny. Potvrzení zaznamenává, co bylo tvrzeno, nikoli co bylo vynuceno.
3. **Identitu nad rámec klíče**: potvrzení říká „tento klíč podepsal tento obsah“. Neříká „tento člověk to schválil“. Propojení klíče s osobou nebo organizací vyžaduje samostatnou infrastrukturu identit (adresář, registr veřejných klíčů atd.).
4. **Pravdivost vstupů**: pokud agent dostane zmanipulovaný prompt a jedná na jeho základě, potvrzení akci věrně zaznamená. Potvrzení navazují na ověřování vstupů, nenahrazují ho.
5. **Provedení nebo účinek v reálném světě**: potvrzení vytvořené po volání zaznamenává, co podle vydavatele nastalo. Důkaz o přijetí nebo sladění s externím účinkem vyžaduje důkazy od skutečného vykonavatele nebo na hranici poskytovatele.
6. **Úplnost**: chybějící potvrzení může znamenat, že akce byla zablokována, vynechána, ztracena nebo nebyla instrumentována. Nepřítomnost se stává důkazem pouze v rámci ověřené uzavřené množiny.
7. **Důvěryhodný čas**: podepsané časové razítko dokazuje, že podepisující uvedl danou hodnotu, nikoli že byla správná. Důvěryhodný čas vyžaduje samostatnou časovou autoritu nebo dosvědčený kontrolní bod.

**Klíč v potvrzení není klíč, kterým ověřujete.** Vyplývá to z bodu 3 a je to jediné místo, kde tento rozdíl musí změnit váš kód, nejen vaše chápání. `public_key` v ukázce výše je uveden proto, aby byl příklad samostatný. Ověřovatel mu nikdy nesmí důvěřovat. Kdokoli může vzít potvrzení, upravit ho, podepsat klíčem, který si vytvořil, a tento klíč do něj vložit; výsledné potvrzení se při ověření samo proti sobě dokonale shoduje. Jde o fixture `04_resigned_receipt.json` v `sample_receipts/`, a proto `verify_receipt` výše přijímá klíč jako argument, místo aby jej četla z potvrzení. Klíč vydavatele získejte nezávisle, ze sady JWK v kontrolním seznamu pro produkční prostředí níže nebo z jiného předem připnutého důvěryhodného zdroje, a ověřujte pomocí něj. Podpis ověřený klíčem, který dorazil ve stejné obálce, dokazuje pouze to, že je obálka vnitřně konzistentní.

Tato hranice je důležitá ze dvou důvodů:

- Ukazuje, k čemu jsou potvrzení užitečná: umožňují auditovat chování agenta a odhalit manipulaci, a to i napříč organizačními hranicemi.
- Ukazuje, jaké další vrstvy stále potřebujete: ověřování vstupů (lekce 6), vynucování zásad (stručně popsáno níže) a infrastrukturu identit (která přesahuje rámec této lekce).

Častou chybou je předpoklad, že „máme potvrzení“ znamená „máme zajištěnou správu a řízení“. Není tomu tak. Potvrzení jsou základem. Správa a řízení je systém, který nad nimi vybudujete.

## Propojení podpisu schvalovatele s přesnou akcí

Bod 3 výše si zaslouží vlastní část: potvrzení akce říká „tento klíč podepsal tento obsah“, nikdy ne „člověk to schválil“. U vysoce rizikových akcí (vrácení peněz, mazání, bankovní převody) může samostatný podpis schvalovatele propojit přesnou akci. Propojení tohoto klíče s člověkem a ověření jeho přítomnosti zůstávají samostatnými odpovědnostmi.

Navazující notebook `code_samples/human-authorization-receipts.ipynb` přidává druhý druh potvrzení, `human.approval.v1`, ve stejném tvaru obálky jako potvrzení v této lekci (typovaná datová část podepsaná algoritmem Ed25519 nad jejími kanonickými bajty JCS, přičemž objekt `signature` zůstává mimo podepsané bajty). Klíč schvalovatele podepisuje **celou kanonickou akci a její digest**; klíč agenta podepisuje tvrzení obsahující **stejný digest akce** a `parent_approval_ref`, `receipt_hash` schválení, podle stejné konvence jako `previous_receipt_hash` v řetězci vytvořeném výše. Jeden `verify_chain` prochází oba artefakty pomocí **samostatných připnutých registrů klíčů** (klíče schvalovatele oproti klíčům agenta), takže cesta v kódu je společná, ale autority se nikdy neslučují.

Vlastnost, kterou tím získáte, lze přesně formulovat takto: *připnutý klíč schvalovatele podepsal tuto přesnou
akci a klíč agenta později podepsal prohlášení obsahující stejný digest akce.*
To je užitečný důkaz, ale samo o sobě nedokazuje, že byla akce provedena. Chcete-li
řídit provedení, je nutné přesné schválení také jednou rezervovat a spotřebovat na
skutečné hranici vykonavatele; neznámé výsledky od poskytovatele musí zůstat neznámé, nikoli být
slepě znovu vyhodnoceny. Testovací příklady odmítnutí v notebooku ověřují vrstvu řetězce potvrzení:

- manipulaci, zmateného zástupce, zfalšované klíče na kterékoli straně a nesprávně formátovaný vstup;
- **zastaralou autoritu**: podpis, který je stále platný, ale přesto je odmítnut, protože se změnila verze zásad, klíč schvalovatele byl odebrán z připnutého registru nebo platnost schválení vypršela před zadaným časem ověření;
- **záměnu digestu**: platně podepsané potvrzení akce odkazující na *skutečné* schválení, které váže *jinou* kanonickou akci.

Každé selhání je odmítnuto s odlišným důvodem, takže auditor čtoucí záznam o odmítnutí pozná, zda autorita zastarala, nebo se změnila deklarovaná akce. Ověřování je pouze pro čtení a lze je opakovat: nespotřebovává schválení ani nevolá poskytovatele. Samostatný vykonavatel potřebuje trvalou atomickou ochranu proti opakovanému použití a výslovné výsledky úspěchu, selhání a neurčitého stavu. Potvrzení lidského schválení je vzdělávací kompozice definovaná touto lekcí, nikoli typ potvrzení definovaný v `draft-farley-acta-signed-receipts`.

## Odkazy pro produkční prostředí

Kód Pythonu v této lekci je záměrně minimální, abyste si mohli přečíst každý řádek a přesně pochopit, co se děje. V produkčním prostředí máte dvě možnosti:

1. **Vycházet přímo z kryptografických primitiv.** 50 řádků, které jste viděli výše, stačí pro mnoho případů použití. PyNaCl (Ed25519) a balíček `jcs` (kanonický JSON) jsou dobře udržované a auditované knihovny.

2. **Použít produkční knihovnu pro potvrzení.** Několik open-source projektů implementuje stejný vzor s dalšími funkcemi (rotace klíčů, dávkové ověřování, distribuce JWK Set, integrace s nástroji pro správu zásad):
   - Podepisovací proces používá konvence JCS a rozsahu podpisu z nezávislého internetového návrhu IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revize 02). Jednoduché výukové potvrzení z této lekce se liší od obálky `{payload, signature}` v návrhu a není prezentováno jako implementace, která by s ním byla v souladu. Návrh zveřejňuje sdílenou sadu testů shody ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) pro implementace, které cílí na jeho formát přenosu.
   - Microsoft Agent Governance Toolkit kombinuje potvrzení s rozhodnutími o zásadách založenými na Cedar; příklad kompletního procesu najdete v tomto úložišti v kurzu 33.
   - Balíčky `protect-mcp` (npm) a `@veritasacta/verify` (npm) poskytují implementaci podepisování potvrzení a offline ověřování v Node.js. Jsou určeny k obalení libovolného serveru MCP auditní stopou odolnou proti neoprávněným změnám, včetně toku pozastavení kvůli spolupodepsání, při němž pozastavená akce vytvoří potvrzení o schválení vázané na výtah akce (v desktopovém toku ji zajišťuje WebAuthn). Jde o stejný vzor potvrzení o schválení člověkem jako v sešitu výše.
   - Pythonové SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) poskytuje stejný vzor podepisování Ed25519 + JCS v Pythonu s integracemi LangChain a CrewAI, včetně zveřejněných testovacích vektorů pro křížovou validaci a mapování shody přispěného prostřednictvím [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protokol EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** poskytuje doplňkovou vrstvu vynucování přesných akcí: offline ověřitelná potvrzení o schválení, připnutou autoritu WebAuthn nebo kvóra, jednorázové použití na hranici vykonavatele a explicitní cestu pro neurčitý výsledek. Jeho adaptéry pro frameworky považují potvrzení za nezbytný doklad, nikoli za důkaz, že došlo k externímu účinku.

Rozhodnutí, zda si řešení vytvořit sami, nebo použít knihovnu, odpovídá rozhodnutí, zda napsat vlastní knihovnu JWT, nebo použít otestovanou: obě možnosti jsou rozumné; knihovna šetří čas a zmenšuje rozsah auditu; přístup od nuly vás nutí porozumět každému primitivu. Tato lekce vás provede cestou od nuly, abyste měli základ pro obě možnosti.

## Ověření znalostí

Než přejdete k praktickému cvičení, ověřte si, co jste se naučili.

**1. Potvrzení je podepsáno soukromým klíčem Ed25519 agenta. Auditor má pouze veřejný klíč. Může auditor potvrzení ověřit offline?**

<details>
<summary>Odpověď</summary>

Ano, ke kryptografickému ověření stačí veřejný klíč a podepsané bajty. Auditor
si ale musí nezávisle na potvrzení opatřit a připnout přijatý veřejný klíč.
Po nastavení této konfigurace důvěry už není potřeba žádné síťové volání.
</details>

**2. Útočník upraví pole `policy_id` v potvrzení a tvrdí, že se na něj vztahovaly benevolentnější zásady. Podpis se vztahoval k původní datové části. Co se stane při ověřování?**

<details>
<summary>Odpověď</summary>

Ověření selže. Podpis byl vypočítán nad kanonickými bajty původní datové části; úpravou libovolného pole datové části se tyto bajty změní, čímž se podpis stane neplatným. Útočník by musel vytvořit nový platný podpis pomocí soukromého klíče, který nemá.
</details>

**3. Proč potvrzení obsahuje `tool_args_hash` a `result_hash` místo nezpracovaných argumentů a výsledku?**

<details>
<summary>Odpověď</summary>

Ze dvou důvodů. Zaprvé může být potřeba potvrzení archivovat nebo předávat v prostředích, kde by únik nezpracovaného obsahu (osobních údajů, obchodních dat) představoval problém. Hašování udržuje potvrzení malé a obsah soukromý; auditor ověří, že hash odpovídá samostatně uložené kopii skutečného obsahu. Zadruhé mají hashe pevnou délku; velikost potvrzení obsahujícího hashe je omezená bez ohledu na velikost vstupů a výstupů.
</details>

**4. Pole `previous_receipt_hash` propojuje každé potvrzení s jeho předchůdcem. Co se stane, když útočník potají odstraní jedno potvrzení ze středu řetězce?**

<details>
<summary>Odpověď</summary>

Zneplatní se každé potvrzení, které následovalo po odstraněném potvrzení. Jejich pole `previous_receipt_hash` už neodpovídají skutečnému řetězci (protože odkazované potvrzení už neexistuje nebo nyní řetězec ukazuje na jiného předchůdce). Aby útočník odstranění skryl, musel by znovu podepsat každé pozdější potvrzení, k čemuž potřebuje soukromý klíč vydavatele. Podpis vytvořený jakýmkoli jiným klíčem při ověření pomocí klíče vydavatele neprojde.
</details>

**5. Potvrzení se úspěšně ověří. Dokazuje to, že akce agenta byla správná, bezchybná nebo v souladu se zásadami?**

<details>
<summary>Odpověď</summary>

Ne. Při použití připnutého klíče a kontextu řetězce platné potvrzení dokazuje přiřazení podpisu,
integritu obsahu a propojení s předloženým předchůdcem. NEDOKAZUJE, že akce byla správná
nebo provedena, že byly vyhodnoceny zásady, že je časové razítko důvěryhodné ani že je
sada záznamů úplná. Toto je nejdůležitější hranice vymezená v této lekci.
</details>

## Praktické cvičení

Otevřete `code_samples/18-signed-receipts.ipynb` a dokončete všechny čtyři části:

1. **Část 1**: Podepište své první potvrzení a ověřte ho.
2. **Část 2**: Změňte potvrzení a sledujte, jak ověření selže.
3. **Část 3**: Vytvořte řetězec tří potvrzení a ověřte jeho integritu.
4. **Část 4**: Použijte tento vzor u agenta vytvořeného pomocí Microsoft Agent Framework: obalte volání nástroje podepisováním potvrzení a poté potvrzení nezávisle ověřte.

**Rozšiřující výzva 1:** Rozšiřte schéma potvrzení o další pole podle vlastního výběru (například ID požadavku pro sledování), upravte kanonickou logiku podepisování tak, aby ho zahrnovala, a ověřte, že potvrzení lze i nadále beze změny zakódovat a následně dekódovat. Pak pole po podepsání upravte a ověřte, že ověření selže. Tím si ověříte, jak každý bajt kanonického kódování přispívá k podpisu.

**Rozšiřující výzva 2:** Spojte dva z vašich potvrzení a vypočítejte jejich hash SHA-256 (zřetězte jejich kanonické bajty v deterministickém pořadí) a výsledný digest před podepsáním vložte do nového pole třetího potvrzení. Ověřte, že všechna tři potvrzení lze i nadále beze změny zakódovat a následně dekódovat. Právě jste vytvořili jednostupňový důkaz zahrnutí: každý, kdo má třetí potvrzení, může prokázat, že první dvě existovala v okamžiku jeho podpisu, aniž by bylo nutné odhalit jejich obsah. To je vzor, který používají potvrzení se selektivním zpřístupněním ve velkém měřítku (Merkleovy závazky, RFC 6962).

## Závěr

Kryptografická potvrzení poskytují agentům AI auditní stopu, která je:

- **Nezávisle ověřitelná na základě připnuté důvěry**: Strana s přijatými veřejnými klíči a podepsanými bajty může provést ověření bez závislosti na službě.
- **Odolná proti neoprávněným změnám**: Jakákoli změna zneplatní podpis.
- **Přenosná**: Potvrzení je malý soubor JSON; lze ho archivovat, předávat a ověřovat kdekoli.
- **V souladu se standardy**: Je založeno na Ed25519 (RFC 8032), JCS (RFC 8785) a SHA-256, což jsou široce používaná primitiva.

Nejsou náhradou za ověřování vstupů, vynucování zásad, přijetí vykonavatelem,
doklady o výsledku, kontroly úplnosti ani infrastrukturu identity. Jsou základem
pro tyto vrstvy. V regulovaných procesech nebo procesech zahrnujících více organizací
umožňují potvrzení nezávisle ověřovat konkrétní tvrzení vydavatele na základě vlastní konfigurace důvěry auditora.

Nejdůležitější poznatek: potvrzení dokazují, že určitý klíč podepsal určitý
obsah. Připojené časové razítko je tvrzením podepisujícího, pokud není samostatně ověřeno časovým razítkem. Potvrzení
nedokazuje, že jeho obsah byl pravdivý, že byla provedena nějaká akce ani že je
sada záznamů úplná. Důsledně tato rozlišení dodržujte.

## Kontrolní seznam pro produkční nasazení

Až budete připraveni přejít od této lekce k nasazení agentů podepisujících potvrzení v reálném prostředí:

- [ ] **Přesuňte podpisový klíč z vývojářova notebooku.** Použijte Azure Key Vault, AWS KMS nebo hardwarový bezpečnostní modul. Soukromý klíč, kterým podepisujete potvrzení, nesmí být nikdy uložen v systému pro správu verzí ani v nešifrované podobě na počítačích s aplikacemi.
- [ ] **Nastavte důvěru ve verifikační klíče.** Zveřejněte klíče prostřednictvím JWK Set nebo registru a poté zajistěte, aby spoléhající strany připnuly přijatou identitu vydavatele, sadu klíčů a zásady rotace mimo jednotlivá potvrzení. Samotný vložený klíč není kořenem důvěry.
- [ ] **Ukotvěte řetězec externě.** Pravidelně zapisujte hash aktuálního konce řetězce do protokolu transparentnosti (Sigstore Rekor, autorita časových razítek RFC 3161 nebo druhý interní systém), aby externí strana mohla potvrdit, že „tento řetězec v daném čase existoval“.
- [ ] **Ukládejte potvrzení neměnným způsobem.** Úložiště blobů pouze pro přidávání (Azure Storage se zásadami neměnnosti, AWS S3 Object Lock) brání zasvěceným osobám v přepisování historie na úrovni úložiště.
- [ ] **Rozhodněte o době uchovávání.** Mnohé předpisy vyžadují uchovávání po dobu několika let. Plánujte, jak naložíte s růstem objemu potvrzení (každé potvrzení má přibližně 500 bajtů; agent, který denně provede 10 tisíc volání, vytvoří přibližně 1,8 GB ročně).
- [ ] **Zdokumentujte, na co se potvrzení nevztahují.** Potvrzení dokazují přiřazení, integritu a pořadí. Provozní příručka by měla výslovně uvádět, které další kontroly (ověřování vstupů, vynucování zásad, omezení rychlosti, infrastruktura identity) jsou ve vašem přístupu ke správě součástí ochrany vedle potvrzení.

### Máte další otázky ohledně zabezpečení agentů AI?

Připojte se na [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord), kde se můžete setkat s dalšími studenty, účastnit se konzultačních hodin a získat odpovědi na otázky týkající se agentů AI.

## Co dalšího se můžete naučit

Tato lekce se zabývá podepisováním jednotlivých potvrzení a sekvencemi propojenými pomocí hashů. Stejná primitiva lze zkombinovat do několika pokročilejších vzorů, se kterými se můžete setkat, až váš přístup ke správě vyspěje:

- **Selektivní zpřístupnění.** Pokud jsou pole potvrzení nezávisle opatřena závazky (pomocí Merkleova stromu ve stylu RFC 6962), můžete zpřístupnit konkrétní pole konkrétním auditorům a prokázat, že ostatní zůstala beze změny, aniž byste je odhalili. Hodí se, když musí stejné potvrzení vyhovět jak komplexnímu auditu (který vyžaduje úplnost), tak předpisům o minimalizaci údajů, jako je GDPR (které požadují, aby auditor viděl jen nezbytné minimum).
- **Odvolání potvrzení.** Pokud dojde ke kompromitaci podpisového klíče, potřebujete způsob, jak označit všechna potvrzení podepsaná tímto klíčem od určitého okamžiku za nedůvěryhodná. Standardní vzory: krátkodobé podpisové klíče spolu se zveřejněným seznamem odvolání, nebo protokol transparentnosti se záznamy o odvolání.
- **Bilaterální potvrzení / potvrzení s rozděleným podpisem.** Některé implementace rozdělují podepsanou datovou část na polovinu před provedením (`authorization_*`) a po provedení (`result_*`), přičemž každá má nezávislý podpis. To se hodí, když rozhodnutí o autorizaci a pozorovaný výsledek vytvářejí různí aktéři nebo vznikají v různých okamžicích. Tento přístup lze přidat nad formát potvrzení, který se vyučuje v této lekci.
- **Skládání datových částí.** Potvrzení zapečetí libovolné bajty, které vložíte do `result_hash`. Datové části v reálném světě často obsahují víc než jen výsledek jediného volání nástroje: uvnitř datové části může být předběžné zdůvodnění rozhodnutí (předpověď modelu, zvažované možnosti, důkazy a jejich úplnost, míra rizika, řetězec odpovědnosti, výsledek kontroly), zapečetěné jediným potvrzením. Formát potvrzení tak zůstává minimální a schémata datových částí se mohou vyvíjet podle jednotlivých oborů.
- **Shoda mezi implementacemi.** Více nezávislých implementací stejného formátu potvrzení (Python, TypeScript, Rust, Go) se vzájemně ověřuje pomocí sdílených testovacích vektorů. Pokud vytváříte vlastní implementaci, ověření proti zveřejněným vektorům potvrdí kompatibilitu formátu přenosu.
- **Přechod na postkvantovou kryptografii.** Ed25519 je dnes široce nasazený, ale není odolný vůči kvantovým počítačům. Samotný štítek `alg` přechod nezajišťuje: profil musí definovat kódování klíčů ML-DSA, kanonické podepsané bajty, ověřování, zásady spoléhajících stran, odolnost proti snížení úrovně zabezpečení a sémantiku přechodu. Než začnete tvrdit, že je zajištěna kompatibilita, naplánujte a otestujte přechod s dvojitým podpisem pomocí sdílených testovacích vektorů.

## Další zdroje

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internetový návrh IETF: Podepsaná potvrzení rozhodnutí pro řízení přístupu mezi stroji</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odpovědná AI pro Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmus digitálního podpisu na Edwardsových křivkách (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Schéma kanonikalizace JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparentnost certifikátů</a> (konstrukce Merkleova stromu používaná potvrzeními se selektivním zpřístupněním)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, kurz 33: Offline ověřitelná potvrzení rozhodnutí</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testovací vektory pro ověření shody mezi implementacemi</a> pro formát potvrzení používaný v této lekci (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentace PyNaCl</a> (Ed25519 v Pythonu)

## Předchozí lekce

[Vytváření lokálních AI agentů](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->