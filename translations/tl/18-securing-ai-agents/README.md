[Panoorin ang video ng aralin: Pag-secure sa mga AI Agent gamit ang mga Cryptographic Receipt](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Idadagdag ng Microsoft content team ang video ng aralin at thumbnail pagkatapos ng merge, alinsunod sa pattern ng aralin 14 / 15.)_

# Pag-secure sa mga AI Agent gamit ang mga Cryptographic Receipt

## Panimula

Tatalakayin sa araling ito ang:

- Bakit mahalaga ang mga audit trail para sa mga AI agent pagdating sa compliance, pag-debug, at tiwala.
- Ano ang cryptographic receipt at paano ito naiiba sa isang hindi nilagdaang linya ng log.
- Paano gumawa ng nilagdaang receipt para sa tawag ng isang agent sa tool gamit ang payak na Python.
- Paano beripikahin ang isang receipt offline at tuklasin ang pakikialam dito.
- Paano pagdugtungin ang mga receipt upang maputol ang pagkakadugtong kapag may inalis o inayos muli.
- Ano ang pinatutunayan ng mga receipt at ano ang tahasan nilang hindi pinatutunayan.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Tukuyin ang mga paraan ng pagkabigo na nagbibigay-katwiran sa paggamit ng cryptographic provenance para sa mga kilos ng agent.
- Gumawa ng Ed25519-signed receipt sa ibabaw ng isang canonical JSON payload.
- Malayang beripikahin ang isang receipt gamit lamang ang pampublikong key ng lumagda.
- Tumuklas ng pakikialam sa pamamagitan ng muling pagpapatakbo ng beripikasyon sa binagong receipt.
- Bumuo ng hanay ng mga receipt na magkakadugtong sa pamamagitan ng hash at ipaliwanag kung bakit mahalaga ang pagkakadugtong.
- Kilalanin ang hangganan sa pagitan ng pinatutunayan ng mga receipt (pag-uugnay sa lumagda, integridad, pagkakasunod-sunod) at hindi nila pinatutunayan (kawastuhan ng kilos, katatagan ng patakaran).

## Ang Problema: Audit Trail ng Iyong Agent

Isipin na nag-deploy ka ng AI agent para sa Contoso Travel. Binabasa ng agent ang mga kahilingan ng customer, tumatawag sa flights API para maghanap ng mga opsyon, at nagbu-book ng mga upuan para sa customer. Noong nakaraang quarter, nagproseso ang agent ng 50,000 booking.

Ngayon, dumating ang isang auditor. Nagtanong siya ng simpleng tanong: "Ipakita mo sa akin kung ano ang ginawa ng agent mo."

Ibinigay mo sa kanya ang iyong mga log file. Tiningnan niya ang mga ito at nagtanong ng mas mahirap na tanong: "Paano ko malalaman na hindi binago ang mga log na ito?"

Ito ang problema sa audit trail. Karamihan sa mga deployment ng agent ngayon ay umaasa sa:

- **Mga log ng application**: isinusulat mismo ng agent, at maaaring i-edit ng sinumang may access sa file system.
- **Mga serbisyo ng cloud logging**: natutukoy ang pakikialam sa antas ng platform, ngunit kung pinagkakatiwalaan lamang ng auditor ang operator ng platform.
- **Mga log ng transaksyon sa database**: angkop para sa mga pagbabago sa database ngunit hindi para sa mga arbitraryong tawag sa tool.

Wala sa mga ito ang makasasagot sa tanong ng auditor nang hindi hinihinging magtiwala siya sa isang tao (sa iyo, sa iyong cloud provider, o sa iyong vendor ng database). Para sa panloob na paggamit, madalas na katanggap-tanggap ang pagtitiwalang iyon. Para sa mga workload na saklaw ng regulasyon (pananalapi, pangangalagang pangkalusugan, anumang saklaw ng EU AI Act), hindi ito katanggap-tanggap.

Nililimitahan ng mga cryptographic receipt ang problemang ito sa pamamagitan ng paggawa ng nilagdaang pahayag na malayang
mabeberipika. Kailangan pa rin ng auditor ng dahilan mula sa labas ng pahayag para pagkatiwalaan ang signing key at
ang component na gumawa ng pahayag. Pinatutunayan ng naka-embed na key ang pagiging konsistente ng pahayag,
hindi ang pagkakakilanlan ng nagbigay o kung saan ipinatupad ang pagpapatupad.

## Ano ang Cryptographic Receipt?

Ang receipt ay isang JSON object na nagtatala ng ginawa ng isang agent, na nilagdaan gamit ang digital signature.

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

