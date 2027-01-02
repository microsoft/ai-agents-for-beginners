[Tazama video ya somo: Kulinda Mawakala wa AI kwa Risiti za Kriptografia](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video ya somo na kijipicha vitaongezwa na timu ya maudhui ya Microsoft baada ya kuunganisha, kwa kufuata / muundo wa 15.)_

# Kulinda Mawakala wa AI kwa Risiti za Kriptografia

## Utangulizi

Somo hili litashughulikia:

- Kwa nini rekodi za ukaguzi za mawakala wa AI ni muhimu kwa uzingatiaji, utatuzi wa hitilafu na uaminifu.
- Risiti ya kriptografia ni nini na inatofautianaje na mstari wa kumbukumbu usiosainiwa.
- Jinsi ya kutoa risiti iliyosainiwa kwa mwito wa zana wa wakala kwa kutumia Python ya kawaida.
- Jinsi ya kuthibitisha risiti bila mtandao na kugundua kuchezewa.
- Jinsi ya kuunganisha risiti ili kwamba kuondoa au kupanga upya moja kuvunje mnyororo.
- Risiti huthibitisha nini na hazithibitishi nini waziwazi.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kutambua hali za kushindwa zinazoonyesha umuhimu wa uthibitisho wa kriptografia wa chanzo cha vitendo vya wakala.
- Kutoa risiti iliyosainiwa kwa Ed25519 juu ya mzigo wa JSON ulio katika umbo sanifu.
- Kuthibitisha risiti kwa kujitegemea kwa kutumia tu ufunguo wa umma wa msaini.
- Kugundua kuchezewa kwa kurudia uthibitishaji kwenye risiti iliyobadilishwa.
- Kuunda mfuatano wa risiti zilizounganishwa kwa heshi na kueleza kwa nini mnyororo huo ni muhimu.
- Kutambua mpaka kati ya kile ambacho risiti huthibitisha (uhusishaji, uadilifu, mpangilio) na kile ambacho hazithibitishi (usahihi wa kitendo, uthabiti wa sera).

## Tatizo: Rekodi ya Ukaguzi ya Wakala Wako

Fikiria umepeleka wakala wa AI kwa Contoso Travel. Wakala huyo husoma maombi ya wateja, hupiga API ya safari za ndege ili kutafuta chaguo, na huwawekea wateja viti kwa niaba yao. Robo iliyopita, wakala huyo alichakata nafasi 50,000.

Leo mkaguzi amewasili. Anauliza swali rahisi: "Nionyeshe kile ambacho wakala wako alifanya."

Unamkabidhi faili zako za kumbukumbu. Mkaguzi anazitazama na kuuliza swali gumu zaidi: "Nitajua vipi kwamba kumbukumbu hizi hazikuhaririwa?"

Hili ndilo tatizo la rekodi za ukaguzi. Utekelezaji mwingi wa mawakala leo hutegemea:

- **Kumbukumbu za programu**: zinazoandikwa na wakala wenyewe na zinaweza kuhaririwa na yeyote aliye na ufikiaji wa mfumo wa faili.
- **Huduma za kumbukumbu za wingu**: zinazozuia kuchezewa katika kiwango cha jukwaa, lakini tu ikiwa mkaguzi anaiamini opereta wa jukwaa.
- **Kumbukumbu za miamala ya hifadhidata**: zinazofaa kwa mabadiliko ya hifadhidata, lakini si kwa miito ya zana ya aina yoyote.

Hakuna mojawapo ya haya inayoweza kujibu swali la mkaguzi bila kumtaka amwamini mtu fulani (wewe, mtoa huduma wako wa wingu, mchuuzi wako wa hifadhidata). Kwa matumizi ya ndani, uaminifu huo mara nyingi hukubalika. Kwa mizigo ya kazi inayodhibitiwa (fedha, huduma za afya, chochote kilicho chini ya Sheria ya AI ya EU), haukubaliki.

Risiti za kriptografia hupunguza tatizo hili kwa kufanya taarifa iliyosainiwa iweze kuthibitishwa
kwa kujitegemea. Mkaguzi bado anahitaji sababu iliyo nje ya risiti ya kuamini ufunguo wa kusaini na
kipengele kilichotoa taarifa hiyo. Ufunguo uliopachikwa huthibitisha uthabiti wa ndani,
si utambulisho wa mtoaji wala mahali pa utekelezaji.

## Risiti ya Kriptografia ni Nini?

Risiti ni kitu cha JSON kinachorekodi kile ambacho wakala alifanya, kikiwa kimesainiwa kwa saini ya kidijitali.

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

Risiti ya msingi kabisa inaonekana hivi:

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

Sifa tatu ndizo zinazofanikisha hili:

1. **Saini**. Risiti husainiwa na lango la wakala kwa kutumia ufunguo wa faragha wa Ed25519. Yeyote aliye na ufunguo wa umma unaolingana anaweza kuthibitisha saini hiyo bila mtandao. Mhusika anayeitegemea lazima abandike ufunguo huo au auupate kutoka kwenye sajili inayoaminika iliyo nje ya risiti. Kuingilia sehemu yoyote iliyosainiwa hubatilisha saini.

