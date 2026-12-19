# Αρχείο αλλαγών

Όλες οι αξιοσημείωτες αλλαγές στο **AI Agents for Beginners** μάθημα καταγράφονται σε αυτό το αρχείο.

## [Released] — 2026-12-07

### Προστέθηκαν

- **Οδηγίες σύνδεσης Azure με προσωπικό λογαριασμό** στο [Course Setup](./00-course-setup/README.md), συμπεριλαμβανομένης της επιλογής μισθωτή, της προαιρετικής δέσμευσης μισθωτή, της πρόσβασης σε έργο Foundry, της επαλήθευσης ρύθμισης και της αντιμετώπισης προβλημάτων ελέγχου ταυτότητας.
- **Παραδείγματα εκτελέσιμου prompt agent Foundry και harness Copilot** στο Μάθημα 02, μαζί με οδηγίες σύγκρισης prompt, hosted και άλλων τύπων agent της Microsoft.
- **Προαιρετικές απομακρυσμένες εξαρτήσεις A2A** στο [Μάθημα 11](./11-agentic-protocols/README.md), διαχωρισμένες από την προεπιλεγμένη εγκατάσταση του μαθήματος, επειδή το notebook ροής εργασίας του παρουσιάζει συνεργασία εντός διεργασίας.
- **Διορθώθηκε το παράδειγμα παράλληλου ταξιδιού του Μαθήματος 08** ώστε το πρόγραμμα σχεδιασμού να λειτουργεί ανεξάρτητα, κάθε απάντηση ροής να επισημαίνεται με το αναγνωριστικό executor και ο οδηγός να συμφωνεί με το γράφημα διακλάδωσης του notebook και να εξηγεί πότε πρέπει να χρησιμοποιείται μια διαδοχική εξάρτηση.

### Άλλαξαν

