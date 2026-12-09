[Nézd meg az oktatóvideót: AI-ügynökök védelme kriptográfiai igazolásokkal](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Az oktatóvideót és a bélyegképet a Microsoft tartalomkészítő csapata adja hozzá az összevonás után, a 14. / 15. lecke mintáját követve.)_

# AI-ügynökök védelme kriptográfiai igazolásokkal

## Bevezetés

Ebben a leckében a következőkről lesz szó:

- Miért fontosak az AI-ügynökök auditnyomai a megfelelőség, a hibakeresés és a bizalom szempontjából?
- Mi a kriptográfiai igazolás, és miben különbözik egy aláíratlan naplóbejegyzéstől?
- Hogyan készíthető aláírt igazolás egy ügynök eszközhívásáról tiszta Pythonban?
- Hogyan ellenőrizhető egy igazolás offline, és hogyan észlelhető a manipuláció?
- Hogyan fűzhetők láncba az igazolások úgy, hogy egy elem eltávolítása vagy átrendezése megszakítsa a láncot?
- Mit bizonyítanak az igazolások, és mit nem bizonyítanak kifejezetten?

## Tanulási célok

A lecke elvégzése után képes leszel:

- Azonosítani azokat a hibalehetőségeket, amelyek indokolják az ügynöki műveletek kriptográfiai eredetigazolását.
- Ed25519-aláírással ellátott igazolást készíteni egy kanonikus JSON-adattartalomról.
- Önállóan ellenőrizni egy igazolást kizárólag az aláíró nyilvános kulcsával.
- Észlelni a manipulációt egy módosított igazolás újbóli ellenőrzésével.
- Hashláncba fűzött igazolássorozatot létrehozni, és elmagyarázni, miért fontos a lánc.
- Felismerni a határt aközött, amit az igazolások bizonyítanak (hozzárendelhetőség, sértetlenség, sorrendiség) és amit nem (a művelet helyessége, a szabályzat megalapozottsága).

## A probléma: az ügynök auditnyoma

Képzeld el, hogy telepítettél egy AI-ügynököt a Contoso Travel számára. Az ügynök elolvassa az ügyfélkéréseket, meghív egy járatkereső API-t a lehetőségek felkutatásához, majd helyeket foglal az ügyfél nevében. Az elmúlt negyedévben 50 000 foglalást dolgozott fel.

Ma megérkezik egy auditor. Egy egyszerű kérdést tesz fel: „Mutassa meg, mit tett az ügynöke.”

Átadod a naplófájlokat. Az auditor átnézi őket, és felteszi a nehezebb kérdést: „Honnan tudhatom, hogy ezeket a naplókat nem módosították?”

Ez az auditnyom problémája. A legtöbb jelenlegi ügynöktelepítés az alábbiakra támaszkodik:

- **Alkalmazásnaplók**: ezeket maga az ügynök írja, és bárki szerkesztheti, aki hozzáfér a fájlrendszerhez.
- **Felhőalapú naplózási szolgáltatások**: platformszinten kimutathatóvá teszik a manipulációt, de csak akkor, ha az auditor megbízik a platform üzemeltetőjében.
- **Adatbázis-tranzakciónaplók**: az adatbázis módosításaihoz jól használhatók, tetszőleges eszközhívásokhoz azonban nem.

Ezek egyike sem ad választ az auditor kérdésére anélkül, hogy az auditornak meg kellene bíznia valakiben (benned, a felhőszolgáltatódban vagy az adatbázis szállítójában). Belső használatra ez a bizalom gyakran elfogadható. Szabályozott területeken (pénzügy, egészségügy, illetve minden, amire az EU AI Act vonatkozik)viszont nem.

A kriptográfiai igazolások enyhítik ezt a problémát azzal, hogy egy aláírt állítást függetlenül
ellenőrizhetővé tesznek. Az auditornak továbbra is szüksége van egy külső okra, hogy megbízzon az aláíró kulcsban és
az állítást előállító komponensben. A beágyazott kulcs az önmagával való konzisztenciát bizonyítja,
nem pedig a kibocsátó azonosságát vagy a kikényszerítés helyét.

## Mi a kriptográfiai igazolás?

Az igazolás egy digitális aláírással ellátott JSON-objektum, amely rögzíti, hogy mit tett egy ügynök.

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

Egy minimális igazolás így néz ki:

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

Három tulajdonság gondoskodik a működésről:

1. **Az aláírás**. Az igazolást az ügynök átjárója írja alá egy Ed25519 privát kulccsal. A megfelelő nyilvános kulcs birtokában bárki ellenőrizheti az aláírást offline. Az igazolásra támaszkodó félnek előzetesen rögzítenie kell ezt a kulcsot, vagy az igazoláson kívüli, megbízható nyilvántartásból kell feloldania. Bármely aláírt mező módosítása érvényteleníti az aláírást.

