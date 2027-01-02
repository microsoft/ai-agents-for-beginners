[Urmăriți videoclipul lecției: Securizarea agenților AI cu dovezi criptografice](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Videoclipul lecției și miniatura vor fi adăugate de echipa de conținut Microsoft după îmbinare, urmând modelul lecției 14 / 15.)_

# Securizarea agenților AI cu dovezi criptografice

## Introducere

În această lecție vom aborda:

- De ce sunt importante pistele de audit pentru agenții AI în ceea ce privește conformitatea, depanarea și încrederea.
- Ce este o dovadă criptografică și prin ce diferă de o linie de jurnal nesemnată.
- Cum se produce în Python simplu o dovadă semnată pentru apelul unui instrument de către un agent.
- Cum se verifică o dovadă offline și se detectează modificările neautorizate.
- Cum se leagă dovezile în lanț, astfel încât eliminarea sau reordonarea uneia să rupă lanțul.
- Ce demonstrează dovezile și ce nu demonstrează în mod explicit.

## Obiectivele lecției

După finalizarea acestei lecții, veți ști cum să:

- Identificați modurile de eșec care justifică proveniența criptografică a acțiunilor agenților.
- Produceți o dovadă semnată cu Ed25519 pe baza unei sarcini utile JSON canonice.
- Verificați independent o dovadă folosind numai cheia publică a semnatarului.
- Detectați modificările neautorizate reluând verificarea unei dovezi modificate.
- Construiți o secvență de dovezi legate prin hash și explicați de ce contează lanțul.
- Recunoașteți limita dintre ceea ce demonstrează dovezile (atribuirea, integritatea, ordonarea) și ceea ce nu demonstrează (corectitudinea acțiunii, validitatea politicii).

## Problema: pista de audit a agentului vostru

Imaginați-vă că ați implementat un agent AI pentru Contoso Travel. Agentul citește solicitările clienților, apelează un API de zboruri pentru a căuta opțiuni și rezervă locuri în numele clienților. În ultimul trimestru, agentul a procesat 50.000 de rezervări.

Astăzi vine un auditor. Pune o întrebare simplă: „Arătați-mi ce a făcut agentul vostru.”

Îi dați fișierele jurnal. Auditorul le privește și pune întrebarea mai dificilă: „De unde știu că aceste jurnale nu au fost modificate?”

Aceasta este problema pistei de audit. Majoritatea implementărilor de agenți se bazează astăzi pe:

- **Jurnale ale aplicației**: scrise chiar de agent, editabile de oricine are acces la sistemul de fișiere.
- **Servicii de jurnalizare în cloud**: care oferă protecție împotriva modificărilor neautorizate la nivelul platformei, dar numai dacă auditorul are încredere în operatorul platformei.
- **Jurnale de tranzacții ale bazei de date**: potrivite pentru modificările bazei de date, dar nu și pentru apelurile arbitrare ale instrumentelor.

Niciuna dintre acestea nu poate răspunde la întrebarea auditorului fără să-i ceară acestuia să aibă încredere în cineva (în voi, în furnizorul vostru de servicii cloud, în furnizorul bazei de date). Pentru uz intern, această încredere este adesea acceptabilă. Pentru sarcini de lucru reglementate (finanțe, sănătate, orice intră sub incidența Regulamentului UE privind IA), nu este.

Dovezile criptografice restrâng această problemă printr-o declarație semnată, verificabilă independent.
Auditorul are în continuare nevoie de un motiv, obținut pe altă cale, pentru a avea încredere în cheia de semnare și în
componenta care a produs declarația. O cheie inclusă în dovadă demonstrează coerența internă,
nu identitatea emitentului sau locul aplicării măsurilor de control.

## Ce este o dovadă criptografică?

O dovadă este un obiect JSON care consemnează ce a făcut un agent și este semnat cu o semnătură digitală.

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

O dovadă minimală arată astfel:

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

