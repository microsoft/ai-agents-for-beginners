# Αρχείο αλλαγών

Όλες οι σημαντικές αλλαγές στο μάθημα **AI Agents for Beginners** τεκμηριώνονται σε αυτό το αρχείο.

## [Κυκλοφόρησε] — 2026-12-07

### Προστέθηκαν

- **Οδηγίες σύνδεσης στο Azure με προσωπικό λογαριασμό** στο [Ρύθμιση μαθήματος](./00-course-setup/README.md), συμπεριλαμβανομένων της επιλογής μισθωτή, της προαιρετικής δέσμευσης μισθωτή, της πρόσβασης σε έργο Foundry, της επαλήθευσης ρύθμισης και της αντιμετώπισης προβλημάτων ελέγχου ταυτότητας.
- **Εκτελέσιμα παραδείγματα prompt-agent του Foundry και harness του Copilot** στο Μάθημα 02, μαζί με οδηγίες που συγκρίνουν τους τύπους agent prompt, hosted και άλλους τύπους agent της Microsoft.
- **Προαιρετικές εξαρτήσεις απομακρυσμένου A2A** στο [Μάθημα 11](./11-agentic-protocols/README.md), διαχωρισμένες από την προεπιλεγμένη εγκατάσταση του μαθήματος, επειδή το notebook ροής εργασιών του επιδεικνύει συνεργασία εντός διεργασίας.
- **Διορθώθηκε το παράδειγμα παράλληλων ταξιδιών του Μαθήματος 08**, ώστε το πρόγραμμα σχεδιασμού να λειτουργεί ανεξάρτητα, κάθε απάντηση ροής να επισημαίνεται με το αναγνωριστικό executor και ο οδηγός να αντιστοιχεί στο γράφημα fan-out του notebook και να εξηγεί πότε πρέπει να χρησιμοποιείται μια διαδοχική εξάρτηση.

### Άλλαξαν