2. **Kanonikus kódolás**. Aláírás előtt az igazolást a JSON Canonicalization Scheme szerint szerializáljuk (JCS, RFC 8785). Ez biztosítja, hogy két, logikailag azonos igazolást előállító implementáció bájtonként azonos kimenetet hozzon létre. Kanonizálás nélkül a különböző JSON-szerializálók ugyanahhoz a tartalomhoz eltérő aláírásokat eredményeznének.

3. **Hashláncolás**. A `previous_receipt_hash` mező minden igazolást az előzőhöz kapcsol. Egy igazolás eltávolítása vagy átrendezése megszakítja a bemutatott sorozatot. A csonkolás vagy az aláíró által végzett átírás észleléséhez rögzített aktuális láncvég, függetlenül tanúsított ellenőrzőpont vagy egy zárt halmazra vonatkozó hitelesített elköteleződés is szükséges.

Ezek a tulajdonságok együtt három garanciát nyújtanak:

- **Kulcshoz rendelhetőség**: ez a kulcs írta alá ezt a tartalmat. Szervezeti vagy személyes azonossághoz megbízható kulcshozzárendelés szükséges.
- **Sértetlenség**: a tartalom nem változott meg az aláírás óta.
- **Sorrendiség az ellenőrzött sorozaton belül**: ez az igazolás ahhoz az elődhöz kapcsolódik.

## Igazolás készítése Pythonban

Igazolás készítéséhez nincs szükség különleges könyvtárra. A kriptográfiai primitívek széles körben elérhetők, a logika pedig néhány tucat sor Python-kódból áll.

A gyakorlati feladatok itt: `code_samples/18-signed-receipts.ipynb` végigvezetnek a teljes folyamaton. A verziókövetett `code_samples/18-signed-receipts.execution-receipt.json` rögzíti a jegyzetfüzet pontos hashét, a Python-környezetet, a cellák számát és a legutóbbi tiszta futtatás ellenőrzéseit, anélkül hogy módosítaná a lecke mentett kimeneteit. A rövidített változat:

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

Ez a teljes aláírási folyamat. A jegyzetfüzet feladatai minden lépésen végigvezetnek.

## Igazolás ellenőrzése és manipuláció észlelése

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

Ez a függvény egy igazolást és a kibocsátó nyilvános kulcsát fogadja, majd ezt adja vissza: `True` ha az aláírás érvényes, egyébként pedig ezt: `False` beleértve azt is, ha a bemenet hibás formátumú. Nincs hálózati hívás és nincs ellenőrző szolgáltatás: ha már rendelkezel a kibocsátó kulcsával, az ellenőrzés teljesen helyben és offline történik. Arra azonban továbbra is szükség van, hogy a kulcsot ne magából az igazolásból szerezd meg.

A manipuláció észlelésének bemutatásához a jegyzetfüzet a következőkön vezet végig:

1. Érvényes igazolás készítése és annak megerősítése, hogy átmegy az ellenőrzésen.
2. Egy bájt módosítása a következő mezőben: `tool_args_hash` .
3. Az ellenőrzés újbóli futtatása és a sikertelenség megfigyelése.
4. Újabb manipuláció, de ezúttal a támadó által generált kulccsal történő újraaláírással és a kulcs igazolásba ágyazásával.

A 4. lépésen érdemes elidőzni. Az az igazolás önmagával konzisztens: az aláírása érvényes a tartalmára és a benne szereplő kulcsra nézve, ezért a benne lévő kulccsal ellenőrizve megfelel. Csak a kibocsátó valódi kulcsával ellenőrizve bukik meg. A 2. és 3. lépés azt a támadót leplezi le, aki nem írta alá újra; a 4. azt, aki igen.

Ez szemlélteti a gyakorlatban, hogy az igazolásokon kimutatható a manipuláció: egy aláírt mező bármilyen módosítása érvényteleníti az aláírást, feltéve, hogy nem a támadó által megadott kulccsal ellenőrzöl. Maga a `signature` objektum az aláírt bájtokon kívül van, ezért az ellenőrzéshez használt kulcsnak az igazolástól független forrásból kell származnia.

## Igazolások láncolása többlépéses ügynökökhöz

Egyetlen aláírt igazolás egy műveletet véd. Az igazolások lánca egy sorozatot véd.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Minden igazolás rögzíti az előző igazolás hashét. A 2. igazolás észrevétlen eltávolításához a támadónak vagy:

- Módosítania kellene a 3. igazolás `previous_receipt_hash` mezőjét (ez érvényteleníti a 3. igazolás aláírását), VAGY
- Új aláírást kellene hamisítania egy módosított 3. igazoláshoz (ehhez szükség van az ügynök privát kulcsára).

Ha a privát kulcs hardveres kulcstárolóban van, és az ellenőrzők minden igazolást a kibocsátó függetlenül beszerzett nyilvános kulcsával ellenőriznek (például egy közzétett JWK Setből vagy rögzített konfigurációs értékből), egyik támadás sem valósítható meg észrevétlenül. Nem elég minden igazoláson belül közzétenni a kulcsot: a támadó újra aláírhatja az igazolást a saját kulcsával, és azt ágyazhatja be helyette; ezt szemlélteti a következő teszteset: `04_resigned_receipt.json`.

A jegyzetfüzet a következőkön vezet végig:

1. Három igazolásból álló lánc létrehozása.
2. Annak ellenőrzése, hogy minden igazolás következő mezőjének értéke: `previous_receipt_hash` megegyezik-e az előző igazolás tényleges hashével.
3. Egy középső igazolás módosítása és annak megfigyelése, hogy a lánc pontosan annál a pontnál szakad meg.

Így készíthetsz olyan auditnyomot, amelyet egy külső auditor a saját
rögzített kibocsátói kulcsaival és láncellenőrzőpontjaival ellenőrizhet anélkül, hogy megbízna a módosítható naplótáradban.

## Mit bizonyítanak az igazolások (és mit nem)

Ez a lecke legfontosabb szakasza. Az igazolások hatékonyak, de a képességeik korlátozottak.

**Az igazolások három dolgot bizonyítanak:**

1. **Hozzárendelhetőség**: egy adott kulcs egy adott adattartalmat írt alá.
2. **Sértetlenség**: az adattartalom nem változott meg az aláírás óta.
3. **Sorrendiség egy bemutatott, ellenőrzött sorozaton belül**: ez az igazolás ahhoz az elődhöz kapcsolódik.

**Az igazolások NEM bizonyítják:**

1. **Helyesség**: hogy az ügynök helyesen cselekedett. Egy hibás válaszhoz ugyanúgy aláírható igazolás, mint egy helyeshez.
2. **A szabályzatnak való megfelelés**: hogy az itt hivatkozott szabályzatot: `policy_id` ténylegesen kiértékelték, vagy hogy ellenőrzés esetén engedélyezte volna a műveletet. Az igazolás az állítást rögzíti, nem pedig a kikényszerített szabályokat.
3. **A kulcson túli azonosság**: az igazolás azt mondja: „ez a kulcs írta alá ezt a tartalmat.” Azt nem mondja: „ez az ember engedélyezte ezt.” Egy kulcs személyhez vagy szervezethez kapcsolásához külön identitáskezelési infrastruktúra szükséges (címtár, nyilvánoskulcs-nyilvántartás stb.).
4. **A bemenetek valóságtartalma**: ha az ügynök manipulált promptot kap, és annak alapján cselekszik, az igazolás hűen rögzíti a műveletet. Az igazolások a bemenetellenőrzés után keletkeznek, nem helyettesítik azt.
5. **Végrehajtás vagy valós hatás**: egy hívás utáni igazolás azt rögzíti, amit a kibocsátója állít a történtekről. Az engedélyezés bizonyításához vagy egy külső hatás egyeztetéséhez a tényleges végrehajtó vagy szolgáltató határáról származó bizonyíték szükséges.
6. **Teljesség**: egy hiányzó igazolás jelentheti azt, hogy a műveletet blokkolták, kihagyták, elveszett, vagy nem látták el a szükséges megfigyelési eszközökkel. A hiány csak egy hitelesített, zárt halmazon belül válik bizonyítékká.
7. **Megbízható idő**: egy aláírt időbélyeg azt bizonyítja, hogy az aláíró ezt az értéket használta, nem pedig azt, hogy az érték helyes volt. A megbízható időhöz külön időhitelesítő szolgáltató vagy tanúsított ellenőrzőpont szükséges.