1. **Ang lagda**. Nilalagdaan ang receipt ng gateway ng agent gamit ang pribadong key na Ed25519. Maaaring beripikahin ng sinumang may katumbas na pampublikong key ang lagda offline. Dapat i-pin ng umaasang partido ang key na iyon o kunin ito mula sa isang pinagkakatiwalaang registry sa labas ng receipt. Pinawawalang-bisa ng pakikialam sa anumang nilagdaang field ang lagda.

2. **Canonical encoding**. Bago lagdaan, sini-serialize ang receipt gamit ang JSON Canonicalization Scheme (JCS, RFC 8785). Tinitiyak nito na ang dalawang implementasyong gumagawa ng magkaparehong lohikal na receipt ay maglalabas ng byte-identical na output. Kung walang canonicalization, maglalabas ng magkakaibang lagda ang iba’t ibang JSON serializer para sa iisang nilalaman.

3. **Pagkakadugtong ng hash**. Iniuugnay ng field na `previous_receipt_hash` ang bawat receipt sa nauna rito. Napuputol ang ipinakitang pagkakasunod-sunod kapag inalis o inayos muli ang isang receipt. Para matukoy ang pagputol o muling pagsulat na kontrolado ng lumagda, kailangan din ng naka-pin na kasalukuyang dulo ng chain, checkpoint na hiwalay na nasaksihan, o commitment sa isang napatotohanang saradong populasyon.

Magkakasama, nagbibigay ang mga katangiang ito ng tatlong garantiya:

- **Pag-uugnay sa isang key**: nilagdaan ng key na ito ang nilalamang ito. Kailangan ng pinagkakatiwalaang pag-uugnay sa key para matukoy ang organisasyon o tao.
- **Integridad**: hindi nagbago ang nilalaman mula nang lagdaan ito.
- **Pagkakasunod-sunod sa loob ng beripikadong hanay**: iniuugnay ng receipt na ito ang sarili nito sa nauunang receipt na iyon.

## Paggawa ng Receipt sa Python

Hindi mo kailangan ng espesyal na library para gumawa ng receipt. Malawakang magagamit ang mga cryptographic primitive at ilang dosenang linya lang ng Python ang kailangan para sa lohika nito.

Ipinapakita nang sunod-sunod ng mga hands-on na pagsasanay sa `code_samples/18-signed-receipts.ipynb` ang buong daloy. Itinatala ng kontroladong-pinagmulan na `code_samples/18-signed-receipts.execution-receipt.json` ang eksaktong hash ng notebook, kapaligiran ng Python, bilang ng cell, at mga pagsusuri mula sa pinakahuling malinis na pagpapatakbo, nang hindi binabago ang mga naka-save na output ng aralin. Narito ang buod na bersyon:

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

Iyan ang buong pipeline ng paglalagda. Ipinapakita nang sunod-sunod ng mga pagsasanay sa notebook ang bawat hakbang.

## Pagberipika ng Receipt at Pagtuklas ng Pakikialam

Kabaligtaran ng operasyon ang beripikasyon:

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

Tumatanggap ang function na ito ng receipt at pampublikong key ng nagbigay, at nagbabalik ng `True` kung wasto ang lagda at `False` kung hindi, kabilang na kapag mali ang pagkakabuo ng input. Walang tawag sa network at walang serbisyo ng beripikasyon: kapag hawak mo na ang key ng nagbigay, ganap na lokal at offline ang beripikasyon. Ang kailangan pa rin nito ay ang key na iyon, na dapat makuha sa ibang lugar at hindi mula sa receipt mismo.

Para makita kung paano gumagana ang pagtuklas ng pakikialam, ipinapakita ng notebook ang:

1. Paggawa ng wastong receipt at pagkumpirmang napapatunayan ito.
2. Pagbabago sa isang byte ng field na `tool_args_hash`.
3. Muling pagpapatakbo ng beripikasyon at pagkakita sa pagkabigo nito.
4. Muling pakikialam, ngunit sa pagkakataong ito ay muling paglagda gamit ang key na ginawa ng umaatake at pag-embed sa key na iyon sa receipt.

Ang hakbang 4 ang dapat pag-isipan nang mabuti. Konsistente ang receipt na iyon sa sarili nito: tunay ang lagda nito para sa nilalaman at key na dala nito, kaya napapatunayan ito gamit ang key na nasa loob nito. Mabibigo lamang ito kapag sinuri gamit ang totoong key ng nagbigay. Nahuhuli sa mga hakbang 2 at 3 ang umaatakeng hindi nag-abala na muling lumagda; nahuhuli naman sa hakbang 4 ang umatakeng gumawa nito.

Ito ang praktikal na pagpapakita na natutukoy ang pakikialam sa mga receipt: sinisira ng anumang pagbabago sa nilagdaang field ang lagda, basta’t ibeberipika mo ito gamit ang key na hindi ibinigay ng umaatake. Nasa labas ng mga nilagdaang byte ang mismong object na `signature`, kaya kailangang manggaling sa ibang lugar at hindi sa receipt ang key na gagamitin mo sa beripikasyon.

