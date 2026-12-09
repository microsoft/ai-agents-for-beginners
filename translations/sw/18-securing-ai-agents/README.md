[Tazama video ya somo: Kulinda Mawakala wa AI kwa Risiti za Kriptografia](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video ya somo na kijipicha vitaongezwa na timu ya maudhui ya Microsoft baada ya kuunganisha, kwa kufuata muundo wa somo la 14 / 15.)_

# Kulinda Mawakala wa AI kwa Risiti za Kriptografia

## Utangulizi

Somo hili litajadili:

- Kwa nini rekodi za ukaguzi za mawakala wa AI ni muhimu kwa uzingatiaji, utatuzi wa hitilafu, na uaminifu.
- Risiti ya kriptografia ni nini na inatofautianaje na mstari wa kumbukumbu usiosainiwa.
- Jinsi ya kutoa risiti iliyosainiwa kwa mwito wa zana wa wakala kwa kutumia Python ya kawaida.
- Jinsi ya kuthibitisha risiti bila mtandao na kugundua kuchezewa.
- Jinsi ya kuunganisha risiti ili kwamba kuondoa au kupanga upya moja kuvunje mnyororo.
- Risiti zinathibitisha nini na hazithibitishi nini waziwazi.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

- Kutambua hali za hitilafu zinazochochea matumizi ya uthibitishaji wa asili wa kriptografia kwa vitendo vya wakala.
- Kutoa risiti iliyosainiwa kwa Ed25519 juu ya mzigo wa JSON wa kikanoni.
- Kuthibitisha risiti kwa kujitegemea kwa kutumia tu ufunguo wa umma wa msainishaji.
- Kugundua kuchezewa kwa kurudia uthibitishaji kwenye risiti iliyorekebishwa.
- Kujenga mfuatano wa risiti zilizounganishwa kwa hashi na kueleza kwa nini mnyororo huo ni muhimu.
- Kutambua mipaka kati ya kile ambacho risiti zinathibitisha (uhusishaji na chanzo, uadilifu, mpangilio) na kile ambacho hazithibitishi (usahihi wa kitendo, uthabiti wa sera).

## Tatizo: Rekodi ya Ukaguzi ya Wakala Wako

Fikiria umeweka wakala wa AI kwa Contoso Travel. Wakala husoma maombi ya wateja, huita API ya safari za ndege ili kutafuta chaguo, na kuweka nafasi za viti kwa niaba ya mteja. Robo iliyopita, wakala alichakata nafasi 50,000.

Leo mkaguzi anafika. Anauliza swali rahisi: "Nionyeshe kile ambacho wakala wako alifanya."

Unamkabidhi faili zako za kumbukumbu. Mkaguzi anazitazama na kuuliza swali gumu zaidi: "Nitajuaje kwamba kumbukumbu hizi hazikuhaririwa?"

Hili ndilo tatizo la rekodi za ukaguzi. Matumizi mengi ya mawakala leo hutegemea:

- **Kumbukumbu za programu**: huandikwa na wakala wenyewe, na zinaweza kuhaririwa na mtu yeyote mwenye ufikiaji wa mfumo wa faili.
- **Huduma za kumbukumbu za wingu**: zinaonyesha kuchezewa katika kiwango cha jukwaa, lakini tu iwapo mkaguzi anaiamini kampuni inayoendesha jukwaa.
- **Kumbukumbu za miamala ya hifadhidata**: zinafaa kwa mabadiliko ya hifadhidata lakini si kwa miito ya zana ya aina yoyote.

Hakuna mojawapo ya hizi inayoweza kujibu swali la mkaguzi bila kumhitaji amwamini mtu fulani (wewe, mtoa huduma wako wa wingu, muuzaji wa hifadhidata yako). Kwa matumizi ya ndani, uaminifu huo mara nyingi hukubalika. Kwa shughuli zinazodhibitiwa (fedha, huduma za afya, chochote kinachodhibitiwa na Sheria ya AI ya EU), haukubaliki.

Risiti za kriptografia hupunguza tatizo hili kwa kufanya taarifa iliyosainiwa iweze
kuthibitishwa kwa kujitegemea. Mkaguzi bado anahitaji sababu isiyotegemea risiti ya kuiamini
funguo ya kusaini na kipengele kilichotoa taarifa hiyo. Ufunguo uliopachikwa huthibitisha
uthabiti wa ndani pekee, si utambulisho wa mtoaji wala mahali pa utekelezaji.

## Risiti ya Kriptografia ni Nini?

Risiti ni kitu cha JSON kinachorekodi kile ambacho wakala alifanya, na kusainiwa kwa sahihi ya kidijitali.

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

Risiti ya msingi inaonekana hivi:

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

Sifa tatu ndizo zinazotekeleza kazi:

1. **Sahihi**. Risiti inasainiwa na lango la wakala kwa kutumia ufunguo binafsi wa Ed25519. Mtu yeyote aliye na ufunguo wa umma unaolingana anaweza kuthibitisha sahihi hiyo bila mtandao. Mhusika anayeitegemea lazima aweke ufunguo huo kama unaoaminika au auipate kutoka kwenye sajili inayoaminika iliyo nje ya risiti. Kuchezea sehemu yoyote iliyosainiwa hubatilisha sahihi.

2. **Usimbaji wa kikanoni**. Kabla ya kusaini, risiti husarifishwa kwa kutumia Mpango wa Ukanonishaji wa JSON (JCS, RFC 8785). Hii huhakikisha kwamba utekelezaji mbili zinazotoa risiti ileile kimantiki huzalisha matokeo yanayofanana baiti kwa baiti. Bila ukanonishaji, visarifuaji tofauti vya JSON vingetoa sahihi tofauti kwa maudhui yale yale.

3. **Kuunganisha kwa hashi**. Sehemu ya `previous_receipt_hash` huunganisha kila risiti na ile iliyotangulia. Kuondoa au kupanga upya risiti huvunja mfuatano uliowasilishwa. Kugundua kufupishwa kwa mfuatano au uandikaji upya unaodhibitiwa na msainishaji pia kunahitaji kichwa cha sasa cha mnyororo kilichowekwa kuwa cha kuaminika, kituo cha ukaguzi kilichoshuhudiwa kivyake, au ahadi iliyothibitishwa ya idadi kamili ya vipengele.

Kwa pamoja, sifa hizi hutoa hakikisho tatu:

- **Kuhusisha na ufunguo**: ufunguo huu ulisaini maudhui haya. Utambulisho wa shirika au mtu unahitaji uhusishaji wa ufunguo unaoaminika.
- **Uadilifu**: maudhui hayajabadilika tangu kusainiwa.
- **Mpangilio ndani ya mfuatano uliothibitishwa**: risiti hii inaunganishwa na iliyotangulia.

## Kutoa Risiti kwa Python

Huhitaji maktaba maalum ili kutoa risiti. Vipengele vya msingi vya kriptografia vinapatikana kwa urahisi na mantiki yake inahitaji takriban mistari kadhaa tu ya Python.

Mazoezi ya vitendo katika `code_samples/18-signed-receipts.ipynb` yanaelezea mtiririko mzima. `code_samples/18-signed-receipts.execution-receipt.json` inayodhibitiwa na mfumo wa udhibiti wa matoleo hurekodi hashi halisi ya daftari, mazingira ya Python, idadi ya visanduku, na ukaguzi kutoka kwa utekelezaji safi wa hivi karibuni, bila kubadilisha matokeo yaliyohifadhiwa ya somo. Toleo la muhtasari:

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

Huo ndio mtiririko mzima wa kusaini. Mazoezi katika daftari yanaelezea kila hatua.

## Kuthibitisha Risiti na Kugundua Kuchezewa

Uthibitishaji ni operesheni iliyo kinyume:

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

Chaguo hili la kukokotoa hupokea risiti na ufunguo wa umma wa mtoaji, na kurudisha `True` ikiwa sahihi ni halali na `False` vinginevyo, ikijumuisha pale ingizo limeumbizwa vibaya. Hakuna mwito wa mtandao wala huduma ya uthibitishaji: ukishakuwa na ufunguo wa mtoaji, uthibitishaji hufanywa wote ndani ya kifaa na bila mtandao. Kitu ambacho bado kinahitajika ni ufunguo huo, uliopatikana kutoka mahali pengine isipokuwa risiti yenyewe.

Ili kuona ugunduzi wa kuchezewa ukifanya kazi, daftari linaelezea:

1. Kutoa risiti halali na kuthibitisha kwamba inathibitishwa.
2. Kubadilisha baiti moja ya sehemu ya `tool_args_hash`.
3. Kurudia uthibitishaji na kuona ukishindwa.
4. Kuchezea tena, lakini safari hii kusaini upya kwa ufunguo ambao mshambuliaji alitengeneza na kuupachika kwenye risiti.

Hatua ya 4 ndiyo ya kutafakari. Risiti hiyo ina uthabiti wa ndani: sahihi yake ni halisi kwa maudhui yake na kwa ufunguo iliyobeba, kwa hiyo inathibitishwa kwa kutumia ufunguo uliomo ndani yake. Inashindwa tu inapokaguliwa dhidi ya ufunguo halisi wa mtoaji. Hatua ya 2 na 3 hunasa mshambuliaji ambaye hakujisumbua kusaini upya; hatua ya 4 humshika yule aliyefanya hivyo.

Huu ndio wonyesho wa vitendo kwamba risiti zinaonyesha kuchezewa: mabadiliko yoyote kwenye sehemu iliyosainiwa huvunja sahihi, mradi uthibitishe kwa kutumia ufunguo ambao mshambuliaji hakutoa. Kitu cha `signature` chenyewe hakimo kwenye baiti zilizosainiwa, ndiyo maana ufunguo unaothibitisha nao lazima upatikane kutoka mahali pengine isipokuwa risiti.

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