1. **Semnătura**. Dovada este semnată de gateway-ul agentului folosind o cheie privată Ed25519. Oricine deține cheia publică corespunzătoare poate verifica semnătura offline. Partea care se bazează pe dovadă trebuie să fixeze acea cheie sau să o obțină dintr-un registru de încredere din afara dovezii. Modificarea oricărui câmp semnat invalidează semnătura.

2. **Codificarea canonică**. Înainte de semnare, dovada este serializată folosind JSON Canonicalization Scheme (JCS, RFC 8785). Astfel, două implementări care produc aceeași dovadă logică generează rezultate identice la nivel de octeți. Fără canonizare, serializatoare JSON diferite ar genera semnături diferite pentru același conținut.

3. **Legarea prin hash**. Câmpul `previous_receipt_hash` leagă fiecare dovadă de cea anterioară. Eliminarea sau reordonarea unei dovezi rupe secvența prezentată. Detectarea trunchierii sau a unei rescrieri controlate de semnatar necesită și fixarea capului curent al lanțului, un punct de control verificat independent sau un angajament autentificat asupra unei populații închise.

Împreună, aceste proprietăți oferă trei garanții:

- **Atribuirea unei chei**: această cheie a semnat acest conținut. Identitatea organizațională sau umană necesită o asociere de încredere cu cheia.
- **Integritate**: conținutul nu a fost modificat de la semnare.
- **Ordonarea în cadrul secvenței verificate**: această dovadă face trimitere la dovada precedentă.

## Producerea unei dovezi în Python

Nu aveți nevoie de o bibliotecă specială pentru a produce o dovadă. Primitivele criptografice sunt disponibile pe scară largă, iar logica necesită doar câteva zeci de linii de Python.

Exercițiile practice din `code_samples/18-signed-receipts.ipynb` parcurg întregul proces. Fișierul controlat prin gestionarea versiunilor `code_samples/18-signed-receipts.execution-receipt.json` înregistrează hash-ul exact al notebook-ului, mediul Python, numărul de celule și verificările efectuate la ultima execuție curată, fără să modifice rezultatele salvate ale lecției. Iată un rezumat:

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

Acesta este întregul proces de semnare. Exercițiile din notebook parcurg fiecare pas.

## Verificarea unei dovezi și detectarea modificărilor neautorizate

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

Această funcție primește o dovadă și cheia publică a emitentului și returnează `True` dacă semnătura este validă și `False` în caz contrar, inclusiv dacă intrarea este malformată. Nu este necesar niciun apel de rețea și niciun serviciu de verificare: odată ce dețineți cheia emitentului, verificarea se face în întregime local și offline. Totuși, este nevoie de acea cheie, obținută din altă parte decât din dovadă.

Pentru a vedea detectarea modificărilor neautorizate în acțiune, notebook-ul parcurge următorii pași:

1. Se produce o dovadă validă și se confirmă că trece verificarea.
2. Se modifică un octet din câmpul `tool_args_hash` .
3. Se reia verificarea și se constată că aceasta eșuează.
4. Se modifică din nou dovada, dar de data aceasta se semnează din nou cu o cheie generată de atacator și se încorporează cheia în dovadă.

Merită să vă opriți asupra pasului 4. Dovada este coerentă intern: semnătura sa este autentică pentru conținutul său și pentru cheia pe care o conține, așa că trece verificarea dacă se folosește cheia inclusă. Eșuează numai când este verificată cu cheia reală a emitentului. Pașii 2 și 3 detectează un atacator care nu s-a obosit să semneze din nou; pasul 4 îl detectează pe cel care a făcut-o.

Aceasta este demonstrația practică a faptului că dovezile indică modificările neautorizate: orice schimbare a unui câmp semnat invalidează semnătura, cu condiția să verificați folosind o cheie pe care atacatorul nu a furnizat-o. Obiectul `signature` în sine nu face parte din octeții semnați, motiv pentru care cheia folosită la verificare trebuie obținută din altă parte decât din dovadă.

## Legarea în lanț a dovezilor pentru agenți cu mai mulți pași

