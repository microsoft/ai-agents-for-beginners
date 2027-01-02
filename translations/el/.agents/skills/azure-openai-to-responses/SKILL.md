---
name: azure-openai-to-responses
license: MIT
---
# Μεταφορά εφαρμογών Python από το Azure OpenAI Chat Completions στο Responses API

> **ΕΠΙΣΗΜΕΣ ΟΔΗΓΙΕΣ — ΑΚΟΛΟΥΘΗΣΤΕ ΤΙΣ ΑΚΡΙΒΩΣ**
>
> Αυτή η δεξιότητα μεταφέρει βάσεις κώδικα Python που χρησιμοποιούν το Azure OpenAI Chat Completions
> στο ενοποιημένο Responses API. Ακολουθήστε αυτές τις οδηγίες με ακρίβεια.
> Μην αυτοσχεδιάζετε στις αντιστοιχίσεις παραμέτρων και μην επινοείτε σχήματα API.

---

## Ενεργοποιείται από

Ενεργοποιήστε αυτήν τη δεξιότητα όταν ο χρήστης θέλει να:
- Μεταφέρει μια εφαρμογή Python από το Azure OpenAI Chat Completions στο Responses API
- Αναβαθμίσει τη χρήση του OpenAI SDK σε Python στην πιο πρόσφατη μορφή API για το Azure OpenAI
- Προετοιμάσει κώδικα Python για μοντέλα GPT-5 ή νεότερα, τα οποία στο Azure απαιτούν το Responses
- Κάνει μετάβαση από το `AzureOpenAI`/`AsyncAzureOpenAI` στο τυπικό `OpenAI`/`AsyncOpenAI` client με το endpoint v1
- Διορθώσει προειδοποιήσεις κατάργησης που σχετίζονται με `AzureOpenAI` constructors ή `api_version`

---

## ⚠️ Συμβατότητα μοντέλων — ΕΛΕΓΞΤΕ ΠΡΩΤΑ

> **Πριν από τη μετάβαση, επαληθεύστε ότι η ανάπτυξη Azure OpenAI υποστηρίζει το Responses API.**

### 1. Κάντε δοκιμή καπνού στην ανάπτυξή σας (ταχύτερος τρόπος)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Σημείωση**: `max_output_tokens` έχει **ελάχιστο 16** στο Azure OpenAI. Τιμές κάτω από 16 επιστρέφουν σφάλμα 400. Χρησιμοποιήστε 50+ για δοκιμές καπνού.

Αν αυτό επιστρέψει 404, το μοντέλο της ανάπτυξης δεν υποστηρίζει ακόμη το Responses — ελέγξτε την παρακάτω αναφορά ή αναπτύξτε ξανά με ένα υποστηριζόμενο μοντέλο.

### 2. Ελέγξτε τα διαθέσιμα μοντέλα στην περιοχή σας (συνιστάται)

Εκτελέστε το ενσωματωμένο εργαλείο συμβατότητας μοντέλων για να δείτε ποια μοντέλα είναι διαθέσιμα με υποστήριξη του Responses API στη συγκεκριμένη περιοχή σας:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Αυτό υποβάλλει ζωντανά ερωτήματα στο Azure ARM και εμφανίζει έναν πίνακα συμβατότητας — ποια μοντέλα υποστηρίζουν Responses, δομημένη έξοδο, εργαλεία κ.λπ. Χρησιμοποιήστε το `--filter gpt-5.1,gpt-5.2` για να περιορίσετε τα αποτελέσματα ή το `--json` για scripting.

### 3. Πλήρης αναφορά υποστήριξης μοντέλων