Kila risiti hurekodi hashi ya risiti iliyotangulia. Ili kuondoa risiti ya 2 kimyakimya, mshambuliaji angelazimika kufanya mojawapo ya yafuatayo:

- Kurekebisha sehemu ya `previous_receipt_hash` ya risiti ya 3 (kunavunja sahihi ya risiti ya 3), AU
- Kughushi sahihi mpya kwenye risiti ya 3 iliyorekebishwa (kunahitaji ufunguo binafsi wa wakala).

Ikiwa ufunguo binafsi uko kwenye hifadhi ya funguo za maunzi na wathibitishaji wanakagua kila risiti dhidi ya ufunguo wa umma wa mtoaji uliopatikana kivyake (Seti ya JWK iliyochapishwa au thamani iliyowekwa kama inayoaminika kwenye usanidi), hakuna shambulio kati ya hayo linalowezekana bila kugunduliwa. Kuchapisha ufunguo ndani ya kila risiti hakutoshi: mshambuliaji anaweza kusaini upya kwa kutumia ufunguo wake na kuupachika badala yake, ambacho ni kigezo `04_resigned_receipt.json`.

Daftari linaelezea:

1. Kujenga mnyororo wa risiti tatu.
2. Kuthibitisha kwamba `previous_receipt_hash` ya kila risiti inalingana na hashi halisi ya risiti iliyotangulia.
3. Kuchezea risiti moja katikati na kuona mnyororo ukivunjika mahali hapo hasa.

Hivi ndivyo unavyotengeneza rekodi ya ukaguzi ambayo mkaguzi wa nje anaweza kuthibitisha kwa kutumia
funguo za mtoaji alizoweka kama zinazoaminika na vituo vya ukaguzi vya mnyororo, bila kuamini hifadhi yako ya kumbukumbu inayoweza kubadilishwa.

## Risiti Zinathibitisha Nini (na Hazithibitishi Nini)

Hii ndiyo sehemu muhimu zaidi ya somo hili. Risiti zina nguvu lakini nguvu zake zina mipaka.

**Risiti zinathibitisha mambo matatu:**

1. **Uhusishaji**: ufunguo mahususi ulisaini mzigo mahususi.
2. **Uadilifu**: mzigo haujabadilika tangu kusainiwa.
3. **Mpangilio ndani ya mfuatano uliowasilishwa na kuthibitishwa**: risiti hii inaunganishwa na iliyotangulia.

**Risiti HAZITHIBITISHI:**

1. **Usahihi**: kwamba kitendo cha wakala kilikuwa kitendo sahihi. Risiti inaweza kusainiwa kwa jibu lisilo sahihi kwa urahisi sawa na jibu sahihi.
2. **Uzingatiaji wa sera**: kwamba sera iliyorejelewa katika `policy_id` ilitathminiwa kweli, au kwamba ingeruhusu kitendo hiki kama ingekaguliwa. Risiti hurekodi kile kilichodaiwa, si kile kilichotekelezwa.
3. **Utambulisho zaidi ya ufunguo**: risiti inasema "ufunguo huu ulisaini maudhui haya." Haisemi "mtu huyu aliidhinisha hili." Kuunganisha ufunguo na mtu au shirika kunahitaji miundombinu tofauti ya utambulisho (saraka, sajili ya funguo za umma, n.k.).
4. **Ukweli wa ingizo**: ikiwa wakala anapokea kidokezo kilichobadilishwa na kukifanyia kazi, risiti hurekodi kitendo hicho kwa uaminifu. Risiti hutegemea uthibitishaji wa ingizo; si mbadala wake.
5. **Utekelezaji au athari katika ulimwengu halisi**: risiti ya baada ya mwito hurekodi kile ambacho mtoaji wake anadai kilitokea. Kuthibitisha kupokelewa au kusawazisha athari ya nje kunahitaji ushahidi kutoka kwa mtekelezaji halisi au mpaka wa mtoa huduma.
6. **Ukamilifu**: risiti isiyokuwepo inaweza kumaanisha imezuiwa, imeachwa, imepotea, au haikurekodiwa. Kutokuwepo kunakuwa ushahidi tu ndani ya kundi lililofungwa na kuthibitishwa.
7. **Muda unaoaminika**: muhuri wa muda uliosainiwa huthibitisha kwamba msainishaji alibeba thamani hiyo, si kwamba thamani hiyo ilikuwa sahihi. Muda unaoaminika unahitaji mamlaka tofauti ya muda au kituo cha ukaguzi kilichoshuhudiwa.

