[Watch di lesson video: Securing AI Agents with Cryptographic Receipts](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Microsoft content team go add lesson video and thumbnail after merge, make e follow di lesson 14 / 15 pattern.)_

# Securing AI Agents with Cryptographic Receipts

## Introduction

Dis lesson go cover:

- Why audit trails for AI agents matter for compliance, debugging, and trust.
- Wetin cryptographic receipt be and how e different from unsigned log line.
- How to produce signed receipt for agent tool call with plain Python.
- How to verify receipt offline and detect tampering.
- How to chain receipts so say removing or reordering one go break di chain.
- Wetin receipts prove and wetin dem clearly no prove.

## Learning Goals

After you complete dis lesson, you go sabi how to:

- Identify di failure modes wey make cryptographic provenance for agent actions necessary.
- Produce Ed25519-signed receipt over canonical JSON payload.
- Verify receipt independently, using only di signer's public key.
- Detect tampering by running verification again on modified receipt.
- Build hash-chained sequence of receipts and explain why di chain matter.
- Recognize di limit of wetin receipts prove (attribution, integrity, ordering) and wetin dem no prove (whether di action correct, and whether di policy sound).

## Di Problem: Your Agent's Audit Trail

Imagine say you don deploy AI agent for Contoso Travel. Di agent dey read customer requests, call flights API to check options, and book seats on behalf of di customer. Last quarter, di agent process 50,000 bookings.

Today auditor show face. Dem ask simple question: "Show me wetin your agent do."

You hand over your log files. Di auditor look dem and ask di harder question: "How I go know say person no edit these logs?"

Na dis be di audit-trail problem. Most agent deployments today dey rely on:

- **Application logs**: wey di agent write by itself, and anybody wey get file-system access fit edit.
- **Cloud logging services**: wey dey tamper-evident for platform level, but only if di auditor trust di platform operator.
- **Database transaction logs**: wey good for database changes but no be for any kind tool calls.

None of these fit answer di auditor question without making di auditor trust person (you, your cloud provider, your database vendor). For internal use, people dey often accept dat kind trust. For regulated work (finance, healthcare, anything wey EU AI Act cover), e no dey acceptable.

Cryptographic receipts narrow down dis problem by making signed statement independently
verifiable. Di auditor still need reason from outside di receipt to trust di signing key and
di component wey produce di statement. Key wey dey inside di receipt prove say e dey consistent with itself,
but e no prove who issue am or where dem enforce am.

## Wetin Be Cryptographic Receipt?

Receipt na JSON object wey record wetin agent do, and dem sign am with digital signature.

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

Minimal receipt fit look like dis:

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

Three properties dey do di work:

1. **Di signature**. Di agent gateway sign di receipt with Ed25519 private key. Anybody wey get di matching public key fit verify di signature offline. Person wey rely on am must pin dat key or find am from trusted registry wey dey outside di receipt. If person tamper with any signed field, di signature no go valid again.

2. **Canonical encoding**. Before signing, dem serialize di receipt with JSON Canonicalization Scheme (JCS, RFC 8785). Dis make sure say two implementations wey produce di same logical receipt go produce byte-identical output. Without canonicalization, different JSON serializers go produce different signatures for di same content.

3. **Hash chaining**. Di `previous_receipt_hash` field dey link each receipt to di one before am. If person remove or reorder receipt, di sequence wey dem present go break. To detect truncation or rewrite wey signer control, you still need pinned current chain head, independently witnessed checkpoint, or authenticated closed-population commitment.

Together, these properties provide three guarantees:

- **Attribution to a key**: na dis key sign dis content. To connect am to organization or human identity, you need trusted key binding.
- **Integrity**: di content never change since dem sign am.
- **Ordering inside di verified sequence**: dis receipt link to dat predecessor.

## How to Produce Receipt for Python

You no need special library to produce receipt. Cryptographic primitives dey widely available, and di logic na only some dozen lines of Python.

Di hands-on exercises for `code_samples/18-signed-receipts.ipynb` go show di full process. Di source-controlled `code_samples/18-signed-receipts.execution-receipt.json` dey record di exact notebook hash, Python environment, cell count, and checks from di latest clean execution without changing di lesson saved outputs. Di summary version be:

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

Na dat be di whole signing pipeline. Di exercises inside di notebook go show each step.

## How to Verify Receipt and Detect Tampering

Verification na di reverse operation:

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