## Pagdudugtong ng mga Receipt para sa mga Multi-Step na Agent

Isang kilos ang pinoprotektahan ng iisang nilagdaang receipt. Isang pagkakasunod-sunod naman ang pinoprotektahan ng hanay ng mga receipt.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Itinatala ng bawat receipt ang hash ng naunang receipt. Para palihim na alisin ang receipt 2, kailangang gawin ng umaatake ang alinman sa mga sumusunod:

- Baguhin ang field na `previous_receipt_hash` ng receipt 3 (masisira ang lagda ng receipt 3), O
- Pekein ang bagong lagda sa binagong receipt 3 (nangangailangan ng pribadong key ng agent).

Kung nasa hardware key vault ang pribadong key at sinusuri ng mga verifier ang bawat receipt gamit ang pampublikong key ng nagbigay na nakuha nang hiwalay (isang inilathalang JWK Set o naka-pin na value ng config), hindi magagawa ang alinman sa mga pag-atakeng ito nang hindi natutuklasan. Hindi sapat ang paglalathala ng key sa loob ng bawat receipt: maaaring muling lumagda ang umaatake gamit ang sarili niyang key at i-embed iyon sa halip, na siyang fixture na `04_resigned_receipt.json`.

Ipinapakita ng notebook ang:

1. Pagbuo ng hanay ng tatlong receipt.
2. Pagberipika na tumutugma ang `previous_receipt_hash` ng bawat receipt sa aktuwal na hash ng naunang receipt.
3. Pakikialam sa isang receipt sa gitna at pagkakita kung saan mismo napuputol ang pagkakadugtong.

Ganito ka makakagawa ng audit trail na mabeberipika ng isang panlabas na auditor gamit ang sarili nitong
mga naka-pin na key ng nagbigay at checkpoint ng chain, nang hindi pinagkakatiwalaan ang nababagong imbakan ng log mo.

## Ano ang Pinatutunayan ng mga Receipt (at Ano ang Hindi Nila Pinatutunayan)

Ito ang pinakamahalagang seksyon ng araling ito. Makapangyarihan ang mga receipt, ngunit may hangganan ang kapangyarihan ng mga ito.

**Tatlong bagay ang pinatutunayan ng mga receipt:**

1. **Pag-uugnay sa lumagda**: nilagdaan ng isang partikular na key ang isang partikular na payload.
2. **Integridad**: hindi nagbago ang payload mula nang lagdaan ito.
3. **Pagkakasunod-sunod sa loob ng ipinakita at beripikadong hanay**: iniuugnay ng receipt na ito ang sarili nito sa nauunang receipt na iyon.

**HINDI pinatutunayan ng mga receipt ang:**

1. **Kawastuhan**: na tama ang ginawa ng agent. Malinis ding malalagdaan ang isang maling sagot gaya ng tamang sagot.
2. **Pagsunod sa patakaran**: na aktuwal na sinuri ang patakarang tinutukoy sa `policy_id`, o na papayagan sana nito ang kilos na ito kung sinuri man ito. Itinatala ng receipt ang ipinahayag na ginawa, hindi ang aktuwal na ipinatupad.
3. **Pagkakakilanlang higit pa sa key**: sinasabi ng receipt na "nilagdaan ng key na ito ang nilalamang ito." Hindi nito sinasabing "pinahintulutan ito ng taong ito." Kailangan ng hiwalay na imprastraktura ng pagkakakilanlan (isang direktoryo, registry ng pampublikong key, atbp.) para maiugnay ang key sa isang tao o organisasyon.
4. **Pagiging totoo ng mga input**: kung makatanggap ang agent ng minanipulang prompt at kumilos batay rito, tapat na itinatala ng receipt ang kilos na iyon. Kasunod ng pagpapatunay ng input ang mga receipt; hindi kapalit ng pagpapatunay ang mga ito.
5. **Pagpapatupad o epekto sa totoong mundo**: itinatala ng receipt pagkatapos ng tawag ang sinasabi ng nagbigay na nangyari. Para mapatunayan ang pagtanggap o mapagkasundo ang isang panlabas na epekto, kailangan ng ebidensiya mula sa mismong executor o hangganan ng provider.
6. **Pagiging kumpleto**: maaaring mangahulugan ang kawalan ng receipt na hinarang, hindi isinama, nawala, o hindi na-instrument. Nagiging ebidensiya lamang ang kawalan sa loob ng isang napatotohanang saradong populasyon.
7. **Pinagkakatiwalaang oras**: pinatutunayan ng nilagdaang timestamp na dala ng lumagda ang value na iyon, hindi na tama ang value. Nangangailangan ng hiwalay na awtoridad sa oras o nasaksihang checkpoint ang pinagkakatiwalaang oras.