**Ufunguo uliomo kwenye risiti si ufunguo unaotumia kuthibitisha.** Hili linafuata kutoka hoja ya 3, na ndilo jambo moja ambalo tofauti hii inapaswa kubadilisha katika msimbo wako, si uelewa wako tu. `public_key` katika mfano ulio juu umo ili mfano ujitosheleze. Mthibitishaji hapaswi kamwe kuuamini. Mtu yeyote anaweza kuchukua risiti, kuibadilisha, kuisaini kwa ufunguo aliozalisha, na kuupachika ufunguo huo; matokeo yanathibitishwa kikamilifu dhidi ya yenyewe. Hicho ndicho kigezo `04_resigned_receipt.json` katika `sample_receipts/`, na ndiyo maana `verify_receipt` iliyo juu hupokea ufunguo kama hoja badala ya kuusoma kutoka kwenye risiti. Pata ufunguo wa mtoaji kivyake, kutoka kwenye Seti ya JWK iliyo katika Orodha ya Ukaguzi wa Uzalishaji hapa chini au chanzo kingine ulichochagua mapema, kisha uthibitishe kwa kutumia huo. Sahihi iliyokaguliwa kwa ufunguo uliowasili ndani ya bahasha hiyo hiyo huthibitisha tu kwamba bahasha hiyo ina uthabiti wa ndani.

Mipaka hii ni muhimu kwa sababu mbili:

- Inakuonyesha faida za risiti: kufanya tabia ya wakala iweze kukaguliwa na kuonyesha kuchezewa, hata katika mipaka ya mashirika.
- Inakuonyesha tabaka za ziada ambazo bado unahitaji: uthibitishaji wa ingizo (Somo la 6), utekelezaji wa sera (unaogusiwa kwa ufupi hapa chini), na miundombinu ya utambulisho (ambayo haimo katika wigo wa somo hili).

Kosa la kawaida ni kudhani kwamba "tuna risiti" kunamaanisha "tunatawaliwa." Sivyo. Risiti ni msingi. Utawala ni mfumo unaojenga juu yake.

## Kufungamanisha Sahihi ya Muidhinishaji na Kitendo Halisi

Hoja ya 3 hapo juu inastahili sehemu yake yenyewe: risiti ya kitendo husema "ufunguo huu ulisaini maudhui haya," kamwe haisemi "mtu aliidhinisha hili." Kwa vitendo vilivyo hatarini sana (marejesho ya fedha, ufutaji, uhamisho wa fedha kwa njia ya benki), sahihi tofauti ya muidhinishaji inaweza kufungamanisha kitendo halisi. Kuunganisha ufunguo huo na mtu na kuthibitisha uwepo wa mtu huyo hubaki kuwa majukumu tofauti.

Daftari linalofuata `code_samples/human-authorization-receipts.ipynb` linaongeza aina ya pili ya risiti, `human.approval.v1`, katika umbo lilelile la bahasha kama risiti za somo (mzigo uliowekewa aina na kusainiwa na Ed25519 juu ya baiti zake za JCS za kikanoni, huku kitu cha `signature` kikiwa nje ya baiti zilizosainiwa). Ufunguo wa muidhinishaji husaini **kitendo kamili cha kikanoni na muhtasari wake wa kidijitali**; ufunguo wa wakala husaini dai lenye **muhtasari uleule wa kitendo** na `parent_approval_ref`, `receipt_hash` ya idhini, kwa kufuata kanuni ileile ya `previous_receipt_hash` katika mnyororo uliojenga hapo juu. `verify_chain` moja hukagua vielelezo vyote viwili kwa kutumia **sajili tofauti za funguo zilizowekwa kama zinazoaminika** (funguo za waidhinishaji dhidi ya funguo za mawakala), kwa hiyo njia ya msimbo inashirikiwa lakini mamlaka hazishiriki kamwe.

Sifa inayopatikana kutokana na hili, ikiainishwa kwa uangalifu: *ufunguo wa muidhinishaji uliowekwa kama unaoaminika ulisaini
kitendo hiki halisi, na baadaye ufunguo wa wakala ulisaini taarifa iliyobeba muhtasari uleule wa kitendo.*
Huo ni ushahidi wenye manufaa, lakini peke yake si uthibitisho kwamba kitendo kilitekelezwa. Ili
kudhibiti utekelezaji, idhini halisi lazima pia ihifadhiwe na itumike mara moja tu kwenye
mpaka halisi wa mtekelezaji; matokeo yasiyojulikana ya mtoa huduma lazima yabaki kuwa yasiyojulikana badala ya
kujaribiwa tena bila kufikiri. Vielelezo vya kukataa vya daftari hukagua tabaka la mnyororo wa risiti:

- kuchezea, matumizi mabaya ya mamlaka na mtekelezaji wa kati, funguo ghushi pande zote mbili, na ingizo lenye muundo mbaya;
- **mamlaka yaliyopitwa na wakati**: sahihi ambayo bado inathibitishwa lakini inakataliwa hata hivyo kwa sababu toleo la sera limebadilika, ufunguo wa muidhinishaji umeondolewa kwenye sajili iliyowekwa kama inayoaminika, au idhini iliisha kabla ya muda wa uthibitishaji uliotolewa;
- **kubadilisha muhtasari**: risiti halali iliyosainiwa ya kitendo inayoelekeza kwenye idhini *halisi* inayofungamanisha kitendo tofauti cha kikanoni.

