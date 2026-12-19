[Guarda il video della lezione: Proteggere gli agenti IA con ricevute crittografiche](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Il video della lezione e la miniatura saranno aggiunti dal team dei contenuti Microsoft dopo il merge, seguendo lo schema della lezione 14 / 15.)_

# Proteggere gli agenti IA con ricevute crittografiche

## Introduzione

Questa lezione tratterà:

- Perché i percorsi di controllo per gli agenti IA sono importanti per la conformità, il debug e la fiducia.
- Che cos’è una ricevuta crittografica e in che cosa differisce da una riga di log non firmata.
- Come produrre una ricevuta firmata per una chiamata a uno strumento effettuata da un agente, usando Python puro.
- Come verificare una ricevuta offline e rilevare le manomissioni.
- Come concatenare le ricevute, in modo che rimuoverne o riordinarne una interrompa la catena.
- Che cosa dimostrano le ricevute e che cosa, esplicitamente, non dimostrano.

## Obiettivi di apprendimento

Al termine di questa lezione saprai:

- Individuare le modalità di errore che rendono necessaria la provenienza crittografica delle azioni degli agenti.
- Produrre una ricevuta firmata con Ed25519 su un payload JSON canonico.
- Verificare una ricevuta in modo indipendente, usando solo la chiave pubblica del firmatario.
- Rilevare le manomissioni ripetendo la verifica su una ricevuta modificata.
- Creare una sequenza di ricevute concatenata tramite hash e spiegare perché la catena è importante.
- Riconoscere il confine tra ciò che le ricevute dimostrano (attribuzione, integrità, ordinamento) e ciò che non dimostrano (correttezza dell’azione, validità della policy).

## Il problema: il percorso di controllo del tuo agente

Immagina di aver distribuito un agente IA per Contoso Travel. L’agente legge le richieste dei clienti, chiama un’API di voli per cercare le opzioni e prenota i posti per conto del cliente. Nel trimestre scorso, l’agente ha elaborato 50.000 prenotazioni.

Oggi arriva un revisore. Ti pone una domanda semplice: «Mostrami che cosa ha fatto il tuo agente».

Gli consegni i file di log. Il revisore li guarda e pone la domanda più difficile: «Come faccio a sapere che questi log non sono stati modificati?»

Questo è il problema dei percorsi di controllo. Oggi, la maggior parte delle distribuzioni di agenti si affida a:

- **Log applicativi**: scritti dall’agente stesso, modificabili da chiunque abbia accesso al file system.
- **Servizi di logging cloud**: a prova di manomissione a livello di piattaforma, ma solo se il revisore si fida dell’operatore della piattaforma.
- **Log delle transazioni del database**: adatti alle modifiche del database, ma non alle chiamate arbitrarie agli strumenti.

Nessuna di queste soluzioni può rispondere alla domanda del revisore senza chiedergli di fidarsi di qualcuno (di te, del tuo provider cloud, del fornitore del tuo database). Per l’uso interno, questa fiducia è spesso accettabile. Per i carichi di lavoro regolamentati (finanza, sanità, qualsiasi attività soggetta all’AI Act dell’UE), non lo è.

Le ricevute crittografiche circoscrivono il problema, rendendo una dichiarazione firmata verificabile
in modo indipendente. Il revisore ha comunque bisogno di un motivo esterno alla banda per fidarsi della chiave di firma e
del componente che ha prodotto la dichiarazione. Una chiave incorporata dimostra la coerenza interna,
non l’identità dell’emittente né il punto in cui è stata applicata la verifica.

## Che cos’è una ricevuta crittografica?

Una ricevuta è un oggetto JSON che registra ciò che ha fatto un agente, firmato con una firma digitale.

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

Una ricevuta minima è simile a questa:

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

Tre proprietà fanno il lavoro:

1. **La firma**. La ricevuta viene firmata dal gateway dell’agente usando una chiave privata Ed25519. Chiunque disponga della chiave pubblica corrispondente può verificare la firma offline. La parte che fa affidamento sulla ricevuta deve fissare tale chiave o recuperarla da un registro attendibile esterno alla ricevuta. La manomissione di qualsiasi campo firmato invalida la firma.

2. **Codifica canonica**. Prima della firma, la ricevuta viene serializzata usando lo JSON Canonicalization Scheme (JCS, RFC 8785). Questo garantisce che due implementazioni che producono la stessa ricevuta logica generino un output identico a livello di byte. Senza canonicalizzazione, serializzatori JSON diversi produrrebbero firme diverse per lo stesso contenuto.

3. **Concatenazione tramite hash**. Il `previous_receipt_hash` campo collega ogni ricevuta a quella precedente. Rimuovere o riordinare una ricevuta interrompe la sequenza presentata. Per rilevare il troncamento o una riscrittura controllata dal firmatario serve anche fissare la testa corrente della catena, disporre di un checkpoint attestato in modo indipendente oppure di un impegno autenticato relativo a una popolazione chiusa.

Insieme, queste proprietà forniscono tre garanzie:

- **Attribuzione a una chiave**: questa chiave ha firmato questo contenuto. L’identità organizzativa o umana richiede un’associazione attendibile alla chiave.
- **Integrità**: il contenuto non è stato modificato dopo la firma.
- **Ordinamento nella sequenza verificata**: questa ricevuta è collegata a quella precedente.

## Produrre una ricevuta in Python

Non serve una libreria speciale per produrre una ricevuta. Le primitive crittografiche sono ampiamente disponibili e la logica richiede solo poche decine di righe di Python.

Gli esercizi pratici in `code_samples/18-signed-receipts.ipynb` illustrano l’intero flusso. Il `code_samples/18-signed-receipts.execution-receipt.json` controllato tramite il sistema di versionamento registra l’hash esatto del notebook, l’ambiente Python, il numero di celle e i controlli dell’ultima esecuzione pulita, senza modificare gli output salvati della lezione. Ecco la versione riassuntiva:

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

Questa è l’intera procedura di firma. Gli esercizi nel notebook illustrano ogni passaggio.

## Verificare una ricevuta e rilevare le manomissioni

La verifica è l’operazione inversa:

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

Questa funzione prende una ricevuta e la chiave pubblica dell’emittente e restituisce `True` se la firma è valida e `False` altrimenti, anche quando l’input è malformato. Nessuna chiamata di rete e nessun servizio di verifica: una volta in possesso della chiave dell’emittente, la verifica è interamente locale e offline. Ciò di cui ha comunque bisogno è quella chiave, ottenuta da una fonte diversa dalla ricevuta stessa.

Per vedere in azione il rilevamento delle manomissioni, il notebook illustra:

1. La produzione di una ricevuta valida e la verifica della sua validità.
2. La modifica di un byte del campo `tool_args_hash` .
3. La ripetizione della verifica e l’osservazione del suo fallimento.
4. Una nuova manomissione, questa volta firmando nuovamente con una chiave generata dall’autore dell’attacco e incorporando tale chiave nella ricevuta.

Vale la pena soffermarsi sul passaggio 4. Quella ricevuta è coerente al proprio interno: la sua firma è autentica per il contenuto e per la chiave che contiene, quindi la verifica riesce usando la chiave al suo interno. Fallisce solo quando viene verificata con la vera chiave dell’emittente. I passaggi 2 e 3 rilevano un attaccante che non si è preso la briga di firmare di nuovo; il passaggio 4 rileva chi invece l’ha fatto.

Questa è la dimostrazione pratica che le ricevute rendono le manomissioni rilevabili: qualsiasi modifica a un campo firmato interrompe la firma, a condizione che la verifica usi una chiave non fornita dall’attaccante. L’oggetto `signature` stesso è esterno ai byte firmati, ed è per questo che la chiave usata per la verifica deve provenire da una fonte diversa dalla ricevuta.