O singură dovadă semnată protejează o acțiune. Un lanț de dovezi protejează o secvență.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Fiecare dovadă înregistrează hash-ul dovezii precedente. Pentru a elimina discret dovada 2, un atacator ar trebui fie să:

- Modifice câmpul `previous_receipt_hash` din dovada 3 (ceea ce invalidează semnătura dovezii 3), FIE
- Falsifice o semnătură nouă pentru o dovadă 3 modificată (ceea ce necesită cheia privată a agentului).

Dacă cheia privată se află într-un seif hardware pentru chei, iar verificatorii verifică fiecare dovadă cu cheia publică a emitentului, obținută independent (dintr-un set JWK publicat sau dintr-o valoare de configurare fixată), niciunul dintre atacuri nu este posibil fără a fi detectat. Publicarea cheii în fiecare dovadă nu este suficientă: un atacator poate semna din nou cu propria cheie și o poate încorpora pe aceasta, situație acoperită de fixture `04_resigned_receipt.json`.

Notebook-ul parcurge următorii pași:

1. Se construiește un lanț de trei dovezi.
2. Se verifică dacă hash-ul fiecărei dovezi `previous_receipt_hash` corespunde hash-ului real al dovezii precedente.
3. Se modifică o dovadă din mijloc și se observă că lanțul se rupe exact în acel punct.

Astfel se produce o pistă de audit pe care un auditor extern o poate verifica folosind
propriile chei de emitent fixate și puncte de control ale lanțului, fără să aibă încredere în magazinul vostru de jurnale modificabile.

## Ce demonstrează dovezile (și ce nu demonstrează)

Aceasta este cea mai importantă secțiune a lecției. Dovezile sunt puternice, dar puterea lor are limite.

**Dovezile demonstrează trei lucruri:**

1. **Atribuirea**: o anumită cheie a semnat o anumită sarcină utilă.
2. **Integritatea**: sarcina utilă nu a fost modificată de la semnare.
3. **Ordonarea în cadrul unei secvențe prezentate și verificate**: această dovadă face trimitere la dovada precedentă.

**Dovezile NU demonstrează:**

1. **Corectitudinea**: că acțiunea agentului a fost cea corectă. O dovadă poate fi semnată la fel de ușor pentru un răspuns greșit ca pentru unul corect.
2. **Conformitatea cu politica**: că politica la care se face referire în `policy_id` a fost într-adevăr evaluată sau că ar fi permis această acțiune dacă ar fi fost verificată. Dovada înregistrează ceea ce s-a afirmat, nu ceea ce s-a aplicat.
3. **Identitatea dincolo de cheie**: dovada spune „această cheie a semnat acest conținut”. Nu spune „această persoană a autorizat acest lucru”. Asocierea unei chei cu o persoană sau o organizație necesită o infrastructură de identitate separată (un director, un registru de chei publice etc.).
4. **Adevărul datelor de intrare**: dacă agentul primește o solicitare manipulată și acționează pe baza ei, dovada înregistrează fidel acțiunea. Dovezile sunt ulterioare validării datelor de intrare, nu un substitut pentru aceasta.
5. **Executarea sau efectul în lumea reală**: o dovadă emisă după apel înregistrează ceea ce emitentul susține că s-a întâmplat. Dovedirea acceptării sau reconcilierea unui efect extern necesită dovezi de la executantul efectiv sau de la limita furnizorului.
6. **Exhaustivitatea**: absența unei dovezi poate însemna că acțiunea a fost blocată, omisă, pierdută sau că nu a fost instrumentată. Absența devine o dovadă numai în cadrul unei populații închise și autentificate.
7. **Timpul de încredere**: o marcă temporală semnată dovedește că semnatarul a inclus acea valoare, nu că valoarea era corectă. Timpul de încredere necesită o autoritate temporală separată sau un punct de control verificat.