- **Ανανεώθηκαν η επισκόπηση του μαθήματος και οι μαθησιακές οδηγίες** στο κύριο README και στον [Οδηγό μελέτης](./STUDY_GUIDE.md), διευκρινίζοντας τις διαδρομές Foundry, απευθείας Azure OpenAI και τοπικού παρόχου και προσθέτοντας συνδέσμους προς τις προϋποθέσεις των μαθημάτων.
- **Τυποποιήθηκε ο έλεγχος ταυτότητας για τα notebook Python του Agent Framework που υποστηρίζονται από Foundry** με διαπιστευτήρια Azure CLI, προαιρετική στόχευση μισθωτή και χρήσιμους προελέγχους. Δεν περιλαμβάνονται ενεργές ρυθμίσεις ή διαπιστευτήρια Azure.
- **Ενημερώθηκαν οι προεπιλεγμένες εκδόσεις εξαρτήσεων SDK** και τεκμηριώθηκαν χωριστά στο `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Μεταφέρθηκε ο διακομιστής MCP του Μαθήματος 11 στο MCP SDK 2.x `MCPServer` API**, ενημερώθηκε ο απευθείας client του για `streamable_http_client`, ενώ απομονώθηκε το σύνολο εξαρτήσεων MCP 1.x της επίδειξης Chainlit. Το δείγμα πρωτοκόλλου παρουσιάζει ειδοποιήσεις προόδου και συλλογής πληροφοριών χωρίς παρωχημένες ειδοποιήσεις δειγματοληψίας ή καταγραφής που εκκινούν από τον διακομιστή.
- **Διορθώθηκαν οι οδηγίες εξουσιοδότησης δοκιμών smoke** ώστε να χρησιμοποιείται ο ρόλος Foundry Agent Consumer για την ταυτότητα φόρτου εργασίας αντί για τον ρόλο Foundry User του προγραμματιστή.

### Επικύρωση και περιορισμοί

- Τα τρέχοντα σύνολα εξαρτήσεων της ρίζας και του απομονωμένου Chainlit επιλύθηκαν με επιτυχία με `pip install --dry-run`· τα ευρετήρια δημοσιευμένων πακέτων επιβεβαίωσαν ότι οι καρφιτσωμένες εκδόσεις των Agent Framework, Azure και MCP είναι τρέχουσες.
- Πέρασαν έξι δοκιμές αποθήκευσης συμβάντων MCP. Μια δοκιμή ολοκλήρωσης loopback στο MCP SDK 2.3.0 εμφάνισε τα εργαλεία, αποδέχτηκε τη συλλογή πληροφοριών, εκτέλεσε και τα τρία εργαλεία διακομιστή και έλαβε επανακλήσεις προόδου· το γράφημα παράλληλου ταξιδιού πέρασε επίσης στο Agent Framework Core 1.26.0 με τοπικούς δοκιμαστικούς agent.
- Η προηγούμενη ζωντανή επικύρωση κάλυψε δέκα βασικά notebook Python του Agent Framework και τα παραδείγματα prompt agent και harness του Μαθήματος 02, με επιτυχία πέντε στοχευμένων δοκιμών ελέγχου ταυτότητας. Προηγήθηκε της τρέχουσας ανανέωσης εξαρτήσεων και δεν αποδεικνύει ότι όλα τα notebook περνούν με τις τρέχουσες καρφιτσωμένες εκδόσεις.
- Το προαιρετικό ζεύγος πακέτων A2A πέρασε τους ελέγχους εξαρτήσεων και την τοπική κατασκευή client. Δεν δοκιμάστηκε η διαλειτουργικότητα απομακρυσμένου A2A.
- Δεν δοκιμάστηκαν ζωντανά η σύνδεση με προσωπικό λογαριασμό, η εκτέλεση hosted Foundry, οι εκτελέσεις notebook με υποστήριξη Azure, η ροή εργασίας σύνδεσης Bing του Μαθήματος 08 και η ανάπτυξη hosted agent· η ροή εργασίας του Μαθήματος 08 δοκιμάστηκε με τοπικούς δοκιμαστικούς agent.
- Δεν προστέθηκαν ενεργές ρυθμίσεις έργου ή διαπιστευτήρια και δεν τροποποιήθηκαν αρχεία μετάφρασης.

## [Released] — 2026-12-02

### Προστέθηκαν

- **Επισκόπηση τύπων agent της Microsoft** στο [Μάθημα 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): πίνακες σύγκρισης για δηλωτικούς agent Microsoft 365 Copilot/με προσαρμοσμένη μηχανή και prompt agent, φωνητικούς prompt agent και hosted agent του Microsoft Foundry· (προεπισκόπηση) οδηγίες χρόνου εκτέλεσης, οδηγός επιλογής και τρεις ερωτήσεις ελέγχου γνώσεων.
- **Σύνδεσμοι μεταξύ μαθημάτων** από [Μάθημα 01](./01-intro-to-ai-agents/README.md), [Μάθημα 14](./14-microsoft-agent-framework/README.md), και [Μάθημα 16](./16-deploying-scalable-agents/README.md), καθώς και σύνδεσμοι για τη μηχανική περιβάλλοντος και τη μνήμη στα Μαθήματα 12 και 13.

### Άλλαξαν

- **Οι οδηγίες υπηρεσίας του Μαθήματος 02** χρησιμοποιούν πλέον την υπηρεσία agent Microsoft Foundry (παλαιότερα Azure AI Agent Service), αφαιρέθηκε η γενική δήλωση ότι βρίσκεται σε δημόσια προεπισκόπηση, διακρίνεται η στοίβα V2 του μαθήματος από τα παραδείγματα SDK παλαιού τύπου thread/run και προστίθενται σύνδεσμοι προς την τρέχουσα τεκμηρίωση.
- **Οι οδηγίες φιλοξενίας του Μαθήματος 16** διακρίνουν πλέον την ιδιοκτησία του orchestration σε hosted agent από το orchestration που διαχειρίζεται το Foundry σε prompt agent. Η προεπισκόπηση του harness Microsoft Copilot δεν συνιστάται για φόρτους εργασίας παραγωγής.
- **Οι διορθώσεις βάσει τρέχουσας πηγής** περιλαμβάνουν το Work IQ Dev Tools ως τη συνιστώμενη pro-code διαδρομή για υποστηριζόμενα σενάρια δηλωτικών agent Microsoft 365, καθώς και τη δυνατότητα του Copilot Studio να δημιουργήσει agent με harness από agent τυπικού harness.

### Σημειώσεις και γνωστοί περιορισμοί

- Οι δηλωτικές ροές εργασίας του Foundry σε (προεπισκόπηση) αποσύρθηκαν την **1η Δεκεμβρίου 2026**; · η επισκόπηση παραπέμπει στον ενορχηστρωτικό κώδικα του Microsoft Agent Framework και στις οδηγίες μετεγκατάστασης.
- Οι πηγές ελέγχθηκαν στις **2 Δεκεμβρίου 2026**. Τα δείγματα κώδικα, τα notebook, οι εξαρτήσεις και το CI δεν άλλαξαν. Οι μεταφράσεις και οι μεταφρασμένες εικόνες ανατίθενται στο Co-op Translator μετά τη συγχώνευση.

## [Released] — 2026-07-14

Αυτή η έκδοση απομακρύνει το μάθημα από δύο μοντέλα που μόλις χαρακτηρίστηκαν παρωχημένα, μεταφέρει τα υπόλοιπα notebook μαθημάτων στο σταθερό API του Microsoft Agent Framework και επικυρώνει τα notebook Python έναντι μιας ενεργής ανάπτυξης Microsoft Foundry.

### Άλλαξαν

- **Απομάκρυνση από παρωχημένα μοντέλα (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Και τα δύο `gpt-4.1` και `gpt-4.1-mini` είναι πλέον παρωχημένα (η δημοσιευμένη ημερομηνία απόσυρσης είναι **14 Οκτωβρίου 2026**). Αντικαταστάθηκε κάθε αναφορά του μαθήματος (στα docs, `.env.example`στα notebook και δείγματα Python/και .NET) με το μη παρωχημένο μοντέλο `gpt-5-mini`. Το παράδειγμα δρομολόγησης μοντέλων του Μαθήματος 16 διατηρεί μια μικρή αντίθεση/μεγάλο με χρήση των `gpt-5-nano` (μικρών) και `gpt-5-mini` (μεγάλων). Τα αρχεία τρίτων που περιλαμβάνονται στο αποθετήριο ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), το ιστορικό κείμενο GitHub Models και `azure-openai-to-responses` οι σημειώσεις δυνατοτήτων του skill διατηρήθηκαν σκόπιμα αμετάβλητα.
- **Το notebook μεταβίβασης του Μαθήματος 14 μεταφέρθηκε στο σταθερό API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) χρησιμοποιεί πλέον `agent_framework.orchestrations.HandoffBuilder` με ροή βασισμένη σε `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`και `FoundryChatClient` (αντικαθιστώντας τα καταργημένα σύμβολα προ της έκδοσης 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` σύμβολα).
- **Το notebook human-in-the-loop του Μαθήματος 14 μεταφέρθηκε στο σταθερό API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) διακόπτει πλέον μέσω `ctx.request_info(...)` + `@response_handler` (αντικαθιστώντας τα καταργημένα `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), δημιουργείται με `WorkflowBuilder(start_executor=..., output_executors=[...])`, κατευθύνει τη δομημένη έξοδο μέσω `default_options={"response_format": ...}`και χρησιμοποιεί προγραμματισμένη απάντηση ώστε το notebook να εκτελείται χωρίς επίβλεψη (χωρίς αποκλεισμό `input()`).
- **Ρύθμιση περιβάλλοντος** ([.env.example](../../.env.example)): τα ονόματα ανάπτυξης μοντέλων άλλαξαν σε `gpt-5-mini`· προστέθηκαν `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (δρομολόγηση του Μαθήματος 16) και το προηγουμένως παραλειφθέν `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (χρήση browser του Μαθήματος 15).
- **Εξαρτήσεις** ([requirements.txt](../../requirements.txt)): καρφιτσώθηκαν οι εκδόσεις των `agent-framework`, `agent-framework-foundry`και `agent-framework-openai` σε `~=1.10.0` για ένα συνεκτικό, επικυρωμένο σύνολο (η έκδοση 1.11.0 περιλαμβάνει πειραματικές αλλαγές που προκαλούν ασυμβατότητες στις επιφάνειες API που χρησιμοποιούν αυτά τα μαθήματα).

### Σημειώσεις και γνωστοί περιορισμοί

- **Επικυρώθηκε έναντι ενεργού Microsoft Foundry.** Τα notebook Python εκτελέστηκαν χωρίς γραφικό περιβάλλον με `nbconvert` σε έργο Microsoft Foundry με χρήση των `gpt-5-mini` (και `gpt-5-nano` για τη δρομολόγηση του Μαθήματος 16). Αναπτύξτε αντίστοιχα μη παρωχημένα μοντέλα στο δικό σας έργο· τα notebook διαβάζουν το όνομα ανάπτυξης από `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Για ορισμένα μαθήματα εξακολουθούν να απαιτούνται πρόσθετοι πόροι.** Το Μάθημα 05 χρειάζεται Azure AI Search· η ροή εργασίας θεμελίωσης Bing του Μαθήματος 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) χρειάζεται σύνδεση Bing και hosted εργαλεία του Microsoft Foundry Agent Service· τα Μαθήματα 13 (με Cognee) και 17 (με Foundry Local) χρειάζονται τους δικούς τους χρόνους εκτέλεσης.

