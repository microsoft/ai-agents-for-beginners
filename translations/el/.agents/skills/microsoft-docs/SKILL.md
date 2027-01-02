---
name: microsoft-docs
---
# Microsoft Docs

Δεξιότητα έρευνας για το οικοσύστημα τεχνολογιών της Microsoft. Καλύπτει το learn.microsoft.com και τεκμηρίωση που βρίσκεται εκτός αυτού (VS Code, GitHub, αποθετήρια Aspire και Agent Framework).

---

## Προεπιλογή: Microsoft Learn MCP

Χρησιμοποιήστε αυτά τα εργαλεία για **όλα στο learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows και άλλα. Αυτό είναι το κύριο εργαλείο για τη συντριπτική πλειονότητα των ερωτημάτων σχετικά με την τεκμηρίωση της Microsoft.

| Εργαλείο | Σκοπός |
|------|---------|
| `microsoft_docs_search` | Αναζήτηση στο learn.microsoft.com — έννοιες, οδηγοί, εκπαιδευτικά προγράμματα, ρυθμίσεις |
| `microsoft_code_sample_search` | Εύρεση λειτουργικών αποσπασμάτων κώδικα από τα έγγραφα του Learn. Περάστε `language` (`python`, `csharp`, κ.λπ.) για καλύτερα αποτελέσματα |
| `microsoft_docs_fetch` | Λήψη του πλήρους περιεχομένου σελίδας από συγκεκριμένη διεύθυνση URL (όταν τα αποσπάσματα της αναζήτησης δεν επαρκούν) |

Χρησιμοποιήστε `microsoft_docs_fetch` μετά την αναζήτηση, όταν χρειάζεστε πλήρη εκπαιδευτικά προγράμματα, όλες τις επιλογές ρύθμισης ή όταν τα αποσπάσματα της αναζήτησης είναι περικομμένα.

---

## Εξαιρέσεις: Πότε να χρησιμοποιείτε άλλα εργαλεία

Οι ακόλουθες κατηγορίες βρίσκονται **εκτός του** learn.microsoft.com. Χρησιμοποιήστε αντί αυτών το καθορισμένο εργαλείο.

### Aspire — Χρησιμοποιήστε τον διακομιστή Aspire MCP (κατά προτίμηση) ή το Context7

Η τεκμηρίωση του Aspire βρίσκεται στο **aspire.dev**, όχι στο Learn. Το καλύτερο εργαλείο εξαρτάται από την έκδοση του Aspire CLI:

**CLI 13.2+** (συνιστάται) — Ο διακομιστής Aspire MCP περιλαμβάνει ενσωματωμένα εργαλεία αναζήτησης τεκμηρίωσης:

| Εργαλείο MCP | Περιγραφή |
|----------|-------------|
| `list_docs` | Παραθέτει όλη τη διαθέσιμη τεκμηρίωση από το aspire.dev |
| `search_docs` | Σταθμισμένη λεξική αναζήτηση στο περιεχόμενο του aspire.dev |
| `get_doc` | Ανακτά ένα συγκεκριμένο έγγραφο βάσει slug |

Αυτά περιλαμβάνονται στο Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Για ενημέρωση: `aspire update --self --channel daily`.

**CLI 13.1** — Ο διακομιστής MCP παρέχει αναζήτηση ενσωματώσεων (`list_integrations`, `get_integration_docs`) αλλά **όχι** αναζήτηση τεκμηρίωσης. Χρησιμοποιήστε εναλλακτικά το Context7:

| Αναγνωριστικό βιβλιοθήκης | Χρήση για |
|---|---|
| `/microsoft/aspire.dev` | Κύριο — οδηγοί, ενσωματώσεις, αναφορά CLI, ανάπτυξη |
| `/microsoft/aspire` | Πηγαίος κώδικας χρόνου εκτέλεσης — εσωτερικά API, λεπτομέρειες υλοποίησης |
| `/communitytoolkit/aspire` | Ενσωματώσεις κοινότητας — Go, Java, Node.js, Ollama |

### VS Code — Χρησιμοποιήστε το Context7

Η τεκμηρίωση του VS Code βρίσκεται στο **code.visualstudio.com**, όχι στο Learn.

| Αναγνωριστικό βιβλιοθήκης | Χρήση για |
|---|---|
| `/websites/code_visualstudio` | Τεκμηρίωση χρήστη — ρυθμίσεις, δυνατότητες, εντοπισμός σφαλμάτων, απομακρυσμένη ανάπτυξη |
| `/websites/code_visualstudio_api` | API επεκτάσεων — webviews, TreeViews, εντολές, σημεία συνεισφοράς |

### GitHub — Χρησιμοποιήστε το Context7

Η τεκμηρίωση του GitHub βρίσκεται στο **docs.github.com** και στο **cli.github.com**.

| Αναγνωριστικό βιβλιοθήκης | Χρήση για |
|---|---|
| `/websites/github_en` | Actions, API, αποθετήρια, ασφάλεια, διαχείριση, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) εντολές και σημαίες |

### Agent Framework — Χρησιμοποιήστε Learn MCP + Context7

Τα εκπαιδευτικά προγράμματα του Agent Framework βρίσκονται στο learn.microsoft.com (χρησιμοποιήστε `microsoft_docs_search`), αλλά το **αποθετήριο GitHub** περιέχει λεπτομέρειες σε επίπεδο API που συχνά είναι πιο ενημερωμένες από τη δημοσιευμένη τεκμηρίωση — ιδίως την αναφορά REST API του DevUI, τις επιλογές CLI και την ενσωμάτωση .NET.

| Αναγνωριστικό βιβλιοθήκης | Χρήση για |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Εκπαιδευτικά προγράμματα — οδηγοί DevUI, ανίχνευση, ενορχήστρωση ροών εργασίας |
| `/microsoft/agent-framework` | Λεπτομέρειες API — τελικά σημεία REST του DevUI, σημαίες CLI, έλεγχος ταυτότητας, .NET `AddDevUI`/`MapDevUI` |

**Συμβουλή DevUI:** Αναζητήστε στον πηγαίο κώδικα του ιστότοπου Learn οδηγούς με οδηγίες και, στη συνέχεια, στην πηγή του αποθετηρίου για λεπτομέρειες σε επίπεδο API (σχήματα τελικών σημείων, ρυθμίσεις διακομιστή μεσολάβησης, διακριτικά ελέγχου ταυτότητας).

---

## Ρύθμιση του Context7

Για κάθε ερώτημα στο Context7, επιλύστε πρώτα το αναγνωριστικό της βιβλιοθήκης (μία φορά ανά συνεδρία):

1. Καλέστε το `mcp_context7_resolve-library-id` με το όνομα της τεχνολογίας
2. Καλέστε το `mcp_context7_query-docs` με το αναγνωριστικό βιβλιοθήκης που επιστράφηκε και ένα συγκεκριμένο ερώτημα

---

## Σύνταξη αποτελεσματικών ερωτημάτων

Να είστε συγκεκριμένοι — συμπεριλάβετε έκδοση, πρόθεση και γλώσσα:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Συμπεριλάβετε το πλαίσιο:
- **Έκδοση** όταν είναι σχετικό (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Πρόθεση εργασίας** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Γλώσσα** για τεκμηρίωση πολλαπλών γλωσσών (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->