Dis function take receipt and di issuer public key, and e return `True` if di signature valid and `False` otherwise, including when di input no well-formed. No network call and no verification service: once you hold di issuer key, verification happen completely local and offline. But you still need dat key, and e must come from somewhere apart from di receipt itself.

To see tampering detection as e dey happen, di notebook go show:

1. Producing valid receipt and confirming say e verify.
2. Changing one byte of di `tool_args_hash` field.
3. Running verification again and seeing say e fail.
4. Tampering again, but this time signing again with key wey attacker generate and putting dat key inside di receipt.

Na Step 4 worth taking time to think about. Dat receipt dey consistent with itself: di signature genuinely match wetin dey inside am and di key wey e carry, so e verify with di key inside am. E only fail when you check am against di issuer real key. Steps 2 and 3 catch attacker wey no bother to sign again; Step 4 catch di one wey do am.

Na dis practical demonstration show say receipts dey tamper-evident: any change to signed field go break di signature, if you verify am with key wey attacker no provide. Di `signature` object itself dey outside di signed bytes, na why di key wey you verify with must come from somewhere apart from di receipt.

## How to Chain Receipts for Agents Wey Get Many Steps

One signed receipt protect one action. Chain of receipts protect sequence of actions.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Each receipt record hash of di receipt before am. To remove receipt 2 without anybody noticing, attacker go need to do one of these:

- Change di `previous_receipt_hash` field for receipt 3 (e go break receipt 3 signature), OR
- Forge new signature on modified receipt 3 (e need di agent private key).

If di private key dey inside hardware key vault and verifiers check every receipt with di issuer public key wey dem get independently (a published JWK Set or a pinned config value), none of di attacks fit happen without detection. To publish di key inside each receipt no dey enough: attacker fit sign am again with their own key and put dat key instead, and na fixture `04_resigned_receipt.json`.

Di notebook go show:

1. How to build chain of three receipts.
2. How to verify say each receipt `previous_receipt_hash` match di actual hash of di receipt before am.
3. How to tamper with one receipt for di middle and see di chain break exactly for dat point.

Na so you go produce audit trail wey external auditor fit verify with its
own pinned issuer keys and chain checkpoints, without trusting your log store wey fit change.

## Wetin Receipts Prove (and Wetin Dem No Prove)

Na dis be di most important section for dis lesson. Receipts get power, but dem get limit.

**Receipts prove three things:**

1. **Attribution**: na specific key sign specific payload.
2. **Integrity**: di payload never change since dem sign am.
3. **Ordering inside sequence wey dem present and verify**: dis receipt link to dat predecessor.

**Receipts NO prove:**

1. **Correctness**: say di agent action na di correct one. Dem fit sign receipt for wrong answer as easily as for correct answer.
2. **Policy compliance**: say dem really check di policy wey dem refer to for `policy_id` , or say di policy go allow dis action if dem check am. Di receipt record wetin person claim, no be wetin dem enforce.
3. **Identity beyond di key**: di receipt talk say "na dis key sign dis content." E no talk say "dis human authorize am." To connect key to person or organization, you need separate identity infrastructure (like directory, public key registry, and so on.).
4. **Whether di input dey true**: if agent receive manipulated prompt and act on am, di receipt go record di action as e happen. Receipts come after input validation; dem no replace am.
5. **Execution or wetin happen for real world**: Receipt wey dem make after call record wetin di issuer claim say happen. To prove say dem accept am or match am with external effect, you need evidence from di actual executor or provider boundary.
6. **Completeness**: If receipt no dey, e fit mean say dem block am, leave am out, lose am, or no instrument am. No receipt only become evidence inside authenticated closed population.
7. **Trusted time**: Signed timestamp prove say signer carry dat value, no be say di value correct. Trusted time need separate time authority or witnessed checkpoint.

**Di key for di receipt no be di key wey you use to verify am.** Dis follow from point 3, and na di one place wey dis difference must change your code, no be only wetin you understand. Di `public_key` inside di sample above dey there to make di example complete by itself. Verifier must never trust am. Anybody fit take receipt, change am, sign am with key wey dem generate, and put dat key inside am; di result go verify perfectly against itself. Na fixture `04_resigned_receipt.json` for `sample_receipts/`, and na why `verify_receipt` above take di key as argument instead of reading am from di receipt. Get di issuer key independently, from di JWK Set inside Production Checklist below or another anchor wey you pin ahead of time, and verify with am. Signature wey dem check with key wey come inside di same envelope only prove say di envelope dey consistent with itself.

