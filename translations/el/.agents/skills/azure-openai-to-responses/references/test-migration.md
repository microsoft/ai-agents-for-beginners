# Μετάβαση υποδομής δοκιμών

Κατά τη μετάβαση μιας βάσης κώδικα από το Chat Completions στο Responses API, **οι δοκιμές αποτυγχάνουν με προβλέψιμους τρόπους**. Αυτός ο οδηγός αναφοράς καλύπτει τι πρέπει να διορθώσετε.

---

## Προσομοίωση αποκρίσεων ροής (Python pytest)

### Βασικές κλάσεις mock

```python
class MockResponseEvent:
    """Simulates a Responses API streaming event."""
    def __init__(self, event_type: str, delta: str | None = None):
        self.type = event_type
        self.delta = delta

class AsyncResponseIterator:
    """Async iterator that yields Responses API streaming events from a string answer."""
    def __init__(self, answer: str):
        self.event_index = 0
        self.events = []
        for i, word in enumerate(answer.split(" ")):
            # Preserve whitespace: prepend space to all words except the first
            if i > 0:
                word = " " + word
            self.events.append(MockResponseEvent("response.output_text.delta", delta=word))
        self.events.append(MockResponseEvent("response.completed"))

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.event_index < len(self.events):
            event = self.events[self.event_index]
            self.event_index += 1
            return event
        raise StopAsyncIteration
```

### Δρομολόγηση αποκρίσεων mock με βάση το περιεχόμενο μηνύματος

Οι πραγματικές εφαρμογές δίνουν διαφορετικές απαντήσεις ανάλογα με το prompt. Κάντε δρομολόγηση με βάση το `input` (όχι `messages`):

```python
async def mock_acreate(*args, **kwargs):
    # Responses API uses 'input' not 'messages'
    last_message = kwargs.get("input", [])[-1]["content"]
    if last_message == "What is the capital of France?":
        return AsyncResponseIterator("The capital of France is Paris.")
    elif last_message == "What is the capital of Germany?":
        return AsyncResponseIterator("The capital of Germany is Berlin.")
    else:
        raise ValueError(f"Unexpected message: {last_message}")
```

### Διαδρομές monkeypatch

| Τύπος client | Διαδρομή monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (σύγχρονο) | `openai.resources.responses.Responses.create` |

> **Πριν** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Μετά** (Responses): `openai.resources.responses.AsyncResponses.create`

### Πλήρες παράδειγμα fixture

```python
@pytest.fixture
def mock_openai_responses(monkeypatch):
    # ... MockResponseEvent and AsyncResponseIterator classes here ...

    async def mock_acreate(*args, **kwargs):
        last_message = kwargs.get("input", [])[-1]["content"]
        if last_message == "What is the capital of France?":
            return AsyncResponseIterator("The capital of France is Paris.")
        else:
            raise ValueError(f"Unexpected message: {last_message}")

    monkeypatch.setattr("openai.resources.responses.AsyncResponses.create", mock_acreate)
```

---

## 1. Ενημέρωση fixture mock

Αντικαταστήστε `ChatCompletionChunk`mocks που βασίζονται σε - με το `MockResponseEvent` / `AsyncResponseIterator` παραπάνω μοτίβο. Βασικές αλλαγές:

| Πριν (Mock Chat Completions) | Μετά (Mock Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` στο chunk | `event.type == "response.completed"` |
| Ειδικά για Azure `prompt_filter_results` chunk | Καταργήστε εντελώς |
| Ειδικά για Azure `content_filter_results` ανά choice | Καταργήστε εντελώς |
| `kwargs.get("messages")` στο mock | `kwargs.get("input")` στο mock |

---

## 2. Ενημέρωση snapshot / golden files

Αν η σουίτα δοκιμών χρησιμοποιεί δοκιμές snapshot (π.χ., `pytest-snapshot`, syrupy ή χειροποίητα στιγμιότυπα JSONL), αλλάζει η αναμενόμενη μορφή εξόδου:

**Πριν** (JSONL ροής Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Μετά** (JSONL ροής Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Η νέα μορφή είναι πολύ απλούστερη — χωρίς `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ή `content_filter_results` πεδία. Ενημερώστε ή αναδημιουργήστε όλα τα αρχεία snapshot.

> **Συμβουλή**: Εκτελέστε τις δοκιμές με `--snapshot-update` (pytest-snapshot) ή `--update-snapshots` (syrupy) μετά τη μετάβαση για αυτόματη αναδημιουργία.

---

## 3. Ενημέρωση assertions δοκιμών

Συνήθεις αστοχίες assertions:

| Παλαιό assertion | Πρόβλημα | Νέο assertion |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` δεν έχει `_azure_ad_token_provider` attribute | `isinstance(client, AsyncOpenAI)` και `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Δεν υπάρχει `api_version` στο `OpenAI`/`AsyncOpenAI` | Καταργήστε εντελώς |
| `isinstance(client, AsyncAzureOpenAI)` | Ο τύπος client άλλαξε | `isinstance(client, AsyncOpenAI)` |

---

## 4. Ενημέρωση μεταβλητών περιβάλλοντος στα fixture δοκιμών

Οι δοκιμές συχνά ορίζουν μεταβλητές περιβάλλοντος μέσω `monkeypatch.setenv`. Ενημερώστε τα εξής:

| Παλιά μεταβλητή περιβάλλοντος | Νέα μεταβλητή περιβάλλοντος | Σημειώσεις |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Τυπική σύμβαση του Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Κατάργηση | Δεν υπάρχει `api_version` απαραίτητο |
| `AZURE_OPENAI_API_VERSION` | Κατάργηση | Δεν υπάρχει `api_version` απαραίτητο |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Διατήρηση (εξακολουθεί να απαιτείται για `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Διατήρηση (όνομα ανάπτυξης για `model` παράμετρο) |

---

## 5. Αναζήτηση κώδικα δοκιμών που χρειάζεται μετάβαση

```bash
# Test-specific legacy patterns
rg "ChatCompletionChunk" tests/
rg "AsyncCompletions\.create" tests/
rg "chat\.completions" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results" tests/
rg "content_filter_results" tests/
rg "AZURE_OPENAI_VERSION|AZURE_OPENAI_API_VERSION" tests/
rg "AZURE_OPENAI_CLIENT_ID" tests/
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->