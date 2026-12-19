[Panoorin ang video ng aralin: Pag-secure sa mga AI Agent gamit ang mga Cryptographic Receipt](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Idadagdag ng pangkat ng content ng Microsoft ang video ng aralin at thumbnail pagkatapos ng merge, alinsunod sa aralin 14 / na pattern.)_

# Pag-secure sa mga AI Agent gamit ang mga Cryptographic Receipt

## Panimula

Tatalakayin sa araling ito ang:

- Bakit mahalaga ang mga audit trail para sa mga AI agent pagdating sa pagsunod sa mga regulasyon, pag-debug, at tiwala.
- Ano ang cryptographic receipt at paano ito naiiba sa isang hindi pirmadong linya ng log.
- Paano gumawa ng pirmadong receipt para sa isang tool call ng agent gamit ang payak na Python.
- Paano mag-verify ng receipt offline at tumukoy ng pakikialam.
- Paano pagdugtungin ang mga receipt upang masira ang chain kapag may inalis o inayos muli.
- Ano ang pinatutunayan ng mga receipt at ano ang tahasan nilang hindi pinatutunayan.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Tukuyin ang mga failure mode na nagpapakitang kailangan ang cryptographic provenance para sa mga pagkilos ng agent.
- Gumawa ng receipt na pirmado ng Ed25519 sa isang canonical JSON payload.
- Mag-verify ng receipt nang nakapag-iisa gamit lamang ang pampublikong key ng lumagda.
- Tumukoy ng pakikialam sa pamamagitan ng muling pagpapatakbo ng verification sa binagong receipt.
- Bumuo ng hash-chained na pagkakasunod-sunod ng mga receipt at ipaliwanag kung bakit mahalaga ang chain.
- Kilalanin ang hangganan ng pinatutunayan ng mga receipt (pag-uugnay sa lumagda, integridad, pagkakasunod-sunod) at ng hindi nila pinatutunayan (pagiging tama ng pagkilos, katumpakan ng patakaran).

## Ang Problema: Audit Trail ng Iyong Agent

Isipin na nag-deploy ka ng AI agent para sa Contoso Travel. Binabasa ng agent ang mga kahilingan ng customer, tumatawag sa flights API upang maghanap ng mga opsyon, at nagbu-book ng mga upuan para sa customer. Noong nakaraang quarter, nagproseso ang agent ng 50,000 booking.

May dumating na auditor ngayon. Nagtanong siya ng simpleng tanong: "Ipakita mo sa akin kung ano ang ginawa ng agent mo."

Ibinigay mo ang mga log file mo. Tiningnan niya ang mga ito at nagtanong ng mas mahirap na tanong: "Paano ko malalaman na hindi binago ang mga log na ito?"

Ito ang problema sa audit trail. Karamihan sa mga deployment ng agent ngayon ay umaasa sa:

- **Mga log ng application**: na mismong agent ang sumusulat at maaaring baguhin ng sinumang may access sa file system.
- **Mga serbisyo ng cloud logging**: na halatang nababago ang mga ito sa antas ng platform, ngunit kung nagtitiwala lamang ang auditor sa operator ng platform.
- **Mga log ng transaksyon sa database**: na angkop para sa mga pagbabago sa database ngunit hindi para sa mga arbitraryong tool call.

Wala sa mga ito ang makasasagot sa tanong ng auditor nang hindi hinihinging magtiwala ang auditor sa isang tao (sa iyo, sa cloud provider mo, o sa vendor ng database mo). Para sa panloob na paggamit, madalas na katanggap-tanggap ang pagtitiwalang iyon. Para sa mga workload na may regulasyon (pananalapi, pangangalagang pangkalusugan, anumang nasasaklaw ng EU AI Act), hindi ito katanggap-tanggap.

Nililimitahan ng mga cryptographic receipt ang problemang ito sa pamamagitan ng paggawa ng pirmadong pahayag na maaaring i-verify nang nakapag-iisa
ngunit kailangan pa rin ng auditor ng dahilan sa labas ng bandang ito upang pagkatiwalaan ang signing key at
ang bahaging gumawa ng pahayag. Pinatutunayan ng naka-embed na key ang pagkakatugma ng sarili nito,
hindi ang pagkakakilanlan ng nag-isyu o ang lugar ng pagpapatupad.

## Ano ang Cryptographic Receipt?

Ang receipt ay isang JSON object na nagtatala ng ginawa ng isang agent at nilagdaan gamit ang digital signature.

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

Ganito ang hitsura ng isang payak na receipt:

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

Tatlong katangian ang gumaganap dito:

1. **Ang lagda**. Nilalagdaan ng gateway ng agent ang receipt gamit ang pribadong key na Ed25519. Maaaring i-verify offline ng sinumang may katumbas na pampublikong key ang lagda. Kailangang i-pin ng umaasa rito ang key na iyon o kunin ito mula sa isang pinagkakatiwalaang registry na nasa labas ng receipt. Mapapawalang-bisa ng pakikialam sa anumang pirmadong field ang lagda.

2. **Canonical encoding**. Bago lagdaan, sine-serialize ang receipt gamit ang JSON Canonicalization Scheme (JCS, RFC 8785). Tinitiyak nito na maglalabas ng byte-identical na output ang dalawang implementasyong gumagawa ng parehong lohikal na receipt. Kung walang canonicalization, maglalabas ng magkakaibang lagda ang magkakaibang JSON serializer para sa parehong content.

3. **Hash chaining**. Ang `previous_receipt_hash` field ang nag-uugnay sa bawat receipt sa nauna rito. Masisira ang ipinakitang pagkakasunod-sunod kapag inalis o inayos muli ang isang receipt. Upang matukoy din ang pagputol o muling pagsulat na kontrolado ng lumagda, kailangan ang isang naka-pin na kasalukuyang chain head, checkpoint na independiyenteng nasaksihan, o commitment sa isang naka-authenticate na saradong populasyon.

Sama-samang nagbibigay ang mga katangiang ito ng tatlong garantiya:

- **Pag-uugnay sa isang key**: nilagdaan ng key na ito ang content na ito. Kailangan ng pinagkakatiwalaang ugnayan ng key upang maiugnay ito sa organisasyon o tao.
- **Integridad**: hindi nagbago ang content mula nang lagdaan ito.
- **Pagkakasunod-sunod sa loob ng na-verify na sequence**: nakaugnay ang receipt na ito sa naunang receipt na iyon.

## Paggawa ng Receipt sa Python

Hindi mo kailangan ng espesyal na library para gumawa ng receipt. Malawakang makukuha ang mga cryptographic primitive at ilang dosenang linya lang ng Python ang lohika.

Ang mga hands-on na pagsasanay sa `code_samples/18-signed-receipts.ipynb` ay gagabay sa iyo sa buong proseso. Itinatala ng source-controlled na `code_samples/18-signed-receipts.execution-receipt.json` ang eksaktong hash ng notebook, kapaligiran ng Python, bilang ng mga cell, at mga pagsusuri mula sa pinakahuling malinis na pagpapatakbo nang hindi binabago ang mga naka-save na output ng aralin. Narito ang buod:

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

Iyan ang buong pipeline ng pagpirma. Ipinapakita sa mga pagsasanay sa notebook ang bawat hakbang.

## Pag-verify ng Receipt at Pagtukoy ng Pakikialam

Kabaligtaran ng operasyon ang verification:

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

Tumatanggap ang function na ito ng receipt at pampublikong key ng nag-isyu, at ibinabalik ang `True` kung wasto ang lagda at `False` kung hindi, pati na kapag mali ang pagkakabuo ng input. Walang tawag sa network at walang serbisyo ng verification: kapag hawak mo na ang key ng nag-isyu, ganap na lokal at offline ang verification. Ang kailangan pa rin nito ay ang key na iyon, na dapat kunin sa ibang lugar bukod sa mismong receipt.

Upang makita kung paano gumagana ang pagtukoy ng pakikialam, ipinapakita sa notebook ang:

1. Paggawa ng wastong receipt at pagkumpirmang pumapasa ito sa verification.
2. Pagbabago ng isang byte ng `tool_args_hash` field.
3. Muling pagpapatakbo ng verification at pagkakita na pumalya ito.
4. Muling pakikialam, ngunit sa pagkakataong ito ay muling pagpirma gamit ang key na ginawa ng umaatake at pag-embed ng key na iyon sa receipt.

Dapat pag-isipan ang Hakbang 4. Magkakatugma ang receipt na iyon sa sarili nito: tunay ang lagda nito para sa nilalaman at key na dala nito, kaya pumapasa ito sa verification gamit ang key na nasa loob nito. Mabibigo lamang ito kapag sinuri gamit ang totoong key ng nag-isyu. Nahuhuli ng Hakbang 2 at 3 ang umaatakeng hindi nag-abala pang muling lumagda; nahuhuli naman ng Hakbang 4 ang umaatakeng muling lumagda.

Ito ang praktikal na pagpapakitang malinaw kapag ginalaw ang mga receipt: sinisira ng anumang pagbabago sa pirmadong field ang lagda, basta't gumagamit ka ng key na hindi ibinigay ng umaatake sa pag-verify. Ang `signature` object mismo ay hindi kabilang sa mga pinirmang byte, kaya kailangang manggaling sa ibang lugar bukod sa receipt ang key na ginagamit mo sa pag-verify.

## Pag-uugnay ng mga Receipt para sa mga Agent na Maraming Hakbang

