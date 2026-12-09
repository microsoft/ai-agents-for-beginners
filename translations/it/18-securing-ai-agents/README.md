[Guarda il video della lezione: Proteggere gli agenti IA con ricevute crittografiche](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Il video della lezione e la miniatura saranno aggiunti dal team dei contenuti Microsoft dopo il merge, seguendo lo schema delle lezioni 14 / 15.)_

# Proteggere gli agenti IA con ricevute crittografiche

## Introduzione

In questa lezione vedremo:

- Perché i percorsi di audit degli agenti IA sono importanti per la conformità, il debug e la fiducia.
- Che cos'è una ricevuta crittografica e in che cosa si differenzia da una riga di log non firmata.
- Come generare una ricevuta firmata per una chiamata a uno strumento da parte di un agente, usando Python semplice.
- Come verificare una ricevuta offline e rilevare le manomissioni.
- Come concatenare le ricevute in modo che rimuoverne o riordinarne una interrompa la catena.
- Che cosa dimostrano le ricevute e che cosa, esplicitamente, non dimostrano.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- Individuare le modalità di errore che motivano la provenienza crittografica delle azioni degli agenti.
- Generare una ricevuta firmata con Ed25519 su un payload JSON canonico.
- Verificare una ricevuta in modo indipendente usando solo la chiave pubblica del firmatario.
- Rilevare le manomissioni ripetendo la verifica su una ricevuta modificata.
- Creare una sequenza di ricevute concatenate tramite hash e spiegare perché la catena è importante.
- Riconoscere il confine tra ciò che le ricevute dimostrano (attribuzione, integrità, ordinamento) e ciò che non dimostrano (correttezza dell'azione, solidità della policy).

## Il problema: il percorso di audit del tuo agente

Immagina di aver distribuito un agente IA per Contoso Travel. L'agente legge le richieste dei clienti, chiama un'API dei voli per cercare le opzioni e prenota i posti per conto del cliente. Nell'ultimo trimestre, l'agente ha elaborato 50.000 prenotazioni.

Oggi arriva un revisore. Pone una domanda semplice: "Mi mostri che cosa ha fatto il suo agente."

Gli consegni i file di log. Il revisore li esamina e pone la domanda più difficile: "Come faccio a sapere che questi log non sono stati modificati?"

Questo è il problema dei percorsi di audit. Oggi la maggior parte delle distribuzioni di agenti si affida a:

- **Log dell'applicazione**: scritti dall'agente stesso, modificabili da chiunque abbia accesso al file system.
- **Servizi di logging cloud**: a prova di manomissione a livello di piattaforma, ma solo se il revisore si fida dell'operatore della piattaforma.
- **Log delle transazioni del database**: adatti alle modifiche del database, ma non a chiamate arbitrarie agli strumenti.

Nessuno di questi può rispondere alla domanda del revisore senza che quest'ultimo debba fidarsi di qualcuno (voi, il vostro provider cloud, il vostro fornitore di database). Per uso interno, questa fiducia è spesso accettabile. Per i carichi di lavoro regolamentati (finanza, sanità, tutto ciò che è soggetto all'AI Act dell'UE), non lo è.

Le ricevute crittografiche circoscrivono questo problema rendendo una dichiarazione firmata verificabile
in modo indipendente. Il revisore ha comunque bisogno di un motivo esterno alla banda per fidarsi della chiave di firma e
del componente che ha prodotto la dichiarazione. Una chiave incorporata dimostra la coerenza interna,
non l'identità dell'emittente né il punto in cui è stato applicato il controllo.

## Che cos'è una ricevuta crittografica?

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

Una ricevuta minima ha questo aspetto:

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

Sono tre le proprietà che svolgono il lavoro:

1. **La firma**. La ricevuta è firmata dal gateway dell'agente usando una chiave privata Ed25519. Chiunque abbia la corrispondente chiave pubblica può verificare la firma offline. La parte che fa affidamento sulla ricevuta deve fissare quella chiave o reperirla da un registro attendibile esterno alla ricevuta. La manomissione di qualsiasi campo firmato invalida la firma.

2. **Codifica canonica**. Prima della firma, la ricevuta viene serializzata usando lo schema JSON Canonicalization Scheme (JCS, RFC 8785). In questo modo, due implementazioni che producono la stessa ricevuta logica generano un output identico byte per byte. Senza canonicalizzazione, serializzatori JSON diversi produrrebbero firme diverse per lo stesso contenuto.

3. **Concatenamento degli hash**. Il campo `previous_receipt_hash` collega ogni ricevuta a quella precedente. Rimuovere o riordinare una ricevuta interrompe la sequenza presentata. Per rilevare anche il troncamento o una riscrittura controllata dal firmatario è necessario un punto finale corrente della catena fissato in anticipo, un checkpoint testimoniato in modo indipendente oppure un impegno autenticato relativo a un insieme chiuso.

Nel loro insieme, queste proprietà forniscono tre garanzie:

- **Attribuzione a una chiave**: questa chiave ha firmato questo contenuto. L'identità organizzativa o umana richiede un'associazione attendibile alla chiave.
- **Integrità**: il contenuto non è cambiato dopo la firma.
- **Ordinamento all'interno della sequenza verificata**: questa ricevuta è collegata a quel predecessore.

## Generare una ricevuta in Python

Non serve una libreria speciale per generare una ricevuta. Le primitive crittografiche sono ampiamente disponibili e la logica richiede poche decine di righe di Python.

Gli esercizi pratici in `code_samples/18-signed-receipts.ipynb` illustrano l'intero flusso. Il file `code_samples/18-signed-receipts.execution-receipt.json`, controllato nel sistema di controllo del codice sorgente, registra l'hash esatto del notebook, l'ambiente Python, il numero di celle e i controlli dell'ultima esecuzione pulita, senza modificare gli output salvati della lezione. Ecco la versione riassuntiva:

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

Questa è l'intera procedura di firma. Gli esercizi nel notebook illustrano ogni passaggio.

## Verificare una ricevuta e rilevare le manomissioni

La verifica è l'operazione inversa:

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

Questa funzione riceve una ricevuta e la chiave pubblica dell'emittente e restituisce `True` se la firma è valida e `False` altrimenti, anche quando l'input è malformato. Nessuna chiamata di rete e nessun servizio di verifica: una volta ottenuta la chiave dell'emittente, la verifica è interamente locale e offline. È comunque necessario disporre di quella chiave, ottenuta da una fonte diversa dalla ricevuta stessa.

Per vedere in pratica il rilevamento delle manomissioni, il notebook illustra:

1. La generazione di una ricevuta valida e la conferma che venga verificata.
2. La modifica di un byte del campo `tool_args_hash`.
3. La ripetizione della verifica e l'osservazione del suo fallimento.
4. Un'altra manomissione, ma questa volta con una nuova firma generata dall'aggressore e la relativa chiave incorporata nella ricevuta.

Vale la pena soffermarsi sul passaggio 4. Quella ricevuta è internamente coerente: la sua firma è autentica per il suo contenuto e per la chiave che contiene, quindi la verifica riesce usando la chiave al suo interno. Fallisce solo quando viene verificata con la vera chiave dell'emittente. I passaggi 2 e 3 intercettano un aggressore che non si è preso la briga di firmare di nuovo; il passaggio 4 intercetta quello che l'ha fatto.

Questa è la dimostrazione pratica del fatto che le ricevute rendono le manomissioni rilevabili: qualsiasi modifica a un campo firmato interrompe la firma, a condizione che la verifica avvenga con una chiave non fornita dall'aggressore. L'oggetto `signature` in sé è escluso dai byte firmati, ed è per questo che la chiave usata per la verifica deve provenire da una fonte diversa dalla ricevuta.

## Concatenare le ricevute per gli agenti multi-passaggio

Una singola ricevuta firmata protegge un'azione. Una catena di ricevute protegge una sequenza.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Ogni ricevuta registra l'hash della ricevuta precedente. Per rimuovere di nascosto la ricevuta 2, un aggressore dovrebbe:

- Modificare il campo `previous_receipt_hash` della ricevuta 3 (interrompendo la firma della ricevuta 3), OPPURE
- Contraffare una nuova firma su una ricevuta 3 modificata (il che richiede la chiave privata dell'agente).

Se la chiave privata si trova in un archivio hardware delle chiavi e i verificatori controllano ogni ricevuta con la chiave pubblica dell'emittente, ottenuta in modo indipendente (da un JWK Set pubblicato o da un valore di configurazione fissato), nessuno dei due attacchi è realizzabile senza essere rilevato. Pubblicare la chiave all'interno di ogni ricevuta non basta: un aggressore può firmare di nuovo con la propria chiave e incorporare quella, che è la fixture `04_resigned_receipt.json`.

Il notebook illustra:

1. La creazione di una catena di tre ricevute.
2. La verifica che `previous_receipt_hash` di ogni ricevuta corrisponda all'hash effettivo della ricevuta precedente.
3. La manomissione di una ricevuta nel mezzo e l'osservazione dell'interruzione della catena esattamente in quel punto.

È così che si produce un percorso di audit che un revisore esterno può verificare usando le proprie
chiavi dell'emittente fissate e i propri checkpoint della catena, senza fidarsi del vostro archivio di log modificabile.

## Che cosa dimostrano le ricevute (e che cosa no)

Questa è la sezione più importante della lezione. Le ricevute sono potenti, ma la loro efficacia ha dei limiti.

**Le ricevute dimostrano tre cose:**

1. **Attribuzione**: una chiave specifica ha firmato un payload specifico.
2. **Integrità**: il payload non è cambiato dopo la firma.
3. **Ordinamento all'interno di una sequenza presentata e verificata**: questa ricevuta è collegata a quel predecessore.

**Le ricevute NON dimostrano:**

1. **Correttezza**: che l'azione dell'agente fosse quella giusta. Una ricevuta può essere firmata per una risposta sbagliata con la stessa facilità che per una risposta corretta.
2. **Conformità alle policy**: che la policy indicata in `policy_id` sia stata effettivamente valutata o che, se verificata, avrebbe autorizzato questa azione. La ricevuta registra ciò che è stato dichiarato, non ciò che è stato applicato.
3. **Identità oltre la chiave**: la ricevuta dice "questa chiave ha firmato questo contenuto". Non dice "questa persona ha autorizzato questa azione". Associare una chiave a una persona o a un'organizzazione richiede un'infrastruttura di identità separata (una directory, un registro di chiavi pubbliche e così via).
4. **Veridicità degli input**: se l'agente riceve un prompt manipolato e agisce di conseguenza, la ricevuta registra fedelmente l'azione. Le ricevute intervengono dopo la convalida dell'input, non la sostituiscono.
5. **Esecuzione o effetto nel mondo reale**: una ricevuta successiva alla chiamata registra ciò che il suo emittente afferma sia successo. Per dimostrare l'ammissione o riconciliare un effetto esterno servono prove provenienti dall'esecutore effettivo o dal confine del provider.
6. **Completezza**: l'assenza di una ricevuta può significare che l'azione è stata bloccata, omessa, persa o non strumentata. L'assenza diventa una prova solo all'interno di una popolazione chiusa autenticata.
7. **Tempo attendibile**: una marca temporale firmata dimostra che il firmatario ha riportato quel valore, non che il valore fosse corretto. Per avere un tempo attendibile serve un'autorità temporale separata o un checkpoint testimoniato.

**La chiave nella ricevuta non è la chiave con cui si verifica la firma.** Questo deriva dal punto 3 ed è il caso in cui la distinzione deve cambiare il codice, non solo il modo di ragionare. `public_key` nell'esempio qui sopra è presente per rendere l'esempio autosufficiente. Un verificatore non deve mai fidarsi di questa chiave. Chiunque può prendere una ricevuta, modificarla, firmarla con una chiave generata appositamente e incorporare quella chiave; il risultato si verifica perfettamente rispetto a sé stesso. Questa è la fixture `04_resigned_receipt.json` in `sample_receipts/`, ed è il motivo per cui `verify_receipt` qui sopra riceve la chiave come argomento invece di leggerla dalla ricevuta. Ottenete la chiave dell'emittente in modo indipendente, dal JWK Set nella Checklist per la produzione qui sotto o da un'altra fonte di fiducia fissata in precedenza, e verificate con quella. Una firma verificata con una chiave arrivata nella stessa busta dimostra solo che la busta è coerente con sé stessa.

Questo confine è importante per due ragioni:

- Indica a che cosa servono le ricevute: rendere il comportamento degli agenti verificabile e rilevabile in caso di manomissione, anche tra organizzazioni diverse.
- Indica quali altri livelli sono comunque necessari: convalida dell'input (Lezione 6), applicazione delle policy (trattata brevemente qui sotto) e infrastruttura di identità (fuori dall'ambito di questa lezione).

Un errore comune è pensare che "abbiamo le ricevute" significhi "siamo governati". Non è così. Le ricevute sono una base. La governance è il sistema che costruite su questa base.

## Associare la firma di un approvatore all'azione esatta

Il punto 3 qui sopra merita una sezione a sé: una ricevuta di un'azione dice "questa chiave ha firmato questo contenuto", mai "una persona ha autorizzato questa azione". Per le azioni ad alto rischio (rimborsi, eliminazioni, bonifici), una firma separata dell'approvatore può associare la firma all'azione esatta. Collegare quella chiave a una persona e verificare la presenza umana restano responsabilità separate.

Il notebook successivo `code_samples/human-authorization-receipts.ipynb` aggiunge un secondo tipo di ricevuta, `human.approval.v1`, con la stessa struttura a busta delle ricevute della lezione (un payload tipizzato firmato con Ed25519 sui suoi byte JCS canonici, con l'oggetto `signature` escluso dai byte firmati). Una chiave dell'approvatore firma **l'azione canonica completa e il relativo digest**; una chiave dell'agente firma una dichiarazione che contiene **lo stesso digest dell'azione** e un `parent_approval_ref`, l'`receipt_hash` dell'approvazione, secondo la stessa convenzione di `previous_receipt_hash` nella catena creata qui sopra. Un `verify_chain` verifica entrambi gli artefatti usando **registri di chiavi fissati separati** (chiavi degli approvatori e chiavi degli agenti), quindi il percorso del codice è condiviso, ma le autorità non lo sono mai.

La proprietà che si ottiene, formulata con precisione: *la chiave dell'approvatore fissata in precedenza ha firmato esattamente
questa azione e, in seguito, la chiave dell'agente ha firmato una dichiarazione contenente lo stesso digest dell'azione.*
Questa è una prova utile, ma da sola non dimostra che l'azione sia stata eseguita. Per
controllare l'esecuzione, l'approvazione esatta deve anche essere riservata e consumata una sola volta al
confine dell'esecutore effettivo; gli esiti sconosciuti del provider devono restare sconosciuti, anziché essere
ritentati alla cieca. I casi di rifiuto del notebook verificano il livello della catena di ricevute:

- manomissione, deputy confuso, chiavi contraffatte da entrambe le parti e input malformato;
- **autorità obsoleta**: una firma che è ancora valida, ma viene comunque rifiutata perché la versione della policy è cambiata, la chiave dell'approvatore è stata rimossa dal registro fissato o l'approvazione è scaduta prima dell'orario di verifica fornito;
- **sostituzione del digest**: una ricevuta di azione firmata validamente che fa riferimento a un'approvazione *reale* vincolata a un'azione canonica *diversa*.

Ogni errore causa un rifiuto con un motivo specifico, così un revisore che lo legge può capire se l'autorità è diventata obsoleta o se l'azione dichiarata è cambiata. La verifica è di sola lettura e ripetibile: non consuma l'approvazione né invoca un provider. Un esecutore separato necessita di una protezione durevole e atomica contro le ripetizioni e di esiti espliciti di successo, fallimento e indeterminatezza. La ricevuta di approvazione umana è una composizione didattica definita da questa lezione, non un tipo di ricevuta definito da `draft-farley-acta-signed-receipts`.

## Riferimenti per la produzione

Il codice Python di questa lezione è intenzionalmente essenziale, così puoi leggere ogni riga e capire esattamente cosa succede. In produzione hai due opzioni:

1. **Costruire direttamente sui primitivi crittografici.** Le 50 righe che hai visto sopra sono sufficienti per molti casi d'uso. PyNaCl (Ed25519) e il pacchetto `jcs` (JSON canonico) sono librerie ben mantenute e sottoposte a revisione.

2. **Usare una libreria di ricevute per la produzione.** Diversi progetti open source implementano lo stesso schema con funzionalità aggiuntive (rotazione delle chiavi, verifica in batch, distribuzione di JWK Set, integrazione con motori di policy):
   - La pipeline di firma usa le convenzioni JCS e signature-scope di un Internet-Draft IETF indipendente ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisione 02). La ricevuta didattica semplice di questa lezione è diversa dall'envelope `{payload, signature}` della bozza e non viene presentata come un'implementazione conforme. La bozza pubblica una suite di test di conformità condivisa ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) per le implementazioni che adottano il suo formato wire.
   - Microsoft Agent Governance Toolkit compone le ricevute con decisioni di policy basate su Cedar; per un esempio completo, consulta il Tutorial 33 in quel repository.
   - I pacchetti `protect-mcp` (npm) e `@veritasacta/verify` (npm) forniscono un'implementazione basata su Node per la firma delle ricevute e la verifica offline, pensata per integrare qualsiasi server MCP con una traccia di audit a prova di manomissione, compreso un flusso in attesa di co-firma in cui un'azione sospesa emette una ricevuta di approvazione associata al digest dell'azione (supportata da WebAuthn nel flusso desktop), lo stesso schema di ricevuta di approvazione del notebook sull'autorizzazione umana qui sopra.
   - L'SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) fornisce lo stesso schema di firma Ed25519 + JCS in Python, con integrazioni LangChain e CrewAI, inclusi vettori di test di convalida incrociata pubblicati e una mappatura di conformità fornita tramite [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** fornisce un livello complementare di applicazione delle azioni esatte: ricevute di approvazione verificabili offline, autorità WebAuthn o di quorum vincolata, consumo monouso al confine dell'esecutore e un percorso esplicito per gli esiti indeterminati. I suoi adattatori di framework considerano una ricevuta come prova necessaria, non come prova che si sia verificato un effetto esterno.