2. **Usimbaji sanifu**. Kabla ya kusaini, risiti husarifiwa kwa kutumia Mpango wa Usanifishaji wa JSON (JCS, RFC 8785). Hii huhakikisha kwamba utekelezaji miwili inayotoa risiti ileile kimantiki hutoa matokeo yanayofanana baiti kwa baiti. Bila usanifishaji, visarifu tofauti vya JSON vingetoa saini tofauti kwa maudhui yale yale.

3. **Uunganishaji wa heshi**. Sehemu ya `previous_receipt_hash` huunganisha kila risiti na iliyotangulia. Kuondoa au kupanga upya risiti huvunja mfuatano uliowasilishwa. Kugundua kukatwa au uandikaji upya unaodhibitiwa na msaini pia kunahitaji kichwa cha sasa cha mnyororo kilichobandikwa, kituo-ukaguzi kilichoshuhudiwa kwa kujitegemea, au ahadi iliyothibitishwa ya seti nzima.

Kwa pamoja, sifa hizi hutoa dhamana tatu:

- **Uhusishaji kwa ufunguo**: ufunguo huu ulisaini maudhui haya. Utambulisho wa shirika au mtu unahitaji uhusishaji wa ufunguo unaoaminika.
- **Uadilifu**: maudhui hayajabadilika tangu kusainiwa.
- **Mpangilio ndani ya mfuatano uliothibitishwa**: risiti hii inaunganishwa na iliyotangulia.

## Kutengeneza Risiti kwa Python

Huhitaji maktaba maalum ili kutengeneza risiti. Vipengele vya msingi vya kriptografia vinapatikana kwa wingi na mantiki yake inahitaji mistari kadhaa tu ya Python.

Mazoezi ya vitendo katika `code_samples/18-signed-receipts.ipynb` yanaeleza mtiririko mzima. Faili inayodhibitiwa na mfumo wa udhibiti wa matoleo `code_samples/18-signed-receipts.execution-receipt.json` hurekodi heshi halisi ya daftari, mazingira ya Python, idadi ya seli na ukaguzi kutoka kwenye utekelezaji safi wa hivi karibuni bila kubadilisha matokeo yaliyohifadhiwa ya somo. Muhtasari wake ni huu:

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

Huo ndio mchakato mzima wa kusaini. Mazoezi katika daftari yanaeleza kila hatua.

## Kuthibitisha Risiti na Kugundua Kuingiliwa

Uthibitishaji ni utendaji wa kinyume:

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

Kazi hii hupokea risiti na ufunguo wa umma wa mtoaji, na kurudisha `True` ikiwa saini ni halali na `False` vinginevyo, ikiwemo pale ingizo linapokuwa limeharibika. Hakuna mwito wa mtandao wala huduma ya uthibitishaji: ukishakuwa na ufunguo wa mtoaji, uthibitishaji hufanyika kikamilifu kwenye kifaa chako na bila mtandao. Hata hivyo, bado unahitaji ufunguo huo, ulioupata kutoka mahali pengine badala ya risiti yenyewe.

Ili kuona ugunduzi wa kuchezewa ukifanya kazi, daftari linaonyesha hatua hizi:

1. Kutengeneza risiti halali na kuthibitisha kwamba inathibitishwa.
2. Kubadilisha baiti moja ya sehemu ya `tool_args_hash` .
3. Kurudia uthibitishaji na kuona ukishindwa.
4. Kuingilia tena, lakini safari hii kusaini upya kwa ufunguo ambao mshambulizi ametengeneza na kuupachika kwenye risiti.

Hatua ya 4 ndiyo inayostahili kutafakariwa. Risiti hiyo inajitosheleza ndani yake: saini yake ni halisi kwa maudhui yake na kwa ufunguo iliyobeba, kwa hiyo inathibitishwa kwa kutumia ufunguo ulio ndani yake. Inashindwa tu inapokaguliwa kwa kutumia ufunguo halisi wa mtoaji. Hatua ya 2 na 3 humkamata mshambulizi ambaye hakujisumbua kusaini upya; hatua ya 4 humkamata aliyefanya hivyo.

Huu ndio uthibitisho wa vitendo kwamba risiti hufichua kuchezewa: mabadiliko yoyote kwenye sehemu iliyosainiwa huvunja saini, mradi uthibitishe kwa kutumia ufunguo ambao mshambulizi hakutoa. Kitu cha `signature` chenyewe kiko nje ya baiti zilizosainiwa, ndiyo maana ufunguo unaothibitisha lazima utoke mahali pengine badala ya risiti.

## Kuunganisha Risiti kwa Mawakala wa Hatua Nyingi

Risiti moja iliyosainiwa hulinda kitendo kimoja. Mnyororo wa risiti hulinda mfuatano.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Kila risiti hurekodi heshi ya risiti iliyotangulia. Ili kuondoa risiti ya 2 kimyakimya, mshambulizi angelazimika kufanya mojawapo ya haya:

- Kubadilisha sehemu ya `previous_receipt_hash` ya risiti ya 3 (huvunja saini ya risiti ya 3), AU
- Kutengeneza saini mpya ya risiti ya 3 iliyobadilishwa (kunahitaji ufunguo wa faragha wa wakala).

Ikiwa ufunguo wa faragha uko kwenye hifadhi ya funguo ya maunzi na wathibitishaji wanakagua kila risiti kwa kutumia ufunguo wa umma wa mtoaji, walioupata kwa kujitegemea (Seti ya JWK iliyochapishwa au thamani ya usanidi iliyobandikwa), hakuna shambulio kati ya hayo linalowezekana bila kugunduliwa. Kuchapisha ufunguo ndani ya kila risiti hakutoshi: mshambulizi anaweza kusaini upya kwa kutumia ufunguo wake mwenyewe na kuupachika badala yake, jambo linalowezekana `04_resigned_receipt.json`.

Daftari linaonyesha hatua hizi:

1. Kuunda mnyororo wa risiti tatu.
2. Kuthibitisha kwamba sehemu ya kila risiti `previous_receipt_hash` inalingana na heshi halisi ya risiti iliyotangulia.
3. Kuingilia risiti moja katikati na kuona mnyororo ukivunjika katika hatua hiyo hasa.

Hivi ndivyo unavyotengeneza rekodi ya ukaguzi ambayo mkaguzi wa nje anaweza kuithibitisha kwa kutumia
funguo zake za mtoaji zilizobandikwa na vituo-ukaguzi vya mnyororo, bila kuamini hifadhi yako ya kumbukumbu inayoweza kubadilishwa.

## Risiti Huthibitisha Nini (na Hazithibitishi Nini)

Hii ndiyo sehemu muhimu zaidi ya somo hili. Risiti zina nguvu, lakini nguvu zake zina mipaka.

**Risiti huthibitisha mambo matatu:**

1. **Uhusishaji**: ufunguo maalum ulisaini mzigo maalum.
2. **Uadilifu**: mzigo haujabadilika tangu kusainiwa.
3. **Mpangilio ndani ya mfuatano uliowasilishwa na kuthibitishwa**: risiti hii inaunganishwa na iliyotangulia.

**Risiti HAZITHIBITISHI:**

1. **Usahihi**: kwamba kitendo cha wakala kilikuwa kitendo sahihi. Risiti inaweza kusainiwa kwa jibu lisilo sahihi kwa urahisi uleule wa kusaini jibu sahihi.
2. **Uzingatiaji wa sera**: kwamba sera iliyorejelewa katika `policy_id` ilifanyiwa tathmini kweli, au kwamba ingeruhusu kitendo hiki kama ingekaguliwa. Risiti hurekodi kilichodaiwa, si kilichotekelezwa.
3. **Utambulisho ulio nje ya ufunguo**: risiti husema "ufunguo huu ulisaini maudhui haya." Haisemi "mtu huyu aliidhinisha hili." Kuunganisha ufunguo na mtu au shirika kunahitaji miundombinu tofauti ya utambulisho (kama vile saraka, sajili ya funguo za umma, n.k.).
4. **Ukweli wa ingizo**: ikiwa wakala atapokea kidokezo kilichodanganywa na kukifanyia kazi, risiti hurekodi kitendo hicho kwa uaminifu. Risiti huja baada ya uthibitishaji wa ingizo, si mbadala wake.
5. **Utekelezaji au athari katika ulimwengu halisi**: risiti ya baada ya mwito hurekodi kile ambacho mtoaji wake anadai kilitokea. Kuthibitisha kwamba kitu kilikubaliwa au kulinganisha athari ya nje kunahitaji ushahidi kutoka kwa mtekelezaji halisi au mpaka wa mtoa huduma.
6. **Ukamilifu**: kukosekana kwa risiti kunaweza kumaanisha kuwa ilizuiwa, ikaachwa, ikapotea au haikurekodiwa. Kutokuwepo huwa ushahidi tu ndani ya seti nzima iliyofungwa na kuthibitishwa.
7. **Muda unaoaminika**: muhuri wa muda uliosainiwa huthibitisha kwamba msaini alibeba thamani hiyo, si kwamba thamani hiyo ilikuwa sahihi. Muda unaoaminika unahitaji mamlaka tofauti ya muda au kituo-ukaguzi kilichoshuhudiwa.