Pinoprotektahan ng iisang pirmadong receipt ang isang pagkilos. Pinoprotektahan ng chain ng mga receipt ang isang pagkakasunod-sunod.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Itinatala ng bawat receipt ang hash ng naunang receipt. Upang palihim na alisin ang receipt 2, kailangang gawin ng umaatake ang isa sa mga sumusunod:

- Baguhin ang `previous_receipt_hash` field ng receipt 3 (na magpapawalang-bisa sa lagda ng receipt 3), O
- Palsipikahin ang bagong lagda sa binagong receipt 3 (na nangangailangan ng pribadong key ng agent).

Kung nasa hardware key vault ang pribadong key at sinusuri ng mga verifier ang bawat receipt gamit ang pampublikong key ng nag-isyu na nakuha nang nakapag-iisa (isang inilathalang JWK Set o naka-pin na value ng config), hindi maisasagawa ang alinman sa mga pag-atakeng ito nang hindi natutuklasan. Hindi sapat ang paglalathala ng key sa loob ng bawat receipt: maaaring muling lumagda ang umaatake gamit ang sarili niyang key at i-embed iyon sa halip, at iyon ang fixture `04_resigned_receipt.json`.

Ipinapakita sa notebook ang:

1. Pagbuo ng chain ng tatlong receipt.
2. Pag-verify na tumutugma ang `previous_receipt_hash` ng bawat receipt sa aktuwal na hash ng naunang receipt.
3. Pakikialam sa isang receipt sa gitna at pagkakita na masira ang chain sa mismong puntong iyon.

Ganito ka makagagawa ng audit trail na mabe-verify ng panlabas na auditor gamit ang sarili nitong
naka-pin na key ng nag-isyu at mga chain checkpoint, nang hindi nagtitiwala sa nababagong log store mo.

## Ano ang Pinatutunayan ng mga Receipt (at Ano ang Hindi Nila Pinatutunayan)

Ito ang pinakamahalagang seksiyon ng araling ito. Makapangyarihan ang mga receipt, ngunit may hangganan ang kapangyarihan ng mga ito.

**Tatlong bagay ang pinatutunayan ng mga receipt:**

1. **Pag-uugnay sa lumagda**: nilagdaan ng isang partikular na key ang isang partikular na payload.
2. **Integridad**: hindi nagbago ang payload mula nang lagdaan ito.
3. **Pagkakasunod-sunod sa loob ng ipinakita at na-verify na sequence**: nakaugnay ang receipt na ito sa naunang receipt na iyon.

**HINDI pinatutunayan ng mga receipt ang mga sumusunod:**

1. **Pagiging tama**: na tama ang pagkilos ng agent. Maaaring lagdaan ang receipt para sa maling sagot nang kasingdali ng paglagda rito para sa tamang sagot.
2. **Pagsunod sa patakaran**: na aktuwal na sinuri ang patakarang tinutukoy sa `policy_id` , o na papayagan sana nito ang pagkilos na ito kung sinuri. Itinatala ng receipt ang ipinahayag, hindi ang ipinatupad.
3. **Pagkakakilanlang lampas sa key**: sinasabi ng receipt na "nilagdaan ng key na ito ang content na ito." Hindi nito sinasabing "pinahintulutan ito ng taong ito." Nangangailangan ng hiwalay na imprastraktura para sa pagkakakilanlan ang pag-uugnay ng key sa isang tao o organisasyon (gaya ng directory, pampublikong key registry, at iba pa.).
4. **Pagiging totoo ng mga input**: kung nakatanggap ang agent ng minanipulang prompt at kumilos batay rito, tapat na itinatala ng receipt ang pagkilos. Kasunod ng pag-validate ng input ang mga receipt; hindi kapalit ng pag-validate ang mga ito.
5. **Pagpapatupad o epekto sa totoong mundo**: nagtatala ang receipt pagkatapos ng tawag ng sinasabi ng nag-isyu na nangyari. Nangangailangan ng ebidensiya mula sa aktuwal na executor o hangganan ng provider ang pagpapatunay na tinanggap ang pagkilos o ang pagtutugma nito sa panlabas na epekto.
6. **Pagiging kumpleto**: maaaring mangahulugan ang kawalan ng receipt na hinarang, inalis, nawala, o hindi naitala ang isang bagay. Nagiging ebidensiya lamang ang kawalan sa loob ng isang naka-authenticate at saradong populasyon.
7. **Pinagkakatiwalaang oras**: pinatutunayan ng pirmadong timestamp na dala ng lumagda ang value na iyon, hindi na tama ang value. Kailangan ng hiwalay na awtoridad sa oras o nasaksihang checkpoint upang magkaroon ng pinagkakatiwalaang oras.