**Cheia din dovadă nu este cheia cu care verificați.** Acest lucru rezultă din punctul 3 și este singurul loc în care distincția trebuie să vă schimbe codul, nu doar modul de înțelegere. Câmpul `public_key` din exemplul de mai sus este prezent pentru ca exemplul să fie autonom. Un verificator nu trebuie să aibă niciodată încredere în el. Oricine poate lua o dovadă, o poate modifica, o poate semna cu o cheie generată de sine și poate încorpora acea cheie; rezultatul trece perfect verificarea folosind propria cheie. Aceasta este demonstrată de fixture `04_resigned_receipt.json` din `sample_receipts/`, iar de aceea funcția `verify_receipt` de mai sus primește cheia ca argument, în loc să o citească din dovadă. Obțineți cheia emitentului independent, din setul JWK din Lista de verificare pentru producție de mai jos sau dintr-un alt punct de încredere fixat dinainte, și verificați folosind acea cheie. O semnătură verificată cu o cheie primită în același plic dovedește doar că plicul este coerent intern.

Această limită contează din două motive:

- Vă arată la ce sunt utile dovezile: fac comportamentul agenților verificabil și detectabil în caz de modificări neautorizate, chiar și între organizații.
- Vă arată ce straturi suplimentare vă mai trebuie: validarea datelor de intrare (Lecția 6), aplicarea politicilor (abordată pe scurt mai jos)și infrastructura de identitate (în afara domeniului acestei lecții).

O greșeală frecventă este să presupuneți că „avem dovezi” înseamnă „suntem guvernați”. Nu înseamnă asta. Dovezile sunt o fundație. Guvernanța este sistemul pe care îl construiți deasupra ei.

## Asocierea semnăturii unui aprobator cu acțiunea exactă

Punctul 3 de mai sus merită o secțiune separată: o dovadă de acțiune spune „această cheie a semnat acest conținut”, niciodată „o persoană a autorizat acest lucru”. Pentru acțiuni cu risc ridicat (rambursări, ștergeri, transferuri bancare), o semnătură separată a aprobatorului poate asocia aprobarea cu acțiunea exactă. Asocierea acelei chei cu o persoană și verificarea prezenței persoanei rămân responsabilități separate.

Notebook-ul suplimentar `code_samples/human-authorization-receipts.ipynb` adaugă un al doilea tip de dovadă, `human.approval.v1`, cu aceeași structură de plic ca dovezile lecției (o sarcină utilă tipizată, semnată cu Ed25519 peste octeții săi JCS canonici, cu obiectul `signature` în afara octeților semnați). O cheie de aprobator semnează **acțiunea canonică completă și rezumatul ei**; o cheie de agent semnează o declarație care conține **același rezumat al acțiunii** și un `parent_approval_ref`, `receipt_hash` aprobării, folosind aceeași convenție ca pentru `previous_receipt_hash` din lanțul construit mai sus. O `verify_chain` parcurge ambele artefacte folosind **registre de chei fixate separat** (cheile aprobatorilor față de cheile agenților), astfel încât traseul de cod este comun, dar autoritățile nu se confundă niciodată.

Proprietatea oferită, formulată cu grijă: *cheia fixată a aprobatorului a semnat această
acțiune exactă, iar cheia agentului a semnat ulterior o declarație care conține același rezumat al acțiunii.*
Aceasta este o dovadă utilă, dar nu demonstrează de una singură că acțiunea a fost executată. Pentru a
controla executarea, aprobarea exactă trebuie, de asemenea, rezervată și consumată o singură dată la
limita executantului efectiv; rezultatele necunoscute de la furnizor trebuie să rămână necunoscute, nu să fie
reluate orbește. Fixturele de refuz din notebook testează stratul lanțului de dovezi:

- modificări neautorizate, confuzie privind delegarea privilegiilor, chei falsificate de oricare parte și date de intrare malformate;
- **autoritate expirată**: o semnătură care încă trece verificarea, dar care este totuși refuzată deoarece versiunea politicii s-a schimbat, cheia aprobatorului a fost eliminată din registrul fixat sau aprobarea a expirat înainte de momentul de verificare furnizat;
- **substituirea rezumatului**: o dovadă de acțiune semnată valid, care indică o *reală* aprobare ce autorizează o *diferită* acțiune canonică.