**Ufunguo ulio kwenye risiti si ufunguo unaotumia kuthibitisha.** Hili linafuata kutoka hoja ya 3, na hapa ndipo tofauti hii inapaswa kubadilisha msimbo wako, si uelewa wako pekee. Sehemu ya `public_key` katika mfano hapo juu ipo ili mfano ujitosheleze. Mthibitishaji hapaswi kamwe kuiamini. Yeyote anaweza kuchukua risiti, kuibadilisha, kuisaini kwa ufunguo aliozalisha, na kuupachika ufunguo huo; matokeo yake yanathibitishwa kikamilifu kwa kutumia ufunguo huo huo. Hilo ndilo tatizo `04_resigned_receipt.json` katika `sample_receipts/`, na ndiyo maana `verify_receipt` hapo juu hupokea ufunguo kama hoja badala ya kuusoma kutoka kwenye risiti. Pata ufunguo wa mtoaji kwa kujitegemea, kutoka kwenye Seti ya JWK iliyo katika Orodha ya Ukaguzi ya Uzalishaji hapa chini au chanzo kingine cha uaminifu ulichobandika mapema, kisha uthibitishe kwa kutumia ufunguo huo. Saini iliyokaguliwa kwa kutumia ufunguo uliofika kwenye bahasha hiyo hiyo huthibitisha tu kwamba bahasha hiyo inajitosheleza.

Mpaka huu ni muhimu kwa sababu mbili:

- Unakuambia risiti zinafaa kwa nini: kufanya tabia ya wakala iweze kukaguliwa na kuonyesha kuchezewa, hata katika mipaka ya mashirika.
- Unakuambia ni tabaka gani za ziada bado unahitaji: uthibitishaji wa ingizo (Somo la 6), utekelezaji wa sera (ulioelezwa kwa ufupi hapa chini), na miundombinu ya utambulisho (ambayo haijashughulikiwa katika somo hili).

Kosa la kawaida ni kudhani kwamba "tuna risiti" inamaanisha "tunaongozwa." Sivyo. Risiti ni msingi. Utawala ni mfumo unaojenga juu yake.

## Kuunganisha Saini ya Muidhinishaji na Kitendo Halisi

Hoja ya 3 hapo juu inastahili sehemu yake: risiti ya kitendo husema "ufunguo huu ulisaini maudhui haya," kamwe haisemi "mtu aliidhinisha hili." Kwa vitendo vyenye hatari kubwa (marejesho ya fedha, ufutaji, uhamisho wa fedha kwa waya), saini tofauti ya muidhinishaji inaweza kuunganisha kitendo halisi. Kuunganisha ufunguo huo na mtu na kuthibitisha uwepo wa mtu huyo bado ni majukumu tofauti.

Daftari la ufuatiliaji `code_samples/human-authorization-receipts.ipynb` huongeza aina ya pili ya risiti, `human.approval.v1`, katika umbo lilelile la bahasha kama risiti za somo (mzigo uliowekewa aina maalum na kusainiwa kwa Ed25519 juu ya baiti zake sanifu za JCS, huku kitu cha `signature` kikiwa nje ya baiti zilizosainiwa). Ufunguo wa muidhinishaji husaini **kitendo kizima sanifu na heshi yake**; ufunguo wa wakala husaini dai lenye **heshi ileile ya kitendo** na `parent_approval_ref`, `receipt_hash` ya idhini, kwa kufuata utaratibu uleule kama `previous_receipt_hash` katika mnyororo uliouunda hapo juu. Hatua moja ya `verify_chain` hupitia vielelezo vyote viwili kwa kutumia **sajili tofauti za funguo zilizobandikwa** (funguo za waidhinishaji dhidi ya funguo za mawakala), kwa hiyo njia ya msimbo inashirikishwa lakini mamlaka hazichanganywi kamwe.

Sifa inayopatikana kutokana na hili, ikielezwa kwa uangalifu: *ufunguo wa muidhinishaji uliobandikwa ulisaini hasa
kitendo hicho, na baadaye ufunguo wa wakala ulisaini taarifa iliyobeba heshi ileile ya kitendo.*
Huo ni ushahidi wenye manufaa, lakini peke yake hauthibitishi kwamba kitendo kilitekelezwa. Ili
kudhibiti utekelezaji, idhini hiyo halisi lazima pia ihifadhiwe na itumike mara moja tu kwenye
mpaka wa mtekelezaji halisi; majibu yasiyojulikana ya mtoa huduma lazima yabaki kuwa yasiyojulikana badala ya
kujaribiwa tena bila kutafakari. Vielelezo vya kukataa vya daftari hukagua tabaka la mnyororo wa risiti:

- kuchezewa, makamu aliyedanganywa, funguo ghushi kwa upande wowote, na ingizo lililoharibika;
- **mamlaka yaliyopitwa na wakati**: saini ambayo bado inathibitishwa, lakini inakataliwa hata hivyo kwa sababu toleo la sera limebadilika, ufunguo wa muidhinishaji umeondolewa kwenye sajili iliyobandikwa, au idhini ilikuwa imekwisha muda kabla ya wakati wa uthibitishaji uliotolewa;
- **ubadilishaji wa heshi**: risiti ya kitendo iliyosainiwa kihalali inayoelekeza kwenye idhini ya *kweli* inayohusisha *kitendo tofauti* kilicho sanifu.