Dis limit matter for two reasons:

- E tell you wetin receipts fit do for you: make agent behavior auditable and tamper-evident, even across organizational boundaries.
- E tell you wetin other layers you still need: input validation (Lesson 6), policy enforcement (wey dem cover briefly below), and identity infrastructure (wey dis lesson no cover).

Common mistake na to assume say "we get receipts" mean say "we dey governed." E no mean dat. Receipts na foundation. Governance na di system wey you build on top.

## How to Bind Approver Signature to Exact Action

Item 3 above deserve its own section: action receipt talk say "na dis key sign dis content," e no ever talk say "human authorize am." For high-risk actions (refunds, deletions, wire transfers), separate approver signature fit bind di exact action. Connecting dat key to human and checking say human dey present still be separate responsibilities.

Di follow-on notebook `code_samples/human-authorization-receipts.ipynb` add another kind of receipt, `human.approval.v1`, with di same envelope shape as di lesson receipts (typed payload wey Ed25519 sign over its canonical JCS bytes, with di `signature` object dey outside di signed bytes). Approver key sign di **full canonical action and its digest**; agent key sign claim wey carry di **same action digest** and one `parent_approval_ref`, di `receipt_hash` of di approval, following di same convention as `previous_receipt_hash` for di chain wey you build above. One `verify_chain` check both artifacts with **separate pinned key registries** (approver keys vs agent keys), so di code path dey shared but di authorities no ever dey same.

Di property wey dis give you, stated carefully: *di pinned approver key sign dis exact
action, and agent key later sign statement wey carry di same action digest.*
Dat na useful evidence, but e no prove by itself say di action happen. To
control execution, you must also reserve di exact approval and use am once for di
actual executor boundary; if provider outcome no clear, e must remain unknown instead of
retrying am anyhow. Di notebook refusal fixtures test di receipt-chain layer:

- tampering, confused deputy, forged keys for either side, and malformed input;
- **stale authority**: signature wey still verify, but dem reject am anyway because di policy version don change, dem don remove di approver key from pinned registry, or di approval expire before di verification time wey dem supply;
- **digest substitution**: action receipt wey dem sign properly but e point to *genuine* approval wey bind *different* canonical action.

Each failure dey reject with its own reason, so auditor wey read rejection fit tell whether authority don stale or di action wey dem claim don change. Verification dey read-only and repeatable: e no use di approval or call any provider. Separate executor need durable, atomic replay protection and clear success, failure, and indeterminate outcomes. Di human-approval receipt na educational composition wey dis lesson define, e no be receipt type wey `draft-farley-acta-signed-receipts`.

## Production References

Python code wey dey this lesson dey intentionally simple so you fit read every line and understand exactly wetin dey happen. For production, you get two options:

1. **Build directly on top the cryptographic primitives.** The 50 lines wey you see above dey enough for plenty use cases. PyNaCl (Ed25519) and `jcs` package (canonical JSON) na libraries wey people dey maintain well and audit.

