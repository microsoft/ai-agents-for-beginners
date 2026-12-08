[Watch di lesson video: How to Secure AI Agents wit Cryptographic Receipts](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Microsoft content team go add lesson video and thumbnail after merge, to match di lesson 14 / 15 pattern.)_

# How to Secure AI Agents wit Cryptographic Receipts

## Introduction

Dis lesson go cover:

- Why audit trails for AI agents matter for compliance, debugging, and trust.
- Wetin cryptographic receipt be and how e different from log line wey no get signature.
- How to make signed receipt for agent tool call with plain Python.
- How to verify receipt offline and detect tampering.
- How to chain receipts so say if person remove one or change dia order, di chain go break.
- Wetin receipts prove and wetin dem clearly no prove.

## Learning Goals

After you finish dis lesson, you go sabi how to:

- Identify di ways things fit fail wey make cryptographic provenance for agent actions important.
- Make Ed25519-signed receipt for canonical JSON payload.
- Verify receipt by yourself with only di signer's public key.
- Detect tampering by running verification again on receipt wey person don change.
- Build hash-chained sequence of receipts and explain why di chain matter.
- Recognize di limit between wetin receipts prove (attribution, integrity, ordering) and wetin dem no prove (whether di action correct or di policy make sense).

## Di Problem: Your Agent's Audit Trail

Imagine say you don deploy AI agent for Contoso Travel. Di agent dey read customer requests, call flights API to find options, and book seats on behalf of di customer. Last quarter, di agent process 50,000 bookings.

Today auditor show face. Dem ask simple question: "Show me wetin your agent do."

You give dem your log files. Di auditor look dem and ask di harder question: "How I go know say person no edit dese logs?"

Na dis be di audit-trail problem. Most agent deployments today dey depend on:

- **Application logs**: di agent dey write dem by itself, and anybody wey get file-system access fit edit dem.
- **Cloud logging services**: dem dey make tampering show for platform level, but na only if di auditor trust di platform operator.
- **Database transaction logs**: dem good for database changes but no be for any kind of tool call.

None of dem fit answer di auditor question without making di auditor trust somebody (you, your cloud provider, or your database vendor). For internal use, people often fit accept dat trust. For regulated workloads (finance, healthcare, anytin wey EU AI Act cover), dem no fit.

Cryptographic receipts reduce dis problem by making signed statement independently
verifiable. Di auditor still need out-of-band reason to trust di signing key and
di component wey produce di statement. Key wey dey inside di receipt prove say e agree
wit itself, e no prove who issue am or where enforcement happen.

## Wetin Cryptographic Receipt Be?

Receipt na JSON object wey record wetin agent do, and digital signature dey sign am.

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

Dis na how simple receipt fit look:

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

Na three properties dey do di work:

1. **Di signature**. Di agent gateway dey sign di receipt wit Ed25519 private key. Anybody wey get di matching public key fit verify di signature offline. Person wey rely on am must pin dat key or find am for trusted registry wey dey outside di receipt. If anybody tamper wit any field wey dem sign, di signature no go valid again.

2. **Canonical encoding**. Before signing, dem serialize di receipt with JSON Canonicalization Scheme (JCS, RFC 8785). Dis make sure say two implementations wey produce di same logical receipt go produce byte-identical output. If dem no canonicalize am, different JSON serializers go produce different signatures for di same content.

3. **Hash chaining**. Di `previous_receipt_hash` field connect each receipt to di one before am. If person remove or change di order of any receipt, di sequence wey dem present go break. To detect say dem cut off di end or di signer change di chain, you still need pinned current chain head, checkpoint wey independent witness confirm, or authenticated closed-population commitment.

Together, dese properties give three guarantees:

- **Attribution to a key**: dis key sign dis content. To connect am to organization or person, you need trusted key binding.
- **Integrity**: di content no change since dem sign am.
- **Ordering inside di verified sequence**: dis receipt connect to dat one wey come before am.

## How to Produce Receipt in Python

You no need special library to produce receipt. Cryptographic primitives dey available well-well, and di logic na just some dozen lines of Python.

Di hands-on exercises for `code_samples/18-signed-receipts.ipynb` show di full process step by step. Di source-controlled `code_samples/18-signed-receipts.execution-receipt.json` record di exact notebook hash, Python environment, cell count, and checks from di latest clean run, without changing di lesson outputs wey dem save. Dis na di short version:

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

Na di whole signing process be dat. Di exercises for di notebook go show each step.