Kila hali ya kushindwa hukataliwa kwa sababu tofauti, ili mkaguzi anayesoma kukataliwa aweze kubaini kama mamlaka yaliisha muda au kitendo kilichodaiwa kilibadilika. Uthibitishaji ni wa kusoma pekee na unaweza kurudiwa: hautumii idhini wala kuita mtoa huduma. Mtekelezaji tofauti anahitaji ulinzi wa kudumu na wa atomiki dhidi ya matumizi tena, pamoja na matokeo dhahiri ya kufanikiwa, kushindwa na kutokuwa na uhakika. Risiti ya idhini ya binadamu ni muundo wa kielimu uliofafanuliwa na somo hili, si aina ya risiti iliyofafanuliwa na `draft-farley-acta-signed-receipts`.

## Marejeo ya Uzalishaji

Msimbo wa Python katika somo hili umewekwa kimakusudi kuwa mfupi ili uweze kusoma kila mstari na kuelewa hasa kinachoendelea. Katika mazingira ya uzalishaji, una chaguo mbili:

1. **Jenga moja kwa moja juu ya viambajengo vya kriptografia.** Mistari 50 uliyoona hapo juu inatosha kwa matumizi mengi. PyNaCl (Ed25519) na `jcs` kifurushi cha (JSON sanifu) ni maktaba zinazotunzwa vizuri na kukaguliwa.