- **Ζωντανό ερώτημα**: `python migrate.py models` (δείτε παραπάνω — εξαρτάται από την περιοχή και είναι πάντα ενημερωμένο)
- **Περιήγηση στη διαθεσιμότητα**: [Συνοπτικός πίνακας μοντέλων και διαθεσιμότητα ανά περιοχή](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Οδηγίες γρήγορης εκκίνησης**: **https://aka.ms/openai/start**

### ⚠️ Περιορισμοί παλαιότερων μοντέλων

> **ΠΡΟΕΙΔΟΠΟΙΗΣΗ**: Τα παλαιότερα μοντέλα (όσα είναι προγενέστερα του `gpt-4.1`) ενδέχεται να μην υποστηρίζουν πλήρως όλες τις λειτουργίες του Responses API.
>
> Γνωστοί περιορισμοί παλαιότερων μοντέλων:
> - **`reasoning` παράμετρος**: Δεν υποστηρίζεται σε πολλά μοντέλα χωρίς συλλογισμό. Μεταφέρετε το `reasoning` μόνο αν υπήρχε ήδη στον αρχικό κώδικα.
> - **`seed` παράμετρος**: Δεν υποστηρίζεται καθόλου στο Responses API — αφαιρέστε την από όλα τα αιτήματα.
> - **Δομημένη έξοδος μέσω `text.format`**: Τα παλαιότερα μοντέλα ενδέχεται να μην εφαρμόζουν αξιόπιστα `strict: true` τα σχήματα JSON.
> - **Ενορχήστρωση εργαλείων**: Το GPT-5+ ενορχηστρώνει τις κλήσεις εργαλείων ως μέρος του εσωτερικού συλλογισμού. Τα παλαιότερα μοντέλα εξακολουθούν να λειτουργούν στο Responses, αλλά δεν διαθέτουν αυτήν τη βαθιά ενσωμάτωση.
> - **Περιορισμοί θερμοκρασίας**: Κατά τη μετάβαση στο `gpt-5`, η temperature πρέπει να παραλειφθεί ή να οριστεί σε `1`. Τα παλαιότερα μοντέλα δεν έχουν αυτόν τον περιορισμό.

### Μοντέλα συλλογισμού σειράς O (o1, o3-mini, o3, o4-mini)

Τα μοντέλα σειράς O έχουν μοναδικούς περιορισμούς παραμέτρων. Κατά τη μεταφορά εφαρμογών που στοχεύουν μοντέλα σειράς O:

- **`temperature`**: Πρέπει να είναι `1` (ή να παραλειφθεί). Τα μοντέλα σειράς O δεν δέχονται άλλες τιμές.
- **`max_completion_tokens` → `max_output_tokens`**: Οι εφαρμογές που χρησιμοποιούν το ειδικό για το Azure `max_completion_tokens` πρέπει να αλλάξουν σε `max_output_tokens`. Ορίστε υψηλές τιμές (4096+) επειδή τα tokens συλλογισμού προσμετρώνται στο όριο.
- **`reasoning_effort`**: Αν η εφαρμογή χρησιμοποιεί `reasoning_effort` (χαμηλό/μεσαίο/υψηλό), διατηρήστε το — το Responses API υποστηρίζει αυτήν την παράμετρο για μοντέλα σειράς O.
- **Συμπεριφορά ροής**: Τα μοντέλα σειράς O ενδέχεται να αποθηκεύουν προσωρινά την έξοδο μέχρι να ολοκληρωθεί ο συλλογισμός και μετά να εκπέμπουν συμβάντα text delta. Η ροή εξακολουθεί να λειτουργεί, αλλά το πρώτο `response.output_text.delta` ενδέχεται να φτάσει με μεγαλύτερη καθυστέρηση σε σχέση με τα μοντέλα GPT.
- **`top_p`**: Δεν υποστηρίζεται στη σειρά O — αφαιρέστε το αν υπάρχει.
- **Χρήση εργαλείων**: Τα μοντέλα σειράς O υποστηρίζουν εργαλεία μέσω του Responses API όπως και τα μοντέλα GPT, αλλά η ποιότητα ενορχήστρωσης κλήσεων εργαλείων διαφέρει ανά μοντέλο.

**Ενέργεια — προληπτική ενημέρωση για το μοντέλο**: Κατά τη φάση σάρωσης, ελέγξτε ποιο μοντέλο στοχεύει η εφαρμογή (ονόματα ανάπτυξης, μεταβλητές περιβάλλοντος, ρυθμίσεις). Αν το μοντέλο είναι προγενέστερο του `gpt-4.1` (όχι gpt-4.1+), ενημερώστε προληπτικά τον χρήστη:
- Η μετάβαση θα λειτουργήσει για βασικό κείμενο, συνομιλία, ροή και εργαλεία στο τρέχον μοντέλο του.
- Τα νεότερα μοντέλα (`gpt-5.1`, `gpt-5.2`) προσφέρουν καλύτερη ενορχήστρωση εργαλείων, επιβολή δομημένης εξόδου, συλλογισμό και διαθεσιμότητα σε διαφορετικές περιοχές.
- Θα πρέπει να εξετάσει το ενδεχόμενο αναβάθμισης της ανάπτυξής του όταν είναι έτοιμος — αυτό δεν εμποδίζει τη μετάβαση.

Μην εμποδίζετε και μην αρνείστε τη μετάβαση με βάση την έκδοση του μοντέλου. Η ενημέρωση είναι μόνο πληροφοριακή.

### Το GitHub Models ΔΕΝ υποστηρίζει το Responses API

> **Το GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) δεν υποστηρίζει το Responses API.**