**Az igazolásban lévő kulcs nem az ellenőrzéshez használt kulcs.** Ez a 3. pontból következik, és itt a különbségnek nemcsak a gondolkodásodat, hanem a kódodat is meg kell változtatnia. A fenti példában szereplő `public_key` azért van ott, hogy a példa önmagában teljes legyen. Az ellenőrző soha nem bízhat meg benne. Bárki vehet egy igazolást, módosíthatja, aláírhatja egy általa generált kulccsal, és beágyazhatja azt; az eredmény önmagához képest tökéletesen ellenőrizhető. Ez a következő teszteset: `04_resigned_receipt.json` itt: `sample_receipts/`, és ezért kapja meg a fenti `verify_receipt` argumentumként a kulcsot ahelyett, hogy kiolvasná az igazolásból. Szerezd be a kibocsátó kulcsát független forrásból, az alábbi éles üzemi ellenőrzőlista JWK Setjéből vagy egy másik, előre rögzített bizalmi horgonyból, és azzal végezd az ellenőrzést. Az ugyanabban a csomagban érkezett kulccsal ellenőrzött aláírás csak azt bizonyítja, hogy a csomag önmagával konzisztens.

Ez a határ két okból fontos:

- Megmutatja, mire hasznosak az igazolások: az ügynök viselkedésének auditálhatóvá és a manipulációnak kimutathatóvá tételére, akár szervezeti határokon át is.
- Megmutatja, milyen további rétegekre van szükség: bemenetellenőrzésre (6. lecke), a szabályzatok kikényszerítésére (röviden lásd alább)és identitáskezelési infrastruktúrára (nem része ennek a leckének).

Gyakori hiba azt feltételezni, hogy „vannak igazolásaink” azt jelenti, hogy „megfelelő irányítás alatt állunk”. Nem ezt jelenti. Az igazolások alapot képeznek. Az irányítás az erre épített rendszer.

## A jóváhagyó aláírásának hozzákötése a pontos művelethez

A fenti 3. pont külön szakaszt érdemel: egy műveleti igazolás azt mondja, hogy „ez a kulcs írta alá ezt a tartalmat”, azt soha, hogy „egy ember engedélyezte ezt”. Nagy kockázatú műveleteknél (visszatérítések, törlések, banki átutalások)egy külön jóváhagyói aláírás köthető a pontos művelethez. A kulcs emberhez kapcsolása és az emberi jelenlét ellenőrzése továbbra is külön feladat.

A következő jegyzetfüzet, `code_samples/human-authorization-receipts.ipynb` egy második igazolástípussal egészíti ki a rendszert: `human.approval.v1`, a lecke igazolásaival megegyező csomagszerkezetben (egy típusos adattartalom, amelyet az Ed25519 a kanonikus JCS-bájtjain ír alá, miközben a `signature` objektum az aláírt bájtokon kívül van). Egy jóváhagyói kulcs írja alá a **teljes kanonikus műveletet és annak kivonatát**; egy ügynökkulcs pedig egy olyan állítást ír alá, amely tartalmazza **ugyanazt a műveleti kivonatot** és egy `parent_approval_ref`értéket, a jóváhagyás `receipt_hash` értékét, ugyanazzal a konvencióval, mint a `previous_receipt_hash` a fent létrehozott láncban. Egyetlen `verify_chain` bejárja mindkét objektumot **külön rögzített kulcsnyilvántartások alapján** (jóváhagyói kulcsok és ügynökkulcsok)így a kódútvonal közös, de a jogosultsági körök soha nem keverednek.

A pontosan megfogalmazott tulajdonság, amelyet ez biztosít: *a rögzített jóváhagyói kulcs pontosan ezt a
műveletet írta alá, és az ügynökkulcs később aláírt egy ugyanazt a műveleti kivonatot tartalmazó állítást.*
Ez hasznos bizonyíték, de önmagában nem bizonyítja, hogy a művelet végrehajtódott. A
végrehajtás szabályozásához a pontos jóváhagyást a tényleges végrehajtó határán
egyszeri felhasználásra le is kell foglalni és fel kell használni; a szolgáltató ismeretlen kimeneteleit ismeretlenként kell kezelni, nem pedig
vakon újrapróbálni. A jegyzetfüzet elutasítási tesztesetei az igazoláslánc rétegét vizsgálják:

- manipuláció, megtévesztett közvetítő, hamisított kulcsok mindkét oldalon és hibás formátumú bemenet;
- **elavult jogosultság**: egy továbbra is ellenőrizhető aláírás elutasítása, mert megváltozott a szabályzat verziója, kivezették a jóváhagyói kulcsot a rögzített nyilvántartásból, vagy a jóváhagyás lejárt a megadott ellenőrzési idő előtt;
- **kivonathelyettesítés**: egy érvényesen aláírt műveleti igazolás, amely egy *valódi* jóváhagyásra mutat, amely egy *másik* kanonikus művelethez kötődik.

