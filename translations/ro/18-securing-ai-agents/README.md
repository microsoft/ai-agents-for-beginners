[Urmăriți videoclipul lecției: Securizarea agenților AI cu chitanțe criptografice](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Videoclipul lecției și miniatura vor fi adăugate de echipa de conținut Microsoft după îmbinare, urmând modelul lecțiilor 14 / 15.)_

# Securizarea agenților AI cu chitanțe criptografice

## Introducere

În această lecție veți învăța despre:

- De ce sunt importante pistele de audit pentru agenții AI în ceea ce privește conformitatea, depanarea și încrederea.
- Ce este o chitanță criptografică și prin ce diferă de o linie de jurnal nesemnată.
- Cum să produceți o chitanță semnată pentru un apel de instrument al unui agent, în Python simplu.
- Cum să verificați o chitanță offline și să detectați manipulările.
- Cum să înlănțuiți chitanțele astfel încât eliminarea sau reordonarea uneia să rupă lanțul.
- Ce dovedesc chitanțele și ce nu dovedesc în mod explicit.

## Obiective de învățare

După finalizarea acestei lecții, veți ști cum să:

- Identificați modurile de eșec care justifică proveniența criptografică a acțiunilor agenților.
- Produceți o chitanță semnată cu Ed25519 peste un payload JSON canonic.
- Verificați independent o chitanță folosind doar cheia publică a semnatarului.
- Detectați manipulările reluând verificarea unei chitanțe modificate.
- Construiți o secvență de chitanțe înlănțuite prin hash și explicați de ce contează lanțul.
- Recunoașteți limita dintre ceea ce dovedesc chitanțele (atribuire, integritate, ordine) și ceea ce nu dovedesc (corectitudinea acțiunii, validitatea politicii).

## Problema: pista de audit a agentului dvs.

Imaginați-vă că ați implementat un agent AI pentru Contoso Travel. Agentul citește solicitările clienților, apelează un API de zboruri pentru a căuta opțiuni și rezervă locuri în numele clientului. În trimestrul trecut, agentul a procesat 50.000 de rezervări.

Astăzi apare un auditor. Pune o întrebare simplă: „Arătați-mi ce a făcut agentul dvs.”

Îi înmânați fișierele jurnal. Auditorul se uită la ele și pune întrebarea mai dificilă: „De unde știu că aceste jurnale nu au fost editate?”

Aceasta este problema pistei de audit. Majoritatea implementărilor de agenți de astăzi se bazează pe:

- **Jurnale ale aplicației**: scrise chiar de agent, editabile de oricine are acces la sistemul de fișiere.
- **Servicii de jurnalizare în cloud**: rezistente la manipulare la nivel de platformă, dar numai dacă auditorul are încredere în operatorul platformei.
- **Jurnale de tranzacții ale bazei de date**: potrivite pentru modificările bazei de date, dar nu pentru apeluri arbitrare de instrumente.

Niciuna dintre acestea nu poate răspunde la întrebarea auditorului fără să-i ceară să aibă încredere în cineva (în dvs., furnizorul dvs. de cloud, furnizorul bazei dvs. de date). Pentru utilizarea internă, această încredere este adesea acceptabilă. Pentru sarcinile de lucru reglementate (finanțe, sănătate, orice intră sub incidența Actului UE privind IA), nu este.

Chitanțele criptografice restrâng această problemă făcând o declarație semnată verificabilă
independent. Auditorul are în continuare nevoie de un motiv independent pentru a avea încredere în cheia de semnare și
în componenta care a produs declarația. O cheie încorporată dovedește coerența internă,
nu identitatea emitentului sau locul în care a fost aplicată măsura.

## Ce este o chitanță criptografică?

O chitanță este un obiect JSON care înregistrează ce a făcut un agent, semnat cu o semnătură digitală.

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

O chitanță minimală arată astfel:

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

Trei proprietăți fac posibil acest lucru:

1. **Semnătura**. Chitanța este semnată de gateway-ul agentului folosind o cheie privată Ed25519. Oricine deține cheia publică corespunzătoare poate verifica semnătura offline. O parte care se bazează pe aceasta trebuie să fixeze cheia sau să o obțină dintr-un registru de încredere din afara chitanței. Modificarea oricărui câmp semnat invalidează semnătura.

2. **Codificarea canonică**. Înainte de semnare, chitanța este serializată folosind JSON Canonicalization Scheme (JCS, RFC 8785). Astfel se asigură că două implementări care produc aceeași chitanță logică generează rezultate identice la nivel de octeți. Fără canonicalizare, serializatoare JSON diferite ar produce semnături diferite pentru același conținut.

3. **Înlanțuirea hashurilor**. Câmpul `previous_receipt_hash` leagă fiecare chitanță de cea anterioară. Eliminarea sau reordonarea unei chitanțe rupe secvența prezentată. Detectarea trunchierii sau a unei rescrieri controlate de semnatar necesită, de asemenea, un capăt curent al lanțului fixat, un punct de control confirmat independent sau un angajament autentificat pentru o populație închisă.

Împreună, aceste proprietăți oferă trei garanții:

- **Atribuire unei chei**: această cheie a semnat acest conținut. Identitatea organizațională sau umană necesită o asociere de încredere cu cheia.
- **Integritate**: conținutul nu s-a modificat de la semnare.
- **Ordine în secvența verificată**: această chitanță este legată de predecesoarea respectivă.

## Generarea unei chitanțe în Python

Nu aveți nevoie de o bibliotecă specială pentru a genera o chitanță. Primitivele criptografice sunt disponibile pe scară largă, iar logica poate fi scrisă în câteva zeci de linii de Python.

Exercițiile practice din `code_samples/18-signed-receipts.ipynb` parcurg întregul flux. Fișierul `code_samples/18-signed-receipts.execution-receipt.json` aflat sub controlul versiunilor înregistrează hashul exact al notebookului, mediul Python, numărul de celule și verificările din cea mai recentă execuție curată, fără să modifice rezultatele salvate ale lecției. Iată versiunea de sinteză:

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

Acesta este întregul flux de semnare. Exercițiile din notebook parcurg fiecare etapă.

## Verificarea unei chitanțe și detectarea manipulărilor

Verificarea este operația inversă:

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

Această funcție primește o chitanță și cheia publică a emitentului și returnează `True` dacă semnătura este validă și `False` în caz contrar, inclusiv dacă intrarea este malformată. Nu este nevoie de un apel de rețea sau de un serviciu de verificare: odată ce dețineți cheia emitentului, verificarea se face integral local și offline. Totuși, este necesar să obțineți cheia dintr-o sursă diferită de chitanța însăși.

Pentru a vedea detectarea manipulărilor în acțiune, notebookul parcurge următoarele:

1. Generarea unei chitanțe valide și confirmarea faptului că se verifică.
2. Modificarea unui octet din câmpul `tool_args_hash`.
3. Reluarea verificării și observarea eșecului.
4. Manipularea din nou, dar de data aceasta resemnarea cu o cheie generată de atacator și încorporarea acelei chei în chitanță.

Merită să zăboviți asupra pasului 4. Chitanța este coerentă intern: semnătura sa este autentică pentru conținutul său și pentru cheia pe care o conține, deci se verifică folosind cheia din interiorul ei. Eșuează numai când este verificată cu cheia reală a emitentului. Pașii 2 și 3 detectează un atacator care nu s-a obosit să semneze din nou; pasul 4 îl detectează pe cel care a făcut-o.

Aceasta este demonstrația practică a faptului că chitanțele fac manipulările detectabile: orice modificare a unui câmp semnat invalidează semnătura, cu condiția să verificați folosind o cheie pe care atacatorul nu a furnizat-o. Obiectul `signature` în sine nu face parte din octeții semnați, de aceea cheia cu care verificați trebuie să provină dintr-o sursă diferită de chitanță.