- **Ανανεώθηκαν η επισκόπηση του μαθήματος και οι οδηγίες μάθησης** στο κύριο README και στον [Οδηγό μελέτης](./STUDY_GUIDE.md), διευκρινίζοντας τις διαδρομές Foundry, άμεσου Azure OpenAI και τοπικού παρόχου, και προσθέτοντας συνδέσμους προς τις προαπαιτούμενες γνώσεις των μαθημάτων.
- **Τυποποιήθηκε ο έλεγχος ταυτότητας για τα notebook Python του Agent Framework που βασίζονται στο Foundry** με διαπιστευτήρια Azure CLI, προαιρετικό καθορισμό μισθωτή και εφαρμόσιμους προκαταρκτικούς ελέγχους. Δεν περιλαμβάνονται ενεργές ρυθμίσεις ή διαπιστευτήρια Azure.
- **Ενημερώθηκαν οι προεπιλεγμένες εκδόσεις εξαρτήσεων SDK** και τεκμηριώθηκαν ξεχωριστά ο προαιρετικός προσαρμογέας A2A και το SDK στο `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Μεταφέρθηκε ο διακομιστής MCP του Μαθήματος 11 στο API `MCPServer` του MCP SDK 2.x**, ανανεώθηκε ο άμεσος client για το `streamable_http_client` και απομονώθηκε το σύνολο εξαρτήσεων MCP 1.x της επίδειξης Chainlit. Το δείγμα πρωτοκόλλου επιδεικνύει την πρόοδο και την υποβολή αιτημάτων πληροφοριών χωρίς παρωχημένες ειδοποιήσεις δειγματοληψίας ή καταγραφής που ξεκινούν από τον διακομιστή.
- **Διορθώθηκαν οι οδηγίες εξουσιοδότησης της δοκιμής smoke** ώστε να χρησιμοποιείται ο ρόλος Foundry Agent Consumer για την ταυτότητα φόρτου εργασίας αντί για τον ρόλο Foundry User του προγραμματιστή.

### Επικύρωση και περιορισμοί

- Τα τρέχοντα σύνολα εξαρτήσεων της ρίζας και του απομονωμένου Chainlit επιλύθηκαν με επιτυχία με το `pip install --dry-run`· οι δημοσιευμένοι δείκτες πακέτων επιβεβαίωσαν ότι οι καρφιτσωμένες εκδόσεις Agent Framework, Azure και MCP είναι οι πιο πρόσφατες.
- Πέρασαν έξι δοκιμές event-store MCP. Μια δοκιμή ενσωμάτωσης loopback στο MCP SDK 2.3.0 εμφάνισε τα εργαλεία, αποδέχτηκε την υποβολή αιτήματος πληροφοριών, εκτέλεσε και τα τρία εργαλεία διακομιστή και έλαβε callbacks προόδου· το γράφημα παράλληλων ταξιδιών πέρασε επίσης με το Agent Framework Core 1.26.0 χρησιμοποιώντας τοπικούς δοκιμαστικούς agents.
- Η προηγούμενη ζωντανή επικύρωση κάλυψε δέκα βασικά notebook Python του Agent Framework και τα παραδείγματα prompt-agent και harness του Μαθήματος 02, με επιτυχία πέντε στοχευμένων δοκιμών ελέγχου ταυτότητας. Προηγήθηκε της τρέχουσας ανανέωσης εξαρτήσεων και δεν αποδεικνύει ότι κάθε notebook περνά με τις τρέχουσες καρφιτσωμένες εκδόσεις.
- Το προαιρετικό ζεύγος πακέτων A2A πέρασε τους ελέγχους εξαρτήσεων και την τοπική δημιουργία client. Δεν δοκιμάστηκε η διαλειτουργικότητα απομακρυσμένου A2A.
- Η σύνδεση με προσωπικό λογαριασμό, η εκτέλεση hosted Foundry, οι εκτελέσεις notebook με υποστήριξη Azure, η ροή εργασιών σύνδεσης Bing του Μαθήματος 08 και η ανάπτυξη hosted agent δεν δοκιμάστηκαν ζωντανά· η ροή εργασιών του Μαθήματος 08 δοκιμάστηκε με τοπικούς δοκιμαστικούς agents.
- Δεν προστέθηκαν ενεργές ρυθμίσεις έργου ή διαπιστευτήρια και δεν τροποποιήθηκαν αρχεία μετάφρασης.

## [Κυκλοφόρησε] — 2026-12-02

### Προστέθηκαν

- **Επισκόπηση των τύπων agent της Microsoft** στο [Μάθημα 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): πίνακες σύγκρισης για declarative/custom engine agents του Microsoft 365 Copilot και prompt, voice-based prompt και hosted agents του Microsoft Foundry· οδηγίες χρόνου εκτέλεσης για το Microsoft Copilot harness (preview)· ένας οδηγός επιλογής και τρεις ερωτήσεις ελέγχου γνώσεων.
- **Σύνδεσμοι παραπομπής** από τα [Μάθημα 01](./01-intro-to-ai-agents/README.md), [Μάθημα 14](./14-microsoft-agent-framework/README.md) και [Μάθημα 16](./16-deploying-scalable-agents/README.md), καθώς και σύνδεσμοι προς τη μηχανική περιβάλλοντος και τη μνήμη στα Μαθήματα 12 και 13.

### Άλλαξαν

- **Οι οδηγίες υπηρεσιών του Μαθήματος 02** χρησιμοποιούν πλέον το Microsoft Foundry Agent Service (πρώην Azure AI Agent Service), αφαιρούν τη γενική δήλωση δημόσιας προεπισκόπησης, διακρίνουν τη στοίβα V2 του μαθήματος από τα παλαιότερα παραδείγματα SDK thread/run και συνδέονται με την τρέχουσα τεκμηρίωση.
- **Οι οδηγίες φιλοξενίας του Μαθήματος 16** διακρίνουν πλέον την ιδιοκτησία της ενορχήστρωσης σε έναν hosted agent από την ενορχήστρωση που διαχειρίζεται το Foundry σε έναν prompt agent. Η προεπισκόπηση Microsoft Copilot harness δεν συνιστάται για φόρτους εργασίας παραγωγής.
- **Οι διορθώσεις βάσει τρεχουσών πηγών** περιλαμβάνουν το Work IQ Dev Tools ως την προτεινόμενη διαδρομή pro-code για υποστηριζόμενα σενάρια declarative agent του Microsoft 365 και τη δυνατότητα του Copilot Studio να δημιουργεί agent με harness από agent τυπικού harness.

### Σημειώσεις και γνωστοί περιορισμοί

- Οι declarative ροές εργασιών του Foundry (preview) αποσύρθηκαν την **1η Δεκεμβρίου 2026**· η επισκόπηση παραπέμπει στο Microsoft Agent Framework για ενορχήστρωση βάσει κώδικα και στις οδηγίες μετεγκατάστασης.
- Οι πηγές ελέγχθηκαν στις **2 Δεκεμβρίου 2026**. Τα δείγματα κώδικα, τα notebook, οι εξαρτήσεις και το CI δεν άλλαξαν. Οι μεταφράσεις και οι μεταφρασμένες εικόνες αφήνονται στον Co-op Translator μετά τη συγχώνευση.

## [Κυκλοφόρησε] — 2026-07-14

Αυτή η έκδοση απομακρύνει το μάθημα από δύο μοντέλα που μόλις καταργήθηκαν, μεταφέρει τα υπόλοιπα notebook των μαθημάτων στο σταθερό API του Microsoft Agent Framework και επικυρώνει τα notebook Python σε μια ζωντανή ανάπτυξη του Microsoft Foundry.

### Άλλαξαν

- **Απομάκρυνση από τα παρωχημένα μοντέλα (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Τόσο το `gpt-4.1` όσο και το `gpt-4.1-mini` είναι πλέον παρωχημένα (ημερομηνία δημοσιευμένης απόσυρσης: **14 Οκτωβρίου 2026**). Αντικαταστάθηκαν όλες οι αναφορές στο μάθημα (έγγραφα, `.env.example`, notebook και δείγματα Python/.NET) με το μη παρωχημένο `gpt-5-mini`. Το παράδειγμα δρομολόγησης μοντέλων του Μαθήματος 16 διατηρεί την αντίθεση μικρού/μεγάλου μεγέθους χρησιμοποιώντας τα `gpt-5-nano` (μικρό) και `gpt-5-mini` (μεγάλο). Τα αρχεία τρίτων που περιλαμβάνονται αυτούσια ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), το ιστορικό κείμενο του GitHub Models και οι σημειώσεις δυνατοτήτων της δεξιότητας `azure-openai-to-responses` έμειναν σκόπιμα αμετάβλητα.
- **Το notebook handoff του Μαθήματος 14 μεταφέρθηκε στο σταθερό API.** Το [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) χρησιμοποιεί πλέον το `agent_framework.orchestrations.HandoffBuilder` με τα `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, ροή βάσει `event.type` και `FoundryChatClient` (αντικαθιστώντας τα αφαιρεθέντα σύμβολα πριν από την έκδοση 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`).
- **Το notebook human-in-the-loop του Μαθήματος 14 μεταφέρθηκε στο σταθερό API.** Το [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) πραγματοποιεί πλέον παύση μέσω των `ctx.request_info(...)` + `@response_handler` (αντικαθιστώντας τα αφαιρεθέντα `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), δημιουργείται με το `WorkflowBuilder(start_executor=..., output_executors=[...])`, κατευθύνει τη δομημένη έξοδο μέσω του `default_options={"response_format": ...}` και χρησιμοποιεί προγραμματισμένη απάντηση ώστε το notebook να εκτελείται χωρίς επίβλεψη (χωρίς αποκλειστικό `input()`).
- **Ρύθμιση περιβάλλοντος** ([.env.example](../../.env.example)): τα ονόματα ανάπτυξης μοντέλων άλλαξαν σε `gpt-5-mini`· προστέθηκαν τα `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (δρομολόγηση Μαθήματος 16) και το `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` που έλειπε προηγουμένως (browser-use Μαθήματος 15).
- **Εξαρτήσεις** ([requirements.txt](../../requirements.txt)): καρφιτσώθηκαν τα `agent-framework`, `agent-framework-foundry` και `agent-framework-openai` στο `~=1.10.0` για ένα συνεκτικό και επικυρωμένο σύνολο (η έκδοση 1.11.0 περιλαμβάνει πειραματικές, μη συμβατές αλλαγές στις επιφάνειες API που χρησιμοποιούν αυτά τα μαθήματα).

### Σημειώσεις και γνωστοί περιορισμοί

- **Επικυρώθηκε σε ζωντανό Microsoft Foundry.** Τα notebook Python εκτελέστηκαν χωρίς γραφικό περιβάλλον με το `nbconvert` σε ένα έργο Microsoft Foundry χρησιμοποιώντας το `gpt-5-mini` (και το `gpt-5-nano` για τη δρομολόγηση του Μαθήματος 16). Αναπτύξτε αντίστοιχα μη παρωχημένα μοντέλα στο δικό σας έργο· τα notebook διαβάζουν το όνομα ανάπτυξης από το `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Ορισμένα μαθήματα εξακολουθούν να χρειάζονται επιπλέον πόρους.** Το Μάθημα 05 χρειάζεται Azure AI Search· η ροή εργασιών Bing-grounding του Μαθήματος 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) χρειάζεται σύνδεση Bing και hosted εργαλεία του Microsoft Foundry Agent Service· τα Μαθήματα 13 (Cognee) και 17 (Foundry Local) χρειάζονται τα δικά τους περιβάλλοντα χρόνου εκτέλεσης.