## [Released] — 2026-07-13

Αυτή η έκδοση προσθέτει δύο νέα μαθήματα που ολοκληρώνουν την πορεία ανάπτυξης — κλιμάκωση agent έως το Microsoft Foundry και σμίκρυνσή τους έως έναν μόνο σταθμό εργασίας — καθώς και μια διοχέτευση δοκιμών smoke, ανανεωμένη πλοήγηση μαθήματος, νέες δεξιότητες εκπαιδευομένων και ενημερωμένη εταιρική ταυτότητα.

### Προστέθηκαν

- **Μάθημα 16 — Ανάπτυξη κλιμακούμενων agent με Microsoft Foundry.** Νέο μάθημα [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) και εκτελέσιμο notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) για την κατασκευή agent υποστήριξης πελατών παραγωγικού επιπέδου (με εργαλεία, RAG, μνήμη, δρομολόγηση μοντέλων, προσωρινή αποθήκευση απαντήσεων, ανθρώπινη έγκριση, πύλη αξιολόγησης και ανίχνευση OpenTelemetry), με διαγράμματα Mermaid για το περιβάλλον ανάπτυξης/και τον χρόνο εκτέλεσης ανάπτυξης/, έλεγχο γνώσεων, εργασία και πρόκληση.
- **Μάθημα 17 — Δημιουργία τοπικών AI agent με Foundry Local και Qwen.** Νέο μάθημα [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) και notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) για την κατασκευή ενός πλήρως τοπικού βοηθού μηχανικής (με κλήση συναρτήσεων Qwen μέσω Foundry Local, εργαλεία αρχείων σε sandbox, τοπικό RAG με Chroma και προαιρετικό τοπικό MCP), με διαγράμματα μόνο για τοπική χρήση / τοπικού RAG / και κλήσης εργαλείων, έλεγχο γνώσεων, εργασία και πρόκληση.
- **Διοχέτευση δοκιμών smoke.** Νέα [δοκιμή smoke AI](https://github.com/marketplace/actions/ai-smoke-test) ροή εργασίας [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) και κατάλογοι ανά μάθημα στο [tests/](./tests/README.md) για τους agent που μπορούν να αναπτυχθούν στα Μαθήματα 01, 04, 05 και 16, μαζί με ένα README ευρετηρίου που αντιστοιχίζει κάθε κατάλογο στο μάθημα και στο όνομα του hosted agent. Στο Μάθημα 16 προστέθηκε ενότητα «Επικύρωση ανεπτυγμένου agent με δοκιμές Smoke»· στα Μαθήματα 01/04/και 05 προστέθηκε προαιρετική παραπομπή σε δοκιμές smoke.
- **Δεξιότητες εκπαιδευομένων.** Νέες δεξιότητες Agent στο `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (για τη συσκευασία των οδηγιών των Μαθημάτων 16 και 17), καθώς και [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (για την επικύρωση των δειγμάτων notebook έναντι ενεργού Microsoft Foundry / και ρύθμισης Azure OpenAI).
- **Εργαλείο εκτέλεσης επικύρωσης notebook.** Νέο [στο/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) που εκτελεί κάθε notebook Python χωρίς γραφικό περιβάλλον με `nbconvert` και εκτυπώνει έναν πίνακα PASS/και FAIL (καθώς και `results.json`). Εντοπίζει αυτόματα τη ρίζα του αποθετηρίου και την Python, εξαιρεί notebook που δεν ανήκουν στο μάθημα (`.venv`, `site-packages`, `translations`και στοιχεία προτύπων skill) από προεπιλογή, `.NET` και υποστηρίζει `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`και `-Python`.
- **Πλοήγηση μαθήματος.** Προστέθηκαν σύνδεσμοι προηγούμενου και επόμενου/μαθήματος για τα Μαθήματα 11–15 (που έλειπαν προηγουμένως) ώστε να δημιουργείται αλυσίδα σε όλο το μάθημα από το 00 έως το 18 και προς τις δύο κατευθύνσεις.
- **Νέες μικρογραφίες.** Μικρογραφίες μαθημάτων για τα Μαθήματα 16 και 17, καθώς και ανανεωμένη κοινωνική εικόνα αποθετηρίου [στο/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (που προβάλλει πλέον τα δύο νέα μαθήματα και τη `aka.ms/ai-agents-beginners` διεύθυνση URL).
- **Εξαρτήσεις** ([requirements.txt](../../requirements.txt)): προστέθηκαν τα `foundry-local-sdk` και `chromadb` για το Μάθημα 17.

### Άλλαξαν

- **Το κύριο [README.md](./README.md)** ο πίνακας μαθημάτων: τα Μαθήματα 16 και 17 συνδέονται πλέον με το περιεχόμενό τους (ενώ προηγουμένως αναφέρονταν ως «Σύντομα διαθέσιμα»)· η εικόνα αποθετηρίου αναβαθμίστηκε σε `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: προστέθηκαν τα Μαθήματα 16 και 17 στον οδηγό ανά μάθημα και στις μαθησιακές διαδρομές, καθώς και ενότητα «Επικύρωση ανεπτυγμένων agent με δοκιμές Smoke».
- **[Το AGENTS.md](./AGENTS.md)**: ενημερώθηκε ο αριθμός μαθημάτων και η/περιγραφή (00–18), προστέθηκε ενότητα επικύρωσης δοκιμών smoke και προστέθηκαν παραδείγματα ονομασίας δειγμάτων για τα Μαθήματα 16/και 17.
- **[Το README.md του 18-securing-ai-agents/18-securing-ai-agents](./18-securing-ai-agents/README.md)**: "η «Προηγούμενο μάθημα» δείχνει πλέον στο Μάθημα 17 (ενώ προηγουμένως έδειχνε στο Μάθημα 15), ολοκληρώνοντας την αλυσίδα.
- **Τυποποιήθηκαν οι αναφορές μοντέλων σε μοντέλα που δεν έχουν καταργηθεί.** Αντικαταστάθηκαν όλες οι `gpt-4o` / `gpt-4o-mini` αναφορές σε όλο το μάθημα (τεκμηρίωσης, `.env.example`, Python/σημειωματάρια .NET και δείγματα) με `gpt-4.1-mini` — `gpt-4o` (όλες τις εκδόσεις) θα αποσυρθεί το 2026. Το παράδειγμα δρομολόγησης μοντέλων του μαθήματος 16 διατηρεί μια μικρή/μεγάλη αντιπαραβολή με χρήση των `gpt-4.1-mini` (μικρού) και `gpt-4.1` (μεγάλου). Τα σημειωματάρια Python επιλέγουν πλέον το μοντέλο από μεταβλητές περιβάλλοντος (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) αντί να ορίζουν απευθείας ένα όνομα μοντέλου.

### Σημειώσεις και γνωστοί περιορισμοί

- **Δοκιμή καπνού εξουσιοδότησης.** Ρυθμίστε τα μυστικά OIDC του Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) και εκχωρήστε στην ταυτότητα φόρτου εργασίας τον ρόλο **Foundry Agent Consumer** σε κάθε στοχευμένο agent ή σε επίπεδο έργου κατά τη δοκιμή πολλών agent. Η ταυτότητα ροής εργασίας δεν χρειάζεται τον ρόλο **Foundry User** . Δείτε το [README/.md των δοκιμών](./tests/README.md).
- **Το μάθημα 17 εκτελείται μόνο τοπικά.** Δεν διαθέτει τελικό σημείο Foundry Responses, επομένως η ενέργεια δοκιμής καπνού δεν εφαρμόζεται· επικυρώστε το εκτελώντας το σημειωματάριο στον υπολογιστή σας.