## Înlanțuirea chitanțelor pentru agenți cu mai mulți pași

O singură chitanță semnată protejează o acțiune. Un lanț de chitanțe protejează o secvență.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Fiecare chitanță înregistrează hashul chitanței anterioare. Pentru a elimina pe ascuns chitanța 2, un atacator ar trebui fie:

- Să modifice câmpul `previous_receipt_hash` al chitanței 3 (ceea ce invalidează semnătura chitanței 3), SAU
- Să falsifice o nouă semnătură pentru o chitanță 3 modificată (ceea ce necesită cheia privată a agentului).

Dacă cheia privată se află într-un seif hardware pentru chei, iar verificatorii controlează fiecare chitanță folosind cheia publică a emitentului, obținută independent (un JWK Set publicat sau o valoare fixată în configurație), niciunul dintre atacuri nu este fezabil fără a fi detectat. Publicarea cheii în fiecare chitanță nu este suficientă: un atacator poate semna din nou cu propria cheie și o poate încorpora pe aceea în locul celeilalte; acesta este cazul fixture `04_resigned_receipt.json`.

Notebookul parcurge următoarele:

1. Construirea unui lanț de trei chitanțe.
2. Verificarea faptului că `previous_receipt_hash` al fiecărei chitanțe corespunde hashului real al chitanței anterioare.
3. Manipularea unei chitanțe din mijloc și observarea ruperii lanțului exact în acel punct.

Astfel se produce o pistă de audit pe care un auditor extern o poate verifica folosind
propriile chei de emitent fixate și punctele de control ale lanțului, fără să aibă încredere în depozitul dvs. de jurnale modificabil.

## Ce dovedesc chitanțele (și ce nu dovedesc)

Aceasta este cea mai importantă secțiune a lecției. Chitanțele sunt puternice, dar puterea lor are limite.

**Chitanțele dovedesc trei lucruri:**

1. **Atribuirea**: o anumită cheie a semnat un anumit payload.
2. **Integritatea**: payloadul nu s-a modificat de la semnare.
3. **Ordinea într-o secvență prezentată și verificată**: această chitanță este legată de predecesoarea respectivă.

**Chitanțele NU dovedesc:**

1. **Corectitudinea**: faptul că acțiunea agentului a fost cea potrivită. O chitanță poate fi semnată la fel de corect pentru un răspuns greșit ca pentru unul corect.
2. **Conformitatea cu politica**: faptul că politica la care se face referire în `policy_id` a fost evaluată efectiv sau că ar fi permis această acțiune dacă ar fi fost verificată. Chitanța înregistrează ceea ce s-a afirmat, nu ceea ce s-a impus.
3. **Identitatea dincolo de cheie**: chitanța spune „această cheie a semnat acest conținut”. Nu spune „acest om a autorizat acest lucru”. Asocierea unei chei cu o persoană sau o organizație necesită o infrastructură de identitate separată (un director, un registru de chei publice etc.).
4. **Adevărul intrărilor**: dacă agentul primește un prompt manipulat și acționează în baza lui, chitanța înregistrează fidel acțiunea. Chitanțele sunt ulterioare validării intrărilor, nu un substitut pentru aceasta.
5. **Executarea sau efectul în lumea reală**: o chitanță emisă după apel înregistrează ceea ce emitentul pretinde că s-a întâmplat. Dovedirea acceptării sau reconcilierea unui efect extern necesită dovezi de la executorul efectiv sau de la limita furnizorului.
6. **Exhaustivitatea**: absența unei chitanțe poate însemna că acțiunea a fost blocată, omisă, pierdută sau neinstrumentată. Absența devine o dovadă numai într-o populație închisă și autentificată.
7. **Timpul de încredere**: un marcaj temporal semnat dovedește că semnatarul a furnizat acea valoare, nu că valoarea era corectă. Timpul de încredere necesită o autoritate temporală separată sau un punct de control confirmat.

