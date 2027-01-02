[Podívejte se na video lekce: Zabezpečení agentů AI pomocí kryptografických potvrzení](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video lekce a miniaturu po sloučení doplní tým Microsoftu pro obsah, podle vzoru lekce 14 / 15.)_

# Zabezpečení agentů AI pomocí kryptografických potvrzení

## Úvod

V této lekci se dozvíte:

- Proč jsou auditní záznamy agentů AI důležité pro dodržování předpisů, ladění a důvěru.
- Co je kryptografické potvrzení a jak se liší od nepodepsaného řádku protokolu.
- Jak v čistém Pythonu vytvořit podepsané potvrzení o volání nástroje agentem.
- Jak potvrzení ověřit offline a odhalit manipulaci.
- Jak potvrzení řetězit, aby odstranění nebo změna pořadí některého z nich přerušily řetězec.
- Co potvrzení dokládají a co výslovně nedokládají.

## Cíle výuky

Po absolvování této lekce budete vědět, jak:

- Rozpoznat způsoby selhání, které vedou k potřebě kryptografického původu akcí agentů.
- Vytvořit potvrzení podepsané pomocí Ed25519 nad kanonickým datovým obsahem JSON.
- Nezávisle ověřit potvrzení pouze pomocí veřejného klíče podepisujícího.
- Odhalit manipulaci opětovným ověřením upraveného potvrzení.
- Vytvořit posloupnost potvrzení propojených hashi a vysvětlit, proč na tomto řetězci záleží.
- Rozpoznat hranici toho, co potvrzení dokládají (přiřazení, integritu, pořadí) a co nedokládají (správnost akce, náležitost zásad).

## Problém: auditní záznamy vašeho agenta

Představte si, že jste nasadili agenta AI pro společnost Contoso Travel. Agent čte požadavky zákazníků, volá rozhraní API pro lety, aby vyhledal možnosti, a jménem zákazníků rezervuje místa. V minulém čtvrtletí agent zpracoval 50 000 rezervací.

Dnes přichází auditor. Položí jednoduchou otázku: „Ukažte mi, co váš agent dělal.“

Předáte mu soubory protokolů. Auditor se na ně podívá a položí obtížnější otázku: „Jak mám vědět, že tyto protokoly nebyly upraveny?“

Tohle je problém auditních záznamů. Většina dnešních nasazení agentů spoléhá na:

- **Protokoly aplikace**: zapisované samotným agentem, které může upravovat kdokoli s přístupem k systému souborů.
- **Služby cloudového protokolování**: odolné proti neoprávněným změnám na úrovni platformy, ale pouze pokud auditor důvěřuje jejímu provozovateli.
- **Protokoly databázových transakcí**: vhodné pro změny v databázi, ale ne pro libovolná volání nástrojů.

Žádná z těchto možností nedokáže odpovědět na auditorovu otázku, aniž by auditor musel někomu důvěřovat (vám, vašemu poskytovateli cloudu, dodavateli databáze). Pro interní použití je taková důvěra často přijatelná. U regulovaných úloh (financí, zdravotnictví, čehokoli, na co se vztahuje akt EU o umělé inteligenci)nikoli.

Kryptografická potvrzení tento problém omezují tím, že vytvářejí nezávisle ověřitelné
podepsané prohlášení. Auditor stále potřebuje důvod získaný jiným kanálem, proč důvěřovat podepisovacímu klíči a
komponentě, která prohlášení vytvořila. Klíč vložený do potvrzení dokládá vnitřní konzistenci,
nikoli totožnost vydavatele ani umístění vynucování.

## Co je kryptografické potvrzení?

Potvrzení je objekt JSON, který zaznamenává, co agent udělal, a je opatřen digitálním podpisem.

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

Funkci plní tři vlastnosti:

1. **Podpis**. Potvrzení podepisuje brána agenta pomocí soukromého klíče Ed25519. Kdokoli s odpovídajícím veřejným klíčem může podpis ověřit offline. Strana, která se na podpis spoléhá, musí tento klíč předem připnout nebo jej získat z důvěryhodného registru mimo samotné potvrzení. Úprava kteréhokoli podepsaného pole podpis zneplatní.