## How to Verify Receipt and Detect Tampering

Verification na di reverse process:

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

Dis function take receipt and di issuer public key, then e return `True` if di signature valid and `False` if e no valid, including when di input no correct. E no need network call or verification service: once you get di issuer key, you fit do verification completely local and offline. Wetin e still need na dat key, wey you must get from somewhere wey no be di receipt itself.

To see how tampering detection work, di notebook show:

1. How to produce valid receipt and confirm say e verify.
2. How to change one byte for di `tool_args_hash` field.
3. How to run verification again and see say e fail.
4. How to tamper again, but dis time sign am again wit key wey attacker generate and put inside di receipt.

Step 4 na di one wey you need take time think about. Dat receipt agree wit itself: di signature really match wetin dey inside am and di key wey e carry, so e verify with di key wey dey inside am. E fail only when person check am with di real issuer key. Steps 2 and 3 catch attacker wey no bother to sign am again; step 4 catch di one wey do am.

Dis na practical example wey show say receipts make tampering show: any change to field wey dem sign go break di signature, as long as you verify am wit key wey attacker no supply. Di `signature` object itself no dey inside di signed bytes, na why di key you verify with must come from somewhere wey no be di receipt.

## How to Chain Receipts for Agents Wey Get Plenty Steps

One signed receipt protect one action. Chain of receipts protect sequence.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Each receipt record hash of di receipt wey come before am. To remove receipt 2 without anybody noticing, attacker go need to:

- Change di `previous_receipt_hash` field for receipt 3 (dis go break receipt 3 signature), OR
- Forge new signature for receipt 3 wey dem don change (dem need di agent private key).

If di private key dey inside hardware key vault and verifiers check each receipt wit di issuer public key wey dem get independently (published JWK Set or pinned config value), nobody fit do either attack without anybody noticing. To publish di key inside each receipt no enough: attacker fit sign again wit their own key and put dat one inside instead, and na fixture `04_resigned_receipt.json`.

Di notebook show:

1. How to build chain of three receipts.
2. How to verify say each receipt `previous_receipt_hash` match di real hash of di receipt before am.
3. How to tamper wit one receipt for di middle and see say di chain break exactly for dat point.

Na so you fit produce audit trail wey external auditor fit verify under its
own pinned issuer keys and chain checkpoints, without trusting your log store wey you fit change.

## Wetin Receipts Prove (and Wetin Dem No Prove)

Dis na di most important section for dis lesson. Receipts get plenty power, but dat power get limit.

**Receipts prove three things:**

1. **Attribution**: one particular key sign one particular payload.
2. **Integrity**: di payload no change since dem sign am.
3. **Ordering inside sequence wey dem present and verify**: dis receipt connect to dat one wey come before am.

**Receipts NO prove:**

1. **Correctness**: say di action wey agent do na di correct one. Receipt fit get signature for wrong answer just as e fit for correct answer.
2. **Policy compliance**: say dem really check di policy wey `policy_id` refer to, or say di policy for allow dis action if dem check am. Di receipt record wetin person claim, no be wetin dem enforce.
3. **Identity beyond di key**: di receipt talk say "dis key sign dis content." E no talk say "dis human authorize dis." To connect key to person or organization, you need separate identity infrastructure (directory, public key registry, etc.).
4. **Whether input dey true**: if agent receive prompt wey person manipulate and act on am, di receipt go record di action as e happen. Receipts come after input validation; dem no fit replace am.
5. **Execution or effect for di real world**: receipt wey issuer make after call record wetin di issuer claim say happen. To prove say executor accept am or check wetin happen outside, you need evidence from di real executor or provider boundary.
6. **Completeness**: if receipt no dey, e fit mean dem block am, leave am out, lose am, or no instrument am. E only become evidence when e dey inside authenticated closed population.
7. **Trusted time**: signed timestamp prove say signer carry dat value, e no prove say di value correct. Trusted time need separate time authority or checkpoint wey person witness.

**Di key wey dey inside receipt no be di key wey you use to verify am.** Dis follow from point 3, and na di one place wey dis difference must change your code, no be only wetin you understand. Di `public_key` for di example above dey there to make di example complete by itself. Verifier must never trust am. Anybody fit take receipt, change am, sign am wit key wey dem generate, and put dat key inside; di result go verify perfectly against itself. Na fixture `04_resigned_receipt.json` for `sample_receipts/` show dis, and na why `verify_receipt` above take key as argument instead of reading am from di receipt. Get di issuer key independently, from di JWK Set for di Production Checklist below or another anchor wey you pin before, then verify with am. If you check signature wit key wey arrive inside di same envelope, all e prove na say di envelope agree wit itself.