**Hindi ang key na nasa receipt ang key na gagamitin mo sa pag-verify.** Kasunod ito ng punto 3, at ito ang bahaging dapat magpabago sa code mo, hindi lamang sa pagkaunawa mo. Naroon ang `public_key` sa halimbawa sa itaas upang maging kumpleto sa sarili nito ang halimbawa. Hindi ito dapat pagkatiwalaan kailanman ng verifier. Maaaring kumuha ng receipt ang sinuman, baguhin ito, lagdaan gamit ang key na ginawa niya, at i-embed ang key na iyon; perpektong papasa sa verification ang resulta gamit ang sarili nitong key. Iyon ang fixture `04_resigned_receipt.json` sa `sample_receipts/`, at iyon ang dahilan kung bakit `verify_receipt` kinukuha sa argumento ang key sa itaas sa halip na basahin ito mula sa receipt. Kunin nang nakapag-iisa ang key ng nag-isyu, mula sa JWK Set sa Production Checklist sa ibaba o sa ibang anchor na na-pin mo nang maaga, at gamitin iyon sa pag-verify. Pinatutunayan lamang ng lagdang sinuri gamit ang key na kasama sa mismong envelope na nagkakatugma ang envelope sa sarili nito.

Mahalaga ang hangganang ito sa dalawang dahilan:

- Sinasabi nito kung para saan kapaki-pakinabang ang mga receipt: ginagawa nilang auditable at malinaw kapag ginalaw ang gawi ng agent, maging sa pagitan ng mga organisasyon.
- Sinasabi nito kung anong mga karagdagang layer ang kailangan mo pa: pag-validate ng input (Aralin 6), pagpapatupad ng patakaran (na maikling tinalakay sa ibaba), at imprastraktura para sa pagkakakilanlan (na hindi saklaw ng araling ito).

Karaniwang pagkakamali ang ipalagay na ang ibig sabihin ng "may mga receipt kami" ay "pinamamahalaan kami." Hindi iyon totoo. Pundasyon ang mga receipt. Ang pamamahala ay ang sistemang itinatayo mo sa ibabaw nito.

## Pag-uugnay ng Lagda ng Tagapag-apruba sa Eksaktong Pagkilos

Karapat-dapat sa sarili nitong seksiyon ang item 3 sa itaas: sinasabi ng receipt ng pagkilos na "nilagdaan ng key na ito ang content na ito," hindi kailanman na "pinahintulutan ito ng isang tao." Para sa mga pagkilos na may mataas na panganib (mga refund, pagtanggal, paglilipat ng pera), maaaring iugnay ng hiwalay na lagda ng tagapag-apruba ang eksaktong pagkilos. Magkahiwalay na responsibilidad pa rin ang pag-uugnay ng key na iyon sa isang tao at pagsuri kung naroon ang tao.

Nagdaragdag ang kasunod na notebook `code_samples/human-authorization-receipts.ipynb` ng pangalawang uri ng receipt, `human.approval.v1`, na gumagamit ng kaparehong hugis ng envelope ng mga receipt sa aralin (isang typed na payload na nilagdaan ng Ed25519 sa ibabaw ng mga canonical byte nito mula sa JCS, habang ang `signature` object ay nasa labas ng mga pinirmang byte). Nilalagdaan ng key ng tagapag-apruba ang **buong canonical na pagkilos at ang digest nito**; nilalagdaan naman ng key ng agent ang pahayag na nagdadala ng **parehong digest ng pagkilos** at `parent_approval_ref`, ang `receipt_hash` ng pag-apruba, kapareho ng kumbensiyong ginamit sa `previous_receipt_hash` sa chain na binuo mo sa itaas. Isang `verify_chain` ang sumusuri sa dalawang artifact gamit ang **magkakahiwalay na naka-pin na key registry** (mga key ng tagapag-apruba kumpara sa mga key ng agent), kaya iisa ang code path ngunit hindi kailanman iisa ang mga awtoridad.

Maingat na paglalahad sa katangiang nakukuha rito: *nilagdaan ng naka-pin na key ng tagapag-apruba ang eksaktong
pagkilos na ito, at nilagdaan kalaunan ng key ng agent ang pahayag na may dalang parehong digest ng pagkilos.*
Kapaki-pakinabang na ebidensiya ito, ngunit hindi ito patunay sa sarili nito na naipatupad ang pagkilos. Upang
makontrol ang pagpapatupad, kailangan ding ireserba at gamitin nang isang beses ang eksaktong pag-apruba sa
hangganan ng aktuwal na executor; dapat manatiling hindi tiyak ang mga hindi alam na resulta mula sa provider sa halip na
bulag na muling subukan. Sinusubok ng mga refusal fixture ng notebook ang layer ng receipt-chain:

- pakikialam, confused deputy, mga palsipikadong key sa alinmang panig, at maling input;
- **lipas na awtoridad**: lagdang pumapasa pa rin sa verification ngunit tinanggihan dahil nagbago ang bersiyon ng patakaran, inalis na ang key ng tagapag-apruba sa naka-pin na registry, o nag-expire na ang pag-apruba bago ang ibinigay na oras ng verification;
- **pagpapalit ng digest**: wastong nilagdaang receipt ng pagkilos na tumutukoy sa isang *totoong* pag-apruba na nag-uugnay sa isang *naiiba* na canonical na pagkilos.

Tinatanggihan ang bawat pagkabigo sa pamamagitan ng natatanging dahilan, kaya malalaman ng auditor na nagbabasa ng pagtanggi kung naluma ang awtoridad o nagbago ang sinasabing pagkilos. Read-only at nauulit ang verification: hindi nito ginagamit ang pag-apruba o tinatawag ang provider. Kailangan ng hiwalay na executor ang matibay at atomikong proteksiyon laban sa replay at tahasang mga resultang tagumpay, pagkabigo, at hindi matiyak. Komposisyong pang-edukasyon na tinukoy ng araling ito ang receipt para sa pag-apruba ng tao, hindi uri ng receipt na tinukoy ng `draft-farley-acta-signed-receipts`.

## Mga Sanggunian sa Produksyon

Sadyang napakapayak ng Python code sa araling ito para mabasa mo ang bawat linya at maintindihan nang eksakto kung ano ang nangyayari. Sa production, mayroon kang dalawang opsyon:

1. **Direktang gumamit ng mga cryptographic primitive.** Sapat na para sa maraming gamit ang 50 linya na nakita mo sa itaas. Ang PyNaCl (Ed25519) at ang `jcs` package (canonical JSON) ay mga library na mahusay na pinananatili at na-audit.