## [Κυκλοφόρησε] — 2026-07-13

Αυτή η έκδοση προσθέτει δύο νέα μαθήματα που ολοκληρώνουν την πορεία ανάπτυξης — κλιμάκωση των agent προς το Microsoft Foundry και προσαρμογή τους σε έναν μόνο σταθμό εργασίας — καθώς και μια διοχέτευση δοκιμών smoke, ανανεωμένη πλοήγηση μαθήματος, νέες δεξιότητες για εκπαιδευόμενους και ενημερωμένη εταιρική ταυτότητα.

### Προστέθηκαν

- **Μάθημα 16 — Ανάπτυξη κλιμακώσιμων agent με το Microsoft Foundry.** Νέο μάθημα [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) και εκτελέσιμο notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) για τη δημιουργία ενός agent υποστήριξης πελατών παραγωγής (εργαλεία, RAG, μνήμη, δρομολόγηση μοντέλων, προσωρινή αποθήκευση αποκρίσεων, ανθρώπινη έγκριση, πύλη αξιολόγησης και ανίχνευση OpenTelemetry), με διαγράμματα Mermaid για την ανάπτυξη, τη δημοσίευση και τον χρόνο εκτέλεσης, έλεγχο γνώσεων, εργασία και πρόκληση.
- **Μάθημα 17 — Δημιουργία τοπικών AI agent με τα Foundry Local και Qwen.** Νέο μάθημα [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) και notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) για τη δημιουργία ενός πλήρως τοπικού βοηθού μηχανικής (κλήση συναρτήσεων Qwen μέσω Foundry Local, εργαλεία αρχείων σε sandbox, τοπικό RAG με Chroma, προαιρετικό τοπικό MCP), με διαγράμματα μόνο για τοπική χρήση / τοπικό RAG / κλήση εργαλείων, έλεγχο γνώσεων, εργασία και πρόκληση.
- **Διοχέτευση δοκιμών smoke.** Νέα ροή εργασιών [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml), καθώς και κατάλογοι ανά μάθημα στο [tests/](./tests/README.md) για τους agent που μπορούν να αναπτυχθούν στα Μαθήματα 01, 04, 05 και 16, μαζί με ένα README ευρετηρίου που αντιστοιχίζει κάθε κατάλογο στο μάθημα και στο όνομα hosted agent. Το Μάθημα 16 αποκτά ενότητα «Επικύρωση ενός αναπτυγμένου agent με δοκιμές smoke»· τα Μαθήματα 01/04/05 αποκτούν προαιρετική παραπομπή στις δοκιμές smoke.
- **Δεξιότητες εκπαιδευομένων.** Νέες δεξιότητες Agent στο `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (συσκευασία των οδηγιών των Μαθημάτων 16 και 17) και [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (πώς να επικυρώνετε τα δείγματα notebook σε ζωντανή ρύθμιση Microsoft Foundry / Azure OpenAI).
- **Εργαλείο εκτέλεσης επικύρωσης notebook.** Νέο [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), το οποίο εκτελεί κάθε notebook Python χωρίς γραφικό περιβάλλον με το `nbconvert` και εκτυπώνει έναν πίνακα PASS/FAIL (καθώς και το `results.json`). Εντοπίζει αυτόματα τη ρίζα του αποθετηρίου και την Python, εξαιρεί από προεπιλογή τα notebook που δεν ανήκουν στο μάθημα (`.venv`, `site-packages`, `translations`, στοιχεία προτύπων δεξιοτήτων) και τα notebook `.NET`, ενώ υποστηρίζει τα `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` και `-Python`.
- **Πλοήγηση μαθήματος.** Προστέθηκαν σύνδεσμοι για το προηγούμενο/επόμενο μάθημα στα Μαθήματα 11–15 (έλειπαν προηγουμένως), ώστε όλο το μάθημα να συνδέεται από το 00 έως το 18 και προς τις δύο κατευθύνσεις.
- **Νέες μικρογραφίες.** Μικρογραφίες μαθημάτων για τα Μαθήματα 16 και 17, καθώς και ανανεωμένη εικόνα κοινωνικής δικτύωσης του αποθετηρίου [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (διαφημίζει πλέον τα δύο νέα μαθήματα και τη διεύθυνση URL `aka.ms/ai-agents-beginners`).
- **Εξαρτήσεις** ([requirements.txt](../../requirements.txt)): προστέθηκαν τα `foundry-local-sdk` και `chromadb` για το Μάθημα 17.

### Άλλαξαν

- **Πίνακας μαθημάτων του κύριου [README.md](./README.md)**: τα Μαθήματα 16 και 17 συνδέονται πλέον με το περιεχόμενό τους (προηγουμένως «Σύντομα διαθέσιμο»)· η εικόνα του αποθετηρίου αναβαθμίστηκε σε `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: προστέθηκαν τα Μαθήματα 16 και 17 στον οδηγό μαθημάτων και στις διαδρομές μάθησης, καθώς και μια ενότητα «Επικύρωση αναπτυγμένων agent με δοκιμές smoke».
- **[AGENTS.md](./AGENTS.md)**: ενημερώθηκε ο αριθμός/περιγραφή μαθημάτων (00–18), προστέθηκε ενότητα επικύρωσης δοκιμών smoke και παραδείγματα ονοματοδοσίας δειγμάτων για τα Μαθήματα 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ο «Προηγούμενος μάθημα» παραπέμπει πλέον στο Μάθημα 17 (ήταν το Μάθημα 15), ολοκληρώνοντας την ακολουθία.
- **Τυποποιημένες αναφορές μοντέλων σε μοντέλα που δεν έχουν καταργηθεί.** Αντικαταστάθηκαν όλες οι αναφορές `gpt-4o` / `gpt-4o-mini` σε όλο το μάθημα (έγγραφα, `.env.example`, σημειωματάρια και δείγματα Python/.NET) με `gpt-4.1-mini` — το `gpt-4o` (όλες οι εκδόσεις) αποσύρεται το 2026. Το παράδειγμα δρομολόγησης μοντέλων του Μαθήματος 16 διατηρεί την αντίθεση μικρού/μεγάλου μοντέλου χρησιμοποιώντας το `gpt-4.1-mini` (μικρό) και το `gpt-4.1` (μεγάλο). Τα σημειωματάρια Python επιλέγουν πλέον το μοντέλο από μεταβλητές περιβάλλοντος (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`), αντί να ορίζουν απευθείας ένα όνομα μοντέλου.

### Σημειώσεις και γνωστοί περιορισμοί

- **Εξουσιοδότηση για δοκιμές βασικής λειτουργίας.** Διαμορφώστε τα μυστικά Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) και εκχωρήστε την ταυτότητα φόρτου εργασίας **Foundry Agent Consumer** σε κάθε στοχευμένο agent ή σε επίπεδο έργου κατά τη δοκιμή πολλών agent. Η ταυτότητα της ροής εργασίας δεν χρειάζεται τον ρόλο **Foundry User** του προγραμματιστή. Δείτε το [tests/README.md](./tests/README.md).
- **Το Μάθημα 17 εκτελείται μόνο τοπικά.** Δεν διαθέτει τελικό σημείο Foundry Responses, επομένως δεν εφαρμόζεται η ενέργεια δοκιμής βασικής λειτουργίας· επικυρώστε το εκτελώντας το σημειωματάριο στον σταθμό εργασίας σας.

## [Κυκλοφόρησε] — 2026-07-06

Αυτή η έκδοση μεταφέρει το μάθημα στο **Azure OpenAI Responses API**, τυποποιεί την ονομασία προϊόντων ως **Microsoft Foundry** και **Microsoft Agent Framework (MAF)**, αποσύρει το GitHub Models, ενημερώνει τις εκδόσεις SDK και προσθέτει νέο περιεχόμενο σχετικά με τοπικά μοντέλα και τη φιλοξενία άλλων πλαισίων στο Foundry.

### Προστέθηκαν

- **Δεξιότητα μετεγκατάστασης** — Εγκαταστάθηκε η δεξιότητα Agent [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (από το [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) στον φάκελο `.agents/skills/`, μαζί με τις αναφορές της και το σενάριο σαρωτή.
- **Foundry Local (εκτέλεση μοντέλων στη συσκευή)** — Νέα ενότητα «Εναλλακτικός πάροχος: Foundry Local» στο [00-course-setup/README.md](./00-course-setup/README.md), η οποία καλύπτει την εγκατάσταση (`winget` / `brew`), το `foundry model run`, το `foundry-local-sdk` και τη σύνδεση του `FoundryLocalManager` με το Microsoft Agent Framework μέσω του `OpenAIChatClient`.
- **Φιλοξενία agent LangChain / LangGraph στο Microsoft Foundry** — Νέα ενότητα στο [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md), καθώς και εκτελέσιμο δείγμα [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) που χρησιμοποιεί τα `langchain-azure-ai[hosting]` και `ResponsesHostServer` (το πρωτόκολλο `/responses`), βασισμένο στο [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Νέα ενότητα «Παράδειγμα από τον πραγματικό κόσμο: Microsoft Project Opal» στο [15-browser-use/README.md](./15-browser-use/README.md), η οποία παρουσιάζει το Opal ως εταιρικό agent χρήσης υπολογιστή και το συσχετίζει με έννοιες του μαθήματος (άνθρωπος στον κύκλο, εμπιστοσύνη/ασφάλεια, σχεδιασμός, Skills).
- **Δεύτερο δείγμα Python για το Μάθημα 02** — Προστέθηκε το [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (δείτε την ενότητα «Άλλαξαν» — μετεγκαταστάθηκε από το προηγούμενο σημειωματάριο Semantic Kernel) και προστέθηκε σύνδεσμος προς αυτό στο README του μαθήματος.
- Προστέθηκε η ενότητα **Μοντέλα και πάροχοι** στο [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Άλλαξαν

- **Chat Completions → Responses API (Python).** Τα δείγματα που καλούσαν απευθείας το μοντέλο μεταφέρθηκαν από το Chat Completions στο Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), χρησιμοποιώντας τον client `OpenAI` με το σταθερό τελικό σημείο Azure OpenAI `/openai/v1/` (χωρίς `api_version`). Στα δείγματα που επηρεάστηκαν περιλαμβάνονται:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — η πλήρης αναλυτική παρουσίαση κλήσης συναρτήσεων (το σχήμα εργαλείου προσαρμόστηκε στη μορφή Responses, τα αποτελέσματα εργαλείων επιστρέφονται ως `function_call_output`, `max_output_tokens` κ.λπ.).
- **GitHub Models → Azure OpenAI.** Το GitHub Models έχει καταργηθεί (η απόσυρσή του έχει προγραμματιστεί για τον **Ιούλιο του 2026**) και δεν υποστηρίζει το Responses API. Όλες οι διαδρομές κώδικα του GitHub Models μετατράπηκαν σε Azure OpenAI / Microsoft Foundry στα δείγματα Python και .NET:
  - Python: σημειωματάρια ροής εργασιών του Μαθήματος 08 (`01`–`03`), Μάθημα 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + συνοδευτικά έγγραφα `.md` και τα σημειωματάρια/`.md` ροής εργασιών dotNET του Μαθήματος 08 (`01`–`03`) χρησιμοποιούν πλέον το `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` με το `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Το προηγούμενο `02-semantic-kernel.ipynb` ξαναγράφηκε ώστε να χρησιμοποιεί το Microsoft Agent Framework με Azure OpenAI (Responses API) και μετονομάστηκε σε `02-python-agent-framework-azure-openai.ipynb`.
- **Τυποποίηση σε `FoundryChatClient` + `as_agent`.** Ο κώδικας στα README και στα σημειωματάρια που αναφερόταν στο `AzureAIProjectAgentProvider` τυποποιήθηκε βάσει του καθιερωμένου μοτίβου που χρησιμοποιούν το Μάθημα 01 και τα ίδια τα δείγματα του framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` με `provider.as_agent(...)`. Ενημερώθηκε στα README και στα σημειωματάρια των Μαθημάτων 02–14 (π.χ., μνήμη στο Μάθημα 13, όλα τα σημειωματάρια του Μαθήματος 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Ονομασία προϊόντων.** Μετονομάστηκαν σε όλο το αγγλικό περιεχόμενο:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Δεν άλλαξαν: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» και τα ονόματα μεταβλητών περιβάλλοντος.)
- **Εξαρτήσεις** ([requirements.txt](../../requirements.txt)):
  - Ορίστηκαν συγκεκριμένες εκδόσεις για τα `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Ορίστηκε συγκεκριμένη έκδοση για το `openai>=1.108.1` (ελάχιστη απαιτούμενη για το Responses API).
  - Αφαιρέθηκε το `azure-ai-inference` (χρησιμοποιούνταν μόνο από τα δείγματα GitHub Models που μεταφέρθηκαν).
- **Διαμόρφωση περιβάλλοντος** ([.env.example](../../.env.example)): αφαιρέθηκαν οι μεταβλητές GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)· προστέθηκαν τα `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` και το προαιρετικό `AZURE_OPENAI_API_KEY`· ενημερώθηκε η ονομασία σε Microsoft Foundry.
- **Τεκμηρίωση** — Ενημερώθηκαν τα [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) και [STUDY_GUIDE.md](./STUDY_GUIDE.md) σχετικά με τα παραπάνω (μεταβλητές περιβάλλοντος για τη ρύθμιση, απόσπασμα επαλήθευσης, οδηγίες για παρόχους, ονομασία).