Dis limit matter for two reasons:

- E tell you wetin receipts fit help with: make people audit agent behavior and see if person tamper wit am, even between different organizations.
- E tell you wetin other layers you still need: input validation (Lesson 6), policy enforcement (dem go talk about am small below), and identity infrastructure (dis lesson no cover am).

Common mistake na to think say "we get receipts" mean "we get governance." E no mean so. Receipts na foundation. Governance na di system wey you build on top.

## How to Bind Approver Signature to Di Exact Action

Point 3 above deserve section by itself: action receipt talk say "dis key sign dis content," e no ever talk say "human authorize dis." For actions wey get high risk (refunds, deletions, wire transfers), separate approver signature fit connect to di exact action. Connecting dat key to human and checking say human dey present still be separate responsibilities.

Di follow-on notebook `code_samples/human-authorization-receipts.ipynb` add second kind of receipt, `human.approval.v1`, with di same envelope shape as receipts for dis lesson (typed payload wey Ed25519 sign over its canonical JCS bytes, with di `signature` object outside di signed bytes). Approver key sign di **complete canonical action and its digest**; agent key sign claim wey carry di **same action digest** and `parent_approval_ref`, di `receipt_hash` of di approval, di same way dem do `previous_receipt_hash` for di chain wey you build above. One `verify_chain` check both artifacts with **separate pinned key registries** (approver keys vs agent keys), so dem share di code path but dem no ever share authority.

Make we explain carefully wetin you gain from dis: *di pinned approver key sign dis exact
action, and di agent key later sign statement wey carry di same action digest.*
Dis na useful evidence, but by itself e no prove say di action happen. To
control execution, di exact approval must also get reserved and used one time only for di
real executor boundary; if you no know wetin provider outcome be, leave am unknown instead of
retry am without thinking. Di refusal fixtures for di notebook test di receipt-chain layer:

- tampering, confused deputy, forged keys for either side, and input wey no correct;
- **stale authority**: signature wey still verify but dem refuse am anyway because di policy version don change, dem don remove di approver key from di pinned registry, or di approval don expire before di verification time wey dem supply;
- **digest substitution**: action receipt wey get valid signature point to *real* approval wey connect to *different* canonical action.

Each failure get different refusal reason, so auditor wey read refusal fit tell if di authority don expire or if di action wey dem claim don change. Verification na read-only and you fit repeat am: e no use up di approval or call provider. Separate executor need durable, atomic replay protection and clear outcomes for success, failure, and when result no clear. Di human-approval receipt na educational combination wey dis lesson define, no be receipt type wey `draft-farley-acta-signed-receipts` define.

## Production References

Python code wey dey this lesson no too much on purpose, so you fit read every line and sabi exactly wetin dey happen. For production, you get two options:

1. **Build directly on the cryptographic primitives.** The 50 lines wey you see for up dey enough for plenty use cases. PyNaCl (Ed25519) and the `jcs` package (canonical JSON) na libraries wey dem dey maintain well and audit.