Kila hitilafu hukataliwa kwa sababu tofauti, ili mkaguzi anayesoma kukataliwa aweze kutambua ikiwa mamlaka yalipitwa na wakati au kitendo kilichodaiwa kilibadilika. Uthibitishaji ni wa kusoma tu na unaweza kurudiwa: hautumii idhini wala kuita mtoa huduma. Mtekelezaji tofauti anahitaji kinga ya kudumu na ya atomiki dhidi ya kurudia, pamoja na matokeo wazi ya mafanikio, hitilafu, na hali isiyojulikana. Risiti ya idhini ya binadamu ni muundo wa kielimu uliofafanuliwa na somo hili, si aina ya risiti iliyofafanuliwa na `draft-farley-acta-signed-receipts`.

## Marejeleo ya Uzalishaji

Msimbo wa Python katika somo hili ni wa makusudi kuwa mfupi ili uweze kusoma kila mstari na kuelewa hasa kinachoendelea. Katika mazingira ya uzalishaji, una chaguo mbili:

1. **Jenga moja kwa moja juu ya vijenzi vya awali vya kriptografia.** Mistari 50 uliyoona hapo juu inatosha kwa matumizi mengi. PyNaCl (Ed25519) na kifurushi cha `jcs` (JSON kanoniki) ni maktaba zinazotunzwa vizuri na zilizokaguliwa.