Minden sikertelen eset külön indokkal utasít el, így az elutasítást olvasó auditor meg tudja állapítani, hogy a jogosultság avult-e el, vagy az állított művelet változott meg. Az ellenőrzés csak olvasási művelet és megismételhető: nem használja fel a jóváhagyást, és nem hív meg szolgáltatót. Egy külön végrehajtónak tartós, atomi újrajátszás elleni védelemre, valamint kifejezett sikeres, sikertelen és bizonytalan kimenetelekre van szüksége. Az emberi jóváhagyás igazolása e lecke által meghatározott oktatási konstrukció, nem pedig a következő által definiált igazolástípus: `draft-farley-acta-signed-receipts`.

## Éles üzemi hivatkozások

A lecke Python-kódja szándékosan minimális, hogy minden sort elolvashass, és pontosan megérthesd, mi történik. Éles környezetben két lehetőséged van:

1. **Építs közvetlenül a kriptográfiai primitívekre.** A fent látott 50 sor számos felhasználási esethez elegendő. A PyNaCl (Ed25519) és a `jcs` csomag (kanonikus JSON) jól karbantartott és auditált könyvtárak.

2. **Használj éles környezetbe szánt bizonylatkönyvtárat.** Több nyílt forráskódú projekt valósítja meg ugyanezt a mintát további funkciókkal (kulcsrotáció, kötegelt ellenőrzés, JWK-készlet terjesztése, integráció szabálymotorokkal):
   - Az aláírási folyamat egy független IETF Internet-Draftban szereplő JCS- és aláírási hatókör-konvenciókat használ ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), 02. változat). Ennek a leckének az egyszerű oktatási célú bizonylata eltér a tervezet `{payload, signature}` burkolójától, és nem tekinthető azzal konform megvalósításnak. A tervezet közös megfelelőségi tesztcsomagot tesz közzé ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) a saját vezetékformátumát célzó megvalósítások számára.
   - A Microsoft Agent Governance Toolkit Cedar-alapú szabályzati döntésekkel kombinálja a bizonylatokat; teljes körű példáért lásd az adott tárház 33. oktatóanyagát.
   - A `protect-mcp` (npm) és a `@veritasacta/verify` (npm) csomagok Node-alapú megvalósítást kínálnak a bizonylatok aláírásához és offline ellenőrzéséhez. Bármely MCP-kiszolgáló meghamisításra utaló nyomokat őrző auditnaplóval való kiegészítésére készültek, beleértve a társaláírásra váró folyamatot is, amelyben egy szüneteltetett művelet a művelet kivonatához kötött jóváhagyási bizonylatot bocsát ki (az asztali folyamatban WebAuthn-alapú módon). Ez ugyanaz a jóváhagyási bizonylatminta, mint a fenti, emberi jóváhagyásról szóló jegyzetfüzetben.
   - A **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) ugyanazt az Ed25519 + JCS aláírási mintát kínálja Pythonban, LangChain- és CrewAI-integrációkkal, közzétett keresztellenőrzési tesztvektorokkal, valamint az [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) keretében közreműködött megfelelőségi leképezéssel.
   - Az **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** kiegészítő, pontos műveletkikényszerítési réteget biztosít: offline ellenőrizhető jóváhagyási bizonylatokat, rögzített WebAuthn- vagy kvórumalapú jogosultságot, egyszeri felhasználást a végrehajtó határán, valamint kifejezett, nem eldönthető kimeneti útvonalat. A keretrendszer-adapterei a bizonylatot szükséges bizonyítéknak tekintik, nem pedig annak bizonyítékaként, hogy egy külső hatás bekövetkezett.

A saját megoldás készítése és egy könyvtár használata közötti döntés hasonlít ahhoz, amikor arról döntesz, hogy saját JWT-könyvtárat írsz, vagy egy teszteltet használsz: mindkettő ésszerű; a könyvtár időt takarít meg és csökkenti az auditálandó felületet; a nulláról induló megközelítés pedig arra kényszerít, hogy minden primitívet megérts. Ez a lecke a nulláról induló utat mutatja be, így bármelyik választáshoz meglesz az alapod.

## Tudásellenőrzés

A gyakorlófeladat előtt teszteld, mennyire érted az anyagot.

**1. Egy bizonylatot az ügynök Ed25519 privát kulcsával írnak alá. Az auditor csak a nyilvános kulccsal rendelkezik. Ellenőrizheti offline a bizonylatot?**

<details>
<summary>Válasz</summary>

Igen, a kriptográfiai ellenőrzéshez csak a nyilvános kulcsra és az aláírt bájtokra van szükség. Az
auditornak a bizonylattól függetlenül kell megszereznie és rögzítenie az elfogadott nyilvános kulcsot.
A bizalmi beállítás megadása után nincs szükség hálózati hívásra.
</details>