2. **Tumia maktaba ya risiti ya uzalishaji.** Miradi kadhaa ya programu huria hutekeleza muundo huohuo ikiwa na vipengele vya ziada (mzunguko wa funguo, uthibitishaji wa kundi, usambazaji wa JWK Set, na muunganisho na injini za sera):
   - Mlolongo wa utiaji saini hutumia kanuni za JCS na wigo wa saini zilizo katika rasimu huru ya IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), toleo la 02). Risiti tambarare ya kielimu ya somo hili inatofautiana na `{payload, signature}` bahasha ya rasimu hiyo na haijawasilishwa kama utekelezaji unaokidhi masharti. Rasimu hiyo hutoa seti ya pamoja ya majaribio ya ulinganifu ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) kwa utekelezaji unaolenga umbizo lake la waya.
   - Microsoft Agent Governance Toolkit huunganisha risiti na maamuzi ya sera yanayotegemea Cedar; angalia Mafunzo ya 33 katika hazina hiyo kwa mfano wa kuanzia hadi mwisho.
   - Kifurushi cha `protect-mcp` (na) kifurushi cha `@veritasacta/verify` (npm) hutoa utekelezaji wa Node wa utiaji saini wa risiti na uthibitishaji nje ya mtandao, uliokusudiwa kufungasha seva yoyote ya MCP pamoja na rekodi ya ukaguzi inayodhihirisha udukuzi, ikijumuisha mtiririko wa kusubiri utiaji saini mwenza ambapo kitendo kilichositishwa hutoa risiti ya idhini iliyofungamanishwa na muhtasari wa kitendo (unaoungwa mkono na WebAuthn katika mtiririko wa kompyuta ya mezani), muundo uleule wa risiti ya idhini kama katika daftari la uidhinishaji wa binadamu lililo hapo juu.
   - SDK ya **[nobulex](https://github.com/arian-gogani/nobulex)** ya Python (`pip install nobulex`) hutoa muundo huohuo wa utiaji saini wa Ed25519 + JCS katika Python wenye miunganisho ya LangChain na CrewAI, ikijumuisha vekta za majaribio za uthibitishaji mtambuka zilizochapishwa na ulinganifu wa uzingatiaji uliochangia kupitia [PR ya OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Itifaki ya EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** hutoa safu inayokamilishana ya utekelezaji wa kitendo mahususi: risiti za idhini zinazoweza kuthibitishwa nje ya mtandao, mamlaka ya WebAuthn iliyowekwa au ya akidi, matumizi ya mara moja kwenye mpaka wa kitekelezaji, na njia dhahiri ya matokeo yasiyojulikana. Viunganishi vyake vya mifumo huchukulia risiti kama ushahidi unaohitajika badala ya uthibitisho kwamba athari ya nje ilitokea.

Uamuzi wa kujitengenezea au kutumia maktaba unafanana na uamuzi wa kuandika maktaba yako ya JWT au kutumia iliyojaribiwa: yote mawili yana mantiki; maktaba huokoa muda na kupunguza eneo la ukaguzi; njia ya kujenga kuanzia mwanzo hukulazimisha kuelewa kila kiambajengo. Somo hili linafundisha njia ya kujenga kuanzia mwanzo ili uwe na msingi wa kufanya mojawapo ya chaguo hizo.

## Jaribio la Maarifa

Pima uelewa wako kabla ya kuendelea na zoezi la vitendo.

**1. Risiti imetiwa saini kwa ufunguo binafsi wa Ed25519 wa wakala. Mkaguzi ana ufunguo wa umma pekee. Je, mkaguzi anaweza kuthibitisha risiti hiyo nje ya mtandao?**

<details>
<summary>Jibu</summary>

Ndiyo, uthibitishaji wa kriptografia huhitaji ufunguo wa umma na baiti zilizotiwa saini pekee. Mkaguzi
bado lazima apate na kuweka ufunguo wa umma unaokubalika kando na risiti.
Hakuna haja ya kupiga simu ya mtandao baada ya usanidi huo wa uaminifu kufanywa.
</details>

**2. Mshambuliaji anarekebisha sehemu ya `policy_id` ya risiti ili kudai kuwa ilisimamiwa na sera iliyoruhusu zaidi. Saini ilitiwa juu ya mzigo asilia. Nini hutokea wakati wa uthibitishaji?**

<details>
<summary>Jibu</summary>

Uthibitishaji hushindwa. Saini ilikokotolewa juu ya baiti sanifu za mzigo asilia; kurekebisha sehemu yoyote ya mzigo hubadilisha baiti hizo, na hivyo kufanya saini kuwa batili. Mshambuliaji angehitaji ufunguo binafsi ili kutengeneza saini mpya halali, lakini hana ufunguo huo.
</details>

**3. Kwa nini risiti inajumuisha `tool_args_hash` na `result_hash` badala ya hoja ghafi na matokeo?**

<details>
<summary>Jibu</summary>

Sababu mbili. Kwanza, huenda risiti ikahitaji kuhifadhiwa au kutumwa katika mazingira ambamo kufichua maudhui ghafi (taarifa binafsi zinazomtambulisha mtu, data za biashara) ni tatizo. Kuhash huifanya risiti kuwa ndogo na maudhui kubaki ya faragha; mkaguzi huthibitisha kuwa hashi inalingana na nakala ya maudhui halisi iliyohifadhiwa kando. Pili, hashi zina ukubwa usiobadilika; risiti yenye hashi ina ukubwa wenye kikomo bila kujali ukubwa wa ingizo na matokeo.
</details>

**4. Sehemu ya `previous_receipt_hash` huunganisha kila risiti na iliyotangulia. Mshambuliaji akifuta kimyakimya risiti moja katikati ya mnyororo, ni nini kinakuwa batili?**

<details>
<summary>Jibu</summary>

Kila risiti iliyokuja baada ya iliyofutwa. Sehemu zake za `previous_receipt_hash` hazilingani tena na mnyororo halisi (kwa sababu risiti iliyorejelewa haipo tena, au mnyororo sasa unaelekeza kwa iliyotangulia tofauti). Ili kuficha ufutaji huo, mshambuliaji angelazimika kutia saini upya kila risiti ya baadaye, jambo linalohitaji ufunguo binafsi wa mtoaji. Saini mpya iliyotiwa kwa ufunguo mwingine wowote hushindwa inapokaguliwa kwa kutumia ufunguo wa mtoaji.
</details>

**5. Risiti imethibitishwa bila tatizo. Je, hilo linathibitisha kuwa kitendo cha wakala kilikuwa sahihi, salama, au kilifuata sera?**

<details>
<summary>Jibu</summary>

Hapana. Kwa kutumia ufunguo uliowekwa na muktadha wa mnyororo, risiti halali huthibitisha uhusishaji wa saini,
uadilifu wa maudhui, na kiungo kwa risiti iliyotangulia iliyowasilishwa. HAIthibitishi kuwa
kitendo kilikuwa sahihi au kilitekelezwa, kuwa sera ilitathminiwa, kuwa muhuri wa muda
unaaminika, au kuwa seti ya rekodi imekamilika. Huu ndio mpaka muhimu zaidi katika somo hili.
</details>

## Zoezi la Vitendo

Fungua `code_samples/18-signed-receipts.ipynb` na ukamilishe sehemu zote nne:

1. **Sehemu ya 1**: Tia saini risiti yako ya kwanza na uithibitishe.
2. **Sehemu ya 2**: Chezea risiti na uone uthibitishaji ukishindwa.
3. **Sehemu ya 3**: Jenga mnyororo wa risiti tatu na uthibitishe uadilifu wa mnyororo huo.
4. **Sehemu ya 4**: Tumia muundo huu kwa wakala aliyejengwa kwa Microsoft Agent Framework: funga mwito wa zana katika utiaji saini wa risiti, kisha uthibitishe risiti hiyo kivyake.

**Changamoto ya ziada ya 1:** panua skima ya risiti kwa sehemu ya ziada unayoichagua (kwa mfano, kitambulisho cha ombi kwa ajili ya ufuatiliaji), sasisha mantiki ya utiaji saini sanifu ili iijumuishe, na uthibitishe kuwa risiti bado inaweza kupitishwa na uthibitishaji na kurejeshwa bila mabadiliko. Kisha rekebisha sehemu hiyo baada ya kutia saini na uthibitishe kuwa uthibitishaji unashindwa. Hii inakulazimisha kuelewa jinsi kila baiti ya usimbaji sanifu inavyochangia kwenye saini.

**Changamoto ya ziada ya 2:** Kokotoa hashi ya SHA-256 ya risiti zako mbili (unganisha baiti zake sanifu kwa mpangilio unaobainishwa) na upachike muhtasari unaotokana na hilo kama sehemu mpya kwenye risiti ya tatu kabla ya kuitia saini. Thibitisha kuwa risiti zote tatu bado zinaweza kupitishwa na uthibitishaji na kurejeshwa bila mabadiliko. Umejenga uthibitisho wa ujumuishaji wa hatua moja: yeyote aliye na risiti ya tatu anaweza kuthibitisha kuwa risiti mbili za kwanza zilikuwepo wakati risiti hiyo ilipotiwa saini, bila kuhitaji kufichua maudhui yake. Huu ndio muundo unaotumiwa kwa kiwango kikubwa na risiti za ufichuzi teule (ahadi za Merkle, RFC 6962).

## Hitimisho

Risiti za kriptografia huwapa mawakala wa AI rekodi ya ukaguzi ambayo ni:

- **Inaweza kuthibitishwa kivyake kwa kutumia uaminifu uliowekwa**: mhusika mwenye funguo za umma zinazokubalika na baiti zilizotiwa saini anaweza kuthibitisha bila kutegemea huduma.
- **Hudhihirisha udukuzi**: marekebisho yoyote hubatilisha saini.
- **Inabebeka**: risiti ni faili ndogo ya JSON; inaweza kuhifadhiwa, kutumwa na kuthibitishwa popote.
- **Inalingana na viwango**: imejengwa kwa kutumia Ed25519 (RFC 8032), JCS (RFC 8785), na SHA-256, viambajengo vyote vinavyotumika sana.

Havichukui nafasi ya uthibitishaji wa ingizo, utekelezaji wa sera, udahili wa kitekelezaji,
ushahidi wa matokeo, vidhibiti vya ukamilifu, au miundombinu ya utambulisho. Ni msingi
wa safu hizo. Katika mitiririko ya kazi inayodhibitiwa au inayohusisha mashirika mengi, risiti hufanya kauli mahususi za
mtoaji ziweze kukaguliwa kivyake kwa kutumia usanidi wa uaminifu wa mkaguzi mwenyewe.

Jambo muhimu zaidi la kukumbuka: risiti huthibitisha kuwa ufunguo mahususi ulitia saini
maudhui mahususi. Muhuri wa muda uliowekwa ndani ni dai la mtia saini isipothibitishwa kivyake kwa muda. Risiti
haithibitishi kuwa maudhui yake yalikuwa ya kweli, kuwa kitendo kilitekelezwa, au kuwa
seti ya rekodi imekamilika. Zingatia tofauti hizo kwa makini.

## Orodha Hakiki ya Uzalishaji

Ukiwa tayari kuhitimu kutoka somo hili na kupeleka mawakala waliotia saini risiti katika mazingira halisi:

- [ ] **Hamisha ufunguo wa utiaji saini kutoka kwenye kompyuta ya msanidi.** Tumia Azure Key Vault, AWS KMS, au moduli ya usalama wa maunzi. Ufunguo binafsi unaotia saini risiti zako haupaswi kamwe kuwa kwenye udhibiti wa matoleo ya msimbo au kuhifadhiwa kama maandishi wazi kwenye mashine za programu.
- [ ] **Weka uaminifu wa funguo za wathibitishaji.** Chapisha funguo kupitia JWK Set au sajili, kisha wahusika wanaozitegemea waweke utambulisho wa mtoaji unaokubalika, seti ya funguo na sera ya mzunguko wa funguo nje ya risiti mahususi. Ufunguo uliowekwa ndani pekee si msingi wa uaminifu.
- [ ] **Weka nanga ya mnyororo nje.** Mara kwa mara andika hashi ya kichwa cha hivi karibuni cha mnyororo kwenye rekodi ya uwazi (Sigstore Rekor, mamlaka ya mihuri ya muda ya RFC 3161, au mfumo wa pili wa ndani) ili mhusika wa nje aweze kuthibitisha "mnyororo huu ulikuwepo wakati huu."
- [ ] **Hifadhi risiti kwa namna isiyoweza kubadilishwa.** Hifadhi ya blob inayoruhusu kuongeza pekee (Azure Storage yenye sera za kutobadilika, AWS S3 Object Lock) huzuia mtu wa ndani kubadilisha historia kwenye safu ya hifadhi.
- [ ] **Amua muda wa kuhifadhi.** Taratibu nyingi za uzingatiaji huhitaji kuhifadhi data kwa miaka mingi. Panga kwa ajili ya ongezeko la risiti (kila risiti ina ukubwa wa ~baiti 500; wakala anayefanya miito 10K kwa siku huzalisha ~GB 1.8 kwa mwaka).
- [ ] **Andika wazi mambo ambayo risiti hazishughulikii.** Risiti huthibitisha uhusishaji, uadilifu na mpangilio. Mwongozo wako wa uendeshaji unapaswa kuorodhesha wazi vidhibiti vingine vya ziada (uthibitishaji wa ingizo, utekelezaji wa sera, udhibiti wa kasi, miundombinu ya utambulisho) vinavyohitajika pamoja na risiti katika msimamo wako wa usimamizi.

### Una Maswali Zaidi kuhusu Kulinda Mawakala wa AI?

Jiunge na [Discord ya Microsoft Foundry](https://aka.ms/ai-agents/discord) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya saa za ushauri, na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Zaidi ya Somo Hili

Somo hili linahusu utiaji saini wa risiti moja na mfuatano wa risiti zilizounganishwa kwa hashi. Viambajengo hivihivi vinaweza kuunganishwa katika miundo kadhaa ya kina zaidi ambayo unaweza kukutana nayo kadiri msimamo wako wa usimamizi unavyokomaa:

- **Ufichuzi teule.** Sehemu za risiti zinapofungamanishwa kivyake (kwa kutumia mti wa Merkle wa mtindo wa RFC 6962), unaweza kufichua sehemu mahususi kwa wakaguzi mahususi na kuthibitisha kuwa zilizosalia hazijabadilika bila kuzifichua. Hili ni muhimu pale ambapo risiti ileile lazima itimize mahitaji ya ukaguzi wa kina (unaohitaji ukamilifu) na kanuni za kupunguza data kama GDPR (zinazotaka mkaguzi aone kiasi kidogo iwezekanavyo).
- **Kubatilisha risiti.** Ufunguo wa utiaji saini ukidukuliwa, unahitaji njia ya kuashiria kuwa risiti zote zilizotiwa saini kwa ufunguo huo si za kuaminiwa kuanzia wakati fulani na kuendelea. Miundo ya kawaida: funguo za utiaji saini za muda mfupi pamoja na orodha ya ubatilishaji iliyochapishwa, au rekodi ya uwazi yenye maingizo ya ubatilishaji.
- **Pande mbili / risiti za saini zilizogawanywa.** Baadhi ya utekelezaji hugawanya mzigo uliotiwa saini katika sehemu za kabla ya utekelezaji (`authorization_*`) na baada ya utekelezaji (`result_*`) zenye saini huru; hili ni muhimu pale ambapo uamuzi wa uidhinishaji na matokeo yaliyoonekana hutolewa na wahusika tofauti au kwa nyakati tofauti. Muundo huu unaweza kuongezwa juu ya umbizo la risiti lililofundishwa katika somo hili.
- **Muundo wa mzigo.** Risiti hufunga baiti zozote utakazoweka ndani yake `result_hash`. Mizigo ya ulimwengu halisi mara nyingi huwa na maudhui mengi zaidi ya matokeo ya mwito mmoja wa zana: hoja zilizotumika kabla ya uamuzi (utabiri wa modeli, chaguo zilizozingatiwa, ushahidi na ukamilifu wake, msimamo wa hatari, mnyororo wa uwajibikaji, matokeo ya kizingiti) vyote vinaweza kuwekwa ndani ya mzigo na kufungwa kwa risiti moja. Hii huifanya umbizo la risiti kuwa rahisi huku ikiruhusu skima za mizigo kubadilika kulingana na kila nyanja.
- **Ulinganifu kati ya utekelezaji.** Utekelezaji huru mingi ya umbizo lilelile la risiti (Python, TypeScript, Rust, Go) huthibitishana kwa kutumia vekta za majaribio za pamoja. Ukitengeneza utekelezaji wako mwenyewe, kuuthibitisha kwa kutumia vekta zilizochapishwa kunathibitisha ulinganifu wa umbizo la waya.
- **Uhamiaji wa baada ya quantum.** Ed25519 inatumika sana leo lakini haistahimili mashambulizi ya quantum. Lebo ya `alg` pekee haimaanishi uhamiaji: wasifu lazima ubainishe usimbaji wa ufunguo wa ML-DSA, baiti sanifu zilizotiwa saini, uthibitishaji, sera ya wahusika wanaoutegemea, ukinzani dhidi ya kushushwa kwa kiwango cha usalama, na semantiki za mpito. Panga na ujaribu mpito wa saini mbili kwa kutumia vekta za pamoja kabla ya kudai ulinganifu.

## Rasilimali za Ziada

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Risiti za Maamuzi Zilizosainiwa kwa Udhibiti wa Ufikiaji wa Mashine kwa Mashine</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI Inayowajibika kwa Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoriti ya Saini ya Kidijitali ya Edwards-Curve (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Mpango wa Kusawazisha JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Uwazi wa Vyeti</a> (Muundo wa mti wa Merkle unaotumiwa na risiti za ufichuzi teule)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Mafunzo ya 33: Risiti za Maamuzi Zinazoweza Kuthibitishwa Nje ya Mtandao</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vekta za majaribio za ulinganifu kati ya utekelezaji</a> kwa umbizo la risiti lililotumika katika somo hili (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Nyaraka za PyNaCl</a> (Ed25519 katika Python)

## Somo Lililotangulia

[Kuunda Mawakala wa AI wa Ndani](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->