**Cheia din chitanță nu este cheia cu care verificați.** Acest lucru decurge din punctul 3 și este locul în care distincția trebuie să vă schimbe codul, nu doar înțelegerea. `public_key` din exemplul de mai sus este inclus pentru ca exemplul să fie autonom. Un verificator nu trebuie să aibă niciodată încredere în ea. Oricine poate lua o chitanță, o poate modifica, o poate semna cu o cheie generată de el și poate încorpora acea cheie; rezultatul se verifică perfect în raport cu sine însuși. Acesta este fixture `04_resigned_receipt.json` din `sample_receipts/` și de aceea `verify_receipt` de mai sus primește cheia ca argument în loc să o citească din chitanță. Obțineți cheia emitentului independent, din JWK Set din Lista de verificare pentru producție de mai jos sau dintr-o altă ancoră fixată în prealabil, și verificați folosind acea cheie. O semnătură verificată cu o cheie primită în același plic dovedește doar că plicul este coerent intern.

Această limită contează din două motive:

- Vă arată la ce sunt utile chitanțele: fac comportamentul agentului auditabil și rezistent la manipulare, inclusiv între organizații.
- Vă arată de ce straturi suplimentare aveți în continuare nevoie: validarea intrărilor (Lecția 6), aplicarea politicilor (abordată pe scurt mai jos) și infrastructura de identitate (în afara scopului acestei lecții).

O greșeală frecventă este să presupuneți că „avem chitanțe” înseamnă „suntem guvernați”. Nu înseamnă. Chitanțele sunt o fundație. Guvernanța este sistemul construit deasupra acesteia.

## Asocierea semnăturii unui aprobator cu acțiunea exactă

Punctul 3 de mai sus merită propria secțiune: o chitanță de acțiune spune „această cheie a semnat acest conținut”, niciodată „un om a autorizat acest lucru”. Pentru acțiunile cu risc ridicat (rambursări, ștergeri, transferuri bancare), o semnătură separată a aprobatorului poate asocia acțiunea exactă. Asocierea acelei chei cu un om și verificarea prezenței omului rămân responsabilități separate.

Notebookul următor `code_samples/human-authorization-receipts.ipynb` adaugă un al doilea tip de chitanță, `human.approval.v1`, cu aceeași structură de plic ca chitanțele lecției (un payload tipizat semnat cu Ed25519 peste octeții săi canonici JCS, iar obiectul `signature` în afara octeților semnați). O cheie de aprobator semnează **acțiunea canonică integrală și digestul acesteia**; o cheie de agent semnează o afirmație care conține **același digest al acțiunii** și un `parent_approval_ref`, `receipt_hash` al aprobării, aceeași convenție ca `previous_receipt_hash` din lanțul construit mai sus. Un singur `verify_chain` parcurge ambele artefacte folosind **registre de chei fixate separate** (cheile aprobatorilor față de cheile agenților), astfel încât traseul de cod este comun, dar autoritățile nu se confundă niciodată.

Proprietatea oferită, formulată cu atenție: *cheia fixată a aprobatorului a semnat exact această
acțiune, iar cheia agentului a semnat ulterior o declarație care conține același digest al acțiunii.*
Aceasta este o dovadă utilă, dar nu demonstrează de la sine că acțiunea a fost executată. Pentru
a controla execuția, aprobarea exactă trebuie, de asemenea, rezervată și consumată o singură dată la
limita executorului efectiv; rezultatele necunoscute de la furnizor trebuie să rămână necunoscute, în loc să fie
reîncercate orbește. Fixture-urile de refuz din notebook testează stratul lanțului de chitanțe:

- manipularea, confuzia de autoritate delegată, cheile falsificate de oricare dintre părți și intrările malformate;
- **autoritatea expirată**: o semnătură care încă se verifică, dar este oricum refuzată deoarece versiunea politicii s-a schimbat, cheia aprobatorului a fost retrasă din registrul fixat sau aprobarea a expirat înainte de momentul de verificare furnizat;
- **substituirea digestului**: o chitanță de acțiune semnată valid care indică o aprobare *reală* ce autorizează o acțiune canonică *diferită*.