## Concatenare le ricevute per gli agenti con più passaggi

Una singola ricevuta firmata protegge una singola azione. Una catena di ricevute protegge una sequenza.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Ogni ricevuta registra l’hash della ricevuta precedente. Per rimuovere di nascosto la ricevuta 2, un attaccante dovrebbe:

- Modificare il campo `previous_receipt_hash` della ricevuta 3 (interrompendo la firma della ricevuta 3), OPPURE
- Creare una nuova firma per una ricevuta 3 modificata (il che richiede la chiave privata dell’agente).

Se la chiave privata si trova in un vault hardware per chiavi e i verificatori controllano ogni ricevuta con la chiave pubblica dell’emittente, ottenuta in modo indipendente (un JWK Set pubblicato o un valore di configurazione fissato), nessuno dei due attacchi è fattibile senza essere rilevato. Pubblicare la chiave all’interno di ogni ricevuta non basta: un attaccante può firmare nuovamente con la propria chiave e incorporare quella, e il risultato è un fixture `04_resigned_receipt.json`.

Il notebook illustra:

1. La creazione di una catena di tre ricevute.
2. La verifica che il campo `previous_receipt_hash` di ciascuna ricevuta corrisponda all’hash effettivo della ricevuta precedente.
3. La manomissione di una ricevuta nel mezzo e l’osservazione dell’interruzione della catena esattamente in quel punto.

È così che si produce un percorso di controllo che un revisore esterno può verificare usando le
proprie chiavi dell’emittente fissate e i checkpoint della catena, senza fidarsi del tuo archivio di log modificabile.

## Che cosa dimostrano le ricevute (e che cosa non dimostrano)

Questa è la sezione più importante della lezione. Le ricevute sono potenti, ma la loro efficacia ha dei limiti.

**Le ricevute dimostrano tre cose:**

1. **Attribuzione**: una specifica chiave ha firmato uno specifico payload.
2. **Integrità**: il payload non è stato modificato dopo la firma.
3. **Ordinamento all’interno di una sequenza presentata e verificata**: questa ricevuta è collegata a quella precedente.

**Le ricevute NON dimostrano:**

1. **Correttezza**: che l’azione dell’agente fosse quella giusta. Una ricevuta può essere firmata per una risposta sbagliata con la stessa facilità di una corretta.
2. **Conformità alle policy**: che la policy a cui si fa riferimento in `policy_id` sia stata effettivamente valutata, o che avrebbe consentito questa azione se fosse stata verificata. La ricevuta registra ciò che è stato dichiarato, non ciò che è stato applicato.
3. **Identità oltre la chiave**: la ricevuta afferma «questa chiave ha firmato questo contenuto». Non afferma «questa persona ha autorizzato questa azione». Collegare una chiave a una persona o a un’organizzazione richiede un’infrastruttura d’identità separata (una directory, un registro di chiavi pubbliche e così via.).
4. **Veridicità degli input**: se l’agente riceve un prompt manipolato e agisce di conseguenza, la ricevuta registra fedelmente l’azione. Le ricevute intervengono a valle della convalida degli input, non la sostituiscono.
5. **Esecuzione o effetto nel mondo reale**: una ricevuta post-chiamata registra ciò che il suo emittente dichiara essere accaduto. Dimostrare l’ammissione o riconciliare un effetto esterno richiede prove provenienti dall’esecutore effettivo o dal confine del provider.
6. **Completezza**: l’assenza di una ricevuta può significare che l’azione è stata bloccata, omessa, persa o non strumentata. L’assenza diventa una prova solo all’interno di una popolazione chiusa autenticata.
7. **Ora attendibile**: una marca temporale firmata dimostra che il firmatario ha riportato quel valore, non che il valore fosse corretto. Per avere un’ora attendibile serve un’autorità temporale separata o un checkpoint attestato.