La scelta tra realizzare una soluzione in proprio e usare una libreria rispecchia quella tra scrivere una propria libreria JWT e usarne una testata: entrambe le scelte sono ragionevoli; la libreria fa risparmiare tempo e riduce la superficie da sottoporre ad audit; l'approccio da zero ti obbliga a comprendere ogni primitivo. Questa lezione insegna l'approccio da zero, così avrai le basi per entrambe le scelte.

## Verifica delle conoscenze

Verifica di aver compreso prima di passare all'esercizio pratico.

**1. Una ricevuta è firmata con la chiave privata Ed25519 dell'agente. Il revisore dispone solo della chiave pubblica. Può verificare la ricevuta offline?**

<details>
<summary>Risposta</summary>

Sì, la verifica crittografica richiede solo la chiave pubblica e i byte firmati. Il
revisore deve comunque ottenere e fissare la chiave pubblica accettata indipendentemente dalla ricevuta.
Una volta stabilita questa configurazione di attendibilità, non è necessaria alcuna chiamata di rete.
</details>

**2. Un aggressore modifica il campo `policy_id` di una ricevuta per affermare che era regolata da una policy più permissiva. La firma era calcolata sul payload originale. Cosa succede durante la verifica?**

<details>
<summary>Risposta</summary>

La verifica non riesce. La firma è stata calcolata sui byte canonici del payload originale; modificare un qualsiasi campo del payload cambia quei byte, invalidando così la firma. Per produrre una nuova firma valida, l'aggressore avrebbe bisogno della chiave privata, di cui non dispone.
</details>