2. **Kanonické kódování**. Před podpisem se potvrzení serializuje pomocí schématu JSON Canonicalization Scheme (JCS, RFC 8785). Tím se zajistí, že dvě implementace vytvářející stejné logické potvrzení vytvoří bajtově totožný výstup. Bez kanonikalizace by různé serializátory JSON vytvořily pro stejný obsah různé podpisy.

3. **Řetězení hashů**. Pole `previous_receipt_hash` propojuje každé potvrzení s předchozím. Odstraněním nebo změnou pořadí potvrzení se přeruší předložená posloupnost. Odhalení zkrácení řetězce nebo přepisu pod kontrolou podepisujícího navíc vyžaduje předem připnutou aktuální hlavu řetězce, nezávisle dosvědčený kontrolní bod nebo ověřený závazek vůči uzavřené množině záznamů.

Tyto vlastnosti společně poskytují tři záruky:

- **Přiřazení ke klíči**: tento klíč podepsal tento obsah. Přiřazení ke konkrétní organizaci nebo osobě vyžaduje důvěryhodné propojení s klíčem.
- **Integrita**: obsah se od podpisu nezměnil.
- **Pořadí v rámci ověřené posloupnosti**: toto potvrzení odkazuje na předchozí potvrzení.

## Vytvoření potvrzení v Pythonu

K vytvoření potvrzení nepotřebujete speciální knihovnu. Kryptografické primitivy jsou široce dostupné a logiku lze zapsat v několika desítkách řádků Pythonu.

Praktická cvičení v zápisníku `code_samples/18-signed-receipts.ipynb` procházejí celý postup. Verzovaný `code_samples/18-signed-receipts.execution-receipt.json` zaznamenává přesný hash zápisníku, prostředí Pythonu, počet buněk a kontroly z posledního čistého spuštění, aniž by měnil uložené výstupy lekce. Stručné shrnutí:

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

To je celý postup podepisování. Cvičení v zápisníku podrobně provádějí každým krokem.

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

Tato funkce přijímá potvrzení a veřejný klíč vydavatele a vrací `True` pokud je podpis platný, a `False` jinak, a to i v případě, že je vstup chybně formátovaný. Není potřeba žádné síťové volání ani ověřovací služba: jakmile máte klíč vydavatele, ověřování probíhá zcela lokálně a offline. Stále však potřebujete tento klíč, získaný z jiného zdroje než ze samotného potvrzení.

Praktické odhalování manipulace ukazují v zápisníku následující kroky:

1. Vytvoření platného potvrzení a ověření, že je možné ho ověřit.
2. Úprava jednoho bajtu pole `tool_args_hash` .
3. Opětovné spuštění ověření a zjištění, že selže.
4. Další manipulace, tentokrát však nové podepsání klíčem vygenerovaným útočníkem a vložení tohoto klíče do potvrzení.

U kroku 4 se vyplatí zastavit a zamyslet. Potvrzení je vnitřně konzistentní: jeho podpis je platný pro jeho obsah i klíč, který obsahuje, takže při ověření pomocí vloženého klíče projde. Selže pouze při ověření skutečným klíčem vydavatele. Kroky 2 a 3 odhalí útočníka, který se neobtěžoval potvrzení znovu podepsat; krok 4 odhalí toho, kdo to udělal.

Toto je praktická ukázka toho, že potvrzení odhalují manipulaci: jakákoli změna podepsaného pole poruší podpis, pokud ověřujete pomocí klíče, který útočník nedodal. Samotný objekt `signature` není součástí podepsaných bajtů, proto musí klíč, kterým ověřujete, pocházet z jiného zdroje než z potvrzení.

## Řetězení potvrzení pro vícekrokové agenty

Jedno podepsané potvrzení chrání jednu akci. Řetězec potvrzení chrání posloupnost akcí.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Každé potvrzení zaznamenává hash předchozího potvrzení. Aby útočník mohl tiše odstranit potvrzení 2, musel by buď:

- upravit pole potvrzení 3 `previous_receipt_hash` , čímž (poruší podpis potvrzení 3), NEBO
- vytvořit nový podpis upraveného potvrzení 3 (což vyžaduje soukromý klíč agenta).

Pokud je soukromý klíč uložen v hardwarovém trezoru klíčů a ověřovatelé kontrolují každé potvrzení pomocí veřejného klíče vydavatele získaného nezávisle (z publikované sady JWK nebo z připnuté konfigurační hodnoty), není žádný z těchto útoků možný bez odhalení. Zveřejnění klíče uvnitř každého potvrzení nestačí: útočník může znovu podepsat potvrzení vlastním klíčem a vložit místo něj tento klíč, což je ukázkový případ `04_resigned_receipt.json`.

Zápisník ukazuje následující postup:

1. Vytvoření řetězce tří potvrzení.
2. Ověření, že hash každého potvrzení `previous_receipt_hash` odpovídá skutečnému hashi předchozího potvrzení.
3. Zásah do jednoho potvrzení uprostřed řetězce a pozorování, že se řetězec přeruší právě v tomto místě.

Takto vytvoříte auditní záznam, který může externí auditor ověřit pomocí svých
vlastních připnutých klíčů vydavatele a kontrolních bodů řetězce, aniž by důvěřoval vašemu měnitelnému úložišti protokolů.

## Co potvrzení dokládají (a co nedokládají)

Toto je nejdůležitější část lekce. Potvrzení jsou mocným nástrojem, ale jejich možnosti mají své hranice.

**Potvrzení dokládají tři věci:**

1. **Přiřazení**: konkrétní klíč podepsal konkrétní datový obsah.
2. **Integrita**: datový obsah se od podpisu nezměnil.
3. **Pořadí v předložené ověřené posloupnosti**: toto potvrzení odkazuje na předchozí potvrzení.

**Potvrzení NEdokládají:**

1. **Správnost**: že akce agenta byla správná. Potvrzení lze stejně snadno podepsat pro nesprávnou odpověď jako pro správnou.
2. **Soulad se zásadami**: že zásady uvedené v `policy_id` byly skutečně vyhodnoceny nebo že by tuto akci povolily, kdyby byly zkontrolovány. Potvrzení zaznamenává tvrzení, nikoli skutečné vynucení zásad.
3. **Totožnost nad rámec klíče**: potvrzení říká „tento klíč podepsal tento obsah“. Neříká „tento člověk to schválil“. Propojení klíče s osobou nebo organizací vyžaduje samostatnou infrastrukturu identit (například adresář, registr veřejných klíčů apod.).
4. **Pravdivost vstupů**: pokud agent dostane podvržený prompt a jedná na jeho základě, potvrzení věrně zaznamená tuto akci. Potvrzení následují až po ověření vstupu, nenahrazují je.
5. **Provedení nebo účinek v reálném světě**: Potvrzení vystavené po volání zaznamenává tvrzení vydavatele o tom, co se stalo. Prokázání přijetí nebo sladění s externím účinkem vyžaduje důkazy od skutečného vykonavatele nebo poskytovatele.
6. **Úplnost**: chybějící potvrzení může znamenat, že akce byla zablokována, vynechána, ztracena nebo nebyla zaznamenávána. Nepřítomnost důkazu se stává důkazem pouze v rámci ověřené uzavřené množiny záznamů.
7. **Důvěryhodný čas**: podepsané časové razítko dokládá, že podepisující uvedl danou hodnotu, nikoli že byla správná. Důvěryhodný čas vyžaduje samostatnou časovou autoritu nebo dosvědčený kontrolní bod.

