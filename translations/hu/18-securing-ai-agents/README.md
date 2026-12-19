[Nézd meg a leckéhez tartozó videót: AI-ügynökök biztosítása kriptográfiai bizonylatokkal](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(A lecke videóját és bélyegképét a Microsoft tartalmi csapata adja hozzá az egyesítés után, a 14. lecke mintájára / 15. lecke mintájára.)_

# AI-ügynökök biztosítása kriptográfiai bizonylatokkal

## Bevezetés

Ebben a leckében a következőket vesszük át:

- Miért fontosak az AI-ügynökök auditnyomai a megfelelőség, a hibakeresés és a bizalom szempontjából.
- Mi az a kriptográfiai bizonylat, és miben különbözik az aláíratlan naplóbejegyzéstől.
- Hogyan készítsünk aláírt bizonylatot egy ügynök eszközhívásáról egyszerű Python-kóddal.
- Hogyan ellenőrizzünk offline egy bizonylatot, és hogyan észleljük a manipulációt.
- Hogyan fűzzük láncba a bizonylatokat úgy, hogy egy elem eltávolítása vagy átrendezése megszakítsa a láncot.
- Mit bizonyítanak a bizonylatok, és mit nem bizonyítanak kifejezetten.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Azonosítani azokat a hibamódokat, amelyek indokolttá teszik az ügynöki műveletek kriptográfiai eredetigazolását.
- Ed25519-aláírás készítésére kanonikus JSON-adattartalomhoz.
- Egy bizonylat önálló ellenőrzésére, kizárólag az aláíró nyilvános kulcsának használatával.
- A manipuláció észlelésére az ellenőrzés módosított bizonylaton történő újbóli lefuttatásával.
- Bizonylatok hash-láncolt sorozatának létrehozására, és annak elmagyarázására, miért fontos a lánc.
- Felismerni a határt aközött, amit a bizonylatok bizonyítanak (hozzárendelhetőség, sértetlenség, sorrendiség) és amit nem (a művelet helyessége, a szabályzat megalapozottsága).

## A probléma: az ügynököd auditnyoma

Képzeld el, hogy egy AI-ügynököt telepítettél a Contoso Travel számára. Az ügynök elolvassa az ügyfelek kéréseit, meghív egy járatinformációs API-t az lehetőségek lekérdezéséhez, majd az ügyfél nevében helyet foglal. Az előző negyedévben az ügynök 50 000 foglalást dolgozott fel.

Ma megérkezik egy auditor. Egyszerű kérdést tesz fel: „Mutassa meg, mit csinált az ügynöke.”

Átadod neki a naplófájlokat. Az auditor rájuk néz, és felteszi a nehezebb kérdést: „Honnan tudhatom, hogy ezeket a naplókat nem módosították?”

Ez az auditnyom problémája. A legtöbb jelenlegi ügynöktelepítés a következőkre támaszkodik:

- **Alkalmazásnaplók**: amelyeket maga az ügynök ír, és a fájlrendszerhez hozzáférő bárki módosíthat.
- **Felhőalapú naplózási szolgáltatások**: amelyek platformszinten manipulációt jelzők, de csak akkor, ha az auditor megbízik a platform üzemeltetőjében.
- **Adatbázis-tranzakciónaplók**: amelyek jól használhatók az adatbázis módosításainak rögzítésére, de tetszőleges eszközhívásokéra nem.

Ezek egyike sem tud választ adni az auditor kérdésére anélkül, hogy az auditornak meg kellene bíznia valakiben (benned, a felhőszolgáltatódban, az adatbázis-szolgáltatódban). Belső használatra ez a bizalom gyakran elfogadható. Szabályozott munkaterhelések esetén (pénzügy, egészségügy, bármi, amire az EU AI Act vonatkozik), azonban nem.

A kriptográfiai bizonylatok azzal szűkítik ezt a problémát, hogy egy aláírt állítást önállóan
ellenőrizhetővé tesznek. Az auditornak továbbra is szüksége van az aláíró kulcsba és az állítást előállító
összetevőbe vetett, más csatornán szerzett bizalmi alapra. A beágyazott kulcs az önkonzisztenciát bizonyítja,
nem a kibocsátó személyazonosságát vagy a kikényszerítés helyét.

## Mi az a kriptográfiai bizonylat?

A bizonylat egy JSON-objektum, amely rögzíti, mit tett egy ügynök, digitális aláírással ellátva.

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

Egy minimális bizonylat így néz ki:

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

Három tulajdonság végzi a munka érdemi részét:

1. **Az aláírás**. A bizonylatot az ügynök átjárója írja alá egy Ed25519 privát kulccsal. A megfelelő nyilvános kulcs birtokában bárki offline ellenőrizheti az aláírást. A bizonylatot használó félnek rögzítenie kell ezt a kulcsot, vagy a bizonylaton kívüli, megbízható nyilvántartásból kell feloldania. Bármely aláírt mező manipulálása érvényteleníti az aláírást.

2. **Kanonikus kódolás**. Aláírás előtt a bizonylat JSON Canonicalization Scheme szerint kerül sorosításra (JCS, RFC 8785). Ez biztosítja, hogy az azonos logikai bizonylatot előállító két implementáció bájtra pontosan azonos kimenetet adjon. Kanonizálás nélkül a különböző JSON-sorosítók eltérő aláírásokat hoznának létre ugyanahhoz a tartalomhoz.

3. **Hash-láncolás**. A `previous_receipt_hash` mező minden bizonylatot az előtte lévőhöz kapcsol. Egy bizonylat eltávolítása vagy átrendezése megszakítja a bemutatott sorozatot. A csonkolás vagy az aláíró által vezérelt átírás észleléséhez azonban rögzített aktuális láncvégre, függetlenül tanúsított ellenőrzőpontra vagy hitelesített, zárt sokaságra vonatkozó kötelezettségvállalásra is szükség van.

Ezek a tulajdonságok együtt három garanciát nyújtanak:

- **Egy kulcshoz való hozzárendelés**: ezt a tartalmat ez a kulcs írta alá. Szervezeti vagy emberi személyazonosság megállapításához megbízható kulcs-hozzárendelés szükséges.
- **Sértetlenség**: az aláírás óta a tartalom nem változott.
- **Sorrendiség az ellenőrzött sorozaton belül**: ez a bizonylat az előtte lévőhöz kapcsolódik.

## Bizonylat készítése Pythonban

Bizonylat készítéséhez nincs szükség különleges könyvtárra. A kriptográfiai primitívek széles körben elérhetők, a logika pedig néhány tucat Python-sorból áll.

A gyakorlati feladatok a `code_samples/18-signed-receipts.ipynb` részben végigvezetnek a teljes folyamaton. A verziókezelés alatt álló `code_samples/18-signed-receipts.execution-receipt.json` rögzíti a legutóbbi hibátlan futtatás pontos notebook-hashét, Python-környezetét, cellaszámát és ellenőrzéseit, a lecke mentett kimeneteinek módosítása nélkül. Röviden összefoglalva:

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

Ez a teljes aláírási folyamat. A notebook feladatai lépésről lépésre bemutatják az egyes szakaszokat.

## Bizonylat ellenőrzése és a manipuláció észlelése

Az ellenőrzés a fordított művelet:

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

Ez a függvény egy bizonylatot és a kibocsátó nyilvános kulcsát kapja meg, és visszaadja, `True` hogy az aláírás érvényes-e, `False` egyébként pedig hamis értéket ad vissza, a hibás bemenet esetét is beleértve. Nincs hálózati hívás és nincs ellenőrző szolgáltatás: ha már nálad van a kibocsátó kulcsa, az ellenőrzés teljes egészében helyben és offline történik. A kulcsra azonban továbbra is szükség van, és azt nem magából a bizonylatból kell beszerezni.

A manipulációészlelés működésének bemutatásához a notebook végigvezet a következőkön:

1. Érvényes bizonylat készítése és annak ellenőrzése.
2. A `tool_args_hash` mező egyetlen bájtjának módosítása.
3. Az ellenőrzés újbóli lefuttatása és a sikertelenség megfigyelése.
4. Újabb manipuláció, ezúttal azonban újbóli aláírással, azzal a kulccsal, amelyet a támadó generált, és a bizonylatba ágyazott.

Érdemes elidőzni a 4. lépésnél. Ez a bizonylat belsőleg konzisztens: az aláírás valódi, a tartalomhoz és a benne szereplő kulcshoz tartozik, ezért a benne lévő kulccsal ellenőrizhető. Csak akkor bukik el, ha a kibocsátó valódi kulcsával ellenőrzik. A 2. és 3. lépés azt a támadót leplezi le, aki nem vette a fáradságot az újbóli aláíráshoz; a 4. lépés azt, aki igen.

Ez a gyakorlati bemutató igazolja, hogy a bizonylatok manipulációt jelzők: az aláírt mezők bármilyen módosítása megszakítja az aláírást, feltéve, hogy olyan kulccsal ellenőrzöl, amelyet a támadó nem adott meg. Maga a `signature` objektum kívül esik az aláírt bájtokon, ezért az ellenőrzéshez használt kulcsot nem a bizonylatból kell beszerezni.

## Bizonylatok láncolása több lépésből álló ügynököknél

Egyetlen aláírt bizonylat egy műveletet véd. A bizonylatok lánca műveletek sorozatát védi.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Minden bizonylat rögzíti az előtte lévő bizonylat hashét. A 2. bizonylat észrevétlen eltávolításához a támadónak az alábbiak egyikét kellene tennie:

- Módosítania kellene a 3. bizonylat `previous_receipt_hash` mezőjét (ami érvényteleníti a 3. bizonylat aláírását), VAGY
- Új aláírást kellene hamisítania a módosított 3. bizonylathoz (amihez szüksége lenne az ügynök privát kulcsára).

Ha a privát kulcs hardveres kulcstárolóban van, és az ellenőrzők minden bizonylatot a kibocsátó nyilvános kulcsával ellenőriznek, amelyet egymástól függetlenül szereznek be (például egy közzétett JWK Setből vagy rögzített konfigurációs értékből), egyik támadás sem hajtható végre észrevétlenül. Nem elég minden bizonylatba beletenni a kulcsot: a támadó saját kulccsal is újra aláírhatja a bizonylatot, és azt ágyazhatja bele helyette, ami egy tesztadat `04_resigned_receipt.json`.

A notebook végigvezet a következőkön:

1. Három bizonylatból álló lánc felépítése.
2. Annak ellenőrzése, hogy minden bizonylat `previous_receipt_hash` mezője megegyezik-e az előző bizonylat tényleges hashével.
3. Egy középső bizonylat manipulálása és annak megfigyelése, hogy a lánc pontosan azon a ponton szakad meg.

Így hozhatsz létre olyan auditnyomot, amelyet egy külső auditor a saját
rögzített kibocsátói kulcsai és lánc-ellenőrzőpontjai alapján ellenőrizhet, anélkül hogy megbízna a módosítható naplótárolódban.

## Mit bizonyítanak a bizonylatok (és mit nem)

Ez a lecke legfontosabb része. A bizonylatok hatékonyak, de a hatókörük korlátozott.

**A bizonylatok három dolgot bizonyítanak:**

1. **Hozzárendelhetőség**: egy adott kulcs aláírt egy adott adattartalmat.
2. **Sértetlenség**: az aláírás óta az adattartalom nem változott.
3. **Sorrendiség egy bemutatott, ellenőrzött sorozaton belül**: ez a bizonylat az előtte lévőhöz kapcsolódik.

**A bizonylatok NEM bizonyítják:**

1. **Helyesség**: hogy az ügynök a megfelelő műveletet hajtotta végre. Egy rossz válaszra szóló bizonylat ugyanolyan szabályosan aláírható, mint egy helyes válaszra szóló.
2. **A szabályzatnak való megfelelés**: hogy a `policy_id` helyen hivatkozott szabályzatot valóban kiértékelték-e, vagy hogy az engedélyezte volna-e ezt a műveletet, ha ellenőrzik. A bizonylat azt rögzíti, amit állítottak, nem azt, amit kikényszerítettek.
3. **A kulcson túli személyazonosság**: a bizonylat azt mondja: „ezt a tartalmat ez a kulcs írta alá”. Azt nem mondja, hogy „ezt egy ember engedélyezte”. A kulcs személyhez vagy szervezethez kapcsolása külön személyazonosság-kezelési infrastruktúrát igényel (például címtárat, nyilvánoskulcs-nyilvántartást stb.).
4. **A bemenetek valódisága**: ha az ügynök manipulált utasítást kap, és annak megfelelően jár el, a bizonylat hűen rögzíti a műveletet. A bizonylatok a bemenet-ellenőrzés utáni lépést rögzítik, nem helyettesítik azt.
5. **Végrehajtás vagy valós hatás**: a hívás után készült bizonylat rögzíti, hogy a kibocsátója szerint mi történt. A befogadás bizonyításához vagy a külső hatás egyeztetéséhez a tényleges végrehajtótól vagy szolgáltatói határfelülettől származó bizonyíték szükséges.
6. **Teljesség**: a hiányzó bizonylat jelentheti azt, hogy a műveletet blokkolták, kihagyták, elveszett, vagy nem rögzítették. A hiány csak hitelesített, zárt sokaságon belül válik bizonyítékká.
7. **Megbízható idő**: az aláírt időbélyeg azt bizonyítja, hogy az aláíró ezt az értéket rögzítette, nem azt, hogy az érték helyes volt. Megbízható időhöz külön időhatóságra vagy tanúsított ellenőrzőpontra van szükség.

**A bizonylatban szereplő kulcs nem az a kulcs, amellyel ellenőrzöl.** Ez a 3. pontból következik, és ez az egyetlen hely, ahol a különbségtételnek a kódodat kell megváltoztatnia, nem csupán a gondolkodásodat. A fenti példában szereplő `public_key` azért van ott, hogy a példa önmagában teljes legyen. Az ellenőrzőnek soha nem szabad megbíznia benne. Bárki foghat egy bizonylatot, módosíthatja, egy általa generált kulccsal aláírhatja, majd beágyazhatja ezt a kulcsot; az eredmény tökéletesen ellenőrizhető önmagával. Ez `04_resigned_receipt.json` a(z) `sample_receipts/`esetében probléma, és ezért `verify_receipt` a fentiekben a kulcsot argumentumként kapja meg, ahelyett hogy a bizonylatból olvasná ki. A kibocsátó kulcsát önállóan szerezd be, például az alábbi Éles környezetre vonatkozó ellenőrzőlistában szereplő JWK Setből vagy egy másik, előre rögzített bizalmi horgonyból, és azzal végezd az ellenőrzést. Azzal a kulccsal ellenőrzött aláírás, amely ugyanabban a csomagban érkezett, csak azt bizonyítja, hogy a csomag önmagával konzisztens.

Ennek a határnak két okból van jelentősége:

- Megmutatja, mire használhatók a bizonylatok: az ügynök viselkedésének auditálhatóvá és manipulációt jelzővé tételére, szervezeti határokon átívelően is.
- Megmutatja, milyen további rétegekre van szükséged: bemenet-ellenőrzésre (a 6. leckében), szabályzat-kikényszerítésre (amelyről alább röviden lesz szó), valamint személyazonosság-kezelési infrastruktúrára (ez kívül esik a lecke tárgykörén).

Gyakori tévedés azt feltételezni, hogy a „vannak bizonylataink” azt jelenti, hogy „irányítás alatt állunk”. Nem így van. A bizonylatok alapot jelentenek. Az irányítás az a rendszer, amelyet erre az alapra építesz.

## A jóváhagyó aláírásának a pontos művelethez kötése

A fenti 3. pont külön részt érdemel: egy műveletről szóló bizonylat azt mondja, hogy „ezt a tartalmat ez a kulcs írta alá”, és soha nem azt, hogy „egy ember engedélyezte”. Nagy kockázatú műveletek esetén (visszatérítések, törlések, átutalások), egy külön jóváhagyói aláírás kötheti a jóváhagyást a pontos művelethez. A kulcs emberhez kapcsolása és az emberi jelenlét ellenőrzése továbbra is külön feladat.

A kiegészítő notebook `code_samples/human-authorization-receipts.ipynb` bevezet egy második bizonylattípust, `human.approval.v1`a lecke bizonylataival azonos csomagolási formában (egy Ed25519-aláírással ellátott, típusozott adattartalmat, amelynek aláírása a kanonikus JCS-bájtokon alapul; a `signature` objektum az aláírt bájtokon kívül van). A jóváhagyó kulcsa aláírja a **teljes kanonikus műveletet és annak digestjét**; egy ügynökkulcs pedig aláír egy állítást, amely tartalmazza **ugyanezt a művelet-digestet** valamint egy `parent_approval_ref`mezőt, a `receipt_hash` jóváhagyásáét, a fent felépített láncban alkalmazottal azonos konvenció szerint. Egy `previous_receipt_hash` ellenőrző `verify_chain` a két objektumot a **külön rögzített kulcsnyilvántartásokban** (a jóváhagyói kulcsokat az ügynökkulcsoktól elválasztva)vizsgálja, így a kódút közös, a jogosultságok azonban soha nem keverednek.

Az így biztosított tulajdonságot pontosan megfogalmazva: *a rögzített jóváhagyói kulcs aláírta ezt a pontos
műveletet, majd az ügynökkulcs aláírt egy állítást, amely ugyanazt a művelet-digestet tartalmazza.*
Ez hasznos bizonyíték, de önmagában nem bizonyítja, hogy a művelet végrehajtásra került. A végrehajtás
ellenőrzéséhez a pontos jóváhagyást a tényleges végrehajtási határnál is le kell foglalni, majd pontosan egyszer fel kell használni;
a szolgáltatói kimenetel ismeretlen maradjon, ahelyett hogy
vakon újrapróbálnánk. A notebook elutasítást bemutató tesztadatai a bizonylatlánc rétegét tesztelik:

- manipulációt, zavaros megbízotti helyzeteket, mindkét oldalon hamisított kulcsokat és hibás bemeneteket;
- **elavult jogosultság**: az aláírás továbbra is ellenőrzéskor érvényes, a rendszer mégis elutasítja, mert megváltozott a szabályzat verziója, a jóváhagyó kulcsot kivonták a rögzített nyilvántartásból, vagy a jóváhagyás a megadott ellenőrzési idő előtt lejárt;
- **digest-helyettesítés**: egy érvényesen aláírt műveletbizonylat, amely egy *valódi* jóváhagyásra mutat, de az másik *műveletet* köt a kanonikus formájában.

Minden hiba külön indokkal járó elutasítást eredményez, így az elutasítást olvasó auditor meg tudja állapítani, hogy a jogosultság évült-e el, vagy a hivatkozott művelet változott-e meg. Az ellenőrzés csak olvasható és megismételhető: nem használja fel a jóváhagyást, és nem hív meg szolgáltatót. Egy külön végrehajtónak tartós, atomi újrajátszás elleni védelemre, valamint a sikeres, sikertelen és meghatározhatatlan kimenetelek egyértelmű kezelésére van szüksége. Az emberi jóváhagyásról szóló bizonylat a lecke által meghatározott oktatási célú kompozíció, nem pedig a `draft-farley-acta-signed-receipts`.

## Éles környezeti hivatkozások

A lecke Python-kódja szándékosan minimális, hogy minden sort elolvashass, és pontosan megérthesd, mi történik. Éles környezetben két lehetőséged van:

1. **Közvetlenül a kriptográfiai primitívekre építesz.** A fent látott 50 sor számos felhasználási esethez elegendő. A PyNaCl (Ed25519) és a `jcs` csomag (kanonikus JSON-kezelést biztosító) jól karbantartott és auditált könyvtárak.

2. **Éles környezetben használható bizonylatkönyvtárat használsz.** Több nyílt forráskódú projekt valósítja meg ugyanezt a mintát további funkciókkal (kulcsrotációval, kötegelt ellenőrzéssel, JWK Set terjesztéssel és házirendmotorokkal való integrációval):
   - Az aláírási folyamat egy független IETF Internet-Draft JCS- és aláírási hatókörre vonatkozó konvencióit használja ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), 02-es verzió). A lecke egyszerű, oktatási célú bizonylata eltér a tervezet `{payload, signature}` burkolóformátumától, és nem állítjuk róla, hogy megfelel az előírásainak. A tervezet közös megfelelőségi tesztvektorokat tesz közzé ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) a huzalformátumát megcélzó implementációk számára.
   - A Microsoft Agent Governance Toolkit Cedar-alapú házirend-döntésekkel kapcsolja össze a bizonylatokat; végpontok közötti példáért lásd a tárház 33. oktatóanyagát.
   - Az `protect-mcp` (npm) és a `@veritasacta/verify` (npm) csomagok Node-alapú implementációt biztosítanak a bizonylatok aláírásához és offline ellenőrzéséhez. Arra szolgálnak, hogy bármely MCP-kiszolgálót manipulációt jelző auditnyommal lássanak el, beleértve a társaláírásra váró folyamatot is, amelyben a szüneteltetett művelet a művelet kivonatához kötött jóváhagyási bizonylatot bocsát ki (az asztali folyamatban WebAuthn-alapú), ugyanazt a jóváhagyásibizonylat-mintát alkalmazva, mint a fenti, emberi engedélyezést bemutató jegyzetfüzet.
   - A **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) ugyanezt az Ed25519 + JCS aláírási mintát valósítja meg Pythonban, LangChain- és CrewAI-integrációkkal, közzétett, implementációk közötti ellenőrzési tesztvektorokkal és egy, a következők révén közreműködéssel létrehozott megfelelőségi megfeleltetéssel [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Az EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** kiegészítő, pontos műveletet kikényszerítő réteget biztosít: offline ellenőrizhető jóváhagyási bizonylatokat, rögzített WebAuthn- vagy kvórumon alapuló jogosultságot, egyszeri felhasználást a végrehajtó határán, valamint kifejezett, meghatározatlan kimenetelű útvonalat. A keretrendszer-adapterek a bizonylatot szükséges bizonyítéknak tekintik, nem pedig annak bizonyítékaként, hogy egy külső hatás bekövetkezett.

A saját megoldás készítése és egy könyvtár használata közötti döntés hasonló ahhoz, mint amikor arról döntesz, hogy saját JWT-könyvtárat írsz vagy egy teszteltet használsz: mindkettő ésszerű; a könyvtár időt takarít meg és csökkenti az auditálandó felületet; a nulláról induló megközelítés pedig arra kényszerít, hogy minden primitívet megérts. Ez a lecke a nulláról építkező utat tanítja, hogy bármelyik választáshoz meglegyen az alapod.

## Ellenőrző kérdések

Mielőtt továbblépnél a gyakorlófeladatra, ellenőrizd a tudásodat.

**1. Egy bizonylatot az ügynök titkos Ed25519-kulcsával írnak alá. Az auditor csak a nyilvános kulcsot ismeri. Ellenőrizheti offline a bizonylatot?**

<details>
<summary>Válasz</summary>

Igen. A kriptográfiai ellenőrzéshez csak a nyilvános kulcsra és az aláírt bájtokra van szükség. Az
auditornak ettől függetlenül, a bizonylattól külön kell megszereznie és rögzítenie az elfogadott nyilvános kulcsot.
A bizalmi beállítás elvégzése után nincs szükség hálózati hívásra.
</details>

**2. Egy támadó módosítja a bizonylat `policy_id` mezőjét, és azt állítja, hogy arra megengedőbb házirend vonatkozott. Az aláírás az eredeti hasznos adatokra készült. Mi történik az ellenőrzés során?**

<details>
<summary>Válasz</summary>

Az ellenőrzés sikertelen lesz. Az aláírás az eredeti hasznos adatok kanonikus bájtjai alapján készült; bármely mező módosítása megváltoztatja ezeket a bájtokat, így érvénytelenné teszi az aláírást. A támadónak a titkos kulcsra lenne szüksége ahhoz, hogy új, érvényes aláírást készítsen, de az nincs a birtokában.
</details>

**3. Miért tartalmaz a bizonylat egy `tool_args_hash` és egy `result_hash` mezőt a nyers argumentumok és eredmény helyett?**

<details>
<summary>Válasz</summary>

Két okból. Először is előfordulhat, hogy a bizonylatot olyan környezetben kell archiválni vagy továbbítani, ahol a nyers tartalom kiszivárgása (személyes adatok, üzleti adatok) miatt problémát jelent. A kivonatolás kis méretűvé és bizalmassá teszi a bizonylatot; az auditor egy külön tárolt példány alapján ellenőrzi, hogy a kivonat egyezik-e a tényleges tartalommal. Másodszor, a kivonatok mérete állandó; a kivonatokat tartalmazó bizonylat mérete a bemenetek és kimenetek méretétől függetlenül korlátozott.
</details>

**4. A `previous_receipt_hash` mező minden bizonylatot az elődjéhez kapcsol. Ha egy támadó titokban töröl egy bizonylatot a lánc közepéről, mi válik érvénytelenné?**

<details>
<summary>Válasz</summary>

Minden, a törölt bizonylat után következő bizonylat. Ezek `previous_receipt_hash` mezői többé nem egyeznek a tényleges lánccal (mert a hivatkozott bizonylat már nem létezik, vagy a lánc most egy másik elődre mutat). A törlés elrejtéséhez a támadónak újra alá kellene írnia az összes későbbi bizonylatot, amihez a kibocsátó titkos kulcsa szükséges. Bármely más kulccsal készített új aláírás megbukik, amikor a kibocsátó kulcsával ellenőrzik.
</details>

**5. Egy bizonylat sikeresen ellenőrizhető. Ez bizonyítja, hogy az ügynök művelete helyes, megalapozott vagy a házirendnek megfelelő volt?**

<details>
<summary>Válasz</summary>

Nem. Rögzített kulcs és lánckontextus mellett egy érvényes bizonylat a következőket bizonyítja: az aláírás a megadott kulcshoz köthető,
a tartalom sértetlen, és a bizonylat a bemutatott elődhöz kapcsolódik. NEM bizonyítja, hogy a
művelet helyes volt vagy végrehajtották, hogy a házirendet kiértékelték, hogy az időbélyeg
megbízható, vagy hogy a rekordkészlet teljes. Ez a lecke legfontosabb korlátja.
</details>

## Gyakorlófeladat

Nyisd meg `code_samples/18-signed-receipts.ipynb` és végezd el mind a négy részt:

1. **1. rész**: Írd alá az első bizonylatodat, majd ellenőrizd.
2. **2. rész**: Módosítsd a bizonylatot, és figyeld meg, hogy az ellenőrzés sikertelen lesz.
3. **3. rész**: Hozz létre három bizonylatból álló láncot, és ellenőrizd annak sértetlenségét.
4. **4. rész**: Alkalmazd a mintát a Microsoft Agent Frameworkkel létrehozott ügynökre: burkolj be egy eszközhívást bizonylat-aláírással, majd ellenőrizd a bizonylatot függetlenül.

**1. extra kihívás:** bővítsd a bizonylatsémát egy általad választott mezővel (például nyomkövetéshez használható kérésazonosítóval), frissítsd úgy a kanonikus aláírási logikát, hogy az tartalmazza az új mezőt, és ellenőrizd, hogy a bizonylat továbbra is sikeresen oda-vissza átalakítható-e az ellenőrzés során. Ezután módosítsd a mezőt az aláírás után, és ellenőrizd, hogy az ellenőrzés sikertelen lesz. Ezzel megérted, hogy a kanonikus kódolás minden egyes bájtja hogyan járul hozzá az aláíráshoz.

**2. extra kihívás:** képezz SHA-256-kivonatot két bizonylatodból (a kanonikus bájtjaik determinisztikus sorrendben történő összefűzésével) majd a kapott kivonatot új mezőként illeszd be egy harmadik bizonylatba, mielőtt aláírod. Ellenőrizd, hogy mindhárom bizonylat továbbra is sikeresen oda-vissza átalakítható-e. Ezzel egylépéses tagsági bizonyítékot hoztál létre: aki a harmadik bizonylat birtokában van, bizonyítani tudja, hogy az első kettő az aláírás pillanatában létezett, anélkül, hogy fel kellene fednie a tartalmukat. Ezt a mintát használják nagy léptékben a szelektív közzétételű bizonylatok (Merkle-kötelezettségvállalások, RFC 6962).

## Összefoglalás

A kriptográfiai bizonylatok a következő tulajdonságú auditnyomot biztosítanak az AI-ügynökök számára:

- **Függetlenül ellenőrizhető, rögzített bizalmi alap mellett**: az elfogadott nyilvános kulcsokkal és az aláírt bájtokkal rendelkező fél szolgáltatásfüggőség nélkül végezheti el az ellenőrzést.
- **A manipulációt jelzi**: bármely módosítás érvénytelenné teszi az aláírást.
- **Hordozható**: a bizonylat egy kis méretű JSON-fájl; bárhol archiválható, továbbítható és ellenőrizhető.
- **A szabványokhoz igazodik**: Ed25519-re épül (RFC 8032), JCS-re (RFC 8785), valamint SHA-256-ra, amelyek mind széles körben használt primitívek.

Nem helyettesítik a bemenetellenőrzést, a házirendek érvényesítését, a végrehajtók általi befogadást,
a kimenetel bizonyítékait, a teljesség ellenőrzését vagy az identitási infrastruktúrát. Ezeknek a rétegeknek
az alapját adják. Szabályozott vagy több szervezetet érintő munkafolyamatokban a bizonylatok lehetővé teszik, hogy az auditor saját bizalmi beállításai alapján függetlenül ellenőrizze a kibocsátó konkrét
állításait.

A legfontosabb tanulság: a bizonylatok azt bizonyítják, hogy egy adott kulccsal aláírtak egy adott
tartalmat. Az időbélyeg a kibocsátó állítása, kivéve, ha külön időbélyegzési szolgáltatás hitelesíti. Egy
bizonylat nem bizonyítja, hogy a tartalma igaz volt, hogy egy művelet végrehajtódott, vagy hogy a
rekordkészlet teljes. Tartsd szem előtt ezeket a különbségeket.

## Éles környezetre vonatkozó ellenőrzőlista

Amikor készen állsz arra, hogy a lecke után éles környezetben telepíts bizonylattal aláíró ügynököket:

- [ ] **Vidd le az aláírókulcsot a fejlesztői laptopról.** Használj Azure Key Vaultot, AWS KMS-t vagy hardveres biztonsági modult. A bizonylatok aláírására szolgáló titkos kulcs soha ne legyen forráskódban vagy az alkalmazásokat futtató gépeken egyszerű szövegként tárolva.
- [ ] **Állítsd be az ellenőrző kulcsokba vetett bizalmat.** Tedd közzé a kulcsokat JWK Seten vagy nyilvántartáson keresztül, majd a bizalmon alapuló felek rögzítsék az elfogadott kibocsátóazonosítót, kulcskészletet és rotációs szabályzatot az egyes bizonylatoktól függetlenül. A bizonylatba beágyazott kulcs önmagában nem bizalmi horgony.
- [ ] **Rögzítsd a láncot külső helyen.** Rendszeresen írd be a lánc aktuális fejének kivonatát egy átláthatósági naplóba (például Sigstore Rekorba, RFC 3161 szerinti időbélyegző hatósághoz vagy egy második belső rendszerbe) hogy egy külső fél megerősíthesse: „ez a lánc ekkor már létezett”.
- [ ] **Tárold változtathatatlanul a bizonylatokat.** Csak hozzáfűzhető blobtároló (Azure Storage változtathatatlansági szabályzatokkal, AWS S3 Object Lock) megakadályozza, hogy egy belső munkatárs a tárolási rétegen átírja az előzményeket.
- [ ] **Határozd meg a megőrzési időt.** Számos megfelelőségi szabályozás többéves megőrzést ír elő. Tervezz a bizonylatok számának növekedésével: (egy-egy bizonylat ~500 bájt; egy napi 10 ezer hívást végző ügynök évente ~1,8 GB adatot állít elő).
- [ ] **Dokumentáld, mire nem terjednek ki a bizonylatok.** A bizonylatok az attribúciót, a sértetlenséget és a sorrendet bizonyítják. Az üzemeltetési kézikönyvben egyértelműen sorold fel, milyen további kontrollok – például (bemenetellenőrzés, házirendek érvényesítése, sebességkorlátozás és identitási infrastruktúra –) egészítik ki a bizonylatokat az irányítási rendszeredben.

### További kérdéseid vannak az AI-ügynökök biztonságossá tételéről?

Csatlakozz a [Microsoft Foundry Discord-közösséghez](https://aka.ms/ai-agents/discord) hogy más tanulókkal találkozz, részt vegyél fogadóórákon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre.

## A leckén túl

Ez a lecke az egyedi bizonylatok aláírását és a hash-láncba rendezett sorozatokat tárgyalja. Ugyanezekből a primitívekből több fejlettebb minta is összeállítható, amelyekkel az irányítási rendszered fejlődésével találkozhatsz:

- **Szelektív közzététel.** Ha a bizonylat mezői külön-külön kötelezettségvállalással vannak rögzítve (RFC 6962-stílusú Merkle-fában), meghatározott mezőket mutathatsz meg egyes auditoroknak, és bizonyíthatod, hogy a többi változatlan, anélkül, hogy felfednéd őket. Ez akkor hasznos, ha ugyanannak a bizonylatnak egyszerre kell megfelelnie egy átfogó auditnak (amely teljességet vár el) és az olyan adatminimalizálási szabályozásoknak, mint a GDPR (amelyek szerint az auditor csak a szükséges legkevesebb adatot láthatja).
- **Bizonylat-visszavonás.** Ha egy aláírókulcs kompromittálódik, szükséged van egy módszerre, amellyel egy adott időponttól kezdve megbízhatatlannak jelölheted az adott kulccsal aláírt összes bizonylatot. Szokásos megoldás a rövid élettartamú aláírókulcsok és egy közzétett visszavonási lista használata, vagy visszavonási bejegyzéseket tartalmazó átláthatósági napló.
- **Kétoldalú / megosztott aláírású bizonylatok.** Egyes implementációk a hasznos adatok aláírt részét végrehajtás előtti (`authorization_*`) és végrehajtás utáni (`result_*`) részekre bontják, amelyek külön aláírást kapnak. Ez akkor hasznos, ha a jogosultságról szóló döntést és a megfigyelt eredményt különböző szereplők hozzák létre, vagy eltérő időpontokban keletkeznek. Ez a lecke által bemutatott bizonylatformátumra rétegezhető.
- **Hasznosadat-összeállítás.** A bizonylat tetszőleges megadott bájtokat hitelesít `result_hash`. A valós hasznos adatok gyakran gazdagabbak egyetlen eszközhívás eredményénél: a döntést megelőző érvelés (a modell előrejelzése, a mérlegelt lehetőségek, a bizonyítékok és azok teljessége, a kockázati helyzet, az elszámoltathatósági lánc, a kapu döntése) mind elhelyezhetők az egyetlen bizonylattal hitelesített hasznos adatok között. Így a bizonylatformátum egyszerű marad, miközben a hasznosadat-sémák tartományonként fejlődhetnek.
- **Implementációk közötti megfelelőség.** Ugyanazon bizonylatformátum több független implementációja (Pythonban, TypeScriptben, Rustban és Goban) közös tesztvektorok alapján kölcsönösen ellenőrizhető. Ha saját implementációt készítesz, a közzétett tesztvektorokkal való ellenőrzés igazolja a huzalformátummal való kompatibilitást.
- **Átállás kvantumrezisztens kriptográfiára.** Az Ed25519 ma széles körben használt, de nem kvantumrezisztens. Egy `alg` címke önmagában nem jelent átállást: a profilnak meg kell határoznia az ML-DSA-kulcs kódolását, a kanonikus aláírt bájtokat, az ellenőrzést, a bizalmon alapuló felek szabályzatát, a visszaminősítés elleni védelmet és az átmenet szemantikáját. Mielőtt kompatibilitási állításokat tennél, tervezd meg és teszteld a két aláírást használó átállást közös tesztvektorokkal.

## További források

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Aláírt döntési bizonylatok gépek közötti hozzáférés-vezérléshez</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Felelős AI a Microsoft Foundryban</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-görbékre épülő digitális aláírási algoritmus (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON kanonizálási séma (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Tanúsítvány-átláthatóság</a> (A szelektív közzétételű bizonylatok által használt Merkle-fa felépítése)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, 33. oktatóanyag: Offline ellenőrizhető döntési bizonylatok</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Implementációk közötti megfelelőségi tesztvektorok</a> a leckében használt bizonylatformátumhoz (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentáció</a> (Ed25519 Pythonban)

## Előző lecke

[Helyi MI-ügynökök létrehozása](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->