**3. Perché la ricevuta include un `tool_args_hash` e un `result_hash` invece degli argomenti e del risultato grezzi?**

<details>
<summary>Risposta</summary>

Per due ragioni. Primo, potrebbe essere necessario archiviare o trasmettere la ricevuta in ambienti in cui la divulgazione dei contenuti grezzi (dati personali, dati aziendali) costituisce un problema. L'hashing mantiene la ricevuta compatta e i contenuti privati; il revisore verifica che l'hash corrisponda a una copia del contenuto effettivo conservata separatamente. Secondo, gli hash hanno una dimensione fissa; una ricevuta con hash ha dimensioni limitate, indipendentemente dalla grandezza degli input e degli output.
</details>

**4. Il campo `previous_receipt_hash` collega ogni ricevuta alla precedente. Se un aggressore elimina di nascosto una ricevuta nel mezzo di una catena, cosa diventa non valido?**

<details>
<summary>Risposta</summary>

Ogni ricevuta successiva a quella eliminata. I loro campi `previous_receipt_hash` non corrispondono più alla catena effettiva (perché la ricevuta a cui facevano riferimento non esiste più, oppure perché la catena ora punta a un predecessore diverso). Per nascondere l'eliminazione, l'aggressore dovrebbe firmare di nuovo tutte le ricevute successive, operazione che richiede la chiave privata dell'emittente. Una nuova firma con qualsiasi altra chiave non supera la verifica con la chiave dell'emittente.
</details>