Αν η βάση κώδικα περιλαμβάνει διαδρομή κώδικα για το GitHub Models (αναζητήστε `base_url` που δείχνει προς `models.github.ai` ή `models.inference.ai.azure.com`), **αφαιρέστε την εντελώς** κατά τη μετάβαση. Το Responses API απαιτεί Azure OpenAI, OpenAI ή συμβατό τοπικό endpoint (π.χ. Ollama με υποστήριξη Responses).

Ενέργεια κατά τη σάρωση:
- Επισημάνετε τυχόν διαδρομές κώδικα για το GitHub Models προς αφαίρεση.

---

## Μετάβαση πλαισίων εργασίας

Πολλές εφαρμογές χρησιμοποιούν πλαίσια εργασίας υψηλότερου επιπέδου πάνω από το OpenAI. Κατά τη μεταφορά τους, αλλάζει το API του ίδιου του πλαισίου εργασίας — όχι μόνο οι υποκείμενες κλήσεις OpenAI.

### Microsoft Agent Framework (MAF)

**Ελέγξτε πρώτα την έκδοση του MAF** — η μετάβαση εξαρτάται από το αν χρησιμοποιείτε MAF 1.0.0+ ή έκδοση beta προγενέστερη της 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **χρησιμοποιεί ήδη το Responses API** — δεν απαιτείται μετάβαση. Αν η βάση κώδικα χρησιμοποιεί το παλαιό `OpenAIChatCompletionClient` (που χρησιμοποιεί το `chat.completions.create`), αντικαταστήστε το με `OpenAIChatClient`.

| Πριν | Μετά |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Για να ελέγξετε την έκδοσή σας: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF προγενέστερο της 1.0.0 (beta/εκδόσεις rc)

Στο MAF προγενέστερο της 1.0.0, το `OpenAIChatClient` χρησιμοποιούσε το Chat Completions. Αναβαθμίστε στο `agent-framework-openai>=1.0.0` όπου το `OpenAIChatClient` χρησιμοποιεί το Responses API από προεπιλογή.

Δεν απαιτούνται άλλες αλλαγές — τα `Agent` και τα API εργαλείων παραμένουν ίδια.

### LangChain (`langchain-openai`)

Προσθέστε το `use_responses_api=True` στο `ChatOpenAI()`. Ενημερώστε επίσης την πρόσβαση στην απόκριση από το `.content` στο `.text`.

| Πριν | Μετά |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Για πλήρη παραδείγματα κώδικα πριν και/μετά, δείτε το [cheat-sheet.md](./references/cheat-sheet.md).