### Καταργήθηκαν

- Τα βήματα έναρξης χρήσης και οι μεταβλητές περιβάλλοντος του GitHub Models από τα έγγραφα ρύθμισης (αντικαταστάθηκαν από το Azure OpenAI / Microsoft Foundry).

### Ασφάλεια / Απόρρητο (καθαρισμός για δημόσια κοινοποίηση)

- Διαγράφηκαν τα αποτελέσματα εκτέλεσης σημειωματαρίων Jupyter που αποκάλυπταν ένα πραγματικό **Azure subscription ID**, ονόματα ομάδων πόρων / πόρων και αναγνωριστικό σύνδεσης Bing, καθώς και **τοπικές διαδρομές αρχείων και ονόματα χρηστών** προγραμματιστών, στα εξής:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Επιβεβαιώθηκε ότι δεν παραμένουν κλειδιά API, διακριτικά, αναγνωριστικά συνδρομών ή προσωπικές διαδρομές στο παρακολουθούμενο αγγλικό περιεχόμενο (οι αναφορές `GITHUB_TOKEN` που παραμένουν αφορούν το διακριτικό GitHub Actions στις ροές εργασιών και το PAT του διακομιστή GitHub MCP στη ρύθμιση του Μαθήματος 11 — και τα δύο είναι θεμιτά και άσχετα με το GitHub Models).