**La chiave nella ricevuta non è la chiave con cui effettuare la verifica.** Questo deriva dal punto 3 ed è l’unico caso in cui la distinzione deve cambiare il tuo codice, non solo il tuo modo di intendere le cose. La `public_key` nell’esempio precedente serve a rendere l’esempio autosufficiente. Un verificatore non deve mai fidarsi di essa. Chiunque può prendere una ricevuta, modificarla, firmarla con una chiave generata autonomamente e incorporare tale chiave; il risultato supera perfettamente la verifica rispetto a sé stesso. È un fixture `04_resigned_receipt.json` in `sample_receipts/`, ed è per questo che `verify_receipt` qui sopra accetta la chiave come argomento anziché leggerla dalla ricevuta. Ottieni la chiave dell’emittente in modo indipendente, dal JWK Set nella checklist di produzione qui sotto o da un altro ancoraggio fissato in anticipo, e verifica usando quella. Una firma verificata con una chiave arrivata nella stessa busta dimostra solo che la busta è coerente al proprio interno.

Questo confine è importante per due motivi:

- Ti indica a che cosa servono le ricevute: rendere il comportamento degli agenti verificabile e a prova di manomissione, anche tra organizzazioni diverse.
- Ti indica quali livelli aggiuntivi ti servono ancora: convalida degli input (Lezione 6), applicazione delle policy (trattata brevemente qui sotto)e infrastruttura d’identità (fuori dall’ambito di questa lezione).

Un errore comune è pensare che «abbiamo le ricevute» significhi «siamo governati». Non è così. Le ricevute sono una base. La governance è il sistema che costruisci sopra di esse.

## Associare la firma di un approvatore all’azione esatta

Il punto 3 qui sopra merita una sezione a sé: una ricevuta dell’azione afferma «questa chiave ha firmato questo contenuto», mai «una persona ha autorizzato questa azione». Per le azioni ad alto rischio (rimborsi, eliminazioni, bonifici), una firma separata dell’approvatore può essere associata all’azione esatta. Collegare tale chiave a una persona e verificare la presenza della persona restano responsabilità separate.

Il notebook di approfondimento `code_samples/human-authorization-receipts.ipynb` aggiunge un secondo tipo di ricevuta, `human.approval.v1`, con la stessa struttura a busta delle ricevute della lezione (un payload tipizzato firmato con Ed25519 sui suoi byte JCS canonici, con l’oggetto `signature` esterno ai byte firmati). Una chiave dell’approvatore firma l’ **azione canonica completa e il relativo digest**; una chiave dell’agente firma una dichiarazione che contiene lo **stesso digest dell’azione** e un `parent_approval_ref`, il `receipt_hash` dell’approvazione, secondo la stessa convenzione di `previous_receipt_hash` nella catena creata qui sopra. Una `verify_chain` verifica entrambi gli artefatti usando **registri di chiavi separati e fissati** (chiavi degli approvatori rispetto alle chiavi degli agenti), così il percorso del codice è condiviso, ma le autorità restano sempre distinte.

La proprietà che si ottiene, espressa con precisione: *la chiave dell’approvatore fissata ha firmato questa esatta
azione, e in seguito la chiave dell’agente ha firmato una dichiarazione contenente lo stesso digest dell’azione.*
Questa è una prova utile, ma da sola non dimostra che l’azione sia stata eseguita. Per
controllare l’esecuzione, anche l’approvazione esatta deve essere riservata e consumata una sola volta presso il
confine dell’esecutore effettivo; gli esiti sconosciuti del provider devono rimanere sconosciuti, anziché essere
ripetuti alla cieca. I fixture di rifiuto del notebook verificano il livello della catena di ricevute:

- manomissioni, confused deputy, chiavi contraffatte da entrambe le parti e input malformato;
- **autorità obsoleta**: una firma ancora valida, ma comunque rifiutata perché la versione della policy è cambiata, la chiave dell’approvatore è stata rimossa dal registro fissato oppure l’approvazione è scaduta prima dell’ora di verifica fornita;
- **sostituzione del digest**: una ricevuta dell’azione firmata validamente che fa riferimento a un’approvazione *reale* che vincola un’azione canonica *diversa* .