2. **Tumia maktaba ya risiti za uzalishaji.** Miradi kadhaa ya chanzo huria hutekeleza muundo huo huo pamoja na vipengele vya ziada (mzunguko wa funguo, uthibitishaji wa kundi, usambazaji wa JWK Set, ujumuishaji na injini za sera):
   - Msururu wa kutia sahihi hutumia kanuni za JCS na wigo wa sahihi zilizo katika Rasimu huru ya IETF ya Mtandaoni ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), toleo la 02). Risiti bapa ya kielimu katika somo hili ni tofauti na bahasha ya `{payload, signature}` ya rasimu hiyo, na haijawasilishwa kama utekelezaji unaokidhi viwango. Rasimu hiyo huchapisha kundi la pamoja la majaribio ya ulinganifu ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) kwa utekelezaji unaolenga muundo wake wa waya.
   - Microsoft Agent Governance Toolkit huunganisha risiti na maamuzi ya sera yanayotegemea Cedar; tazama Mafunzo ya 33 katika hazina hiyo kwa mfano kamili wa mwanzo hadi mwisho.
   - Vifurushi vya `protect-mcp` (npm) na `@veritasacta/verify` (npm) hutoa utekelezaji unaotegemea Node wa utiaji sahihi wa risiti na uthibitishaji nje ya mtandao, uliokusudiwa kufungasha seva yoyote ya MCP kwa njia ya rekodi ya ukaguzi inayodhihirisha kuchezewa, ikijumuisha mtiririko wa kusubiri idhini ya pamoja ambapo kitendo kilichositishwa hutoa risiti ya idhini iliyofungwa kwa digest ya kitendo (inayotegemea WebAuthn katika mtiririko wa kompyuta ya mezani), muundo uleule wa risiti ya idhini kama ule wa daftari la idhini ya binadamu lililo hapo juu.
   - SDK ya Python ya **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) hutoa muundo huohuo wa utiaji sahihi wa Ed25519 + JCS katika Python pamoja na miunganisho ya LangChain na CrewAI, ikijumuisha vekta za majaribio zilizochapishwa za uthibitishaji mtambuka na ramani ya ulinganifu iliyochangiwa kupitia [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** hutoa safu saidizi ya utekelezaji wa hatua hususa: risiti za idhini zinazoweza kuthibitishwa nje ya mtandao, mamlaka ya WebAuthn au ya akidi iliyobandikwa, matumizi ya mara moja kwenye mpaka wa kitekelezaji, na njia bayana ya matokeo yasiyojulikana. Adapta zake za mifumo huchukulia risiti kuwa ushahidi unaohitajika badala ya uthibitisho kwamba athari ya nje imetokea.

Uamuzi kati ya kujitengenezea mwenyewe na kutumia maktaba unaakisi uamuzi kati ya kuandika maktaba yako mwenyewe ya JWT na kutumia iliyojaribiwa: yote yana mantiki; maktaba huokoa muda na kupunguza eneo la ukaguzi; mbinu ya kuanzia mwanzo hukulazimisha kuelewa kila kijenzi cha awali. Somo hili linafundisha njia ya kuanzia mwanzo ili uwe na msingi wa kufanya mojawapo ya maamuzi hayo.

## Jaribio la Maarifa

Jaribu uelewa wako kabla ya kuendelea na zoezi la vitendo.

**1. Risiti imetiwa sahihi kwa kutumia ufunguo binafsi wa Ed25519 wa wakala. Mkaguzi ana ufunguo wa umma pekee. Je, mkaguzi anaweza kuthibitisha risiti hiyo nje ya mtandao?**

<details>
<summary>Jibu</summary>

Ndiyo, uthibitishaji wa kriptografia unahitaji ufunguo wa umma na baiti zilizotiwa sahihi pekee. Mkaguzi
bado lazima apate na abandike ufunguo wa umma unaokubalika bila kutegemea risiti.
Hakuna mawasiliano ya mtandao yanayohitajika baada ya usanidi huo wa uaminifu kuwekwa.
</details>

**2. Mshambulizi anabadilisha sehemu ya `policy_id` ya risiti ili kudai kuwa ilisimamiwa na sera inayoruhusu zaidi. Sahihi ilitiwa kwenye shehena ya awali. Nini hutokea wakati wa uthibitishaji?**

<details>
<summary>Jibu</summary>

Uthibitishaji hushindwa. Sahihi ilikokotolewa juu ya baiti kanoniki za shehena ya awali; kubadilisha sehemu yoyote ya shehena hubadilisha baiti hizo, na hivyo kufanya sahihi isiwe halali. Mshambulizi angehitaji ufunguo binafsi ili kutoa sahihi mpya halali, ambao hana.
</details>

**3. Kwa nini risiti inajumuisha `tool_args_hash` na `result_hash` badala ya hoja ghafi na matokeo?**

<details>
<summary>Jibu</summary>

Sababu mbili. Kwanza, huenda risiti ikahitaji kuhifadhiwa au kutumwa katika mazingira ambapo kufichua maudhui ghafi (PII, data za biashara) ni tatizo. Uwekaji hashi huifanya risiti iwe ndogo na maudhui yawe ya faragha; mkaguzi huthibitisha kuwa hashi inalingana na nakala ya maudhui halisi iliyohifadhiwa kando. Pili, hashi huwa na ukubwa usiobadilika; risiti yenye hashi ina ukubwa wenye kikomo bila kujali ukubwa wa ingizo na matokeo.
</details>

**4. Sehemu ya `previous_receipt_hash` huunganisha kila risiti na iliyotangulia. Mshambulizi akifuta kimyakimya risiti moja katikati ya mnyororo, nini huwa batili?**

<details>
<summary>Jibu</summary>

Kila risiti iliyokuja baada ya iliyofutwa. Sehemu zao za `previous_receipt_hash` haziendani tena na mnyororo halisi (kwa sababu risiti waliyorejelea haipo tena, au mnyororo sasa unaelekeza kwa iliyotangulia tofauti). Ili kuficha ufutaji huo, mshambuliaji angelazimika kutia sahihi tena kila risiti inayofuata, jambo linalohitaji ufunguo binafsi wa mtoaji. Sahihi mpya iliyotiwa kwa ufunguo mwingine wowote hushindwa inapokaguliwa dhidi ya ufunguo wa mtoaji.
</details>

**5. Risiti imethibitishwa bila matatizo. Je, hilo linathibitisha kuwa kitendo cha wakala kilikuwa sahihi, kizuri, au kilitii sera?**

<details>
<summary>Jibu</summary>

Hapana. Kwa kutumia ufunguo uliobandikwa na muktadha wa mnyororo, risiti halali huthibitisha uhusishaji wa sahihi,
uadilifu wa maudhui, na kiungo kwa risiti iliyotangulia iliyowasilishwa. HAITHIBITISHI kuwa
kitendo kilikuwa sahihi au kilitekelezwa, kuwa sera ilitathminiwa, kuwa muhuri wa wakati
unaaminika, au kuwa seti ya rekodi imekamilika. Huu ndio mpaka muhimu zaidi katika somo hili.
</details>

## Zoezi la Vitendo

Fungua `code_samples/18-signed-receipts.ipynb` na ukamilishe sehemu zote nne:

1. **Sehemu ya 1**: Tia sahihi kwenye risiti yako ya kwanza na uithibitishe.
2. **Sehemu ya 2**: Chezea risiti na uone uthibitishaji ukishindwa.
3. **Sehemu ya 3**: Jenga mnyororo wa risiti tatu na uthibitishe uadilifu wa mnyororo huo.
4. **Sehemu ya 4**: Tumia muundo huo kwa wakala aliyejengwa kwa Microsoft Agent Framework: funga mwito wa zana katika utiaji sahihi wa risiti, kisha uthibitishe risiti hiyo kwa kujitegemea.

**Changamoto ya ziada 1:** ongeza sehemu ya ziada utakayochagua kwenye taratibu za risiti (kwa mfano, kitambulisho cha ombi cha kufuatilia), sasisha mantiki ya utiaji sahihi kanoniki ili iijumuishe, na thibitisha kuwa risiti bado inaweza kuzunguka na kupita uthibitishaji. Kisha badilisha sehemu hiyo baada ya kutia sahihi na uthibitishe kuwa uthibitishaji unashindwa. Hii inakulazimisha kuelewa jinsi kila baiti ya usimbaji kanoniki inavyochangia kwenye sahihi.

**Changamoto ya ziada 2:** weka hash ya SHA-256 ya risiti zako mbili pamoja (unganisha baiti zao kanoniki kwa mpangilio unaoweza kubainishwa) na upachike digest inayotokana kama sehemu mpya kwenye risiti ya tatu kabla ya kuitia sahihi. Thibitisha kuwa risiti zote tatu bado zinaweza kuzunguka na kupita uthibitishaji. Umejenga uthibitisho wa ujumuishaji wa hatua moja: mtu yeyote aliye na risiti ya tatu anaweza kuthibitisha kuwa risiti mbili za kwanza zilikuwepo wakati ilipotiwa sahihi, bila kuhitaji kufichua maudhui yake. Huu ndio muundo ambao risiti za ufichuaji teule hutumia kwa kiwango kikubwa (ahadi za Merkle, RFC 6962).

## Hitimisho

Risiti za kriptografia huwapa mawakala wa AI rekodi ya ukaguzi ambayo ni:

- **Inaweza kuthibitishwa kwa kujitegemea chini ya uaminifu uliobandikwa**: mhusika aliye na funguo za umma zinazokubalika na baiti zilizotiwa sahihi anaweza kuthibitisha bila kutegemea huduma.
- **Hudhihirisha kuchezewa**: mabadiliko yoyote hubatilisha sahihi.
- **Inabebeka**: risiti ni faili ndogo ya JSON; inaweza kuhifadhiwa, kutumwa, na kuthibitishwa popote.
- **Inalingana na viwango**: imejengwa juu ya Ed25519 (RFC 8032), JCS (RFC 8785), na SHA-256, vijenzi vya awali vinavyotumika kwa mapana.

Si mbadala wa uthibitishaji wa ingizo, utekelezaji wa sera, udhibiti wa uandikishaji wa kitekelezaji,
ushahidi wa matokeo, vidhibiti vya ukamilifu, au miundombinu ya utambulisho. Ni msingi
wa safu hizo. Katika mitiririko ya kazi iliyodhibitiwa au inayohusisha mashirika mengi, risiti hufanya
taarifa mahususi za mtoaji ziweze kukaguliwa kwa kujitegemea chini ya usanidi wa uaminifu wa mkaguzi mwenyewe.

Jambo muhimu zaidi la kukumbuka: risiti huthibitisha kuwa ufunguo fulani ulitia sahihi maudhui
fulani. Muhuri wa wakati unaobebwa ni dai la mtia sahihi isipokuwa uthibitishwe kando kwa muhuri wa wakati. Risiti
haithibitishi kuwa maudhui yake yalikuwa ya kweli, kuwa kitendo kilitekelezwa, au kuwa
seti ya rekodi imekamilika. Zingatia kwa makini tofauti hizo.

## Orodha Hakiki ya Uzalishaji

Ukiwa tayari kutoka kwenye somo hili na kuanza kusambaza mawakala waliotiwa sahihi za risiti katika mazingira halisi:

- [ ] **Hamisha ufunguo wa kutia sahihi kutoka kwenye kompyuta ya msanidi.** Tumia Azure Key Vault, AWS KMS, au moduli ya usalama ya maunzi. Ufunguo binafsi unaotia sahihi risiti zako haupaswi kamwe kuwa kwenye udhibiti wa matoleo au katika maandishi ya kawaida kwenye mashine za programu.
- [ ] **Weka uaminifu wa ufunguo wa mthibitishaji.** Chapisha funguo kupitia JWK Set au sajili, kisha hakikisha wahusika wanaotegemea funguo wanabandika utambulisho wa mtoaji unaokubalika, seti ya funguo, na sera ya mzunguko wa funguo nje ya risiti mahususi. Ufunguo uliowekwa ndani pekee si nanga ya uaminifu.
- [ ] **Unganisha mnyororo na chanzo cha nje.** Andika mara kwa mara hashi ya kichwa cha hivi karibuni cha mnyororo kwenye kumbukumbu ya uwazi (Sigstore Rekor, mamlaka ya muhuri wa wakati ya RFC 3161, au mfumo mwingine wa ndani) ili mhusika wa nje aweze kuthibitisha "mnyororo huu ulikuwepo wakati huu."
- [ ] **Hifadhi risiti bila uwezekano wa kubadilishwa.** Hifadhi ya blob ya kuongeza pekee (Azure Storage yenye sera za kutobadilika, AWS S3 Object Lock) huzuia mtu wa ndani kuandika upya historia kwenye safu ya hifadhi.
- [ ] **Amua muda wa kuhifadhi.** Mifumo mingi ya utii wa kanuni huhitaji uhifadhi wa miaka mingi. Panga kwa ukuaji wa risiti (kila risiti ina takriban baiti 500; wakala anayepiga miito 10K kwa siku huzalisha takriban GB 1.8 kwa mwaka).
- [ ] **Andika mambo ambayo risiti hazihusu.** Risiti huthibitisha uhusishaji, uadilifu, na mpangilio. Mwongozo wako wa uendeshaji unapaswa kuorodhesha wazi vidhibiti gani vya ziada (uthibitishaji wa ingizo, utekelezaji wa sera, ukomo wa kiwango, miundombinu ya utambulisho) vinaambatana na risiti katika msimamo wako wa usimamizi.

### Una Maswali Zaidi kuhusu Kulinda Mawakala wa AI?

Jiunge na [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya maswali na majibu, na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Zaidi ya Somo Hili

Somo hili linahusu utiaji sahihi wa risiti moja na mifululizo iliyounganishwa kwa hashi. Vijenzi hivyo hivyo vinaweza kuunganishwa na kuwa miundo kadhaa ya hali ya juu zaidi ambayo unaweza kukutana nayo kadiri msimamo wako wa usimamizi unavyoimarika:

- **Ufichuaji teule.** Sehemu za risiti zinapowekewa ahadi kando (mti wa Merkle wa mtindo wa RFC 6962), unaweza kufichua sehemu mahususi kwa wakaguzi mahususi na kuthibitisha kuwa sehemu zilizosalia hazijabadilika bila kuzifichua. Ni muhimu pale risiti hiyo hiyo inapohitajika kukidhi ukaguzi wa kina (unaohitaji ukamilifu) na kanuni za kupunguza data kama GDPR (zinazotaka mkaguzi aone kiasi kidogo tu kinachohitajika).
- **Kubatilisha risiti.** Ufunguo wa kutia sahihi ukiathiriwa, unahitaji njia ya kuweka alama kuwa risiti zote zilizotiwa sahihi kwa ufunguo huo si za kuaminika kuanzia wakati fulani na kuendelea. Miundo ya kawaida: funguo za kutia sahihi za muda mfupi pamoja na orodha iliyochapishwa ya ubatilishaji, au kumbukumbu ya uwazi yenye maingizo ya ubatilishaji.
- **Risiti za pande mbili / za sahihi zilizogawanywa.** Baadhi ya utekelezaji hugawa shehena iliyotiwa sahihi katika nusu ya kabla ya utekelezaji (`authorization_*`) na nusu ya baada ya utekelezaji (`result_*`) zenye sahihi huru, jambo linalofaa pale ambapo uamuzi wa idhini na matokeo yaliyoonekana yanatolewa na wahusika tofauti au nyakati tofauti. Huu ni muundo unaoongezwa juu ya umbizo la risiti lililofundishwa katika somo hili.
- **Uundaji wa shehena.** Risiti hufunga baiti zozote utakazoweka ndani ya `result_hash`. Shehena za ulimwengu halisi mara nyingi huwa na maudhui mengi zaidi kuliko matokeo ya mwito mmoja wa zana: hoja za kabla ya uamuzi (utabiri wa modeli, chaguo zilizozingatiwa, ushahidi na ukamilifu wake, msimamo wa hatari, mnyororo wa uwajibikaji, matokeo ya lango) zinaweza kuwekwa zote ndani ya shehena, zikiwa zimefungwa kwa risiti moja. Hii huifanya umbizo la risiti kuwa dogo huku ikiruhusu taratibu za shehena kubadilika kulingana na kila eneo.
- **Ulinganifu kati ya utekelezaji.** Utekelezaji huru mingi wa umbizo lilelile la risiti (Python, TypeScript, Rust, Go) huthibitishana kwa kutumia vekta za majaribio zinazoshirikiwa. Ukitengeneza utekelezaji wako mwenyewe, kuuthibitisha dhidi ya vekta zilizochapishwa huthibitisha ulinganifu wa umbizo la waya.
- **Uhamiaji wa baada ya kvantamu.** Ed25519 imesambazwa kwa mapana leo lakini haihimili mashambulizi ya kvantamu. Lebo ya `alg` pekee si uhamiaji: wasifu lazima ubainishe usimbaji wa ufunguo wa ML-DSA, baiti kanoniki zinazotiwa sahihi, uthibitishaji, sera ya wahusika wanaotegemea funguo, ukinzani dhidi ya kushushwa kwa kiwango cha usalama, na semantiki za mpito. Panga na ujaribu mpito wa sahihi mbili dhidi ya vekta zinazoshirikiwa kabla ya kudai ulinganifu.

## Rasilimali za Ziada

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Rasimu ya IETF ya Mtandaoni: Risiti za Maamuzi Zilizotiwa Sahihi kwa Udhibiti wa Ufikiaji wa Mashine kwa Mashine</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI Inayowajibika kwa Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoriti ya Sahihi Dijitali ya Edwards-Curve (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Mpango wa Ukanonishaji wa JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Uwazi wa Vyeti</a> (muundo wa mti wa Merkle unaotumiwa na risiti za ufichuaji teule)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Mafunzo ya 33: Risiti za Maamuzi Zinazoweza Kuthibitishwa Nje ya Mtandao</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vekta za majaribio za ulinganifu kati ya utekelezaji</a> za umbizo la risiti linalotumika katika somo hili (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Nyaraka za PyNaCl</a> (Ed25519 katika Python)

## Somo Lililotangulia

[Kuunda Mawakala wa AI wa Ndani](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->