**Hindi ang key na nasa receipt ang key na gagamitin mo sa beripikasyon.** Bunga ito ng punto 3, at dito kailangang maapektuhan ng pagkakaibang ito ang code mo, hindi lang ang pag-unawa mo. Nasa halimbawang nasa itaas ang `public_key` para kumpleto ang halimbawa. Hindi ito dapat pagkatiwalaan kailanman ng verifier. Maaaring kumuha ang sinuman ng receipt, baguhin ito, lagdaan gamit ang key na ginawa niya, at i-embed ang key na iyon; ganap na mapapatunayan ang resulta gamit ang sarili nitong key. Iyan ang fixture na `04_resigned_receipt.json` sa `sample_receipts/`, at kaya kinukuha ng `verify_receipt` sa itaas ang key bilang argumento sa halip na basahin ito mula sa receipt. Kunin nang hiwalay ang key ng nagbigay, mula sa JWK Set sa Production Checklist sa ibaba o sa ibang anchor na na-pin mo nang maaga, at gamitin iyon sa beripikasyon. Pinatutunayan lamang ng lagdang sinuri gamit ang key na dumating sa parehong sobre na konsistente ang sobre sa sarili nito.

Mahalaga ang hangganang ito sa dalawang dahilan:

- Ipinakikita nito kung saan kapaki-pakinabang ang mga receipt: ginagawa nitong auditable at natutukoy ang pakikialam sa gawi ng agent, kahit sa pagitan ng mga organisasyon.
- Ipinakikita nito kung anong mga karagdagang layer ang kailangan mo pa rin: pagpapatunay ng input (Aralin 6), pagpapatupad ng patakaran (maikling tatalakayin sa ibaba), at imprastraktura ng pagkakakilanlan (hindi saklaw ng araling ito).

Karaniwang pagkakamali ang isipin na nangangahulugan ang "mayroon kaming mga receipt" na "mayroon kaming pamamahala." Hindi ganoon. Pundasyon ang mga receipt. Ang pamamahala ang sistemang itinatayo mo sa ibabaw nito.

## Pag-uugnay ng Lagda ng Tagapag-apruba sa Eksaktong Kilos

Karapat-dapat sa sarili nitong seksyon ang item 3 sa itaas: sinasabi ng receipt ng kilos na "nilagdaan ng key na ito ang nilalamang ito," at hindi kailanman na "pinahintulutan ito ng isang tao." Para sa mga kilos na may mataas na panganib (mga refund, pagtanggal, wire transfer), maaaring iugnay ng hiwalay na lagda ng tagapag-apruba ang eksaktong kilos. Nananatiling magkahiwalay na pananagutan ang pag-uugnay ng key na iyon sa isang tao at pagsuri kung naroon ang tao.

Nagdaragdag ang kasunod na notebook na `code_samples/human-authorization-receipts.ipynb` ng ikalawang uri ng receipt, ang `human.approval.v1`, na kapareho ang anyo ng sobre sa mga receipt ng aralin (isang typed payload na nilagdaan ng Ed25519 sa ibabaw ng canonical JCS bytes nito, kung saan nasa labas ng mga nilagdaang byte ang object na `signature`). Nilalagdaan ng key ng tagapag-apruba ang **buong canonical na kilos at digest nito**; nilalagdaan naman ng key ng agent ang isang pahayag na nagdadala ng **parehong digest ng kilos** at ng isang `parent_approval_ref`, ang `receipt_hash` ng pag-apruba, na kapareho ng kumbensiyong `previous_receipt_hash` sa chain na binuo mo sa itaas. Sinusuri ng iisang `verify_chain` ang dalawang artifact gamit ang **magkakahiwalay na naka-pin na registry ng key** (mga key ng tagapag-apruba laban sa mga key ng agent), kaya iisa ang code path ngunit hindi kailanman magkapareho ang mga awtoridad.

Maingat na ilahad ang katangiang ibinibigay nito: *nilagdaan ng naka-pin na key ng tagapag-apruba ang eksaktong
kilos na ito, at nilagdaan kalaunan ng key ng agent ang pahayag na nagdadala ng parehong digest ng kilos.*
Kapaki-pakinabang na ebidensiya ito, ngunit hindi nito mismo pinatutunayan na naipatupad ang kilos. Para
makontrol ang pagpapatupad, dapat ding ireserba at gamitin nang isang beses lamang ang eksaktong pag-apruba sa
hangganan ng aktuwal na executor; dapat manatiling hindi tiyak ang mga hindi tiyak na resulta mula sa provider sa halip na
basta ulitin ang mga ito. Sinusubok ng mga refusal fixture ng notebook ang layer ng receipt-chain:

- pakikialam, nalilitong deputy, mga pekeng key sa alinmang panig, at maling pagkakabuo ng input;
- **lipas na awtoridad**: lagdang napapatunayan pa rin ngunit tinatanggihan pa rin dahil nagbago ang bersyon ng patakaran, inalis na ang key ng tagapag-apruba sa naka-pin na registry, o nag-expire ang pag-apruba bago ang ibinigay na oras ng beripikasyon;
- **pagpapalit ng digest**: isang wastong nilagdaang receipt ng kilos na tumutukoy sa isang *totoong* pag-apruba na nagbibigkis sa *ibang* canonical na kilos.

Tumatanggi ang bawat pagkabigo sa pamamagitan ng natatanging dahilan, kaya matutukoy ng auditor na nagbabasa ng pagtanggi kung nalipasan na ng panahon ang awtoridad o kung nagbago ang inaangking kilos. Read-only at nauulit ang beripikasyon: hindi nito ginagamit ang pag-apruba o tinatawag ang provider. Kailangan ng hiwalay na executor ng matibay at atomic na proteksiyon laban sa muling paggamit at tahasang resulta para sa tagumpay, pagkabigo, at kawalan ng katiyakan. Komposisyong pang-edukasyon na itinatakda ng araling ito ang receipt ng pag-apruba ng tao, hindi uri ng receipt na itinakda ng `draft-farley-acta-signed-receipts`.

## Mga Sanggunian para sa Produksiyon

Sadyang minimal ang Python code sa araling ito para mabasa mo ang bawat linya at maunawaan nang eksakto kung ano ang nangyayari. Sa production, mayroon kang dalawang pagpipilian:

1. **Direktang bumuo batay sa mga cryptographic primitive.** Sapat na para sa maraming gamit ang 50 linyang nakita mo sa itaas. Mga libraryong maayos na pinananatili at na-audit ang PyNaCl (Ed25519) at ang package na `jcs` (canonical JSON).