2. **Use production receipt library.** Some open-source projects dey implement the same pattern with extra features (key rotation, batch verification, JWK Set distribution, integration with policy engines):
   - The signing pipeline dey use the JCS and signature-scope conventions wey dey an independent IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revision 02). The flat educational receipt for this lesson dey different from the draft `{payload, signature}` envelope, and we no dey present am as implementation wey conform to the draft. The draft publish shared conformance test suite ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) for implementations wey dey target im wire format.
   - The Microsoft Agent Governance Toolkit dey join receipts with Cedar-based policy decisions; check Tutorial 33 for that repository to see end-to-end example.
   - The `protect-mcp` (npm) and `@veritasacta/verify` (npm) packages get Node-based implementation for receipt signing and offline verification. Dem dey designed to wrap any MCP server with audit trail wey show if person tamper with am, including flow wey wait for co-sign. For that flow, paused action dey create approval receipt wey connect to the action digest (wey WebAuthn support back for desktop flow), na the same approval-receipt pattern as the human-authorization notebook wey dey above.
   - The **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) dey provide the same Ed25519 + JCS signing pattern for Python, with LangChain and CrewAI integrations. E include published cross-validation test vectors and compliance mapping wey person contribute through [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** dey provide another exact-action enforcement layer: approval receipts wey fit verify offline, pinned WebAuthn or quorum authority, one-time use for executor boundary, and clear path for outcome wey no sure. Its framework adapters treat receipt as necessary evidence, no be proof say external effect happen.

The choice between making your own and using library dey similar to the choice between writing your own JWT library and using tested one: both fit make sense; library dey save time and reduce wetin you need audit; starting from scratch dey force you to understand every primitive. This lesson dey teach the from-scratch way so you get foundation for either choice.

## Knowledge Check

Test wetin you understand before you move go the practice exercise.

**1. Dem sign receipt with the agent private Ed25519 key. Auditor get only the public key. Auditor fit verify the receipt offline?**

<details>
<summary>Answer</summary>

Yes. Cryptographic verification need only the public key and the signed bytes. The
auditor still need to get and pin the accepted public key independently from the receipt.
After dem establish that trust configuration, no network call dey necessary.
</details>

**2. Attacker change the `policy_id` field for receipt to claim say more permissive policy govern am. The signature cover the original payload. Wetin go happen during verification?**

<details>
<summary>Answer</summary>

Verification go fail. Dem calculate the signature over the canonical bytes of the original payload; changing any payload field dey change those bytes, so the signature no go valid again. Attacker go need the private key to create fresh valid signature, but e no get am.
</details>

**3. Why receipt include `tool_args_hash` and `result_hash` instead of the raw arguments and result?**

<details>
<summary>Answer</summary>

Two reasons. First, dem fit need to archive or send the receipt for places where leaking the raw content (PII, business data) na problem. Hashing dey keep the receipt small and the content private; auditor fit check say the hash match separate copy of the real content. Second, hashes get fixed size; receipt wey get hashes get limit to im size no matter how large the inputs and outputs be.
</details>

**4. The `previous_receipt_hash` field dey link each receipt to the one before am. If attacker secretly delete one receipt from the middle of chain, wetin go stop to be valid?**

<details>
<summary>Answer</summary>

Every receipt wey come after the one dem delete. Their `previous_receipt_hash` fields no go match the real chain again (because the receipt wey dem refer to don disappear, or the chain don point to another predecessor). To hide the deletion, attacker go need sign every later receipt again, and that one need the issuer private key. If dem sign am again with any other key, e go fail when dem check am with the issuer key.
</details>

**5. If receipt verify without problem, e prove say the agent action correct, sound, or follow policy?**

<details>
<summary>Answer</summary>

No. If dem pin key and chain context, valid receipt prove who sign am, say
the content no change, and say e link to the predecessor wey dem present. E NO prove say the
action correct or happen, say dem evaluate the policy, say the timestamp get
trust, or say the record set complete. Na the most important limit for this lesson.
</details>

## Practice Exercise

Open `code_samples/18-signed-receipts.ipynb` and complete all four sections:

1. **Section 1**: Sign your first receipt and verify am.
2. **Section 2**: Tamper with the receipt and see verification fail.
3. **Section 3**: Build chain of three receipts and verify the chain integrity.
4. **Section 4**: Use the pattern for agent wey Microsoft Agent Framework build: wrap tool call with receipt-signing, then verify the receipt independently.

**Stretch challenge 1:** add one new field wey you choose to the receipt schema (for example, request ID for tracing), update the canonical signing logic to include am, and confirm say verification still fit validate the receipt after e go and come back. Then change the field after signing and confirm say verification fail. This go make you understand how every byte for the canonical encoding dey contribute to the signature.

**Stretch challenge 2:** Use SHA-256 to hash two of your receipts together (join their canonical bytes in one fixed order) and put the digest wey come out as new field for third receipt before you sign am. Verify say all three receipts still fit go and come back. You don build one-step inclusion proof: anybody wey get the third receipt fit prove say the first two dey exist when dem sign am, without showing their content. Na this pattern selective-disclosure receipts dey use for large scale (Merkle commitments, RFC 6962).

## Conclusion

Cryptographic receipts dey give AI agents audit trail wey be:

- **People fit verify am independently with pinned trust**: person wey get accepted public keys and signed bytes fit verify am without depending on any service.
- **E show if person tamper with am**: any change go make the signature invalid.
- **Portable**: receipt na small JSON file; person fit archive am, send am, and verify am anywhere.
- **E follow standards**: e dey use Ed25519 (RFC 8032), JCS (RFC 8785), and SHA-256, wey all be primitives people dey use widely.

Dem no replace input validation, policy enforcement, executor admission,
outcome evidence, completeness controls, or identity infrastructure. Dem be foundation
for those layers. For regulated work or workflow between organizations, receipts dey make specific
issuer statements something auditor fit check independently under im own trust configuration.

The most important thing to remember: receipts prove say particular key sign particular
content. Timestamp wey dem carry na claim from the signer, unless separate time-attestation dey. A
receipt no prove say the content true, say action happen, or say the
record set complete. Make you hold these differences well.

## Production Checklist

When you ready to move from this lesson to deploying agents wey dey sign receipts for real environment:

- [ ] **Move the signing key comot from developer laptop.** Use Azure Key Vault, AWS KMS, or hardware security module. The private key wey dey sign your receipts no suppose ever dey source control or plain text for application machines.
- [ ] **Set up trust for verifier key.** Publish keys through JWK Set or registry, then make the parties wey rely on am pin the accepted issuer identity, key set, and rotation policy outside individual receipts. Key wey dey inside receipt alone no be trust anchor.
- [ ] **Anchor the chain outside.** From time to time, write the latest chain head hash to transparency log (Sigstore Rekor, RFC 3161 timestamp authority, or another internal system) so outside party fit confirm say "this chain dey exist for this time."
- [ ] **Store receipts so nobody fit change dem.** Append-only blob storage (Azure Storage with immutability policies, AWS S3 Object Lock) dey stop insider from rewriting history for storage layer.
- [ ] **Decide how long to keep am.** Plenty compliance rules require make people keep records for many years. Plan for receipt growth (each receipt na ~500 bytes; agent wey make 10K calls every day dey produce ~1.8 GB every year).
- [ ] **Write down wetin receipts no cover.** Receipts prove who sign am, say e no change, and the order. Your runbook suppose clearly list the extra controls wey (input validation, policy enforcement, rate limiting, identity infrastructure) dey work together with receipts for your governance setup.

### You Get More Questions About How to Secure AI Agents?

Join [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) to meet other learners, join office hours, and get answers to your AI Agents questions.

## Beyond This Lesson

This lesson cover how to sign one receipt and sequences wey use hash chain. The same primitives fit join together into some more advanced patterns wey you fit meet as your governance setup dey mature:

- **Selective disclosure.** When dem commit each field for receipt separately (with Merkle tree wey follow RFC 6962 style), you fit show specific fields to specific auditors and prove say the rest no change without revealing dem. E useful when the same receipt need satisfy both complete audit (wey need everything) and data-minimization rules like GDPR (wey want make auditor see only wetin necessary).
- **Receipt revocation.** If person compromise signing key, you need way to mark every receipt wey that key sign as untrusted from one time go forward. Common patterns: signing keys wey expire quickly plus published revocation list, or transparency log wey get revocation entries.
- **Two-party / split-signature receipts.** Some implementations dey split the signed payload into pre-execution (`authorization_*`) and post-execution (`result_*`) parts wey get separate signatures. E useful when different actors or different times produce the authorization decision and the result wey dem observe. E fit join on top the receipt format wey this lesson teach.
- **Payload composition.** Receipt dey seal any bytes wey you put inside am `result_hash`. Real-world payloads often get more detail than result of one tool call: reasoning before decision (model prediction, options wey dem consider, evidence and whether e complete, risk level, accountability chain, gate outcome) all fit dey inside payload, sealed by one receipt. This dey keep receipt format simple while payload schemas fit change for each domain.
- **Conformance between implementations.** Different independent implementations of the same receipt format (Python, TypeScript, Rust, Go) fit verify each other against shared test vectors. If you build your own implementation, checking am against published vectors go confirm say e fit communicate in the same wire format.
- **Moving to post-quantum cryptography.** People dey use Ed25519 widely today, but e no dey resist quantum attacks. Just put `alg` label no mean say you don migrate: profile suppose define ML-DSA key encoding, canonical signed bytes, verification, relying-party policy, downgrade resistance, and how the transition go work. Plan and test dual-signature transition against shared vectors before you claim say everything compatible.

## Extra Resources

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Signed Decision Receipts for Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsible AI for Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-Curve Digital Signature Algorithm (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Canonicalization Scheme (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (Merkle-tree construction wey selective-disclosure receipts dey use)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline-Verifiable Decision Receipts</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Conformance test vectors between implementations</a> for the receipt format wey this lesson use (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl documentation</a> (Ed25519 for Python)

## Previous Lesson

[Make Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->