2. **Gumamit ng production receipt library.** May ilang open-source na proyekto na nagpapatupad ng kaparehong pattern at nagdaragdag ng mga feature (pag-ikot ng key, batch verification, pamamahagi ng JWK Set, integrasyon sa mga policy engine):
   - Ginagamit ng signing pipeline ang mga kumbensiyon ng JCS at signature-scope mula sa isang hiwalay na IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), rebisyon 02). Naiiba ang payak na pang-edukasyong receipt sa araling ito sa `{payload, signature}` envelope ng draft at hindi ito inilalahad bilang implementasyong sumusunod dito. Naglalathala ang draft ng isang pinagsasaluhang conformance suite ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) para sa mga implementasyong nagta-target sa wire format nito.
   - Pinagsasama ng Microsoft Agent Governance Toolkit ang mga receipt at mga pasya ng policy na nakabatay sa Cedar; tingnan ang Tutorial 33 sa repositoryong iyon para sa kumpletong halimbawa.
   - Ang `protect-mcp` (npm) at `@veritasacta/verify` (npm) packages ay nagbibigay ng implementasyong nakabatay sa Node para sa paglagda ng receipt at offline na verification, na nilayong bumalot sa anumang MCP server ng audit trail na nagpapakita ng pakikialam, kabilang ang daloy na nakabinbin para sa co-sign kung saan naglalabas ng approval receipt na nakatali sa digest ng aksiyon ang isang naka-pause na aksiyon (na sinusuportahan ng WebAuthn sa desktop flow), ang kaparehong pattern ng approval receipt gaya ng nasa human-authorization notebook sa itaas.
   - Ang **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) ay nagbibigay ng kaparehong pattern ng paglagda gamit ang Ed25519 + JCS sa Python, na may integrasyon sa LangChain at CrewAI, kabilang ang mga inilathalang cross-validation test vector at mapping para sa pagsunod na iniambag sa pamamagitan ng [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** ay nagbibigay ng komplementaryong layer para sa pagpapatupad ng eksaktong aksiyon: mga approval receipt na mabe-verify offline, awtoridad na naka-pin sa WebAuthn o quorum, minsanang paggamit sa hangganan ng executor, at tahasang landas para sa hindi tiyak na resulta. Itinuturing ng mga framework adapter nito ang receipt bilang kinakailangang ebidensiya, hindi bilang patunay na naganap ang isang panlabas na epekto.

Katulad ng pagpili kung gagawa ka ng sarili mong JWT library o gagamit ng nasubukan na, makatuwiran ang dalawang opsyon: nakakatipid ng oras at nagpapaliit ng saklaw ng pag-audit ang library; pinipilit ka namang unawain ng paggawa mula sa simula ang bawat primitive. Itinuturo ng araling ito ang paggawa mula sa simula para magkaroon ka ng pundasyon para sa alinmang pagpili.

## Pagsusuri sa Kaalaman

Subukan ang iyong pagkaunawa bago magpatuloy sa pagsasanay.

**1. Nilagdaan ang receipt gamit ang pribadong Ed25519 key ng agent. Pampublikong key lamang ang hawak ng auditor. Mabe-verify ba ng auditor ang receipt offline?**

<details>
<summary>Sagot</summary>

Oo, pampublikong key at nilagdaang mga byte lamang ang kailangan para sa cryptographic verification. Kailangan pa ring kunin at i-pin ng
auditor ang tinatanggap na pampublikong key nang hiwalay sa receipt.
Hindi na kailangan ng network call kapag naitatag na ang konfigurasyon ng tiwalang iyon.
</details>

**2. Binabago ng isang attacker ang `policy_id` field ng isang receipt para palabasing pinamamahalaan ito ng mas maluwag na policy. Nilagdaan ang orihinal na payload. Ano ang mangyayari sa verification?**

<details>
<summary>Sagot</summary>

Bumabagsak ang verification. Kinuwenta ang lagda batay sa mga canonical byte ng orihinal na payload; binabago ng pagbabago sa alinmang field ng payload ang mga byte na iyon kaya nagiging di-wasto ang lagda. Kakailanganin ng attacker ang pribadong key para gumawa ng panibagong wastong lagda, pero wala siya nito.
</details>

**3. Bakit may kasamang `tool_args_hash` at `result_hash` ang receipt sa halip na ang mga raw argument at resulta?**

<details>
<summary>Sagot</summary>

Dalawang dahilan. Una, maaaring kailanganing i-archive o ipadala ang receipt sa mga kapaligirang may problema ang paglalantad ng hilaw na nilalaman (PII, datos ng negosyo) na ito. Pinananatili ng hashing na maliit ang receipt at pribado ang nilalaman; vine-verify ng auditor na tumutugma ang hash sa hiwalay na nakaimbak na kopya ng aktuwal na nilalaman. Ikalawa, may takdang laki ang mga hash; limitado ang laki ng receipt na gumagamit ng mga hash gaano man kalaki ang mga input at output.
</details>

**4. Iniuugnay ng field na `previous_receipt_hash` ito?**

<details>
<summary>ang bawat receipt sa nauna rito. Kung palihim na buburahin ng attacker ang isang receipt sa gitna ng chain, ano ang magiging di-wasto</summary>

Sagot `previous_receipt_hash` Ang lahat ng receipt na kasunod ng binura. Hindi na tutugma ang mga (field ng mga iyon sa aktuwal na chain)dahil wala na ang receipt na tinutukoy ng mga iyon, o nakaturo na ngayon ang chain sa ibang naunang receipt. Para maitago ang pagbura, kakailanganing muling lagdaan ng attacker ang lahat ng kasunod na receipt, na nangangailangan ng pribadong key ng issuer. Mabibigo ang muling paglagda gamit ang ibang key kapag sinuri ito gamit ang key ng issuer.
</details>

**5. Matagumpay na na-verify ang isang receipt. Pinatutunayan ba nito na tama, wasto, o sumusunod sa policy ang aksiyon ng agent?**

<details>
<summary>Sagot</summary>

Hindi. Sa ilalim ng naka-pin na key at konteksto ng chain, pinatutunayan ng wastong receipt ang pagtatalaga ng lagda,
integridad ng nilalaman, at ugnayan sa ipinakitang naunang receipt. HINDI nito pinatutunayang
tama o naisagawa ang aksiyon, nasuri ang policy, mapagkakatiwalaan ang timestamp,
o kumpleto ang hanay ng mga tala. Ito ang pinakamahalagang hangganan sa araling ito.
</details>

## Pagsasanay

Buksan ang `code_samples/18-signed-receipts.ipynb` at kumpletuhin ang lahat ng apat na seksiyon:

1. **Seksyon 1**: Lagdaan ang una mong receipt at i-verify ito.
2. **Seksyon 2**: Pakialaman ang receipt at obserbahan kung paano bumabagsak ang verification.
3. **Seksyon 3**: Bumuo ng chain na may tatlong receipt at i-verify ang integridad ng chain.
4. **Seksyon 4**: Ilapat ang pattern sa isang agent na binuo gamit ang Microsoft Agent Framework: balutan ng paglagda ng receipt ang isang tool call, pagkatapos ay i-verify ang receipt nang hiwalay.

**Dagdag na hamon 1:** palawakin ang schema ng receipt gamit ang karagdagang field na ikaw ang pipili (halimbawa, request ID para sa pagsubaybay), i-update ang lohika ng canonical signing para maisama ito, at tiyaking matagumpay pa ring nagagamit ang receipt sa round-trip verification. Pagkatapos, baguhin ang field matapos itong lagdaan at tiyaking bumabagsak ang verification. Mapipilitan kang unawain kung paano nakaaambag sa lagda ang bawat byte ng canonical encoding.

**Dagdag na hamon 2:** Gumawa ng SHA-256 hash mula sa dalawang receipt mo (pagsamahin ang mga canonical byte ng mga ito sa isang deterministikong pagkakasunod-sunod) at ilagay ang resultang digest bilang bagong field sa ikatlong receipt bago ito lagdaan. Tiyaking matagumpay pa ring nagagamit sa round-trip ang tatlong receipt. Nakabuo ka lang ng isang hakbang na patunay ng pagsasama: maaaring patunayan ng sinumang may hawak ng ikatlong receipt na umiiral ang unang dalawa noong nilagdaan ito, nang hindi inilalantad ang nilalaman ng mga iyon. Ito ang pattern na ginagamit sa malakihang selective-disclosure receipt (Mga Merkle commitment, RFC 6962).

## Konklusyon

Nagbibigay ang mga cryptographic receipt sa mga AI agent ng audit trail na:

- **Mabe-verify nang hiwalay batay sa naka-pin na tiwala**: maaaring mag-verify nang walang pagdepende sa serbisyo ang partidong may mga tinatanggap na pampublikong key at nilagdaang byte.
- **Nagpapakita ng pakikialam**: pinawawalang-bisa ng anumang pagbabago ang lagda.
- **Naililipat**: maliit na JSON file ang receipt; maaari itong i-archive, ipadala, at i-verify saanman.
- **Nakaayon sa mga pamantayan**: binuo gamit ang Ed25519 (RFC 8032), JCS (RFC 8785), at SHA-256, na pawang malawakang ginagamit na mga primitive.

Hindi pamalit ang mga ito sa pag-validate ng input, pagpapatupad ng policy, pag-apruba ng executor,
ebidensiya ng resulta, mga kontrol sa pagiging kumpleto, o imprastraktura ng pagkakakilanlan. Pundasyon ang mga ito
para sa mga layer na iyon. Sa mga workflow na kinokontrol ng regulasyon o may maraming organisasyon, ginagawang malayang masusuri ng mga receipt ang mga partikular na pahayag ng
issuer batay sa sariling konfigurasyon ng tiwala ng auditor.

Ang pinakamahalagang aral: pinatutunayan ng mga receipt na nilagdaan ng isang partikular na key ang partikular na
nilalaman. Pahayag ito ng lumagda ang nakalakip na timestamp maliban kung hiwalay itong pinagtibay sa oras. Hindi
pinatutunayan ng receipt na totoo ang nilalaman nito, naisagawa ang isang aksiyon, o kumpleto ang
hanay ng mga tala. Mahigpit na tandaan ang mga pagkakaibang ito.

## Checklist para sa Production

Kapag handa ka nang lumipat mula sa araling ito tungo sa pag-deploy ng mga agent na nilagdaan ng receipt sa tunay na kapaligiran:

- [ ] **Ilipat sa labas ng laptop ng developer ang signing key.** Gumamit ng Azure Key Vault, AWS KMS, o hardware security module. Hindi dapat kailanman mapunta sa source control o naka-plain text sa mga makina ng application ang pribadong key na lumalagda sa mga receipt mo.
- [ ] **Itatag ang tiwala sa key ng verifier.** I-publish ang mga key sa pamamagitan ng JWK Set o registry, pagkatapos ay ipa-pin sa mga umaasa rito ang tinatanggap na pagkakakilanlan ng issuer, hanay ng key, at policy sa pag-ikot ng key sa labas ng mga indibidwal na receipt. Hindi trust anchor ang key na nasa loob lamang ng receipt.
- [ ] **I-angkla sa panlabas na sistema ang chain.** Pana-panahong isulat ang pinakahuling hash ng ulo ng chain sa transparency log (Sigstore Rekor, awtoridad ng timestamp na RFC 3161, o pangalawang panloob na sistema) para makumpirma ng panlabas na partido na “umiral ang chain na ito sa panahong ito.”
- [ ] **Imbakín nang di-nababago ang mga receipt.** Imbakang blob na dagdag-lamang (Azure Storage na may mga policy sa immutability, AWS S3 Object Lock) upang pigilan ang isang tagaloob na baguhin muli ang kasaysayan sa layer ng imbakan.
- [ ] **Magpasya sa panahon ng pagpapanatili.** Nangangailangan ang maraming rehimen ng pagsunod sa regulasyon ng pagpapanatili nang maraming taon. Pagplanuhan ang paglaki ng mga receipt (bawat receipt ay ~500 byte; lumilikha ng ~1.8 GB kada taon).
- [ ] **Idokumento ang mga hindi saklaw ng receipt.** Pinatutunayan ng mga receipt ang pagtatalaga, integridad, at pagkakasunod-sunod. Dapat tahasang ilista sa runbook mo kung anu-anong karagdagang kontrol (pag-validate ng input, pagpapatupad ng policy, paglilimita ng rate, imprastraktura ng pagkakakilanlan) ang kaakibat ng mga receipt sa iyong pamamaraan ng pamamahala.

### May Iba Ka Pang Tanong Tungkol sa Pag-secure ng mga AI Agent?

Sumali sa [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) para makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa AI Agents.

## Higit Pa sa Araling Ito

Saklaw ng araling ito ang paglagda sa iisang receipt at mga pagkakasunod-sunod na pinagdurugtong ng hash. Maaaring pagsamahin ang mga kaparehong primitive upang makabuo ng ilang mas masulong na pattern na maaari mong makaharap habang pinauunlad mo ang pamamaraan ng pamamahala mo:

- **Selective disclosure.** Kapag magkakahiwalay na kino-commit ang mga field ng receipt (gamit ang istilong Merkle tree ng RFC 6962), maaari mong ilantad ang mga partikular na field sa mga partikular na auditor at patunayang hindi nagbago ang iba nang hindi inilalantad ang mga iyon. Kapaki-pakinabang ito kapag kailangang tumugon ang iisang receipt kapwa sa komprehensibong pag-audit (na nangangailangan ng pagiging kumpleto) at sa mga regulasyong nagpapaliit ng paggamit ng datos gaya ng GDPR (na nangangailangan na kaunti lamang ang makikita ng auditor).
- **Pagpapawalang-bisa ng receipt.** Kung makompromiso ang signing key, kailangan mo ng paraan para markahang hindi mapagkakatiwalaan ang lahat ng receipt na nilagdaan ng key na iyon simula sa isang partikular na panahon. Mga karaniwang pattern: maiikling-buhay na signing key kasama ng inilalathalang listahan ng pagpapawalang-bisa, o transparency log na may mga entry para sa pagpapawalang-bisa.
- **Bilateral / mga receipt na hinati ang lagda.** Hinahati ng ilang implementasyon ang nilagdaang payload sa mga bahagi bago ang pagpapatupad (`authorization_*`) at pagkatapos ng pagpapatupad (`result_*`) na may magkakahiwalay na lagda. Kapaki-pakinabang ito kapag magkaibang aktor o panahon ang gumawa sa pasya ng awtorisasyon at sa naobserbahang resulta. Idinadagdag ito sa ibabaw ng format ng receipt na itinuro sa araling ito.
- **Pagbubuo ng payload.** Tinatatakan ng receipt ang anumang mga byte na inilagay mo rito `result_hash`. Kadalasang mas mayaman ang mga payload sa tunay na mundo kaysa sa resulta ng iisang tool call: pangangatwiran bago ang pasya (hula ng modelo, mga opsyong isinaalang-alang, ebidensiya at pagiging kumpleto nito, antas ng panganib, hanay ng pananagutan, kinalabasan ng pagsusuri) ay maaaring ilagay lahat sa loob ng payload at selyuhan ng iisang receipt. Pinananatili nitong payak ang format ng receipt habang pinahihintulutang magbago ang mga schema ng payload ayon sa bawat larangan.
- **Conformance sa iba’t ibang implementasyon.** Nagkukumpara ng resulta sa mga pinagsasaluhang test vector ang maraming magkakahiwalay na implementasyon ng iisang format ng receipt (Python, TypeScript, Rust, Go) . Kung gagawa ka ng sarili mong implementasyon, kinukumpirma ng pag-validate nito gamit ang mga nailathalang vector ang pagiging tugma ng wire format.
- **Paglipat sa post-quantum.** Malawakang ginagamit ngayon ang Ed25519 ngunit hindi ito quantum-resistant. Hindi sapat ang `alg` label lamang para makalipat: kailangang tukuyin ng isang profile ang pag-encode ng ML-DSA key, mga canonical byte na nilagdaan, verification, policy ng umaasa rito, paglaban sa downgrade, at semantika ng transisyon. Planuhin at subukan ang transisyong may dalawang lagda gamit ang mga pinagsasaluhang vector bago magpahayag ng pagiging tugma.

## Mga Karagdagang Sanggunian

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Mga Nilagdaang Decision Receipt para sa Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsible AI para sa Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digital Signature Algorithm na Edwards-Curve (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Canonicalization Scheme (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (Pagbuo ng Merkle tree na ginagamit ng mga selective-disclosure receipt)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Mga Decision Receipt na Mabe-verify Offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Mga conformance test vector para sa iba’t ibang implementasyon</a> para sa format ng receipt na ginamit sa araling ito (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentasyon ng PyNaCl</a> (Ed25519 sa Python)

## Nakaraang Aralin

[Paglikha ng mga Lokal na AI Agent](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->