2. **Use a production receipt library.** Plenty open-source projects dey implement the same pattern with extra features (key rotation, batch verification, JWK Set distribution, integration with policy engines):
   - The signing pipeline dey use the JCS and signature-scope conventions wey dey for independent IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revision 02). The flat educational receipt for this lesson dey different from the draft's `{payload, signature}` envelope, and dem no present am as implementation wey follow the draft. The draft publish one shared conformance suite ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) for implementations wey dey target the draft's wire format.
   - The Microsoft Agent Governance Toolkit dey join receipts with policy decisions wey Cedar base on; check Tutorial 33 for that repository to see end-to-end example.
   - The `protect-mcp` (npm) and `@veritasacta/verify` (npm) packages get implementation wey dey use Node to sign receipts and verify dem offline. Dem make am so person fit wrap any MCP server with audit trail wey go show if person tamper with am. E include held-for-co-sign flow wey paused action dey send out approval receipt wey bind to the action digest (WebAuthn-backed for the desktop flow), the same approval-receipt pattern as the human-authorization notebook for up.
   - The **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) get the same Ed25519 + JCS signing pattern for Python with LangChain and CrewAI integrations. E include published cross-validation test vectors and compliance mapping wey dem contribute through [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** get complementary exact-action enforcement layer: approval receipts wey person fit verify offline, pinned WebAuthn or quorum authority, one-time use for the executor boundary, and clear path for outcome wey no clear. E framework adapters treat receipt as evidence wey dem need, no be proof say external effect happen.

The choice between making your own and using library resemble the choice between writing your own JWT library and using one wey dem don test: both make sense; the library save time and reduce wetin auditor need check; the from-scratch way force you to understand every primitive. This lesson teach the from-scratch way so you get foundation for either choice.

## Test Wetin You Know

Test wetin you understand before you move go the practice exercise.

**1. Dem sign receipt with the agent's private Ed25519 key. Auditor get only the public key. Auditor fit verify the receipt offline?**

<details>
<summary>Answa</summary>

Yes, cryptographic verification need only the public key and signed bytes. The
auditor still need to get and pin the public key wey dem accept, separate from the receipt.
No network call dey necessary after dem don establish that trust configuration.
</details>

**2. Attacker change the `policy_id` field of a receipt to claim say more permissive policy govern am. Dem sign the original payload. Wetin go happen during verification?**

<details>
<summary>Answa</summary>

Verification go fail. Dem calculate the signature using the canonical bytes of the original payload; changing any payload field change those bytes, and that make the signature invalid. The attacker go need the private key to produce fresh valid signature, but e no get am.
</details>

**3. Why receipt get `tool_args_hash` and `result_hash` instead of the raw arguments and result?**

<details>
<summary>Answa</summary>

Two reasons. First, person fit need archive or send the receipt for places wey leaking the raw content (PII, business data) be problem. Hashing make the receipt small and keep the content private; the auditor go check say the hash match separate copy wey dem store of the actual content. Second, hashes get fixed size; receipt wey get hashes get limit for size, no matter how big the inputs and outputs be.
</details>

**4. The `previous_receipt_hash` field link each receipt to the one before am. If attacker quietly delete one receipt from middle of chain, wetin go become invalid?**

<details>
<summary>Answa</summary>

Every receipt wey come after the one dem delete. Their `previous_receipt_hash` fields no go match the real chain again (because the receipt wey dem point to no dey again, or the chain now point to different receipt wey come before am). To hide the deletion, the attacker go need sign every later receipt again, and that one need the issuer's private key. If dem sign am again with any other key, e go fail when dem check am with the issuer's key.
</details>

**5. Receipt verify well. E prove say the agent's action correct, sound, or follow policy?**

<details>
<summary>Answa</summary>

No. If key and chain context dey pinned, valid receipt prove who sign am,
say content no change, and link to the predecessor wey dem show. E no prove say the
action correct or happen, say dem evaluate the policy, say the timestamp get
trust, or say the record set complete. This na the most important limit for this lesson.
</details>

## Practice Exercise

Open `code_samples/18-signed-receipts.ipynb` and complete all four sections:

1. **Section 1**: Sign your first receipt and verify am.
2. **Section 2**: Tamper with the receipt and see verification fail.
3. **Section 3**: Build chain with three receipts and verify the chain integrity.
4. **Section 4**: Apply the pattern to agent wey dem build with the Microsoft Agent Framework: wrap tool call with receipt-signing, then verify the receipt separately.

**Stretch challenge 1:** add another field wey you choose to the receipt schema (for example, request ID for tracing), update the canonical signing logic to include am, and confirm say the receipt still round-trip through verification. Then change the field after signing and confirm say verification fail. This go make you understand how every byte for the canonical encoding contribute to the signature.

**Stretch challenge 2:** SHA-256-hash two of your receipts together (join their canonical bytes in deterministic order) and put the digest wey come out as new field for third receipt before you sign am. Verify say all three receipts still round-trip. You don just build one-step inclusion proof: anybody wey get the third receipt fit prove say the first two don exist by the time dem sign am, without revealing their contents. This na the pattern wey selective-disclosure receipts use at scale (Merkle commitments, RFC 6962).

## Conclusion

Cryptographic receipts give AI agents audit trail wey be:

- **Person fit verify am independently under pinned trust**: person wey get public keys wey dem accept and signed bytes fit verify without depending on service.
- **E dey show if person tamper with am**: any change make the signature invalid.
- **Person fit carry am go anywhere**: receipt na small JSON file; person fit archive, send, and verify am anywhere.
- **E follow standards**: dem build am on Ed25519 (RFC 8032), JCS (RFC 8785), and SHA-256, all na primitives wey dem widely dey use.

Dem no replace input validation, policy enforcement, executor admission,
outcome evidence, completeness controls, or identity infrastructure. Dem na foundation
for those layers. For workflows wey regulation cover or wey involve many organizations, receipts make particular
issuer statements possible for auditor to check independently under the auditor's own trust configuration.

The most important thing to remember: receipts prove say particular key sign particular
content. Timestamp wey dem carry na claim from the signer unless dem separately attest to the time. A
receipt no prove say the content true, say an action happen, or say the
record set complete. Hold these differences well.

## Checklist for Production

When you ready to move from this lesson to deploy agents wey dem sign their receipts in real environment:

- [ ] **Move the signing key comot from developer laptop.** Use Azure Key Vault, AWS KMS, or hardware security module. The private key wey dey sign your receipts no suppose ever dey source control or dey as plaintext for application machines.
- [ ] **Set up trust for verifier keys.** Publish keys through JWK Set or registry, then make relying parties pin the issuer identity, key set, and rotation policy wey dem accept outside individual receipts. Key wey dey inside receipt alone no be trust anchor.
- [ ] **Anchor the chain outside.** From time to time, write the latest chain head hash to transparency log (Sigstore Rekor, RFC 3161 timestamp authority, or another internal system) so person outside fit confirm "this chain don dey by this time."
- [ ] **Store receipts in a way wey nobody fit change.** Append-only blob storage (Azure Storage with immutability policies, AWS S3 Object Lock) stop insider from changing history for storage layer.
- [ ] **Decide how long to keep am.** Plenty compliance regimes require make dem keep records for many years. Plan for receipt growth (each receipt na about 500 bytes; agent wey dey make 10K calls every day go produce about 1.8 GB every year).
- [ ] **Write down wetin receipts no cover.** Receipts prove who sign am, integrity, and order. Your runbook suppose clearly list other controls (input validation, policy enforcement, rate limiting, identity infrastructure) wey dey alongside receipts for your governance setup.

### You Get More Questions About Securing AI Agents?

Join [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) to meet other learners, join office hours, and get answers to your AI Agents questions.

## After This Lesson

This lesson cover signing single receipt and sequences wey hash-chain join. You fit join the same primitives into some more advanced patterns wey you fit meet as your governance setup dey mature:

- **Selective disclosure.** When dem commit each field of a receipt separately (RFC 6962-style Merkle tree), you fit show particular fields to particular auditors and prove say the rest no change without exposing dem. E useful when the same receipt must satisfy both full audit (wey want completeness) and data-minimization regulations like GDPR (wey want make auditor see only wetin e need).
- **Receipt revocation.** If person compromise signing key, you need way to mark all receipts wey that key sign as untrusted from one time go forward. Standard patterns: signing keys wey no last long plus published revocation list, or transparency log with revocation entries.
- **Bilateral / split-signature receipts.** Some implementations split the signed payload into pre-execution (`authorization_*`) and post-execution (`result_*`) halves with separate signatures. E useful when different people or systems produce the authorization decision and the result wey dem observe, or when dem produce dem at different times. You fit add this on top of the receipt format wey this lesson teach.
- **Payload composition.** Receipt seal any bytes wey you put inside `result_hash`. Payloads for real world often get more things than just one tool call result: reasoning before decision (model prediction, options wey dem consider, evidence and whether e complete, risk posture, accountability chain, gate outcome) fit all dey inside the payload, sealed with one receipt. This keep receipt format small while payload schemas fit change for different domains.
- **Conformance across implementations.** Different implementations of the same receipt format (Python, TypeScript, Rust, Go) verify each other against shared test vectors. If you build your own implementation, check am against published vectors to confirm say e fit the same wire format.
- **Post-quantum migration.** People dey widely use Ed25519 today, but e no fit resist quantum computers. `alg` label alone no be migration: profile must define ML-DSA key encoding, canonical signed bytes, verification, relying-party policy, protection against downgrade, and transition rules. Plan and test transition with dual signatures against shared vectors before you claim say e compatible.

## More Resources

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Signed Decision Receipts for Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsible AI for Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-Curve Digital Signature Algorithm (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Canonicalization Scheme (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (Merkle-tree construction wey selective-disclosure receipts dey use)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline-Verifiable Decision Receipts</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Cross-implementation conformance test vectors</a> for the receipt format wey this lesson use (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl documentation</a> (Ed25519 for Python)

## Lesson Before This One

[To Create Local AI Agent dem](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->