**2. Egy támadó módosítja a bizonylat `policy_id` mezőjét, azt állítva, hogy arra egy engedékenyebb szabályzat vonatkozott. Az aláírás az eredeti adatokra készült. Mi történik az ellenőrzés során?**

<details>
<summary>Válasz</summary>

Az ellenőrzés sikertelen. Az aláírás az eredeti adatok kanonikus bájtjai alapján készült; bármely adatmező módosítása megváltoztatja ezeket a bájtokat, amitől érvénytelenné válik az aláírás. A támadónak friss, érvényes aláírás létrehozásához szüksége lenne a privát kulcsra, amellyel nem rendelkezik.
</details>

**3. Miért tartalmaz a bizonylat `tool_args_hash` és `result_hash` mezőt a nyers argumentumok és az eredmény helyett?**

<details>
<summary>Válasz</summary>

Két okból. Először is, előfordulhat, hogy a bizonylatot olyan környezetben kell archiválni vagy továbbítani, ahol problémát jelentene a nyers tartalom kiszivárgása (személyazonosításra alkalmas adatok, üzleti adatok). A kivonatolás kicsiben tartja a bizonylatot, és megőrzi a tartalom bizalmasságát; az auditor ellenőrzi, hogy a kivonat megegyezik-e a tartalom külön tárolt példányáéval. Másodszor, a kivonatok mérete rögzített; a kivonatokat tartalmazó bizonylat mérete korlátozott marad, függetlenül a bemenetek és kimenetek méretétől.
</details>

**4. A `previous_receipt_hash` mező minden bizonylatot az elődjéhez kapcsol. Ha egy támadó észrevétlenül töröl egy bizonylatot a lánc közepéről, mi válik érvénytelenné?**

<details>
<summary>Válasz</summary>

A törölt bizonylat után következő összes bizonylat. A `previous_receipt_hash` mezőik többé nem egyeznek a tényleges lánccal (mert a hivatkozott bizonylat már nem létezik, vagy a lánc most egy másik elődre mutat). A törlés elrejtéséhez a támadónak újra alá kellene írnia minden későbbi bizonylatot, amihez szüksége lenne a kibocsátó privát kulcsára. Bármely más kulccsal készült új aláírás megbukik a kibocsátó kulcsával végzett ellenőrzéskor.
</details>

**5. Egy bizonylat ellenőrzése sikeres. Ez bizonyítja, hogy az ügynök művelete helyes, megalapozott vagy szabályzatnak megfelelő volt?**

<details>
<summary>Válasz</summary>

Nem. Rögzített kulcs és lánckörnyezet mellett egy érvényes bizonylat bizonyítja az aláíróhoz való hozzárendelést,
a tartalom sértetlenségét, valamint a bemutatott elődhöz való kapcsolódást. NEM bizonyítja, hogy a
művelet helyes volt vagy végrehajtották, hogy a szabályzatot kiértékelték, hogy az időbélyeg
megbízható, vagy hogy a rekordkészlet teljes. Ez a lecke legfontosabb korlátja.
</details>

## Gyakorlófeladat

Nyisd meg a `code_samples/18-signed-receipts.ipynb` fájlt, és végezd el mind a négy részt:

1. **1. szakasz**: Írd alá az első bizonylatodat, majd ellenőrizd.
2. **2. szakasz**: Hamisítsd meg a bizonylatot, és figyeld meg, hogy az ellenőrzés sikertelen lesz.
3. **3. szakasz**: Építs három bizonylatból álló láncot, és ellenőrizd a lánc sértetlenségét.
4. **4. szakasz**: Alkalmazd a mintát a Microsoft Agent Frameworkkel készített ügynökre: csomagolj egy eszközhívást bizonylat-aláírásba, majd ellenőrizd a bizonylatot önállóan.

**1. kiegészítő kihívás:** bővítsd ki a bizonylatsémát egy általad választott további mezővel (például egy nyomkövetésre szolgáló kérésazonosítóval), frissítsd úgy a kanonikus aláírási logikát, hogy az is szerepeljen benne, majd ellenőrizd, hogy a bizonylat továbbra is sikeresen oda-vissza bejárja-e az ellenőrzési folyamatot. Ezután aláírás után módosítsd a mezőt, és ellenőrizd, hogy az ellenőrzés sikertelen-e. Ezzel meg kell értened, hogyan járul hozzá a kanonikus kódolás minden bájtja az aláíráshoz.