**5. Una ricevuta viene verificata senza problemi. Questo dimostra che l'azione dell'agente era corretta, valida o conforme alla policy?**

<details>
<summary>Risposta</summary>

No. Con una chiave e un contesto della catena fissati, una ricevuta valida dimostra l'attribuzione della firma,
l'integrità del contenuto e il collegamento al predecessore presentato. NON dimostra che l'azione fosse corretta o sia stata eseguita, che la policy sia stata valutata, che la marca temporale sia
attendibile o che il set di record sia completo. Questo è il limite più importante della lezione.

</details>

## Esercizio pratico

Apri `code_samples/18-signed-receipts.ipynb` e completa tutte e quattro le sezioni:

1. **Sezione 1**: firma la tua prima ricevuta e verificala.
2. **Sezione 2**: manometti la ricevuta e osserva il fallimento della verifica.
3. **Sezione 3**: crea una catena di tre ricevute e verifica l'integrità della catena.
4. **Sezione 4**: applica lo schema a un agente creato con Microsoft Agent Framework: avvolgi una chiamata a uno strumento nella firma di una ricevuta, poi verifica la ricevuta in modo indipendente.

**Sfida aggiuntiva 1:** estendi lo schema della ricevuta con un campo aggiuntivo a tua scelta (ad esempio, un ID di richiesta per il tracciamento), aggiorna la logica di firma canonica per includerlo e verifica che la ricevuta continui a superare la verifica dopo un ciclo di serializzazione e deserializzazione. Poi modifica il campo dopo la firma e verifica che la verifica fallisca. Questo ti obbliga a capire come ogni byte della codifica canonica contribuisca alla firma.