### Σημειώσεις και γνωστοί περιορισμοί

- **Δεν εκτελέστηκαν/μεταγλωττίστηκαν.** Πρόκειται για εκπαιδευτικά δείγματα που ενημερώθηκαν ως προς την ορθότητα του API/της ονομασίας· δεν εκτελέστηκαν σε ενεργούς πόρους Azure και τα δείγματα .NET δεν μεταγλωττίστηκαν σε αυτό το περιβάλλον. Επικυρώστε τα με τη δική σας ανάπτυξη Microsoft Foundry / Azure OpenAI.
- **Η ανάπτυξη μοντέλου πρέπει να υποστηρίζει το Responses API.** Χρησιμοποιήστε μια ανάπτυξη όπως τα `gpt-4.1-mini`, `gpt-4.1` ή ένα μοντέλο `gpt-5.x`. Τα παλαιότερα μοντέλα υποστηρίζουν τις βασικές λειτουργίες του Responses, αλλά όχι όλες τις δυνατότητες.
- **Έκδοση του agent framework.** Τα δείγματα στοχεύουν στην πιο πρόσφατη έκδοση MAF (`>=1.10.0`). Η καθιερωμένη κλήση δημιουργίας agent είναι η `client.as_agent(...)`· τα API επικυρώθηκαν βάσει της δημοσιευμένης τεκμηρίωσης του framework και μιας εγκατεστημένης έκδοσης. Αν ορίσετε διαφορετική έκδοση, επιβεβαιώστε τη διαθεσιμότητα των μεθόδων (`as_agent` έναντι `create_agent`).
- **Το σημειωματάριο 04 της ροής εργασιών του Μαθήματος 08** διατηρεί σκόπιμα το `AzureAIAgentClient` (από το `agent-framework-azure-ai`), επειδή χρησιμοποιεί εργαλεία που φιλοξενούνται στο Microsoft Foundry Agent Service (γείωση Bing, διερμηνέας κώδικα)· βασίζεται ήδη στο Responses.
- **Προεπιλεγμένη ανάπτυξη .NET.** Δύο δείγματα ροής εργασιών dotNET του Μαθήματος 08 όριζαν προηγουμένως απευθείας ένα συγκεκριμένο μοντέλο· τώρα χρησιμοποιούν από προεπιλογή το `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Αν ένα δείγμα βασίζεται σε πολυτροπική/οπτική είσοδο, ορίστε το `AZURE_OPENAI_DEPLOYMENT` σε κατάλληλο μοντέλο.
- Το **Foundry Local** παρέχει ένα τελικό σημείο **Chat Completions** συμβατό με το OpenAI και προορίζεται για τοπική ανάπτυξη· χρησιμοποιήστε το Azure OpenAI / Microsoft Foundry για το πλήρες σύνολο δυνατοτήτων του Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->