## [Released] — 2026-07-06

Αυτή η έκδοση μεταφέρει το μάθημα στο **Azure OpenAI Responses API**, τυποποιεί την ονομασία προϊόντων σε **Microsoft Foundry** και το **Microsoft Agent Framework (MAF)**, καταργεί το GitHub Models, ενημερώνει τις εκδόσεις SDK και προσθέτει νέο περιεχόμενο για τοπικά μοντέλα και τη φιλοξενία άλλων πλαισίων στο Foundry.

### Προστέθηκαν

- **Δεξιότητα μετεγκατάστασης** — Εγκαταστάθηκε η [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) δεξιότητα Agent (από το [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) στη διαδρομή `.agents/skills/`, μαζί με τις αναφορές της και το σενάριο σαρωτή.
- **Foundry Local (εκτελεί μοντέλα στη συσκευή)** — Νέα ενότητα «Εναλλακτικός πάροχος: Foundry Local» στο [00-course-setup/README.md](./00-course-setup/README.md) με κάλυψη της εγκατάστασης (`winget` / `brew`), `foundry model run`, του `foundry-local-sdk`και της σύνδεσης `FoundryLocalManager` με το Microsoft Agent Framework μέσω του `OpenAIChatClient`.
- **Φιλοξενία LangChain / agent LangGraph στο Microsoft Foundry** — Νέα ενότητα στο [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) καθώς και δείγμα που μπορεί να εκτελεστεί [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) με χρήση των `langchain-azure-ai[hosting]` και του `ResponsesHostServer` (του `/responses` πρωτοκόλλου), βάσει του [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Νέα ενότητα «Παράδειγμα από τον πραγματικό κόσμο: Microsoft Project Opal» στο [15-browser-use/README.md](./15-browser-use/README.md) που παρουσιάζει το Opal ως εταιρικό agent χρήσης υπολογιστή και το συσχετίζει με τις έννοιες του μαθήματος (ανθρώπινη εποπτεία, εμπιστοσύνη/ασφάλεια, σχεδιασμός, δεξιότητες).
- **Δεύτερο δείγμα Python για το μάθημα 02** — Προστέθηκε το [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (βλ. «Άλλαξε» — μετεγκαταστάθηκε από το παλιό σημειωματάριο Semantic Kernel) και προστέθηκε σύνδεσμος σε αυτό στο README του μαθήματος.
- **Μοντέλα και πάροχοι** ενότητα που προστέθηκε στο [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Άλλαξε

- **Chat Completions → Responses API (Python).** Τα δείγματα που καλούσαν απευθείας το μοντέλο μετεγκαταστάθηκαν από το Chat Completions στο Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), χρησιμοποιώντας τον `OpenAI` client με το σταθερό τελικό σημείο Azure OpenAI `/openai/v1/` τελικό σημείο (χωρίς `api_version`). Στα δείγματα που επηρεάστηκαν περιλαμβάνονται:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — η πλήρης αναλυτική παρουσίαση κλήσεων συναρτήσεων (το σχήμα εργαλείου μετατράπηκε σε μορφή Responses, ενώ τα αποτελέσματα εργαλείων επιστρέφονται ως `function_call_output`, `max_output_tokens`, κ.λπ.).
- **GitHub Models → Azure OpenAI.** Το GitHub Models έχει καταργηθεί (και θα αποσυρθεί τον **Ιούλιο του 2026**) και δεν υποστηρίζει το Responses API. Όλες οι διαδρομές κώδικα GitHub Models μετατράπηκαν σε Azure OpenAI / Microsoft Foundry στα δείγματα Python και .NET:
  - Python: σημειωματάρια ροής εργασίας του μαθήματος 08 (`01`–`03`), μάθημα 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + συνοδευτικά `.md` έγγραφα και σημειωματάρια ροής εργασίας dotNET του μαθήματος 08/`.md` (`01`–`03`) χρησιμοποιούν πλέον `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` με `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Το παλιό `02-semantic-kernel.ipynb` ξαναγράφτηκε ώστε να χρησιμοποιεί το Microsoft Agent Framework με Azure OpenAI (Responses API) και μετονομάστηκε σε `02-python-agent-framework-azure-openai.ipynb`.
- **Τυποποίηση στη χρήση του `FoundryChatClient` + `as_agent`.** Τα README και ο κώδικας των σημειωματαρίων που αναφέρονταν στο `AzureAIProjectAgentProvider` τυποποιήθηκαν σύμφωνα με το κανονικό μοτίβο που χρησιμοποιείται στο μάθημα 01 και στα ίδια τα δείγματα του πλαισίου: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` με `provider.as_agent(...)`. Ενημερώθηκε στα README και στα σημειωματάρια των μαθημάτων 02–14 (π.χ. η μνήμη του μαθήματος 13, όλα τα σημειωματάρια του μαθήματος 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Ονομασία προϊόντων.** Μετονομάστηκαν σε όλο το αγγλικό περιεχόμενο:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Δεν άλλαξαν: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» και τα ονόματα μεταβλητών περιβάλλοντος.)
- **Εξαρτήσεις** ([requirements.txt](../../requirements.txt)):
  - Καρφιτσώθηκε η έκδοση `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Καρφιτσώθηκε η έκδοση `openai>=1.108.1` (ελάχιστη έκδοση για το Responses API).
  - Καταργήθηκε το `azure-ai-inference` (χρησιμοποιούνταν μόνο από τα δείγματα GitHub Models που μετεγκαταστάθηκαν).
- **Ρύθμιση περιβάλλοντος** ([.env.example](../../.env.example)): καταργήθηκαν οι μεταβλητές GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)· προστέθηκαν τα `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`και τα προαιρετικά `AZURE_OPENAI_API_KEY`· ενημερώθηκε η ονομασία σε Microsoft Foundry.
- **Τεκμηρίωση** — Ενημερώθηκαν τα [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)και το [STUDY_GUIDE.md](./STUDY_GUIDE.md) για τα παραπάνω (μεταβλητές περιβάλλοντος ρύθμισης, απόσπασμα επαλήθευσης, καθοδήγηση παρόχων, ονομασία).

### Καταργήθηκαν

- τα βήματα εγγραφής στο GitHub Models και οι μεταβλητές περιβάλλοντος από τα έγγραφα ρύθμισης (αντικαταστάθηκαν από Azure OpenAI / Microsoft Foundry).

### Ασφάλεια / Απόρρητο (καθαρισμός δημόσια κοινοποιημένων δεδομένων)

- Διαγράφηκαν από τα σημειωματάρια Jupyter τα αποτελέσματα εκτέλεσης που αποκάλυπταν ένα πραγματικό **Azure subscription ID**, ονόματα ομάδων πόρων / ονόματα πόρων και ID σύνδεσης Bing, καθώς και **τοπικές διαδρομές αρχείων και ονόματα χρηστών προγραμματιστών**, στα:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Επαληθεύτηκε ότι δεν υπάρχουν πλέον κλειδιά API, διακριτικά, ID συνδρομών ή προσωπικές διαδρομές στο παρακολουθούμενο αγγλικό περιεχόμενο (τα `GITHUB_TOKEN` εναπομείναντα αναφερόμενα στοιχεία είναι το διακριτικό GitHub Actions στις ροές εργασίας και το PAT του διακομιστή GitHub MCP στις οδηγίες ρύθμισης του μαθήματος 11 — και τα δύο είναι νόμιμα και δεν σχετίζονται με το GitHub Models).

### Σημειώσεις και γνωστοί περιορισμοί

- **Δεν εκτελέστηκαν/ούτε μεταγλωττίστηκαν.** Πρόκειται για εκπαιδευτικά δείγματα που ενημερώθηκαν ως προς την ορθότητα API/και ονομασίας· δεν εκτελέστηκαν με ζωντανούς πόρους Azure, ενώ τα δείγματα .NET δεν μεταγλωττίστηκαν σε αυτό το περιβάλλον. Επικυρώστε τα στη δική σας ανάπτυξη Microsoft Foundry / Azure OpenAI.
- **Η ανάπτυξη μοντέλου πρέπει να υποστηρίζει το Responses API.** Χρησιμοποιήστε μια ανάπτυξη όπως το `gpt-4.1-mini`, `gpt-4.1`, ή ένα `gpt-5.x` μοντέλο. Τα παλαιότερα μοντέλα υποστηρίζουν τη βασική λειτουργικότητα Responses, αλλά όχι όλες τις δυνατότητες.
- **Έκδοση agent-framework.** Τα δείγματα στοχεύουν στην πιο πρόσφατη έκδοση MAF (`>=1.10.0`). Η κανονική κλήση δημιουργίας agent είναι `client.as_agent(...)`· τα API επικυρώθηκαν βάσει της δημοσιευμένης τεκμηρίωσης του πλαισίου και μιας εγκατεστημένης έκδοσης. Αν καρφιτσώσετε διαφορετική έκδοση, επιβεβαιώστε ότι οι μέθοδοι είναι διαθέσιμες (`as_agent` σε σχέση με την `create_agent`).
- **Σημειωματάριο 04 ροής εργασίας του μαθήματος 08** διατηρεί σκόπιμα `AzureAIAgentClient` (από το `agent-framework-azure-ai`) επειδή χρησιμοποιεί φιλοξενούμενα εργαλεία του Microsoft Foundry Agent Service (Bing grounding, διερμηνέα κώδικα)· βασίζεται ήδη στο Responses.
- **.Προεπιλεγμένη ανάπτυξη .NET.** Δύο δείγματα ροής εργασίας dotNET του μαθήματος 08 είχαν προηγουμένως ορίσει απευθείας ένα συγκεκριμένο μοντέλο· πλέον χρησιμοποιούν ως προεπιλογή το `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Αν ένα δείγμα βασίζεται σε πολυτροπική/είσοδο όρασης, ορίστε το `AZURE_OPENAI_DEPLOYMENT` σε κατάλληλο μοντέλο.
- **Foundry Local** παρέχει ένα συμβατό με OpenAI **Chat Completions** τελικό σημείο και προορίζεται για τοπική ανάπτυξη· χρησιμοποιήστε Azure OpenAI / Microsoft Foundry για το πλήρες σύνολο δυνατοτήτων του Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->