**Sfida aggiuntiva 2:** calcola l'hash SHA-256 di due delle tue ricevute insieme (concatenando i relativi byte canonici in un ordine deterministico) e incorpora il digest risultante come nuovo campo in una terza ricevuta prima di firmarla. Verifica che tutte e tre le ricevute continuino a superare la verifica dopo un ciclo di serializzazione e deserializzazione. Hai appena costruito una prova di inclusione a un passaggio: chiunque possieda la terza ricevuta può dimostrare che le prime due esistevano al momento della firma, senza doverne rivelare il contenuto. È lo schema che le ricevute a divulgazione selettiva usano su larga scala (impegni di Merkle, RFC 6962).

## Conclusione

Le ricevute crittografiche forniscono agli agenti IA una traccia di audit che è:

- **Verificabile in modo indipendente con un'attendibilità fissata**: chi dispone di chiavi pubbliche accettate e byte firmati può verificare senza dipendere da un servizio.
- **A prova di manomissione**: qualsiasi modifica invalida la firma.
- **Portatile**: una ricevuta è un piccolo file JSON; può essere archiviata, trasmessa e verificata ovunque.
- **Allineata agli standard**: si basa su Ed25519 (RFC 8032), JCS (RFC 8785) e SHA-256, tutti primitivi ampiamente adottati.