**2. kiegészítő kihívás:** készíts SHA-256-kivonatot két bizonylatodról (kanonikus bájtjaik determinisztikus sorrendű összefűzésével), majd a kapott kivonatot aláírás előtt ágyazd be egy harmadik bizonylat új mezőjeként. Ellenőrizd, hogy mindhárom bizonylat továbbra is sikeresen oda-vissza bejárja-e az ellenőrzési folyamatot. Ezzel egy egylépéses tagsági bizonyítást építettél: a harmadik bizonylat birtokában bárki bizonyíthatja, hogy az első kettő létezett az aláírás időpontjában, anélkül, hogy fel kellene fednie a tartalmukat. Ezt a mintát használják nagy léptékben a szelektív közzétételre szolgáló bizonylatok (Merkle-kötelezettségvállalások, RFC 6962).

## Összefoglalás

A kriptográfiai bizonylatok auditnyomot biztosítanak a MI-ügynököknek, amely:

- **Rögzített bizalom mellett önállóan ellenőrizhető**: az elfogadott nyilvános kulcsokkal és aláírt bájtokkal rendelkező fél szolgáltatási függőség nélkül is ellenőrizheti.
- **Hamisításra utaló nyomokat őriz**: bármilyen módosítás érvényteleníti az aláírást.
- **Hordozható**: a bizonylat egy kis méretű JSON-fájl; bárhol archiválható, továbbítható és ellenőrizhető.
- **Szabványokhoz igazodik**: Ed25519-re (RFC 8032), JCS-re (RFC 8785) és SHA-256-ra épül, amelyek mind széles körben alkalmazott primitívek.

Nem helyettesítik a bemenetek ellenőrzését, a szabályzatok kikényszerítését, a végrehajtói befogadási
folyamatot, az eredményt alátámasztó bizonyítékokat, a teljesség ellenőrzését vagy az identitási infrastruktúrát. Ezekhez a rétegekhez
nyújtanak alapot. Szabályozott vagy több szervezetet érintő munkafolyamatokban a bizonylatok révén az auditor saját
bizalmi beállításai alapján önállóan ellenőrizheti a kibocsátók konkrét állításait.

A legfontosabb tanulság: a bizonylatok azt bizonyítják, hogy egy adott kulcs adott
tartalmat írt alá. A továbbított időbélyeg a kibocsátó állítása, kivéve, ha külön időhitelesítéssel látták el. Egy
bizonylat nem bizonyítja, hogy a tartalma igaz volt, hogy végrehajtottak egy műveletet, vagy hogy a
rekordkészlet teljes. Tartsd szem előtt ezeket a különbségeket.

## Éles környezetbe állítási ellenőrzőlista

Ha készen állsz arra, hogy a lecke után valódi környezetben telepíts bizonylatokkal aláíró ügynököket:

- [ ] **Helyezd át az aláírókulcsot a fejlesztői laptopról.** Használj Azure Key Vaultot, AWS KMS-t vagy hardveres biztonsági modult. A bizonylataidat aláíró privát kulcs soha ne kerüljön forráskódkezelőbe, és ne legyen egyszerű szövegként tárolva az alkalmazásgépeken.
- [ ] **Alakítsd ki az ellenőrző kulcsokba vetett bizalmat.** Tedd közzé a kulcsokat JWK-készleten vagy regiszteren keresztül, majd gondoskodj arról, hogy a bizaló felek az elfogadott kibocsátói identitást, kulcskészletet és rotációs szabályzatot az egyes bizonylatokon kívül rögzítsék. Egy önmagában megadott kulcs nem bizalmi horgony.
- [ ] **Rögzítsd külsőleg a láncot.** Rendszeres időközönként írd ki a lánc legfrissebb fejének kivonatát egy átláthatósági naplóba (Sigstore Rekor, RFC 3161 szerinti időbélyegző szolgáltató vagy egy második belső rendszer), hogy egy külső fél megerősíthesse: „ez a lánc ekkor már létezett”.
- [ ] **Tárold a bizonylatokat változtathatatlanul.** A csak hozzáfűzést engedő blobtárolás (Azure Storage változtathatatlansági szabályzatokkal, AWS S3 Object Lock) megakadályozza, hogy egy bennfentes az adattárolási rétegen átírja az előzményeket.
- [ ] **Dönts az adatmegőrzésről.** Számos megfelelőségi rendszer többéves adatmegőrzést ír elő. Tervezz a bizonylatok számának növekedésével (egy bizonylat ~500 bájt; egy napi 10K hívást végző ügynök évente ~1,8 GB adatot termel).
- [ ] **Dokumentáld, mire nem terjednek ki a bizonylatok.** A bizonylatok a hozzárendelést, a sértetlenséget és a sorrendet bizonyítják. Az üzemeltetési útmutatód sorolja fel kifejezetten, hogy mely további kontrollok (bemenet-ellenőrzés, szabályzat-kikényszerítés, sebességkorlátozás, identitási infrastruktúra) egészítik ki a bizonylatokat az irányítási keretrendszeredben.