2. **Gumamit ng production receipt library.** May ilang open-source na proyekto na nagpapatupad ng kaparehong pattern na may mga karagdagang feature (pag-ikot ng key, batch verification, pamamahagi ng JWK Set, integrasyon sa mga policy engine):
   - Ginagamit ng signing pipeline ang mga kumbensiyon ng JCS at signature-scope sa isang independiyenteng IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revision 02). Naiiba ang flat educational receipt sa araling ito sa `{payload, signature}` envelope ng draft at hindi ito inilalahad bilang isang implementasyong sumusunod sa pamantayan. Naglalathala ang draft ng shared conformance suite ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) para sa mga implementasyong nagta-target sa wire format nito.
   - Pinagsasama ng Microsoft Agent Governance Toolkit ang mga receipt at mga pasyang batay sa Cedar; tingnan ang Tutorial 33 sa repositoryong iyon para sa isang end-to-end na halimbawa.
   - Nagbibigay ang mga package na `protect-mcp` (npm) at `@veritasacta/verify` (npm) ng Node-based na implementasyon ng receipt signing at offline verification, na nilayong pambalot sa anumang MCP server gamit ang audit trail na nagpapakita ng pakikialam, kabilang ang daloy na nakabinbin para sa co-sign kung saan naglalabas ang naka-pause na aksiyon ng approval receipt na nakatali sa action digest (sinusuportahan ng WebAuthn sa desktop flow)—kaparehong pattern ng approval receipt na nasa human-authorization notebook sa itaas.
   - Nagbibigay ang **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) ng kaparehong pattern ng Ed25519 + JCS signing sa Python, na may mga integrasyon sa LangChain at CrewAI, kabilang ang mga inilathalang cross-validation test vector at compliance mapping na iniambag sa pamamagitan ng [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - Nagbibigay ang **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** ng komplementaryong layer para sa pagpapatupad ng eksaktong aksiyon: mga approval receipt na mabe-verify offline, nakapin na awtoridad ng WebAuthn o quorum, minsanang paggamit sa hangganan ng executor, at tahasang landas para sa hindi tiyak na kinalabasan. Itinuturing ng mga framework adapter nito na kinakailangang ebidensiya ang isang receipt, sa halip na patunay na naganap ang isang panlabas na epekto.

Katulad ng pagpili sa pagitan ng paggawa ng sarili mong JWT library at paggamit ng nasubukan na, ang pagpili sa pagitan ng pagbuo ng sarili mong solusyon at paggamit ng library ay kapwa makatuwiran; nakatitipid ng oras at nagpapaliit ng saklaw ng audit ang library; pinipilit ka naman ng paraang mula sa simula na maunawaan ang bawat primitive. Itinuturo ng araling ito ang paraang mula sa simula para magkaroon ka ng pundasyon para sa alinmang pagpipilian.

## Pagsusuri ng Kaalaman

Subukan ang iyong pagkaunawa bago magpatuloy sa pagsasanay.

**1. Nilagdaan ang isang receipt gamit ang pribadong Ed25519 key ng agent. Pampublikong key lang ang hawak ng auditor. Maaari ba niyang i-verify ang receipt offline?**

<details>
<summary>Sagot</summary>

Oo, pampublikong key at mga nilagdaang byte lang ang kailangan para sa cryptographic verification. Kailangan pa ring
kunin at i-pin ng auditor ang tinatanggap na pampublikong key nang hiwalay sa receipt.
Hindi na kailangan ng network call kapag naitatag na ang configuration ng tiwalang iyon.
</details>

**2. Binabago ng isang umaatake ang field na `policy_id` ng receipt para palabasing pinamahalaan ito ng mas maluwag na policy. Ang orihinal na payload ang nilagdaan. Ano ang mangyayari sa verification?**

<details>
<summary>Sagot</summary>

Mabibigo ang verification. Kinuwenta ang signature batay sa mga canonical byte ng orihinal na payload; binabago ng pagbabago sa anumang field ng payload ang mga byte na iyon, kaya nagiging invalid ang signature. Kakailanganin ng umaatake ang pribadong key para makagawa ng bagong valid na signature, at wala nito ang umaatake.
</details>

**3. Bakit may `tool_args_hash` at `result_hash` ang receipt sa halip na ang mga raw argument at resulta?**

<details>
<summary>Sagot</summary>

Dalawang dahilan. Una, maaaring kailangang i-archive o ipadala ang receipt sa mga kapaligirang problema ang paglalantad ng raw na nilalaman (PII, datos ng negosyo). Pinananatiling maliit ng hashing ang receipt at pribado ang nilalaman; bine-verify ng auditor na tumutugma ang hash sa hiwalay na nakaimbak na kopya ng aktuwal na nilalaman. Ikalawa, nakapirmi ang laki ng mga hash; may takdang laki ang receipt na gumagamit ng mga hash, gaano man kalaki ang mga input at output.
</details>

**4. Iniuugnay ng field na `previous_receipt_hash` ang bawat receipt sa nauna rito. Kung palihim na magtatanggal ang umaatake ng isang receipt sa gitna ng chain, ano ang magiging invalid?**

<details>
<summary>Sagot</summary>

Lahat ng receipt na sumunod sa tinanggal. Hindi na tutugma ang mga field nilang `previous_receipt_hash` sa aktuwal na chain (dahil wala na ang receipt na tinukoy ng mga ito, o iba na ang naunang receipt na tinutukoy ng chain). Para maitago ang pagtanggal, kakailanganing lagdaan muli ng umaatake ang bawat kasunod na receipt, na nangangailangan ng pribadong key ng issuer. Mabibigo ang muling paglagda gamit ang anumang ibang key kapag sinuri ito gamit ang key ng issuer.
</details>

**5. Malinis na pumapasa sa verification ang isang receipt. Pinatutunayan ba nito na tama, wasto, o sumusunod sa policy ang aksiyon ng agent?**

<details>
<summary>Sagot</summary>

Hindi. Kapag may nakapin na key at konteksto ng chain, pinatutunayan ng valid na receipt ang pagkakaugnay sa lumagda,
integridad ng nilalaman, at ugnayan sa ipinakitang naunang receipt. HINDI nito pinatutunayan na tama o
naisagawa ang aksiyon, na nasuri ang policy, na mapagkakatiwalaan ang timestamp, o na kumpleto ang
hanay ng mga tala. Ito ang pinakamahalagang hangganan sa araling ito.
</details>

## Pagsasanay

Buksan ang `code_samples/18-signed-receipts.ipynb` at kumpletuhin ang lahat ng apat na seksiyon:

1. **Seksyon 1**: Lagdaan ang una mong receipt at i-verify ito.
2. **Seksyon 2**: Pakialaman ang receipt at obserbahan kung paano mabibigo ang verification.
3. **Seksyon 3**: Bumuo ng chain na may tatlong receipt at i-verify ang integridad ng chain.
4. **Seksyon 4**: Ilapat ang pattern sa isang agent na binuo gamit ang Microsoft Agent Framework: balutin ng receipt-signing ang isang tool call, at pagkatapos ay i-verify nang hiwalay ang receipt.

**Karagdagang hamon 1:** palawakin ang schema ng receipt gamit ang karagdagang field na ikaw ang pipili (halimbawa, isang request ID para sa pagsubaybay), i-update ang canonical signing logic para maisama ito, at tiyaking nananatiling maayos ang round-trip ng receipt sa verification. Pagkatapos, baguhin ang field matapos itong lagdaan at tiyaking mabibigo ang verification. Pinipilit ka nitong maunawaan kung paano nakaaambag sa signature ang bawat byte ng canonical encoding.

**Karagdagang hamon 2:** pagsamahin sa deterministic na pagkakasunod-sunod ang canonical byte ng dalawa sa mga receipt mo at kuwentahin ang SHA-256 hash ng mga ito. Isama ang nagresultang digest bilang bagong field sa ikatlong receipt bago ito lagdaan. Tiyaking maayos pa ring nagro-round-trip sa verification ang lahat ng tatlong receipt. Nakabuo ka na ng one-step inclusion proof: mapatutunayan ng sinumang may hawak ng ikatlong receipt na umiral ang unang dalawa noong nilagdaan ito, nang hindi inilalantad ang mga nilalaman ng mga iyon. Ito ang pattern na ginagamit ng mga selective-disclosure receipt sa malawakang saklaw (Merkle commitment, RFC 6962).

## Kongklusyon

Nagbibigay ang mga cryptographic receipt sa mga AI agent ng audit trail na:

- **Malayang mabe-verify gamit ang nakapin na tiwala**: makapagve-verify nang hindi umaasa sa isang serbisyo ang partidong may mga tinatanggap na pampublikong key at nilagdaang byte.
- **Nagpapakita ng pakikialam**: ginagawang invalid ng anumang pagbabago ang signature.
- **Nadadala**: maliit na JSON file ang isang receipt; maaari itong i-archive, ipadala, at i-verify saanman.
- **Nakaayon sa mga pamantayan**: binuo batay sa Ed25519 (RFC 8032), JCS (RFC 8785), at SHA-256, na pawang mga primitive na malawakang ginagamit.

Hindi kapalit ang mga ito ng validation ng input, pagpapatupad ng policy, pag-apruba ng executor,
ebidensiya ng kinalabasan, mga kontrol sa pagkakumpleto, o imprastraktura ng pagkakakilanlan. Pundasyon
ang mga ito para sa mga layer na iyon. Sa mga workflow na kinokontrol o kinasasangkutan ng maraming organisasyon, nagiging
malayang nasusuri ang mga partikular na pahayag ng issuer sa mga receipt gamit ang sariling configuration ng tiwala ng auditor.

Ang pinakamahalagang aral: pinatutunayan ng mga receipt na nilagdaan ng isang partikular na key ang partikular na
nilalaman. Pahayag ng lumagda ang timestamp na kasama sa receipt maliban kung hiwalay itong pinatotohanan ng oras. Hindi
pinatutunayan ng isang receipt na totoo ang nilalaman nito, na naisagawa ang isang aksiyon, o na
kumpleto ang hanay ng mga tala. Mahigpit na tandaan ang mga pagkakaibang ito.

## Checklist para sa Production

Kapag handa ka nang lumipat mula sa araling ito tungo sa pag-deploy ng mga agent na nilagdaan ng receipt sa totoong kapaligiran:

- [ ] **Ilipat ang signing key mula sa laptop ng developer.** Gumamit ng Azure Key Vault, AWS KMS, o hardware security module. Hindi dapat mapunta kailanman sa source control o manatili sa plaintext sa mga makina ng application ang pribadong key na lumalagda sa iyong mga receipt.
- [ ] **Magtatag ng tiwala sa mga key ng verifier.** Ilathala ang mga key sa pamamagitan ng JWK Set o registry, at pagkatapos ay ipa-pin sa mga umaasang partido ang tinatanggap na pagkakakilanlan ng issuer, hanay ng mga key, at policy sa pag-ikot sa labas ng mga indibidwal na receipt. Hindi sapat na trust anchor ang isang inline key lamang.
- [ ] **I-angkla ang chain sa labas ng system.** Pana-panahong isulat ang pinakahuling chain head hash sa transparency log (Sigstore Rekor, awtoridad sa timestamp ng RFC 3161, o pangalawang panloob na system) para makumpirma ng panlabas na partido na “umiral ang chain na ito sa oras na ito.”
- [ ] **Imbakang hindi mababago ang mga receipt.** Pinipigilan ng append-only na blob storage (Azure Storage na may mga policy sa immutability, AWS S3 Object Lock) ang isang tagaloob na baguhin muli ang kasaysayan sa antas ng storage.
- [ ] **Magpasya sa tagal ng pagpapanatili.** Nangangailangan ang maraming compliance regime ng pagpapanatili sa loob ng ilang taon. Magplano para sa paglaki ng mga receipt (humigit-kumulang 500 byte ang bawat receipt; ang agent na gumagawa ng 10K call kada araw ay lilikha ng humigit-kumulang 1.8 GB kada taon).
- [ ] **Idokumento kung ano ang hindi saklaw ng mga receipt.** Pinatutunayan ng mga receipt ang pagkakaugnay sa lumagda, integridad, at pagkakasunod-sunod. Dapat tahasang ilista sa iyong runbook kung aling mga karagdagang kontrol (validation ng input, pagpapatupad ng policy, paglilimita ng rate, imprastraktura ng pagkakakilanlan) ang kasama ng mga receipt sa iyong pamamaraan sa pamamahala.

### May Iba Ka Pa Bang Tanong Tungkol sa Pag-secure ng mga AI Agent?

Sumali sa [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) para makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at makakuha ng mga sagot sa iyong mga tanong tungkol sa AI Agents.

## Higit Pa Tungkol sa Araling Ito

Sinasaklaw ng araling ito ang paglagda sa iisang receipt at mga pagkakasunod-sunod na pinagdurugtong ng hash. Pinagsasama ang kaparehong mga primitive sa ilang mas masulong na pattern na maaari mong makaharap habang nahihinog ang iyong pamamaraan sa pamamahala:

- **Piling pagsisiwalat.** Kapag magkakahiwalay na naka-commit ang mga field ng receipt (Merkle tree na gaya ng RFC 6962), maaari mong ihayag ang mga partikular na field sa mga partikular na auditor at patunayang hindi nagbago ang iba pa nang hindi inilalantad ang mga iyon. Kapaki-pakinabang ito kapag kailangang matugunan ng iisang receipt ang komprehensibong audit (na nangangailangan ng pagkakumpleto) at mga regulasyon sa pagpapaliit ng datos gaya ng GDPR (na nangangailangan na kaunti lamang hangga't maaari ang makita ng auditor).
- **Pagbawi ng receipt.** Kung makompromiso ang signing key, kailangan mo ng paraan para markahang hindi pinagkakatiwalaan ang lahat ng receipt na nilagdaan ng key na iyon mula sa isang partikular na oras pasulong. Mga karaniwang pattern: maiikling-buhay na signing key kasama ng inilathalang listahan ng pagbawi, o transparency log na may mga entry ng pagbawi.
- **Mga bilateral / split-signature receipt.** Hinahati ng ilang implementasyon ang nilagdaang payload sa mga bahaging bago ang pagpapatupad (`authorization_*`) at pagkatapos ng pagpapatupad (`result_*`), na may magkakahiwalay na signature. Kapaki-pakinabang ito kapag magkaibang aktor o magkaibang oras nagmula ang pasya sa pahintulot at ang naobserbahang resulta. Maidaragdag ito sa format ng receipt na itinuro sa araling ito.
- **Pagsasama ng payload.** Tinatatakan ng receipt ang anumang byte na inilalagay mo sa `result_hash`. Kadalasang mas mayaman ang mga payload sa totoong mundo kaysa sa resulta ng iisang tool call: maaaring ilagay sa payload ang pangangatwiran bago magpasya (prediksiyon ng modelo, mga opsyong pinag-isipan, ebidensiya at pagkakumpleto nito, antas ng panganib, hanay ng pananagutan, kinalabasan ng gate), na tatatakan ng iisang receipt. Pinananatili nitong minimal ang format ng receipt habang pinahihintulutan ang mga schema ng payload na umunlad ayon sa bawat domain.
- **Pagsunod ng maraming implementasyon.** Nagbe-verify ang maraming independiyenteng implementasyon ng iisang format ng receipt (Python, TypeScript, Rust, Go) laban sa mga shared test vector. Kung gagawa ka ng sarili mong implementasyon, kinukumpirma ng pagpapatunay nito laban sa mga inilathalang vector ang pagiging tugma ng wire format.
- **Paglipat sa post-quantum.** Malawakang ginagamit ngayon ang Ed25519 ngunit hindi ito ligtas laban sa quantum computing. Hindi sapat ang label na `alg` para sabihing nagsagawa na ng paglipat: kailangang tukuyin ng isang profile ang encoding ng ML-DSA key, mga canonical na nilagdaang byte, verification, policy ng relying party, paglaban sa downgrade, at mga tuntunin ng transisyon. Magplano at sumubok ng transisyong may dalawang signature laban sa mga shared vector bago magpahayag ng pagiging tugma.

## Mga Karagdagang Mapagkukunan

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Mga Nilagdaang Decision Receipt para sa Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsableng AI para sa Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digital Signature Algorithm na Edwards-Curve (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Canonicalization Scheme (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (konstruksiyon ng Merkle tree na ginagamit ng mga selective-disclosure receipt)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Mga Decision Receipt na Mabe-verify Offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Mga conformance test vector para sa maraming implementasyon</a> ng format ng receipt na ginamit sa araling ito (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentasyon ng PyNaCl</a> (Ed25519 sa Python)

## Nakaraang Aralin

[Paglikha ng mga Lokal na Ahente ng AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->