Non sostituiscono la convalida degli input, l'applicazione delle policy, l'ammissione da parte dell'esecutore,
le prove dell'esito, i controlli di completezza o l'infrastruttura di identità. Sono una base
per questi livelli. Nei flussi di lavoro regolamentati o che coinvolgono più organizzazioni, le ricevute rendono verificabili in modo indipendente dichiarazioni specifiche
dell'emittente secondo la configurazione di attendibilità del revisore.

Il punto più importante da ricordare: le ricevute dimostrano che una determinata chiave ha firmato un determinato
contenuto. Una marca temporale inclusa è un'affermazione del firmatario, a meno che non sia attestata separatamente. Una
ricevuta non dimostra che il suo contenuto fosse vero, che un'azione sia stata eseguita o che il
set di record sia completo. Tieni ben presenti queste distinzioni.

## Lista di controllo per la produzione

Quando sei pronto a passare da questa lezione alla distribuzione di agenti con ricevute firmate in un ambiente reale:

- [ ] **Sposta la chiave di firma fuori dal portatile dello sviluppatore.** Usa Azure Key Vault, AWS KMS o un modulo di sicurezza hardware. La chiave privata che firma le tue ricevute non deve mai trovarsi nel controllo del codice sorgente né in testo in chiaro sulle macchine applicative.
- [ ] **Definisci l'attendibilità delle chiavi di verifica.** Pubblica le chiavi tramite un JWK Set o un registro, poi fai in modo che le parti che si affidano a esse fissino l'identità dell'emittente accettata, il set di chiavi e la policy di rotazione al di fuori delle singole ricevute. Una chiave incorporata da sola non è un'ancora di attendibilità.
- [ ] **Ancora la catena esternamente.** Scrivi periodicamente l'hash dell'ultima testa della catena in un log di trasparenza (Sigstore Rekor, autorità di marcatura temporale RFC 3161 o un secondo sistema interno), così una parte esterna può confermare «questa catena esisteva a questo momento».
- [ ] **Archivia le ricevute in modo immutabile.** L'archiviazione di blob in modalità append-only (Azure Storage con policy di immutabilità, AWS S3 Object Lock) impedisce a un dipendente interno di riscrivere la cronologia a livello di archiviazione.
- [ ] **Decidi i tempi di conservazione.** Molti regimi di conformità richiedono una conservazione pluriennale. Pianifica la crescita delle ricevute (ogni ricevuta è di circa 500 byte; un agente che effettua 10.000 chiamate al giorno produce circa 1,8 GB all'anno).
- [ ] **Documenta ciò che le ricevute non coprono.** Le ricevute dimostrano attribuzione, integrità e ordinamento. La tua procedura operativa dovrebbe elencare esplicitamente quali controlli aggiuntivi (convalida degli input, applicazione delle policy, limitazione della frequenza, infrastruttura di identità) affiancano le ricevute nel tuo assetto di governance.

### Hai altre domande sulla protezione degli agenti IA?

Unisciti a [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) per incontrare altri studenti, partecipare alle sessioni di consulenza e ricevere risposte alle tue domande sugli agenti IA.

## Oltre questa lezione

Questa lezione tratta la firma di singole ricevute e sequenze concatenate tramite hash. Gli stessi primitivi si combinano in diversi schemi più avanzati che potresti incontrare man mano che il tuo assetto di governance matura:

- **Divulgazione selettiva.** Quando i campi di una ricevuta sono sottoposti a impegno indipendentemente (albero di Merkle in stile RFC 6962), puoi rivelare campi specifici a determinati revisori e dimostrare che gli altri non sono stati modificati, senza esporli. Utile quando la stessa ricevuta deve soddisfare sia un audit completo (che richiede completezza) sia normative di minimizzazione dei dati come il GDPR (che richiedono che il revisore veda solo ciò che è necessario).
- **Revoca delle ricevute.** Se una chiave di firma viene compromessa, serve un modo per contrassegnare come non attendibili tutte le ricevute firmate da quella chiave a partire da un determinato momento. Schemi standard: chiavi di firma a breve durata più un elenco di revoca pubblicato, oppure un log di trasparenza con voci di revoca.
- **Ricevute bilaterali / con firma suddivisa.** Alcune implementazioni suddividono il payload firmato in parti pre-esecuzione (`authorization_*`) e post-esecuzione (`result_*`), con firme indipendenti; sono utili quando la decisione di autorizzazione e il risultato osservato sono prodotti da attori diversi o in momenti diversi. Questo schema si compone in modo additivo con il formato di ricevuta insegnato in questa lezione.
- **Composizione del payload.** Una ricevuta sigilla qualsiasi byte inserito in `result_hash`. I payload del mondo reale sono spesso più ricchi del risultato di una singola chiamata a uno strumento: il ragionamento precedente alla decisione (previsione del modello, opzioni considerate, prove e relativa completezza, profilo di rischio, catena di responsabilità, esito del controllo) può essere inserito tutto nel payload e sigillato da una singola ricevuta. In questo modo il formato della ricevuta resta essenziale, mentre gli schemi dei payload possono evolversi per ciascun dominio.
- **Conformità tra implementazioni.** Più implementazioni indipendenti dello stesso formato di ricevuta (Python, TypeScript, Rust, Go) si verificano reciprocamente usando vettori di test condivisi. Se realizzi una tua implementazione, convalidarla rispetto ai vettori pubblicati ne conferma la compatibilità wire.
- **Migrazione post-quantistica.** Ed25519 è ampiamente adottato oggi, ma non è resistente agli attacchi quantistici. Una semplice etichetta `alg` non costituisce una migrazione: un profilo deve definire la codifica delle chiavi ML-DSA, i byte canonici firmati, la verifica, la policy per le parti che si affidano al sistema, la resistenza al downgrade e la semantica della transizione. Pianifica e testa una transizione a doppia firma rispetto a vettori condivisi prima di dichiarare la compatibilità.

## Risorse aggiuntive

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internet-Draft IETF: ricevute di decisione firmate per il controllo degli accessi da macchina a macchina</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsabile per Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: algoritmo di firma digitale a curva di Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: schema di canonicalizzazione JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: trasparenza dei certificati</a> (costruzione ad albero di Merkle usata dalle ricevute a divulgazione selettiva)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: ricevute di decisione verificabili offline</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vettori di test di conformità tra implementazioni</a> per il formato delle ricevute usato in questa lezione (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentazione di PyNaCl</a> (Ed25519 in Python)

## Lezione precedente

[Creare agenti IA locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->