Fiecare eșec este refuzat cu un motiv distinct, astfel încât un auditor care citește un refuz poate stabili dacă autoritatea a expirat sau dacă acțiunea declarată s-a schimbat. Verificarea este doar în citire și poate fi repetată: nu consumă aprobarea și nu apelează un furnizor. Un executant separat are nevoie de protecție durabilă și atomică împotriva reluării și de rezultate explicite de succes, eșec și stare nedeterminată. Dovada aprobării umane este o compoziție didactică definită de această lecție, nu un tip de dovadă definit de `draft-farley-acta-signed-receipts`.

## Referințe pentru producție

Codul Python din această lecție este intenționat minimal, astfel încât să puteți citi fiecare linie și să înțelegeți exact ce se întâmplă. În producție, aveți două opțiuni:

1. **Construiți direct pe primitivele criptografice.** Cele 50 de linii pe care le-ați văzut mai sus sunt suficiente pentru multe cazuri de utilizare. PyNaCl (Ed25519) și `jcs` pachetul (JSON canonic) sunt biblioteci bine întreținute și auditate.

2. **Folosiți o bibliotecă de producție pentru dovezi.** Mai multe proiecte open-source implementează același tipar, cu funcționalități suplimentare (rotirea cheilor, verificarea în loturi, distribuirea seturilor JWK și integrarea cu motoare de politici):
   - Fluxul de semnare utilizează convențiile JCS și de domeniu al semnăturii dintr-un proiect independent de Internet-Draft al IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revizia 02). Dovada educațională simplă din această lecție diferă de formatul envelope al proiectului și nu este prezentată ca o implementare conformă. Proiectul publică o suită de teste comune pentru conformitate `{payload, signature}` pentru implementările care vizează formatul său wire. ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) pentru implementările care vizează formatul său wire.
   - Microsoft Agent Governance Toolkit combină dovezile cu decizii de politică bazate pe Cedar; consultați Tutorialul 33 din acel depozit pentru un exemplu cap-coadă.
   - Pachetele `protect-mcp` (npm) și `@veritasacta/verify` (npm) oferă o implementare bazată pe Node pentru semnarea dovezilor și verificarea offline, concepută pentru a înveli orice server MCP cu o pistă de audit rezistentă la falsificare, inclusiv un flux de aprobare cu cosemnare în așteptare, în care o acțiune pusă pe pauză emite o dovadă de aprobare asociată cu digestul acțiunii (susținută de WebAuthn în fluxul desktop), același tipar de dovadă de aprobare ca în caietul de lucru de mai sus privind autorizarea umană.
   - SDK-ul **[nobulex](https://github.com/arian-gogani/nobulex)** pentru Python (`pip install nobulex`) oferă același tipar de semnare Ed25519 + JCS în Python, cu integrări LangChain și CrewAI, inclusiv vectori de testare pentru validare încrucișată publicați și o mapare de conformitate contribuită prin [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** oferă un nivel complementar de aplicare a acțiunilor exacte: dovezi de aprobare verificabile offline, autoritate WebAuthn sau de cvorum fixată, consumare unică la limita executorului și o cale explicită pentru rezultate nedeterminate. Adaptoarele sale pentru framework-uri tratează o dovadă ca pe o probă necesară, nu ca pe o dovadă că a avut loc un efect extern.

Alegerea dintre a vă crea propria soluție și a folosi o bibliotecă reflectă alegerea dintre a vă scrie propria bibliotecă JWT și a folosi una testată: ambele sunt opțiuni rezonabile; biblioteca economisește timp și reduce suprafața de audit; abordarea de la zero vă obligă să înțelegeți fiecare primitivă. Această lecție prezintă abordarea de la zero, astfel încât să aveți bazele necesare pentru oricare dintre variante.

## Verificarea cunoștințelor

Testați-vă înțelegerea înainte de a trece la exercițiul practic.

**1. O dovadă este semnată cu cheia privată Ed25519 a agentului. Auditorul are numai cheia publică. Poate auditorul să verifice dovada offline?**

<details>
<summary>Răspuns</summary>

Da, verificarea criptografică necesită numai cheia publică și octeții semnați. Totuși,
auditorul trebuie să obțină și să fixeze cheia publică acceptată, independent de dovadă.
După stabilirea acelei configurații de încredere, nu este necesar niciun apel de rețea.
</details>

**2. Un atacator modifică câmpul `policy_id` al unei dovezi pentru a pretinde că aceasta a fost guvernată de o politică mai permisivă. Semnătura a fost calculată asupra payloadului original. Ce se întâmplă în timpul verificării?**

<details>
<summary>Răspuns</summary>

Verificarea eșuează. Semnătura a fost calculată asupra octeților canonici ai payloadului original; modificarea oricărui câmp al payloadului schimbă acei octeți, ceea ce invalidează semnătura. Atacatorul ar avea nevoie de cheia privată pentru a genera o semnătură nouă și validă, dar nu o deține.
</details>

**3. De ce include dovada un `tool_args_hash` și un `result_hash` în locul argumentelor și rezultatului brute?**

<details>
<summary>Răspuns</summary>

Din două motive. În primul rând, poate fi necesar ca dovada să fie arhivată sau transmisă în medii în care divulgarea conținutului brut (PII, date comerciale) este o problemă. Hashuirea păstrează dovada compactă și conținutul privat; auditorul verifică dacă hashul corespunde unei copii a conținutului efectiv stocate separat. În al doilea rând, hashurile au o dimensiune fixă; o dovadă care conține hashuri are o dimensiune limitată, indiferent de mărimea intrărilor și ieșirilor.
</details>

**4. Câmpul `previous_receipt_hash` leagă fiecare dovadă de predecesoarea sa. Dacă un atacator șterge pe ascuns o dovadă din mijlocul unui lanț, ce devine invalid?**

<details>
<summary>Răspuns</summary>

Fiecare dovadă care a urmat-o pe cea ștearsă. Câmpurile lor `previous_receipt_hash` nu mai corespund lanțului efectiv (deoarece dovada la care făceau referire nu mai există sau lanțul indică acum un alt predecesor). Pentru a ascunde ștergerea, atacatorul ar trebui să semneze din nou fiecare dovadă ulterioară, ceea ce necesită cheia privată a emitentului. O semnătură refăcută cu orice altă cheie eșuează când este verificată cu cheia emitentului.
</details>

**5. O dovadă se verifică fără probleme. Demonstrează acest lucru că acțiunea agentului a fost corectă, validă sau conformă cu politica?**

<details>
<summary>Răspuns</summary>

Nu. În contextul unei chei și al unui lanț fixate, o dovadă validă demonstrează atribuirea semnăturii,
integritatea conținutului și legătura cu predecesorul prezentat. NU demonstrează că
acțiunea a fost corectă sau executată, că politica a fost evaluată, că marcajul temporal este
de încredere sau că setul de înregistrări este complet. Aceasta este cea mai importantă limită prezentată în lecție.
</details>

## Exercițiu practic

Deschideți `code_samples/18-signed-receipts.ipynb` și parcurgeți toate cele patru secțiuni:

1. **Secțiunea 1**: Semnați prima dovadă și verificați-o.
2. **Secțiunea 2**: Modificați dovada și observați cum verificarea eșuează.
3. **Secțiunea 3**: Construiți un lanț cu trei dovezi și verificați integritatea lanțului.
4. **Secțiunea 4**: Aplicați tiparul unui agent construit cu Microsoft Agent Framework: înveliți un apel de instrument într-un proces de semnare a dovezii, apoi verificați dovada independent.

**Provocarea suplimentară 1:** extindeți schema dovezii cu un câmp suplimentar ales de dumneavoastră (de exemplu, un ID de solicitare pentru urmărire), actualizați logica de semnare canonică pentru a-l include și confirmați că dovada trece în continuare testul dus-întors al verificării. Apoi modificați câmpul după semnare și confirmați că verificarea eșuează. Astfel veți înțelege cum contribuie fiecare octet al codificării canonice la semnătură.

**Provocarea suplimentară 2:** Calculați hashul SHA-256 al două dintre dovezile dumneavoastră împreună (concatenând octeții lor canonici într-o ordine deterministă) și încorporați digestul rezultat ca un câmp nou într-o a treia dovadă, înainte de a o semna. Verificați că toate cele trei dovezi trec în continuare testul dus-întors. Tocmai ați construit o dovadă de includere cu un singur pas: oricine deține a treia dovadă poate demonstra că primele două existau în momentul semnării acesteia, fără a le dezvălui conținutul. Acesta este tiparul pe care dovezile cu divulgare selectivă îl folosesc la scară largă (angajamentele Merkle, RFC 6962).

## Concluzie

Dovezile criptografice le oferă agenților AI o pistă de audit care este:

- **Verificabilă independent folosind încredere fixată**: o parte care deține chei publice acceptate și octeți semnați poate verifica fără a depinde de un serviciu.
- **Evidentă la modificare**: orice modificare invalidează semnătura.
- **Portabilă**: o dovadă este un fișier JSON compact; poate fi arhivată, transmisă și verificată oriunde.
- **Aliniată la standarde**: bazată pe Ed25519 (RFC 8032), JCS (RFC 8785)și SHA-256, toate primitive utilizate pe scară largă.

Ele nu înlocuiesc validarea intrărilor, aplicarea politicilor, admiterea executorului,
dovezile rezultatului, controalele de completitudine sau infrastructura de identitate. Ele constituie o bază
pentru aceste niveluri. În fluxurile de lucru reglementate sau între mai multe organizații, dovezile fac anumite
declarații ale emitentului verificabile independent, folosind propria configurație de încredere a auditorului.

Ideea esențială: dovezile demonstrează că o anumită cheie a semnat un anumit
conținut. Un marcaj temporal inclus este o afirmație a semnatarului, cu excepția cazului în care este atestat separat de un serviciu de timp. O
dovadă nu demonstrează că acel conținut era adevărat, că o acțiune a fost executată sau că
setul de înregistrări este complet. Păstrați cu strictețe aceste distincții.

## Listă de verificare pentru producție

Când sunteți gata să treceți de la această lecție la implementarea agenților cu dovezi semnate într-un mediu real:

- [ ] **Mutați cheia de semnare în afara laptopului dezvoltatorului.** Folosiți Azure Key Vault, AWS KMS sau un modul de securitate hardware. Cheia privată cu care semnați dovezile nu trebuie să se afle niciodată în controlul surselor sau în clar pe mașinile aplicației.
- [ ] **Stabiliți încrederea în cheile verificatorului.** Publicați cheile printr-un set JWK sau un registru, apoi configurați părțile care se bazează pe acestea să fixeze identitatea emitentului acceptat, setul de chei și politica de rotație, în afara dovezilor individuale. O cheie inclusă direct nu este, de una singură, o ancoră de încredere.
- [ ] **Ancorați lanțul extern.** Scrieți periodic hashul celui mai recent capăt al lanțului într-un jurnal de transparență (Sigstore Rekor, o autoritate de marcare temporală RFC 3161 sau un al doilea sistem intern) astfel încât o parte externă să poată confirma „acest lanț exista la momentul respectiv”.
- [ ] **Stocați dovezile în mod imuabil.** Stocare de tip append-only (Azure Storage cu politici de imuabilitate, AWS S3 Object Lock) împiedică un angajat din interior să rescrie istoricul la nivelul stocării.
- [ ] **Stabiliți perioada de păstrare.** Multe regimuri de conformitate impun păstrarea timp de mai mulți ani. Planificați creșterea volumului dovezilor (fiecare dovadă are ~500 de octeți; un agent care efectuează 10K apeluri pe zi generează ~1,8 GB pe an).
- [ ] **Documentați ce nu acoperă dovezile.** Dovezile atestă atribuirea, integritatea și ordonarea. Ghidul operațional ar trebui să enumere explicit controalele suplimentare (validarea intrărilor, aplicarea politicilor, limitarea ratei, infrastructura de identitate) care fac parte din postura dumneavoastră de guvernanță, pe lângă dovezi.

### Mai aveți întrebări despre securizarea agenților AI?

Alăturați-vă serverului [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările despre agenții AI.

## Dincolo de această lecție

Această lecție prezintă semnarea unei singure dovezi și secvențe legate prin hashuri. Aceleași primitive se combină în mai multe tipare avansate pe care le puteți întâlni pe măsură ce postura dumneavoastră de guvernanță se maturizează:

- **Divulgare selectivă.** Când câmpurile unei dovezi sunt comise independent într-un (arbore Merkle în stilul RFC 6962), puteți dezvălui anumite câmpuri anumitor auditori și puteți demonstra că restul sunt neschimbate, fără a le expune. Este util când aceeași dovadă trebuie să satisfacă atât un audit cuprinzător (care dorește completitudine) cât și reglementări de minimizare a datelor, precum GDPR, (care doresc ca auditorul să vadă cât mai puține informații necesare).
- **Revocarea dovezilor.** Dacă o cheie de semnare este compromisă, aveți nevoie de o modalitate de a marca drept nefiabile toate dovezile semnate cu acea cheie, începând de la un anumit moment. Tipare standard: chei de semnare cu durată scurtă de viață, împreună cu o listă de revocare publicată, sau un jurnal de transparență cu intrări de revocare.
- **Dovezi bilaterale / cu semnătură împărțită.** Unele implementări împart payloadul semnat în componente premergătoare execuției (`authorization_*`) și ulterioare execuției (`result_*`) cu semnături independente; acest lucru este util când decizia de autorizare și rezultatul observat sunt produse de actori diferiți sau în momente diferite. Acest mecanism se adaugă peste formatul dovezii prezentat în această lecție.
- **Compoziția payloadului.** O dovadă sigilează orice octeți includeți în ea `result_hash`. Payloadurile din lumea reală sunt adesea mai complexe decât rezultatul unui singur apel de instrument: raționamentul anterior deciziei (predicția modelului, opțiunile luate în considerare, dovezile și gradul lor de completitudine, postura de risc, lanțul de responsabilitate, rezultatul porții de control) pot fi incluse toate în payload și sigilate de o singură dovadă. Astfel, formatul dovezii rămâne minimal, iar schemele payloadurilor pot evolua separat, în funcție de domeniu.
- **Conformitate între implementări.** Mai multe implementări independente ale aceluiași format de dovadă (Python, TypeScript, Rust, Go) se verifică reciproc folosind vectori de testare comuni. Dacă vă creați propria implementare, validarea pe baza vectorilor publicați confirmă compatibilitatea wire.
- **Migrarea post-cuantică.** Ed25519 este utilizat pe scară largă în prezent, dar nu este rezistent la calculul cuantic. O etichetă `alg` singură nu constituie o migrare: un profil trebuie să definească codificarea cheilor ML-DSA, octeții semnați canonici, verificarea, politica părților care se bazează pe acestea, rezistența la retrogradare și semantica tranziției. Planificați și testați o tranziție cu semnătură dublă pe baza vectorilor comuni înainte de a afirma compatibilitatea.

## Resurse suplimentare

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internet-Draft IETF: Dovezi de decizie semnate pentru controlul accesului între mașini</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI responsabil pentru Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritmul de semnătură digitală cu curbe Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Schema de canonizare JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparența certificatelor</a> (Construcția arborelui Merkle utilizată de dovezile cu divulgare selectivă)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorialul 33: Dovezi de decizie verificabile offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vectori de testare pentru conformitatea între implementări</a> pentru formatul de dovadă utilizat în această lecție (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentația PyNaCl</a> (Ed25519 în Python)

## Lecția anterioară

[Crearea agenților AI locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->