**Klíč v potvrzení není klíč, kterým ověřujete.** To vyplývá z bodu 3 a je to jediná část, kde tento rozdíl musí změnit váš kód, nikoli jen vaše chápání. Pole `public_key` ve výše uvedeném příkladu slouží k tomu, aby byl příklad soběstačný. Ověřovatel mu nikdy nesmí důvěřovat. Kdokoli může potvrzení upravit, podepsat klíčem, který si sám vygeneroval, a tento klíč do něj vložit; takový výsledek se při ověření pomocí sebe sama dokonale ověří. To je ukázkový případ `04_resigned_receipt.json` v `sample_receipts/`a proto `verify_receipt` výše přijímá klíč jako argument, místo aby jej četla z potvrzení. Získejte klíč vydavatele nezávisle, ze sady JWK v níže uvedeném produkčním kontrolním seznamu nebo z jiného předem připnutého důvěryhodného zdroje, a ověřujte pomocí něj. Podpis ověřený klíčem, který dorazil ve stejné obálce, dokládá pouze její vnitřní konzistenci.

Tato hranice je důležitá ze dvou důvodů:

- Ukazuje, k čemu se potvrzení hodí: k tomu, aby bylo možné chování agentů auditovat a odhalovat manipulaci, a to i napříč hranicemi organizací.
- Ukazuje, jaké další vrstvy ještě potřebujete: ověřování vstupů (lekce 6), vynucování zásad (stručně probrané níže)a infrastrukturu identit (mimo rozsah této lekce).

Častou chybou je předpoklad, že „máme potvrzení“ znamená „máme zavedené řízení“. Tak tomu není. Potvrzení jsou základem. Řízení je systém, který na tomto základu vybudujete.

## Svázání podpisu schvalujícího s přesnou akcí

Bod 3 výše si zaslouží vlastní část: potvrzení akce říká „tento klíč podepsal tento obsah“, nikdy však „člověk tuto akci schválil“. U vysoce rizikových akcí (vrácení peněz, mazání, bankovní převody)může samostatný podpis schvalujícího svázat s konkrétní akcí. Propojení tohoto klíče s člověkem a ověření jeho přítomnosti zůstávají samostatnými odpovědnostmi.

Navazující zápisník `code_samples/human-authorization-receipts.ipynb` přidává druhý typ potvrzení, `human.approval.v1`, ve stejném tvaru obálky jako potvrzení v lekci (typovaný datový obsah podepsaný pomocí Ed25519 nad jeho kanonickými bajty JCS, přičemž objekt `signature` je mimo podepsané bajty). Klíč schvalujícího podepisuje **celou kanonickou akci a její digest**; klíč agenta podepisuje tvrzení obsahující **stejný digest akce** a `parent_approval_ref`, `receipt_hash` schválení, tedy podle stejné konvence jako `previous_receipt_hash` v řetězci vytvořeném výše. Jeden `verify_chain` ověřuje oba artefakty pomocí **samostatných připnutých registrů klíčů** (klíče schvalujících a klíče agentů), takže cesta kódem je sdílená, ale autority jsou vždy oddělené.

Opatrně formulováno, tato vlastnost znamená: *připnutý klíč schvalujícího podepsal přesně tuto
akci a klíč agenta později podepsal prohlášení obsahující stejný digest akce.*
To je užitečný důkaz, ale samo o sobě to neprokazuje, že byla akce provedena. Chcete-li
řídit provedení, je třeba přesné schválení také rezervovat a spotřebovat právě jednou na
hranici skutečného vykonavatele; neznámé výsledky od poskytovatele musí zůstat neznámé a nesmějí být
slepě opakovány. Testovací případy odmítnutí v zápisníku ověřují vrstvu řetězce potvrzení:

- manipulaci, zmateného zmocněnce, podvržené klíče na kterékoli straně a chybně formátovaný vstup;
- **zastaralá oprávnění**: podpis, který se stále ověří, ale přesto je odmítnut, protože se změnila verze zásad, klíč schvalujícího byl odebrán z připnutého registru nebo schválení před zadaným časem ověření vypršelo;
- **záměna digestu**: platně podepsané potvrzení akce odkazující na *skutečné* schválení, které se vztahuje k *jiné* kanonické akci.