Ogni errore viene rifiutato con una motivazione distinta, così un revisore che legge un rifiuto può capire se l’autorità è diventata obsoleta o se l’azione dichiarata è cambiata. La verifica è in sola lettura e ripetibile: non consuma l’approvazione né invoca un provider. Un esecutore separato ha bisogno di una protezione duratura e atomica contro le ripetizioni e di esiti espliciti di successo, fallimento e indeterminazione. La ricevuta di approvazione umana è una composizione didattica definita da questa lezione, non un tipo di ricevuta definito da `draft-farley-acta-signed-receipts`.

## Riferimenti di produzione

Il codice Python di questa lezione è intenzionalmente minimale, così puoi leggere ogni riga e capire esattamente cosa succede. In produzione hai due opzioni:

1. **Basarti direttamente sulle primitive crittografiche.** Le 50 righe viste sopra sono sufficienti per molti casi d'uso. PyNaCl (Ed25519) e il pacchetto `jcs` package (JSON canonico) sono librerie ben mantenute e sottoposte ad audit.

2. **Usare una libreria di ricevute per la produzione.** Diversi progetti open source implementano lo stesso schema con funzionalità aggiuntive (rotazione delle chiavi, verifica in batch, distribuzione di JWK Set, integrazione con motori di policy):
   - La pipeline di firma segue le convenzioni JCS e signature-scope di una bozza Internet IETF indipendente ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisione 02). La ricevuta didattica piatta di questa lezione differisce dall'envelope della bozza e `{payload, signature}` non viene presentata come un'implementazione conforme. La bozza pubblica una suite di test di conformità condivisa ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) per le implementazioni che adottano il suo formato di trasmissione.
   - Microsoft Agent Governance Toolkit combina le ricevute con decisioni di policy basate su Cedar; per un esempio completo, consulta il Tutorial 33 nel relativo repository.
   - I pacchetti `protect-mcp` (npm) e `@veritasacta/verify` (npm) offrono un'implementazione basata su Node per la firma delle ricevute e la verifica offline, pensata per avvolgere qualsiasi server MCP con una traccia di audit a prova di manomissione, inclusa una procedura di co-firma differita in cui un'azione sospesa emette una ricevuta di approvazione associata al digest dell'azione (supportata da WebAuthn nel flusso desktop), lo stesso schema di ricevuta di approvazione del notebook sulla autorizzazione umana visto sopra.
   - L'SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** Python (`pip install nobulex`) offre lo stesso schema di firma Ed25519 + JCS in Python, con integrazioni per LangChain e CrewAI, inclusi vettori di test di convalida incrociata pubblicati e una mappatura di conformità fornita tramite [PR OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Il protocollo EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** offre un livello complementare di applicazione dell'azione esatta: ricevute di approvazione verificabili offline, autorità WebAuthn fissata o basata su quorum, consumo una tantum al confine dell'esecutore e un percorso esplicito per gli esiti indeterminati. I suoi adattatori per framework considerano una ricevuta una prova necessaria, non la dimostrazione che si sia verificato un effetto esterno.

La scelta tra sviluppare da zero e usare una libreria rispecchia quella tra scrivere una propria libreria JWT e usarne una verificata: entrambe sono ragionevoli; la libreria fa risparmiare tempo e riduce la superficie da sottoporre ad audit; l'approccio da zero obbliga a comprendere ogni primitiva. Questa lezione insegna l'approccio da zero, così avrai le basi per entrambe le scelte.

## Verifica delle conoscenze

Verifica di aver compreso prima di passare all'esercizio pratico.

**1. Una ricevuta è firmata con la chiave privata Ed25519 dell'agente. Il revisore dispone solo della chiave pubblica. Può verificare la ricevuta offline?**