---

## Οδηγίες μετάβασης στο frontend

> **Το Responses API αφορά την πλευρά του διακομιστή.** Μεταφέρετε το backend Python· το HTTP συμβόλαιο του frontend πρέπει να παραμείνει αμετάβλητο, εκτός αν το backend σας είναι απλώς ένας λεπτός ενδιάμεσος — σε αυτήν την περίπτωση, εξετάστε το ενδεχόμενο υιοθέτησης της μορφής αιτήματος Responses για να εξαλείψετε ένα επίπεδο μετάφρασης. Αν το frontend καλεί απευθείας το OpenAI με κλειδί πελάτη, μεταφέρετε πρώτα αυτές τις κλήσεις σε backend.

### `@microsoft/ai-chat-protocol` κατάργησης

Το πακέτο `@microsoft/ai-chat-protocol` npm έχει καταργηθεί και πρέπει να αντικατασταθεί με το [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Αν το συναντήσετε σε frontend:

1. Αντικαταστήστε την ετικέτα script του CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Αφαιρέστε την `AIChatProtocolClient` δημιουργία στιγμιότυπου (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Αντικαταστήστε το `client.getStreamedCompletion(messages)` με απευθείας `fetch()` κλήση στο endpoint ροής του backend.
4. Αντικαταστήστε το `for await (const response of result)` με το `for await (const chunk of readNDJSONStream(response.body))`.
5. Ενημερώστε την πρόσβαση στις ιδιότητες από το `response.delta.content` / `response.error` στο `chunk.delta.content` / `chunk.error`.

---

## Στόχοι

- Καταγράψτε όλα τα σημεία κλήσης Python που χρησιμοποιούν Chat Completions ή παλαιό Completions με το Azure OpenAI.
- Προτείνετε σχέδιο μετάβασης και σειρά εργασιών για τη βάση κώδικα Python.
- Εφαρμόστε ασφαλείς, ελάχιστες αλλαγές για μετάβαση στο Responses API.
- Ενημερώστε τους καλούντες ώστε να καταναλώνουν το σχήμα εξόδου του Responses· χωρίς περιτυλίγματα συμβατότητας προς τα πίσω.
- Εκτελέστε δοκιμές/και lints· διορθώστε ασήμαντες αστοχίες που προκλήθηκαν από τη μετάβαση.
- Προετοιμάστε μικρά, εύκολα ελέγξιμα σύνολα αλλαγών και δώστε μια τελική σύνοψη με τις διαφορές (μην κάνετε commit).

---

## Περιορισμοί

- Τροποποιείτε μόνο αρχεία εντός του χώρου εργασίας του git. Μην γράφετε ποτέ εκτός αυτού.
- Μην διατηρείτε βοηθητικά στοιχεία συμβατότητας προς τα πίσω· μεταφέρετε τον κώδικα στη νέα μορφή API.
- Μην αφήνετε σχόλια/μετάβασης ή αρχεία αντιγράφων ασφαλείας.
- Διατηρήστε τη σημασιολογία ροής, αν χρησιμοποιούνταν προηγουμένως· διαφορετικά, χρησιμοποιήστε λειτουργία χωρίς ροή.
- Ζητήστε έγκριση πριν από την εκτέλεση εντολών ή κλήσεων δικτύου, αν η λειτουργία απαιτεί έγκριση.
- Μην εκτελείτε `git add`/`git commit`/`git push`· κάντε μόνο αλλαγές στο working tree.

---

## Βήμα 0: Μετάβαση του Azure OpenAI Client (Προαπαιτούμενο)

Αν η βάση κώδικα χρησιμοποιεί `AzureOpenAI` ή `AsyncAzureOpenAI` constructors, μεταβείτε πρώτα στους τυπικούς `OpenAI` / `AsyncOpenAI` constructors. Οι ειδικοί για το Azure constructors έχουν καταργηθεί στο `openai>=1.108.1`.

### Γιατί η διαδρομή API v1;

Το νέο endpoint `/openai/v1` χρησιμοποιεί τον τυπικό `OpenAI()` client αντί του `AzureOpenAI()`, δεν απαιτεί παράμετρο `api_version` και λειτουργεί με τον ίδιο τρόπο σε OpenAI και Azure OpenAI. Ο ίδιος κώδικας client είναι έτοιμος για το μέλλον — δεν απαιτείται διαχείριση εκδόσεων.

### Βασικές αλλαγές

| Πριν | Μετά |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Αφαιρέστε εντελώς |

### Λίστα ελέγχου καθαρισμού

- Αφαιρέστε το `api_version` όρισμα από τη δημιουργία του client.
- Αφαιρέστε τις μεταβλητές περιβάλλοντος `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` από τα `.env`, τις ρυθμίσεις εφαρμογής και τα αρχεία υποδομής Bicep./Αλλάξτε το όνομα
- σε `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` στις `.env`, στις ρυθμίσεις εφαρμογής, στην υποδομή Bicep/και στα δεδομένα δοκιμών (σύμφωνα με την τυπική σύμβαση του Azure Identity SDK).
- Βεβαιωθείτε ότι το `openai>=1.108.1` σε `requirements.txt` ή `pyproject.toml`.

### Μετάβαση μεταβλητών περιβάλλοντος

| Παλιά μεταβλητή περιβάλλοντος | Ενέργεια | Σημειώσεις |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Αφαίρεση** | Δεν απαιτείται `api_version` με το endpoint v1 |
| `AZURE_OPENAI_API_VERSION` | **Αφαίρεση** | Όπως παραπάνω |
| `AZURE_OPENAI_CLIENT_ID` | **Μετονομασία** → `AZURE_CLIENT_ID` | Τυπική σύμβαση του Azure Identity SDK για `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Διατήρηση** | Εξακολουθεί να απαιτείται για τη δημιουργία `base_url` του |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Διατήρηση** | Χρησιμοποιείται ως `model` παράμετρος στο `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Διατήρηση** | Χρησιμοποιείται ως `api_key` για έλεγχο ταυτότητας με κλειδί |

Για παραδείγματα κώδικα ρύθμισης client (sync, async, EntraID, κλειδί API, πολλαπλοί μισθωτές), δείτε το [cheat-sheet.md](./references/cheat-sheet.md).

---

## Βήμα 1: Εντοπισμός παλαιών σημείων κλήσης

Εκτελέστε το σκριπτ [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) για να βρείτε όλα τα σημεία κλήσης που χρειάζονται μετάβαση:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Ή εκτελέστε αυτές τις αναζητήσεις χειροκίνητα — κάθε αντιστοιχία αποτελεί στόχο μετάβασης:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Ευρετικές μέθοδοι (εντοπισμός και επανεγγραφή)

- **Client Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure client constructors**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Εργαλεία**: μετατρέψτε τους ορισμούς εργαλείων κλήσης συναρτήσεων από ένθετη μορφή (`{"type": "function", "function": {"name": ...}}`) σε επίπεδη μορφή Responses (`{"type": "function", "name": ...}`)· χρησιμοποιήστε `tool_choice`· επιστρέψτε τα αποτελέσματα εργαλείων ως στοιχεία `{"type": "function_call_output", "call_id": ..., "output": ...}` items (όχι `{"role": "tool", ...}`).
- **Κυκλικές εναλλαγές εργαλείων**: όταν το μοντέλο επιστρέφει κλήσεις συναρτήσεων, προσθέστε `response.output` στοιχεία στη συνομιλία (όχι ένα χειροκίνητο `{"role": "assistant", "tool_calls": [...]}` dict), και στη συνέχεια προσθέστε `function_call_output` στοιχεία για κάθε αποτέλεσμα.
- **Παραδείγματα εργαλείων few-shot**: αν η συνομιλία περιλαμβάνει ενσωματωμένα παραδείγματα κλήσεων εργαλείων, μετατρέψτε τα σε `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items. Τα ID πρέπει να αρχίζουν με `fc_`.
- **`pydantic_function_tool()`**: αυτός ο βοηθητικός κώδικας εξακολουθεί να δημιουργεί την παλιά ένθετη μορφή και δεν είναι **συμβατός** με το `responses.create()`. Αντικαταστήστε τον με χειροκίνητους ορισμούς εργαλείων ή ένα wrapper που ισοπεδώνει τη δομή.
- **Πολλαπλοί γύροι**: διατηρήστε το ιστορικό συνομιλίας στην εφαρμογή· περάστε τους προηγούμενους γύρους μέσω `input` items.
- **Μορφοποίηση**: αντικαταστήστε το ανώτατου επιπέδου `response_format` του Chat με το `text.format` στο Responses. Κανονική μορφή: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Στοιχεία περιεχομένου**: αντικαταστήστε το Chat `content[].type: "text"` με το Responses `content[].type: "input_text"` για τις σειρές μηνυμάτων χρήστη/και συστήματος.
- **Στοιχεία περιεχομένου εικόνας**: αντικαταστήστε το Chat `content[].type: "image_url"` με το Responses `content[].type: "input_image"`. Το πεδίο `image_url` αλλάζει από ένθετο αντικείμενο `{"url": "..."}` σε επίπεδη συμβολοσειρά. Δείτε το φύλλο αναφοράς για παραδείγματα πριν από/και μετά.
- **Προσπάθεια συλλογισμού**: **μεταφέρετέ την μόνο `reasoning` αν υπάρχει ήδη στον αρχικό κώδικα**.
- **Χειρισμός σφαλμάτων φίλτρου περιεχομένου**: η δομή του σώματος σφάλματος άλλαξε. Το Chat Completions χρησιμοποιούσε `error.body["innererror"]["content_filter_result"]` (ενικό)· το Responses API χρησιμοποιεί `error.body["content_filters"][0]["content_filter_results"]` (πληθυντικό, μέσα σε πίνακα). Ο κώδικας που προσπελαύνει `innererror` θα προκαλέσει `KeyError`. Ενημερώστε τον ώστε να χρησιμοποιεί τη νέα διαδρομή.
- **Απευθείας κλήσεις HTTP**: αν η εφαρμογή καλεί απευθείας το REST API του Azure OpenAI (μέσω `requests`, `httpx`, κ.λπ.) χρησιμοποιώντας `/openai/deployments/{name}/chat/completions?api-version=...`, αλλάξτε τον κώδικα ώστε να χρησιμοποιεί `/openai/v1/responses`. Αλλάζει το σώμα του αιτήματος: `messages` → `input`, προσθέστε `max_output_tokens` και `store: false`, αφαιρέστε την παράμετρο `api-version` του ερωτήματος. Αλλάζει το σώμα της απόκρισης: `choices[0].message.content` → `output[0].content[0].text` (σημείωση: `output_text` είναι ιδιότητα ευκολίας του SDK που δεν υπάρχει στο ακατέργαστο JSON REST).

---

## Βήμα 2: Εφαρμογή της μετάβασης

### Σημειώσεις μετάβασης (Chat Completions → Responses)

- **Γιατί να γίνει η μετάβαση**: Το Responses είναι το ενοποιημένο API για κείμενο, εργαλεία και ροή δεδομένων· το Chat Completions είναι παρωχημένο. Με το GPT-5, το Responses είναι απαραίτητο για βέλτιστη απόδοση.
- **HTTP**: Το endpoint του Azure αλλάζει από `/openai/deployments/{name}/chat/completions` σε `/openai/v1/responses`.
- **Πεδία**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` παραμένει.
- **Μορφοποίηση**: `response_format` → `text.format` με κατάλληλο αντικείμενο.
- **Στοιχεία περιεχομένου**: Αντικαταστήστε το Chat `content[].type: "text"` με το Responses `content[].type: "input_text"` για τις σειρές μηνυμάτων συστήματος/και χρήστη.
- **Στοιχεία περιεχομένου εικόνας**: Αντικαταστήστε το Chat `content[].type: "image_url"` με το Responses `content[].type: "input_image"`. Ισοπεδώστε το πεδίο `image_url` από `{"image_url": {"url": "..."}}` σε `{"image_url": "..."}` (απλή συμβολοσειρά — είτε διεύθυνση URL HTTPS είτε `data:image/...;base64,...` URI δεδομένων).

### Αναφορά αντιστοίχισης παραμέτρων

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (πίνακας στοιχείων) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (αντικείμενο) |
| `temperature` | `temperature` (αμετάβλητο) |
| `stop` | `stop` (αμετάβλητο) |
| `frequency_penalty` | `frequency_penalty` (αμετάβλητο) |
| `presence_penalty` | `presence_penalty` (αμετάβλητο) |
| `tools` / κλήση συναρτήσεων | `tools` (αμετάβλητο) |
| `seed` | **Αφαίρεση** (δεν υποστηρίζεται) |
| `store` | `store` (ορίζεται σε `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (επίπεδη συμβολοσειρά) |

Για ολοκληρωμένα παραδείγματα κώδικα πριν από/και μετά, δείτε το [cheat-sheet.md](./references/cheat-sheet.md).

Για τη μετάβαση της υποδομής δοκιμών (mocks, στιγμιότυπα, ισχυρισμοί), δείτε το [test-migration.md](./references/test-migration.md).

Για αντιμετώπιση σφαλμάτων και παγίδων, δείτε το [troubleshooting.md](./references/troubleshooting.md).

---

## Διατήρηση δεδομένων και κατάσταση

- Ορίστε το `store: false` σε όλα τα αιτήματα Responses.
- Μην βασίζεστε σε προηγούμενα ID μηνυμάτων ή σε περιεχόμενο που αποθηκεύεται στον διακομιστή· διατηρείτε την κατάσταση στον client και περιορίστε τα μεταδεδομένα.

---

## Κριτήρια αποδοχής

### Έλεγχοι σε επίπεδο κώδικα (πρέπει να περάσουν όλα)

- [ ] Καμία αντιστοιχία για `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` στα αρχεία που μεταφέρθηκαν.
- [ ] Καμία αντιστοιχία για `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — όλοι οι κατασκευαστές χρησιμοποιούν `OpenAI`/`AsyncOpenAI` με το endpoint v1.
- [ ] Καμία αντιστοιχία για `rg "models\.github\.ai|models\.inference\.ai\.azure"` — αφαιρέθηκαν οι διαδρομές κώδικα του GitHub Models.
- [ ] Καμία αντιστοιχία για `rg "OpenAIChatCompletionClient"` — ο κώδικας MAF 1.0.0+ χρησιμοποιεί `OpenAIChatClient` (που χρησιμοποιεί το Responses API). Σε εκδόσεις πριν από την 1.0.0, αναβαθμίστε σε `agent-framework-openai>=1.0.0`.
- [ ] Όλες οι `ChatOpenAI(...)` κλήσεις περιλαμβάνουν `use_responses_api=True`.
- [ ] Καμία αντιστοιχία για `rg "choices\[0\]"` — όλη η πρόσβαση στις αποκρίσεις χρησιμοποιεί `resp.output_text` ή το σχήμα εξόδου Responses.
- [ ] Δεν υπάρχει `response_format` στο ανώτατο επίπεδο· όλη η δομημένη έξοδος χρησιμοποιεί `text={"format": {...}}`.
- [ ] `openai>=1.108.1` και `azure-identity` σε `requirements.txt` ή `pyproject.toml`· οι εξαρτήσεις εγκαταστάθηκαν ξανά.
- [ ] `store=False` ορίστε σε κάθε `responses.create` κλήση.
- [ ] Δεν υπάρχει `api_version` κατά τη δημιουργία του client· το `AZURE_OPENAI_API_VERSION` αφαιρέθηκε από αρχεία περιβάλλοντος και υποδομών.

### Έλεγχοι υποδομής δοκιμών (πρέπει να περάσουν όλα)

- [ ] Καμία αντιστοιχία για `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Καμία αντιστοιχία για `rg "_azure_ad_token_provider" tests/` — οι ισχυρισμοί ενημερώθηκαν ώστε να ελέγχουν `isinstance(client, AsyncOpenAI)` ή `base_url`.
- [ ] Καμία αντιστοιχία για `rg "prompt_filter_results|content_filter_results" tests/` — αφαιρέθηκαν τα mocks φίλτρων ειδικά για το Azure.
- [ ] Τα mock fixtures χρησιμοποιούν `kwargs.get("input")` όχι `kwargs.get("messages")`.
- [ ] Τα αρχεία / golden ενημερώθηκαν ώστε να αντιστοιχούν στη μορφή ροής του Responses (χωρίς `choices[0]`, `function_call`, `logprobs`, κ.λπ.).
- [ ] `pytest` περνά χωρίς αποτυχίες μετά από όλες τις ενημερώσεις δοκιμών.

### Έλεγχοι συμπεριφοράς (επαληθεύστε χειροκίνητα ή μέσω test harness)

- [ ] **Βασική ολοκλήρωση**: μη ροής `responses.create` επιστρέφει μη κενό `output_text`.
- [ ] **Ισοδυναμία ροής**: αν ο αρχικός κώδικας χρησιμοποιούσε ροή, ο κώδικας μετά τη μετάβαση μεταδίδει ροή και παράγει `response.output_text.delta` συμβάντα με μη κενά deltas.
- [ ] **Δομημένη έξοδος**: αν χρησιμοποιείται το `text.format` με το `json_schema`, `json.loads(resp.output_text)` ολοκληρώνεται με επιτυχία και συμφωνεί με το σχήμα.
- [ ] **Βρόχος κλήσεων εργαλείων**: αν χρησιμοποιούνται εργαλεία, το μοντέλο εκδίδει κλήσεις εργαλείων, η εφαρμογή τις εκτελεί και το επόμενο αίτημα επιστρέφει ένα τελικό `output_text` (χωρίς ατέρμονο βρόχο).
- [ ] **Ισοδυναμία ασύγχρονης λειτουργίας**: αν χρησιμοποιούνταν το `AsyncAzureOpenAI` , το `AsyncOpenAI` ισοδύναμο λειτουργεί με το `await`.
- [ ] **Ποσοστό σφαλμάτων**: δεν υπάρχουν νέα σφάλματα 400/401/ή 404 σε σύγκριση με τη βασική γραμμή πριν από τη μετάβαση.

### Παραδοτέα

- Η σύνοψη περιλαμβάνει τα αρχεία που επεξεργάστηκαν, τον αριθμό των παλιών σημείων κλήσης πριν από/και μετά, καθώς και τα επόμενα βήματα.
- Οι αλλαγές είναι μόνο τροποποιήσεις στο working tree (χωρίς commits).

---

## Απαιτήσεις έκδοσης SDK

| Πακέτο | Ελάχιστη έκδοση |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Τελευταία έκδοση (για έλεγχο ταυτότητας EntraID) |

---

## Αναφορές

- [Φύλλο αναφοράς — όλα τα αποσπάσματα κώδικα](./references/cheat-sheet.md)
- [Μετάβαση δοκιμών — mocks, στιγμιότυπα, ισχυρισμοί](./references/test-migration.md)
- [Αντιμετώπιση προβλημάτων — σφάλματα, πίνακας κινδύνων, παγίδες](./references/troubleshooting.md)
- [detect_legacy.py — αυτοματοποιημένος σαρωτής](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Τεκμηρίωση Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Κύκλος ζωής εκδόσεων API του Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Αναφορά OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->