### További kérdéseid vannak a MI-ügynökök biztonságossá tételéről?

Csatlakozz a [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) szerverhez, ismerkedj meg más tanulókkal, vegyél részt fogadóórákon, és kapj választ a MI-ügynökökkel kapcsolatos kérdéseidre.

## A lecke utáni témák

Ez a lecke az egyedi bizonylatok aláírásáról és a hash-láncba rendezett sorozatokról szól. Ugyanezekből a primitívekből több fejlettebb minta is összeállítható, amelyekkel az irányítási keretrendszered fejlődésével találkozhatsz:

- **Szelektív közzététel.** Ha a bizonylat mezői külön-külön vannak lekötve (RFC 6962-stílusú Merkle-fa), meghatározott mezőket tárhatsz fel bizonyos auditorok előtt, és bizonyíthatod, hogy a többi változatlan maradt, anélkül, hogy felfednéd őket. Ez akkor hasznos, ha ugyanannak a bizonylatnak egy átfogó audit (amely teljességet követel) és az olyan adatminimalizálási szabályozások, mint a GDPR (amelyek szerint az auditor csak a szükséges mértékben láthatja az adatokat) követelményeinek is meg kell felelnie.
- **Bizonylat-visszavonás.** Ha egy aláírókulcs illetéktelen kezekbe kerül, módot kell találnod arra, hogy egy adott időponttól kezdve megbízhatatlannak jelöld az adott kulccsal aláírt összes bizonylatot. Szokásos megoldások: rövid élettartamú aláírókulcsok és közzétett visszavonási lista, vagy visszavonási bejegyzéseket tartalmazó átláthatósági napló.
- **Kétoldalú / megosztott aláírású bizonylatok.** Egyes megvalósítások az aláírt adatokat végrehajtás előtti (`authorization_*`) és végrehajtás utáni (`result_*`) részre bontják, független aláírásokkal. Ez akkor hasznos, ha a jogosultsági döntést és a megfigyelt eredményt különböző szereplők vagy különböző időpontokban hozzák létre. Ez a minta a leckében tanított bizonylatformátumra épül.
- **Adatok összetétele.** A bizonylat lezárja az `result_hash` mezőben megadott bájtokat, bármi legyen is az. A valós adatok gyakran összetettebbek egyetlen eszközhívás eredményénél: a döntés előtti gondolatmenet (modell-előrejelzés, megfontolt lehetőségek, bizonyítékok és azok teljessége, kockázati helyzet, elszámoltathatósági lánc, kapu eredménye) mind elhelyezhető az adatok között, és egyetlen bizonylattal lezárható. Így a bizonylatformátum egyszerű marad, miközben az adatsémák területenként fejlődhetnek.
- **Megfelelőség megvalósítások között.** Ugyanazon bizonylatformátum több, egymástól független megvalósítása (Python, TypeScript, Rust, Go) közös tesztvektorokkal keresztellenőrzi egymást. Ha saját megvalósítást készítesz, a közzétett vektorokkal való ellenőrzés igazolja a vezetékformátum-kompatibilitást.
- **Átállás kvantumrezisztens kriptográfiára.** Az Ed25519 ma széles körben alkalmazott, de nem kvantumrezisztens. Egy `alg` címke önmagában még nem jelent átállást: a profilnak meg kell határoznia az ML-DSA-kulcs kódolását, az aláírt bájtok kanonikus formáját, az ellenőrzést, a bizaló felek szabályzatát, a gyengébb algoritmusra való visszalépés elleni védelmet és az átmenet szemantikáját. Mielőtt kompatibilitási állításokat tennél, tervezd meg és teszteld a kettős aláírású átállást közös tesztvektorokkal.

## További források

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Aláírt döntési bizonylatok gépek közötti hozzáférés-szabályozáshoz</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Felelősségteljes MI a Microsoft Foundryban</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-görbén alapuló digitális aláírási algoritmus (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON-kanonizálási séma (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Tanúsítvány-átláthatóság</a> (szelektív közzétételre szolgáló bizonylatok által használt Merkle-fa felépítése)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, 33. oktatóanyag: Offline ellenőrizhető döntési bizonylatok</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Keresztmegvalósítási megfelelőségi tesztvektorok</a> a leckében használt bizonylatformátumhoz (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentáció</a> (Ed25519 Pythonban)

## Előző lecke

[Helyi MI-ügynökök létrehozása](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->