<details>
<summary>Risposta</summary>

Sì, la verifica crittografica richiede solo la chiave pubblica e i byte firmati. Il
revisore deve comunque ottenere e fissare la chiave pubblica accettata indipendentemente dalla ricevuta.
Una volta stabilita questa configurazione di attendibilità, non è necessaria alcuna chiamata di rete.
</details>

**2. Un aggressore modifica il campo `policy_id` di una ricevuta per sostenere che fosse disciplinata da una policy più permissiva. La firma è stata calcolata sul payload originale. Cosa succede durante la verifica?**

<details>
<summary>Risposta</summary>

La verifica non riesce. La firma è stata calcolata sui byte canonici del payload originale; la modifica di un qualsiasi campo del payload cambia quei byte e rende non valida la firma. L'aggressore avrebbe bisogno della chiave privata per produrre una nuova firma valida, ma non ne dispone.
</details>

**3. Perché la ricevuta include un `tool_args_hash` e un `result_hash` invece degli argomenti e del risultato non elaborati?**

<details>
<summary>Risposta</summary>

Per due motivi. Primo, potrebbe essere necessario archiviare o trasmettere la ricevuta in contesti in cui divulgare il contenuto grezzo (dati personali, dati aziendali) è un problema. L'hashing mantiene la ricevuta piccola e il contenuto riservato; il revisore verifica che l'hash corrisponda a una copia del contenuto effettivo conservata separatamente. Secondo, gli hash hanno dimensione fissa; una ricevuta contenente hash ha dimensioni limitate, indipendentemente dalla grandezza degli input e degli output.
</details>

**4. Il campo `previous_receipt_hash` collega ogni ricevuta alla precedente. Se un aggressore elimina di nascosto una ricevuta nel mezzo di una catena, cosa diventa non valido?**

<details>
<summary>Risposta</summary>

Ogni ricevuta successiva a quella eliminata. I relativi campi `previous_receipt_hash` non corrispondono più alla catena effettiva (perché la ricevuta a cui facevano riferimento non esiste più oppure perché la catena punta ora a un predecessore diverso). Per nascondere l'eliminazione, l'aggressore dovrebbe firmare nuovamente tutte le ricevute successive, operazione che richiede la chiave privata dell'emittente. Una nuova firma con qualsiasi altra chiave non supera la verifica con la chiave dell'emittente.
</details>

**5. Una ricevuta supera correttamente la verifica. Questo prova che l'azione dell'agente fosse corretta, valida o conforme alla policy?**

<details>
<summary>Risposta</summary>

No. Con una chiave fissata e il contesto della catena, una ricevuta valida prova l'attribuzione della firma,
l'integrità del contenuto e il collegamento al predecessore presentato. NON prova che l'
azione fosse corretta o sia stata eseguita, che la policy sia stata valutata, che il timestamp sia
attendibile o che l'insieme di record sia completo. Questo è il limite più importante della lezione.
</details>

## Esercizio pratico

Apri `code_samples/18-signed-receipts.ipynb` e completa tutte e quattro le sezioni:

1. **Sezione 1**: Firma la tua prima ricevuta e verificala.
2. **Sezione 2**: ManomettI la ricevuta e osserva il fallimento della verifica.
3. **Sezione 3**: Crea una catena di tre ricevute e verifica l'integrità della catena.
4. **Sezione 4**: Applica lo schema a un agente realizzato con Microsoft Agent Framework: avvolgi una chiamata a uno strumento nella firma di una ricevuta, quindi verifica la ricevuta in modo indipendente.

**Sfida extra 1:** estendi lo schema della ricevuta con un campo aggiuntivo a tua scelta (per esempio, un ID di richiesta per la tracciabilità), aggiorna la logica di firma canonica affinché lo includa e verifica che la ricevuta superi ancora la verifica senza alterazioni. Modifica quindi il campo dopo la firma e verifica che la verifica fallisca. Questo ti obbliga a capire come ogni byte della codifica canonica contribuisca alla firma.