Fiecare eșec este refuzat cu un motiv distinct, astfel încât auditorul care citește un refuz poate afla dacă autoritatea a expirat sau dacă acțiunea declarată s-a schimbat. Verificarea este doar pentru citire și poate fi repetată: nu consumă aprobarea și nu invocă un furnizor. Un executor separat are nevoie de protecție durabilă și atomică împotriva reluării și de rezultate explicite de succes, eșec și nedeterminare. Chitanța de aprobare umană este o compoziție didactică definită de această lecție, nu un tip de chitanță definit de `draft-farley-acta-signed-receipts`.

## Referințe pentru producție

Codul Python din această lecție este intenționat minimal, astfel încât să puteți citi fiecare linie și să înțelegeți exact ce se întâmplă. În producție, aveți două opțiuni:

1. **Construiți direct pe baza primitivelor criptografice.** Cele 50 de linii pe care le-ați văzut mai sus sunt suficiente pentru multe cazuri de utilizare. PyNaCl (Ed25519) și pachetul `jcs` (JSON canonic) sunt biblioteci bine întreținute și auditate.

2. **Folosiți o bibliotecă de producție pentru chitanțe.** Mai multe proiecte open-source implementează același tipar cu funcționalități suplimentare (rotația cheilor, verificare în lot, distribuirea seturilor JWK, integrare cu motoare de politici):
   - Fluxul de semnare folosește convențiile JCS și privind domeniul de aplicare al semnăturii dintr-un Internet-Draft IETF independent ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revizia 02). Chitanța educațională simplă din această lecție diferă de anvelopa `{payload, signature}` din draft și nu este prezentată ca o implementare conformă. Draftul publică o suită comună de teste de conformitate ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) pentru implementările care vizează formatul său de transfer.
   - Microsoft Agent Governance Toolkit compune chitanțele cu decizii de politică bazate pe Cedar; consultați Tutorialul 33 din acel depozit pentru un exemplu de la un capăt la altul.
   - Pachetele `protect-mcp` (npm) și `@veritasacta/verify` (npm) oferă o implementare bazată pe Node pentru semnarea chitanțelor și verificarea offline, concepută pentru a integra orice server MCP cu o pistă de audit cu dovezi de falsificare, inclusiv un flux de co-semnare în așteptare în care o acțiune pusă pe pauză emite o chitanță de aprobare asociată cu digestul acțiunii (susținută de WebAuthn în fluxul desktop), același tipar de chitanță de aprobare ca în notebookul de mai sus privind autorizarea umană.
   - SDK-ul Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) oferă același tipar de semnare Ed25519 + JCS în Python, cu integrări LangChain și CrewAI, inclusiv vectori de testare pentru validare încrucișată publicați și o mapare de conformitate contribuită prin [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** oferă un nivel complementar de aplicare a acțiunilor exacte: chitanțe de aprobare verificabile offline, autoritate WebAuthn sau de cvorum fixată, consumare unică la limita executorului și o cale explicită pentru rezultate nedeterminate. Adaptoarele sale pentru cadre de lucru tratează o chitanță drept dovadă necesară, nu drept dovadă că a avut loc un efect extern.

Alegerea între a vă construi propria soluție și a folosi o bibliotecă reflectă alegerea dintre a vă scrie propria bibliotecă JWT și a folosi una testată: ambele variante sunt rezonabile; biblioteca economisește timp și reduce suprafața de audit; abordarea de la zero vă obligă să înțelegeți fiecare primitivă. Această lecție vă învață abordarea de la zero, astfel încât să aveți bazele pentru oricare dintre opțiuni.

## Verificarea cunoștințelor

Testați-vă înțelegerea înainte de a trece la exercițiul practic.

**1. O chitanță este semnată cu cheia privată Ed25519 a agentului. Auditorul are doar cheia publică. Poate auditorul verifica chitanța offline?**

<details>
<summary>Răspuns</summary>

Da, verificarea criptografică necesită doar cheia publică și octeții semnați. Auditorul
trebuie totuși să obțină și să fixeze cheia publică acceptată independent de chitanță.
După stabilirea acelei configurații de încredere, nu este necesar niciun apel de rețea.
</details>

**2. Un atacator modifică câmpul `policy_id` al unei chitanțe pentru a pretinde că aceasta a fost guvernată de o politică mai permisivă. Semnătura a fost calculată pentru payloadul original. Ce se întâmplă în timpul verificării?**

<details>
<summary>Răspuns</summary>

Verificarea eșuează. Semnătura a fost calculată pentru octeții canonici ai payloadului original; modificarea oricărui câmp al payloadului schimbă acei octeți, ceea ce invalidează semnătura. Atacatorul ar avea nevoie de cheia privată pentru a produce o nouă semnătură validă, pe care nu o deține.
</details>

**3. De ce include chitanța un `tool_args_hash` și un `result_hash` în locul argumentelor și rezultatului brute?**

<details>
<summary>Răspuns</summary>

Din două motive. În primul rând, poate fi necesar ca chitanța să fie arhivată sau transmisă în medii în care divulgarea conținutului brut (date cu caracter personal, date comerciale) este o problemă. Hasharea menține chitanța compactă și păstrează confidențialitatea conținutului; auditorul verifică dacă hashul corespunde unei copii stocate separat a conținutului real. În al doilea rând, hashurile au o dimensiune fixă; dimensiunea unei chitanțe care conține hashuri este limitată, indiferent de mărimea intrărilor și ieșirilor.
</details>

**4. Câmpul `previous_receipt_hash` leagă fiecare chitanță de predecesoarea sa. Dacă un atacator șterge în tăcere o chitanță din mijlocul unui lanț, ce devine invalid?**

<details>
<summary>Răspuns</summary>

Toate chitanțele care au urmat celei șterse. Câmpurile lor `previous_receipt_hash` nu mai corespund lanțului real (deoarece chitanța la care făceau referire nu mai există sau lanțul indică acum un alt predecesor). Pentru a ascunde ștergerea, atacatorul ar trebui să semneze din nou toate chitanțele ulterioare, ceea ce necesită cheia privată a emitentului. O nouă semnătură cu orice altă cheie nu trece verificarea efectuată cu cheia emitentului.
</details>

**5. O chitanță se verifică fără probleme. Dovedește acest lucru că acțiunea agentului a fost corectă, validă sau conformă cu politica?**

<details>
<summary>Răspuns</summary>

Nu. În contextul unei chei fixate și al lanțului, o chitanță validă dovedește atribuirea semnăturii,
integritatea conținutului și legătura cu predecesorul prezentat. NU dovedește că
acțiunea a fost corectă sau executată, că politica a fost evaluată, că marca temporală este
de încredere sau că setul de înregistrări este complet. Aceasta este cea mai importantă limită a lecției.
</details>

## Exercițiu practic

Deschideți `code_samples/18-signed-receipts.ipynb` și completați toate cele patru secțiuni:

1. **Secțiunea 1**: Semnați prima chitanță și verificați-o.
2. **Secțiunea 2**: Modificați chitanța și observați eșecul verificării.
3. **Secțiunea 3**: Construiți un lanț de trei chitanțe și verificați integritatea lanțului.
4. **Secțiunea 4**: Aplicați tiparul unui agent construit cu Microsoft Agent Framework: integrați un apel de instrument în semnarea chitanței, apoi verificați chitanța în mod independent.

**Provocare suplimentară 1:** extindeți schema chitanței cu un câmp suplimentar la alegere (de exemplu, un ID de solicitare pentru urmărire), actualizați logica de semnare canonică pentru a-l include și confirmați că verificarea permite în continuare serializarea și deserializarea chitanței fără modificări. Apoi modificați câmpul după semnare și confirmați că verificarea eșuează. Astfel veți înțelege cum contribuie fiecare octet al codificării canonice la semnătură.

**Provocare suplimentară 2:** calculați hashul SHA-256 pentru două dintre chitanțele voastre (concatenând octeții lor canonici într-o ordine deterministă) și încorporați digestul rezultat ca un câmp nou într-o a treia chitanță înainte de a o semna. Verificați că toate cele trei chitanțe pot fi în continuare serializate și deserializate fără modificări. Tocmai ați construit o dovadă de includere cu un singur pas: oricine deține a treia chitanță poate dovedi că primele două existau în momentul semnării acesteia, fără a dezvălui conținutul lor. Acesta este tiparul folosit la scară de chitanțele cu divulgare selectivă (angajamente Merkle, RFC 6962).

## Concluzie

Chitanțele criptografice oferă agenților AI o pistă de audit care este:

- **Verificabilă independent pe baza unei încrederi fixate**: o parte care deține cheile publice acceptate și octeții semnați poate verifica fără dependență de un serviciu.
- **Cu dovezi de falsificare**: orice modificare invalidează semnătura.
- **Portabilă**: o chitanță este un fișier JSON mic; poate fi arhivată, transmisă și verificată oriunde.
- **Aliniată la standarde**: construită pe Ed25519 (RFC 8032), JCS (RFC 8785) și SHA-256, primitive utilizate pe scară largă.

Ele nu înlocuiesc validarea intrărilor, aplicarea politicilor, admiterea executorului,
dovezile privind rezultatul, controalele de exhaustivitate sau infrastructura de identitate. Ele sunt o bază
pentru aceste niveluri. În fluxurile de lucru reglementate sau dintre mai multe organizații, chitanțele fac ca declarațiile specifice ale
emitentului să poată fi verificate independent folosind propria configurație de încredere a auditorului.

Cea mai importantă idee de reținut: chitanțele dovedesc că o anumită cheie a semnat un anumit
conținut. O marcă temporală inclusă este o declarație a semnatarului, dacă nu este atestată temporal separat. O
chitanță nu dovedește că conținutul ei era adevărat, că o acțiune a fost executată sau că
setul de înregistrări este complet. Păstrați clar aceste distincții.

## Listă de verificare pentru producție

Când sunteți gata să treceți de la această lecție la implementarea agenților cu chitanțe semnate într-un mediu real:

- [ ] **Mutați cheia de semnare în afara laptopului de dezvoltare.** Folosiți Azure Key Vault, AWS KMS sau un modul de securitate hardware. Cheia privată care semnează chitanțele nu trebuie să se afle niciodată în controlul versiunilor sau în text simplu pe mașinile aplicației.
- [ ] **Stabiliți încrederea în cheile verificatorului.** Publicați cheile printr-un set JWK sau un registru, apoi configurați părțile care se bazează pe ele să fixeze identitatea acceptată a emitentului, setul de chei și politica de rotație în afara chitanțelor individuale. O cheie inclusă direct nu este singură un punct de ancorare a încrederii.
- [ ] **Ancorați lanțul extern.** Scrieți periodic hashul celei mai recente valori de capăt a lanțului într-un jurnal de transparență (Sigstore Rekor, o autoritate de marcare temporală RFC 3161 sau un al doilea sistem intern), astfel încât o parte externă să poată confirma „acest lanț exista la acest moment”.
- [ ] **Stocați chitanțele în mod imuabil.** Stocarea de obiecte cu adăugare exclusivă (Azure Storage cu politici de imuabilitate, AWS S3 Object Lock) împiedică un angajat din interior să rescrie istoricul la nivelul stocării.
- [ ] **Stabiliți perioada de păstrare.** Multe regimuri de conformitate impun păstrarea pe mai mulți ani. Planificați creșterea volumului de chitanțe (fiecare chitanță are ~500 de octeți; un agent care face 10K de apeluri pe zi produce ~1,8 GB pe an).
- [ ] **Documentați ce nu acoperă chitanțele.** Chitanțele dovedesc atribuirea, integritatea și ordonarea. Ghidul vostru de operare ar trebui să enumere explicit ce controale suplimentare (validarea intrărilor, aplicarea politicilor, limitarea ratei, infrastructura de identitate) fac parte din postura voastră de guvernanță alături de chitanțe.

### Aveți mai multe întrebări despre securizarea agenților AI?

Alăturați-vă [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările voastre despre agenții AI.

## Dincolo de această lecție

Această lecție acoperă semnarea unei singure chitanțe și secvențele legate prin hashuri. Aceleași primitive pot fi combinate în mai multe tipare avansate pe care le-ați putea întâlni pe măsură ce postura voastră de guvernanță se maturizează:

- **Divulgare selectivă.** Când câmpurile unei chitanțe sunt angajate independent (arbore Merkle de tip RFC 6962), puteți dezvălui anumite câmpuri anumitor auditori și puteți dovedi că restul nu au fost modificate, fără a le expune. Este util când aceeași chitanță trebuie să satisfacă atât un audit cuprinzător (care cere exhaustivitate), cât și reglementări privind minimizarea datelor, precum GDPR (care impun ca auditorul să vadă cât mai puțin posibil).
- **Revocarea chitanțelor.** Dacă o cheie de semnare este compromisă, aveți nevoie de o modalitate de a marca drept nefiabile toate chitanțele semnate cu acea cheie începând cu un anumit moment. Tipare standard: chei de semnare cu durată scurtă de viață plus o listă de revocare publicată sau un jurnal de transparență cu înregistrări de revocare.
- **Chitanțe bilaterale / cu semnături separate.** Unele implementări împart payloadul semnat în jumătăți anterioare execuției (`authorization_*`) și ulterioare execuției (`result_*`), cu semnături independente; acest lucru este util când decizia de autorizare și rezultatul observat sunt produse de actori diferiți sau în momente diferite. Acest tipar se adaugă formatului de chitanță predat în această lecție.
- **Compoziția payloadului.** O chitanță sigilează orice octeți includeți în `result_hash`. În practică, payloadurile sunt adesea mai bogate decât rezultatul unui singur apel de instrument: raționamentul anterior deciziei (predicția modelului, opțiunile luate în considerare, dovezile și exhaustivitatea lor, postura de risc, lanțul de responsabilitate, rezultatul porții de control) poate fi inclus în payload și sigilat printr-o singură chitanță. Astfel, formatul chitanței rămâne minimal, permițând în același timp evoluția schemelor payloadurilor în funcție de domeniu.
- **Conformitatea între implementări.** Mai multe implementări independente ale aceluiași format de chitanță (Python, TypeScript, Rust, Go) se verifică reciproc folosind vectori de testare comuni. Dacă vă construiți propria implementare, validarea ei cu vectorii publicați confirmă compatibilitatea formatului de transfer.
- **Migrarea post-cuantică.** Ed25519 este utilizat pe scară largă astăzi, dar nu este rezistent la calculul cuantic. O etichetă `alg` singură nu înseamnă migrare: un profil trebuie să definească codificarea cheilor ML-DSA, octeții semnați canonici, verificarea, politica părții care se bazează pe semnătură, rezistența la retrogradare și semantica tranziției. Planificați și testați o tranziție cu semnături duale folosind vectori comuni înainte de a face afirmații privind compatibilitatea.

## Resurse suplimentare

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internet-Draft IETF: Chitanțe de decizie semnate pentru controlul accesului de la mașină la mașină</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsabilă pentru Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmul de semnătură digitală pe curbe Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Schema de canonizare JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparența certificatelor</a> (construcție de arbore Merkle folosită de chitanțele cu divulgare selectivă)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorialul 33: Chitanțe de decizie verificabile offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vectori de testare a conformității între implementări</a> pentru formatul chitanței folosit în această lecție (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentația PyNaCl</a> (Ed25519 în Python)

## Lecția anterioară

[Crearea agenților AI locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->