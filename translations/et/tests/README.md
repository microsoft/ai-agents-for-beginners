# Agentide suitsutestid

See kaust sisaldab **suitsutestide katalooge** kursusel loodavate agentide jaoks.
Suitsutest on odav ja kiire kontroll, millega veendutakse, et **Microsoft Foundrys hostitud juurutatud
agent** on kättesaadav, vastab ning järgib viiba kõige põhilisemaid
ootusi. See on esimene kontrollvärav, mitte täieliku hindamise töövoo
asendus, mida õpid jaotistes [Õppetund 10](../10-ai-agents-production/README.md) ja
[Õppetund 16](../16-deploying-scalable-agents/README.md).

Katalooge kasutab [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHubi toimingut [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
töövoo kaudu.

## Kuidas käivitada

1. **Juuruta õppetunni agent** Microsoft Foundrys hostitud agendina (vaata
   Õppetund 16 juurutamise töövoogu). Pane tähele **agendi nime** ja oma
   **Foundry projekti lõpp-punkti**.
2. Lisa need hoidla saladused (Seaded → Saladused ja muutujad → Toimingud):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Föderatiivne
   identiteet kutsub ainult juurutatud agenti; määra sellele **Foundry Agent Consumer**
   agendi tasemel või projekti tasemel, kui testitakse mitut agenti. See ei
   vaja arendaja **Foundry User** rolli. Vt [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Vahekaardil **Actions** käivita **Smoke-test hosted agents** ning vali
   `tests_file` õppetunni jaoks sobiv `agent_name` ning
   `project_endpoint`.

## Kataloog → õppetund → agendi nimi

| Kataloog | Õppetund | Juuruta agent kui |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Sissejuhatus tehisintellekti agentidesse](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tööriistade kasutamine](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentne RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Skaleeritavate agentide juurutamine](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Millistel õppetundidel on suitsutestid?

Suitsutestid kehtivad õppetundidele, kus **juurutad agendi** mille tekstivastuseid saab
võrrelda teadaoleva sisuga. Mõistepõhised, ainult lokaalselt käivitatavad
või mittedeterministlikku loomingulist väljundit andvad õppetunnid on teadlikult välja jäetud:

- **Õppetund 17 (Kohalike tehisintellekti agentide loomine)** töötab täielikult sinu tööjaamas, kasutades
  Foundry Locali ning **ei** avalda Foundry Responsesi lõpp-punkti, seega see
  toiming ei kehti. Valideeri see, käivitades märkmiku lokaalselt.
- Disaini- ja teooriaõppetunnid (02, 03, 06, 07, 09, 12) ei sisalda ühtainsat
  juurutatavat agenti suitsutestimiseks.

## Kataloogi skeem (kiirviide)

Iga kataloog on JSON-dokument, mille ülatasemel on `tests` massiiv. Iga kirje saadab POST-päringuga
ühe viiba ja kontrollib vastust:

| Väli | Tähendus |
|-------|---------|
| `id` | Logis kuvatav kordumatu sammu identifikaator. |
| `description` | Inimloetav eesmärk. |
| `prompt` | Agendile saadetav sõnum. |
| `assertions.status` | Oodatav HTTP olek (vaikimisi 200). |
| `assertions.contains_any` | Läbitud, kui vastus sisaldab mõnda neist alamstringidest. |
| `assertions.contains_all` | Läbitud, kui vastus sisaldab kõiki alamstringe. |
| `assertions.contains_none` | Läbitud, kui vastus ei sisalda ühtegi neist alamstringidest. |
| `save_response_id_as` | Salvesta vastuse ID hilisema mitmevoorulise sammu jaoks. |
| `use_previous_response_id` | Saada see voor salvestatud vastuse ID-ga aheldatult. |

Kontrollid on tõstutundetud alamstringi kontrollid. Vt
[toimingu dokumentatsiooni](https://github.com/marketplace/actions/ai-smoke-test) täieliku
skeemi kohta, sh Foundry hallatavad vestlusressursid.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->