**Sfida extra 2:** Calcola l'hash SHA-256 di due delle tue ricevute (concatenando i relativi byte canonici in un ordine deterministico) e incorpora il digest risultante in un nuovo campo di una terza ricevuta prima di firmarla. Verifica che tutte e tre le ricevute superino ancora la verifica senza alterazioni. Hai appena creato una prova di inclusione a un passaggio: chiunque possieda la terza ricevuta può dimostrare che le prime due esistevano al momento della firma, senza doverne rivelare il contenuto. È questo lo schema usato su larga scala dalle ricevute a divulgazione selettiva (impegni di Merkle, RFC 6962).

## Conclusione

Le ricevute crittografiche forniscono agli agenti IA una traccia di audit che è:

- **Verificabile in modo indipendente con attendibilità fissata**: una parte in possesso di chiavi pubbliche accettate e dei byte firmati può verificare senza dipendere da un servizio.
- **A prova di manomissione**: qualsiasi modifica invalida la firma.
- **Portatile**: una ricevuta è un piccolo file JSON; può essere archiviata, trasmessa e verificata ovunque.
- **Allineata agli standard**: basata su Ed25519 (RFC 8032), JCS (RFC 8785)e SHA-256, primitive tutte ampiamente utilizzate.

Non sostituiscono la convalida degli input, l'applicazione delle policy, l'ammissione dell'esecutore,
le prove dell'esito, i controlli di completezza o l'infrastruttura di identità. Costituiscono le fondamenta
di questi livelli. Nei flussi di lavoro regolamentati o tra più organizzazioni, le ricevute rendono determinate
dichiarazioni dell'emittente verificabili in modo indipendente secondo la configurazione di attendibilità del revisore.

Il messaggio più importante: le ricevute dimostrano che una determinata chiave ha firmato determinati
contenuti. Un timestamp incluso è un'affermazione del firmatario, a meno che non sia attestato temporalmente separatamente. Una
ricevuta non dimostra che il suo contenuto fosse vero, che un'azione sia stata eseguita o che l'
insieme di record sia completo. Mantieni ben distinte queste nozioni.

## Lista di controllo per la produzione

Quando sarai pronto a passare da questa lezione alla distribuzione di agenti che firmano ricevute in un ambiente reale:

- [ ] **Sposta la chiave di firma fuori dal portatile dello sviluppatore.** Usa Azure Key Vault, AWS KMS o un modulo di sicurezza hardware. La chiave privata che firma le ricevute non deve mai trovarsi nel controllo del codice sorgente né in testo in chiaro sulle macchine applicative.
- [ ] **Stabilisci l'attendibilità delle chiavi di verifica.** Pubblica le chiavi tramite un JWK Set o un registro, quindi fai in modo che le parti dipendenti fissino l'identità dell'emittente accettata, l'insieme di chiavi e la policy di rotazione al di fuori delle singole ricevute. Una chiave incorporata, da sola, non è un'ancora di attendibilità.
- [ ] **Ancora la catena esternamente.** Scrivi periodicamente l'hash dell'ultima testa della catena in un log di trasparenza (Sigstore Rekor, un'autorità di timestamp RFC 3161 o un secondo sistema interno) così una parte esterna può confermare «questa catena esisteva in questo momento».
- [ ] **Conserva le ricevute in modo immutabile.** Archiviazione di oggetti con sola aggiunta (Azure Storage con criteri di immutabilità, AWS S3 Object Lock) impedisce a un insider di riscrivere la cronologia a livello di archiviazione.
- [ ] **Definisci la conservazione.** Molti regimi di conformità richiedono una conservazione pluriennale. Pianifica la crescita delle ricevute (ogni ricevuta è di ~500 byte; un agente che effettua 10K chiamate al giorno produce ~1,8 GB all'anno).
- [ ] **Documenta ciò che le ricevute non coprono.** Le ricevute provano l'attribuzione, l'integrità e l'ordinamento. La procedura operativa dovrebbe elencare esplicitamente quali ulteriori controlli (convalida degli input, applicazione delle policy, limitazione della frequenza, infrastruttura di identità) affiancano le ricevute nel tuo sistema di governance.

### Hai altre domande sulla protezione degli agenti IA?

Unisciti al [Discord di Microsoft Foundry](https://aka.ms/ai-agents/discord) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Oltre questa lezione

Questa lezione tratta la firma di singole ricevute e le sequenze collegate tramite hash. Le stesse primitive si combinano in vari schemi più avanzati che potresti incontrare man mano che il tuo sistema di governance matura:

- **Divulgazione selettiva.** Quando i campi di una ricevuta sono impegnati in modo indipendente (con un albero di Merkle in stile RFC 6962), puoi rivelare campi specifici a determinati revisori e dimostrare che gli altri sono rimasti invariati senza esporli. Utile quando la stessa ricevuta deve soddisfare sia un audit completo (che richiede esaustività) sia normative di minimizzazione dei dati come il GDPR (che richiedono al revisore di vedere il meno possibile).
- **Revoca delle ricevute.** Se una chiave di firma viene compromessa, serve un modo per contrassegnare come non attendibili tutte le ricevute firmate da quella chiave a partire da un determinato momento. Schemi standard: chiavi di firma a breve durata più un elenco di revoca pubblicato, oppure un log di trasparenza con voci di revoca.
- **Ricevute bilaterali / con firma suddivisa.** Alcune implementazioni suddividono il payload firmato in una parte precedente all'esecuzione (`authorization_*`) e una successiva all'esecuzione (`result_*`) con firme indipendenti, utile quando la decisione di autorizzazione e il risultato osservato sono prodotti da attori diversi o in momenti diversi. Questo schema si aggiunge al formato delle ricevute presentato in questa lezione.
- **Composizione del payload.** Una ricevuta sigilla i byte che vi inserisci `result_hash`. I payload del mondo reale sono spesso più ricchi del solo risultato di una chiamata a uno strumento: il ragionamento precedente alla decisione (la previsione del modello, le opzioni considerate, le prove e la loro completezza, il profilo di rischio, la catena di responsabilità, l'esito del controllo) possono essere tutti inclusi nel payload e sigillati da una singola ricevuta. In questo modo il formato della ricevuta resta minimale, mentre gli schemi dei payload possono evolversi in base al dominio.
- **Conformità tra implementazioni.** Più implementazioni indipendenti dello stesso formato di ricevuta (Python, TypeScript, Rust, Go) eseguono verifiche incrociate usando vettori di test condivisi. Se crei una tua implementazione, convalidarla rispetto ai vettori pubblicati conferma la compatibilità del formato di trasmissione.
- **Migrazione post-quantistica.** Ed25519 è ampiamente utilizzato oggi, ma non è resistente agli attacchi quantistici. Una semplice `alg` etichetta non è una migrazione: un profilo deve definire la codifica delle chiavi ML-DSA, i byte canonici firmati, la verifica, le policy delle parti dipendenti, la resistenza al downgrade e la semantica della transizione. Pianifica e testa una transizione con doppia firma rispetto a vettori condivisi prima di dichiarare la compatibilità.

## Risorse aggiuntive

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Bozza Internet IETF: ricevute di decisione firmate per il controllo degli accessi da macchina a macchina</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsabile per Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: algoritmo di firma digitale a curva di Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: schema di canonicalizzazione JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (Costruzione di alberi di Merkle usata dalle ricevute a divulgazione selettiva)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: ricevute di decisione verificabili offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vettori di test di conformità tra implementazioni</a> per il formato di ricevuta usato in questa lezione (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentazione di PyNaCl</a> (Ed25519 in Python)

## Lezione precedente

[Creazione di agenti IA locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->