Každé selhání se odmítne s odlišným důvodem, takže auditor může z odmítnutí poznat, zda oprávnění zastaralo, nebo se změnila deklarovaná akce. Ověřování je pouze pro čtení a lze je opakovat: nespouští schválení ani nevolá poskytovatele. Samostatný vykonavatel potřebuje trvalou atomickou ochranu před opakováním a výslovně definované výsledky úspěchu, selhání a neurčitého stavu. Potvrzení o lidském schválení je vzdělávací kompozice definovaná touto lekcí, nikoli typ potvrzení definovaný v `draft-farley-acta-signed-receipts`.

## Produkční reference

Kód Pythonu v této lekci je záměrně co nejjednodušší, abyste si mohli přečíst každý řádek a přesně pochopit, co se děje. V produkčním prostředí máte dvě možnosti:

1. **Vycházet přímo z kryptografických primitiv.** Těch 50 řádků, které jste viděli výše, postačuje pro mnoho případů použití. PyNaCl (Ed25519) a `jcs` balíček (kanonického JSON) jsou dobře udržované a auditované knihovny.

2. **Použít produkční knihovnu pro potvrzení.** Několik open-source projektů implementuje stejný vzor s dalšími funkcemi (rotace klíčů, dávkové ověřování, distribuce sady JWK, integrace s nástroji pro práci s policy):
   - Podpisová pipeline používá konvence JCS a rozsahu podpisu z nezávislého internetového návrhu IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revize 02). `{payload, signature}` obal a není prezentováno jako implementace splňující jeho požadavky. Návrh zveřejňuje společnou sadu testů shody ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) pro implementace, které cílí na jeho formát přenosu.
   - Microsoft Agent Governance Toolkit kombinuje potvrzení s rozhodnutími policy založenými na Cedar; kompletní příklad najdete v tutoriálu 33 v tomto repozitáři.
   - Balíčky `protect-mcp` (npm) a `@veritasacta/verify` (npm) poskytují implementaci podepisování potvrzení a offline ověřování založenou na Node, určenou k obalení libovolného serveru MCP vrstvou auditu odolnou proti neoprávněným změnám; podporují také tok čekající na spolupodpis, v němž pozastavená akce vygeneruje potvrzení o schválení svázané s digestem akce (ve variantě pro počítače využívající WebAuthn), tedy stejný vzor potvrzení o schválení jako v sešitu o autorizaci člověkem výše.
   - Sada **[nobulex](https://github.com/arian-gogani/nobulex)** SDK pro Python (`pip install nobulex`) poskytuje stejný vzor podepisování Ed25519 + JCS v Pythonu a integruje se s LangChain a CrewAI. Obsahuje také zveřejněné testovací vektory pro křížové ověřování a mapování na požadavky shody přispěné prostřednictvím [PR OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protokol EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** poskytuje doplňkovou vrstvu vynucování přesných akcí: offline ověřitelná potvrzení o schválení, připnutou autoritu WebAuthn nebo kvóra, jednorázové použití na hranici vykonavatele a výslovný postup pro neurčitý výsledek. Adaptéry frameworků považují potvrzení za nezbytný důkaz, nikoli za důkaz toho, že došlo k externímu účinku.

Rozhodnutí, zda si řešení vytvořit sami, nebo použít knihovnu, se podobá rozhodnutí, zda napsat vlastní knihovnu JWT, nebo použít otestovanou knihovnu: obě možnosti jsou rozumné; knihovna šetří čas a zmenšuje plochu, kterou je třeba auditovat; přístup od základu vás nutí porozumět každému primitivu. Tato lekce učí postup od základu, abyste měli potřebné základy pro kteroukoli z možností.

## Ověření znalostí

Než přejdete k praktickému cvičení, ověřte si, čemu jste porozuměli.

**1. Potvrzení je podepsáno soukromým klíčem Ed25519 agenta. Auditor má k dispozici pouze veřejný klíč. Může auditor potvrzení ověřit offline?**

<details>
<summary>Odpověď</summary>

Ano, ke kryptografickému ověření stačí veřejný klíč a podepsané bajty. Auditor
však musí získat a připnout přijatý veřejný klíč nezávisle na potvrzení.
Po nastavení této důvěryhodné konfigurace není potřeba žádné síťové volání.
</details>

**2. Útočník upraví pole `policy_id` v potvrzení, aby tvrdil, že se na něj vztahovala méně restriktivní policy. Podpis byl vytvořen nad původním datovým obsahem. Co se stane při ověřování?**

<details>
<summary>Odpověď</summary>

Ověření selže. Podpis byl vypočítán nad kanonickými bajty původního datového obsahu; úpravou libovolného pole se tyto bajty změní, a podpis proto přestane být platný. Útočník by musel mít soukromý klíč, aby vytvořil nový platný podpis, ale ten nemá.
</details>

**3. Proč potvrzení obsahuje `tool_args_hash` a `result_hash` místo nezpracovaných argumentů a výsledku?**

<details>
<summary>Odpověď</summary>

Ze dvou důvodů. Zaprvé může být potřeba potvrzení archivovat nebo předávat v prostředích, kde je únik nezpracovaného obsahu (osobních údajů či obchodních dat) problémem. Hašování udržuje potvrzení malé a obsah soukromý; auditor ověří, že hash odpovídá samostatně uložené kopii skutečného obsahu. Zadruhé mají hashe pevnou délku; velikost potvrzení s hashi je omezená bez ohledu na velikost vstupů a výstupů.
</details>

**4. Pole `previous_receipt_hash` propojuje každé potvrzení s předchozím. Pokud útočník potají smaže jedno potvrzení uprostřed řetězce, co přestane být platné?**

<details>
<summary>Odpověď</summary>

Každé potvrzení, které následovalo po smazaném. Jejich pole `previous_receipt_hash` už neodpovídají skutečnému řetězci (protože potvrzení, na které odkazovaly, už neexistuje, nebo řetězec nyní ukazuje na jiného předchůdce). Aby útočník smazání skryl, musel by znovu podepsat všechna následující potvrzení, k čemuž potřebuje soukromý klíč vydavatele. Opětovný podpis jiným klíčem při ověření pomocí klíče vydavatele selže.
</details>

**5. Potvrzení se úspěšně ověří. Dokazuje to, že akce agenta byla správná, řádně odůvodněná nebo v souladu s policy?**

<details>
<summary>Odpověď</summary>

Ne. Při použití připnutého klíče a kontextu řetězce platné potvrzení dokazuje přiřazení podpisu,
integritu obsahu a vazbu na předloženého předchůdce. NEDOKAZUJE, že
akce byla správná nebo provedena, že byla vyhodnocena policy, že časové razítko je
důvěryhodné ani že je sada záznamů úplná. Toto je nejdůležitější hranice popsaná v lekci.
</details>

## Praktické cvičení

Otevřete `code_samples/18-signed-receipts.ipynb` a dokončete všechny čtyři části:

1. **Část 1**: Podepište své první potvrzení a ověřte je.
2. **Část 2**: Upravte potvrzení a sledujte, jak ověření selže.
3. **Část 3**: Vytvořte řetězec tří potvrzení a ověřte jeho integritu.
4. **Část 4**: Použijte tento vzor na agenta vytvořeného pomocí Microsoft Agent Framework: obalte volání nástroje podepisováním potvrzení a poté potvrzení nezávisle ověřte.

**Rozšiřující úloha 1:** rozšiřte schéma potvrzení o další pole podle vlastního výběru (například ID požadavku pro trasování), upravte kanonickou logiku podepisování tak, aby ho zahrnovala, a ověřte, že lze potvrzení stále bez problémů podepsat a ověřit. Poté pole po podpisu změňte a ověřte, že ověření selže. Díky tomu pochopíte, jak každý bajt kanonického kódování přispívá k podpisu.

**Rozšiřující úloha 2:** Spojte pomocí SHA-256 hashe dvou svých potvrzení (jejich kanonické bajty zřetězte v deterministickém pořadí) a výsledný digest vložte jako nové pole do třetího potvrzení ještě před jeho podpisem. Ověřte, že lze všechna tři potvrzení stále bez problémů podepsat a ověřit. Právě jste vytvořili jednostupňový důkaz zahrnutí: kdokoli, kdo má třetí potvrzení, může prokázat, že první dvě v době jeho podpisu existovala, aniž by musel odhalit jejich obsah. Takto fungují potvrzení se selektivním zveřejněním ve velkém měřítku (Merkleovy závazky, RFC 6962).

## Závěr

Kryptografická potvrzení poskytují agentům AI auditní stopu, která je:

- **Nezávisle ověřitelná při připnuté důvěře**: strana, která má k dispozici přijaté veřejné klíče a podepsané bajty, může provést ověření bez závislosti na službě.
- **Odolná proti neoprávněným změnám**: jakákoli úprava zneplatní podpis.
- **Přenosná**: potvrzení je malý soubor JSON; lze jej archivovat, přenášet a ověřovat kdekoli.
- **V souladu se standardy**: založená na Ed25519 (RFC 8032), JCS (RFC 8785)a SHA-256, tedy primitivách, které jsou všechny široce používané.

Nenahrazují ověřování vstupů, vynucování policy, schvalování vykonavatelem,
kontroly důkazů o výsledku, kontroly úplnosti ani infrastrukturu identit. Jsou základem
pro tyto vrstvy. V regulovaných pracovních postupech nebo postupech napříč více organizacemi umožňují potvrzení nezávisle ověřovat konkrétní
prohlášení vydavatele podle vlastní konfigurace důvěry auditora.

Nejdůležitější poznatek: potvrzení dokazují, že určitý klíč podepsal určitý
obsah. Přenesené časové razítko je tvrzením podepisujícího, pokud není samostatně časově ověřeno. Potvrzení
nedokazuje, že jeho obsah byl pravdivý, že byla provedena akce ani že je
sada záznamů úplná. Tyto rozdíly mějte jasně na paměti.

## Kontrolní seznam pro produkční prostředí

Až budete připraveni přejít od této lekce k nasazení agentů podepisujících potvrzení ve skutečném prostředí:

- [ ] **Přesuňte podpisový klíč z vývojářského počítače.** Použijte Azure Key Vault, AWS KMS nebo hardwarový bezpečnostní modul. Soukromý klíč, kterým podepisujete potvrzení, nesmí být nikdy uložen ve správě zdrojového kódu ani v nešifrované podobě na aplikačních počítačích.
- [ ] **Zajistěte důvěryhodnost ověřovacích klíčů.** Zveřejněte klíče prostřednictvím sady JWK nebo registru a poté zajistěte, aby spoléhající se strany připnuly přijatou identitu vydavatele, sadu klíčů a pravidla jejich rotace nezávisle na jednotlivých potvrzeních. Samotný vložený klíč není základem důvěry.
- [ ] **Ukotvěte řetězec externě.** Pravidelně zapisujte hash aktuální hlavy řetězce do protokolu transparentnosti (například Sigstore Rekor, autority časových razítek RFC 3161 nebo druhého interního systému) aby externí strana mohla potvrdit, že „tento řetězec v daném čase existoval“.
- [ ] **Ukládejte potvrzení neměnně.** Do úložiště objektů pouze přidávejte (například Azure Storage s pravidly neměnnosti nebo AWS S3 Object Lock) aby interní uživatel nemohl přepsat historii na vrstvě úložiště.
- [ ] **Rozhodněte o době uchovávání.** Mnoho režimů shody vyžaduje uchovávání po dobu několika let. Naplánujte růst objemu potvrzení (každé potvrzení má ~500 bajtů; agent, který provede 10K volání denně, vytvoří ~1,8 GB ročně).
- [ ] **Zdokumentujte, na co se potvrzení nevztahují.** Potvrzení dokládají přiřazení, integritu a pořadí. Váš provozní postup by měl výslovně uvádět, které další kontroly (ověřování vstupů, vynucování policy, omezení rychlosti, infrastruktura identit) jsou součástí vašeho systému správy vedle potvrzení.

### Máte další otázky ohledně zabezpečení agentů AI?

Připojte se na [Discord Microsoft Foundry](https://aka.ms/ai-agents/discord) a setkejte se s dalšími účastníky, zúčastněte se konzultačních hodin a získejte odpovědi na své otázky o agentech AI.

## Nad rámec této lekce

Tato lekce se věnuje podepisování jednotlivých potvrzení a řetězcům propojeným pomocí hashů. Stejná primitiva lze kombinovat do několika pokročilejších vzorů, se kterými se můžete setkat při rozvoji svého systému správy:

- **Selektivní zveřejnění.** Když jsou pole potvrzení samostatně potvrzena pomocí (Merkleova stromu ve stylu RFC 6962), můžete konkrétním auditorům odhalit vybraná pole a prokázat, že ostatní zůstala nezměněna, aniž byste je zveřejnili. Užitečné, když stejné potvrzení musí splňovat požadavky komplexního auditu (který vyžaduje úplnost) i předpisů pro minimalizaci údajů, jako je GDPR (které požadují, aby auditor viděl jen nezbytné minimum).
- **Odvolání potvrzení.** Pokud dojde ke kompromitaci podpisového klíče, potřebujete způsob, jak označit všechna potvrzení podepsaná tímto klíčem od určitého okamžiku jako nedůvěryhodná. Mezi běžné postupy patří krátkodobé podpisové klíče a zveřejněný seznam odvolaných klíčů nebo protokol transparentnosti se záznamy o odvolání.
- **Bilaterální / potvrzení s rozděleným podpisem.** Některé implementace rozdělují podepsaný datový obsah na část před provedením (`authorization_*`) a po provedení (`result_*`) s nezávislými podpisy. To je užitečné, když rozhodnutí o autorizaci a pozorovaný výsledek vytvářejí různí aktéři nebo vznikají v různých časech. Tento postup lze doplnit nad rámec formátu potvrzení popsaného v této lekci.
- **Skládání datového obsahu.** Potvrzení uzavírá libovolné bajty, které do něj vložíte `result_hash`. Datový obsah v praxi bývá často bohatší než výsledek jediného volání nástroje: uvažování před rozhodnutím (predikce modelu, zvažované možnosti, důkazy a jejich úplnost, rizikový profil, řetězec odpovědnosti, výsledek rozhodovací brány) mohou být součástí datového obsahu, který uzavírá jediné potvrzení. Formát potvrzení tak zůstává jednoduchý a současně umožňuje, aby se schémata datového obsahu vyvíjela podle jednotlivých oblastí.
- **Shoda mezi implementacemi.** Více nezávislých implementací stejného formátu potvrzení (v jazycích Python, TypeScript, Rust a Go) se vzájemně ověřuje pomocí sdílených testovacích vektorů. Pokud vytváříte vlastní implementaci, ověřením vůči zveřejněným vektorům potvrdíte kompatibilitu formátu přenosu.
- **Přechod na postkvantovou kryptografii.** Ed25519 se dnes široce používá, ale není odolný vůči kvantovým útokům. Samotné označení `alg` není přechodem: profil musí definovat kódování klíčů ML-DSA, kanonické podepisované bajty, ověřování, pravidla pro spoléhající se strany, odolnost proti snížení úrovně zabezpečení a sémantiku přechodu. Než začnete tvrdit, že je řešení kompatibilní, naplánujte a otestujte přechod s dvojím podpisem pomocí sdílených vektorů.

## Další zdroje

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internetový návrh IETF: Podepsaná potvrzení rozhodnutí pro řízení přístupu mezi stroji</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odpovědná AI pro Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmus digitálního podpisu na Edwardsových křivkách (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Schéma kanonikalizace JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparentnost certifikátů</a> (Konstrukce Merkleova stromu používaná v potvrzeních se selektivním zveřejněním)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, tutoriál 33: Offline ověřitelná potvrzení rozhodnutí</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testovací vektory shody mezi implementacemi</a> pro formát potvrzení použitý v této lekci (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentace PyNaCl</a> (Ed25519 v Pythonu)

## Předchozí lekce

[Vytváření lokálních agentů AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->