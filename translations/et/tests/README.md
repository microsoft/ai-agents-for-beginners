# Agendi suitsutestid

## Märkmiku käivitaja regressioonikontrollid

Käivita `python -m unittest discover -s tests -p test_validate_notebooks.py` PATH-is oleva
PowerShelli (`pwsh`) abil. Need võrguühenduseta kontrollid kasutavad asendusinterpretaatorit ja
ajutisi märkmikke; need ei käivita märkmiku lahtreid, ei kasuta Azure’i identimisteavet
ega vaja kursuse sõltuvusi. Need kontrollivad, et käivitamiseks on vaja selgesõnalist
usaldust ja valikut, samas kui `-List` ei käivita kunagi Pythonit. Reaalajas märkmiku käivitamine
on eraldi ning eeldab esmalt käivitaja ja valitud märkmike ülevaatamist; vt
valideerimisjuhendit [valideerimisjuhend](../.agents/skills/testing-course-samples/SKILL.md).

## Majutatud agentide suitsutestid

See kaust sisaldab **suitsutestide katalooge** kursusel loodavate agentide jaoks.
Suitsutest on lihtne ja kiire kontroll, millega veendutakse, et **juurutatud Microsoft Foundry majutatud
agent** on kättesaadav, vastab ja järgib oma kõige elementaarsemaid viiba
ootusi. See on esimene kontrollvärav — mitte kogu hindamisprotsessi
konveieri asendus, mida õpid [10. õppetunnis](../10-ai-agents-production/README.md) ja
[16. õppetunnis](../16-deploying-scalable-agents/README.md).

Katalooge kasutab [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action töövoo [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
kaudu.

## Kuidas käivitada

1. **Juuruta õppetunni agent** Microsoft Foundrysse majutatud agendina ((vt
   16. õppetunni juurutamise töövoogu)). Pane tähele **agendi nime** ja oma
   **Foundry projekti lõpp-punkti**.
2. Lisa need hoidla saladused (Sätted → Saladused ja muutujad → Toimingud):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Liitidentiteet
   kutsub ainult juurutatud agenti; määra sellele roll **Foundry Agent Consumer**
   agendi ulatuses või projekti ulatuses, kui see testib mitut agenti. See ei
   vaja arendaja **Foundry Useri** rolli. Vt [Foundry RBAC-i](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Ava **Toimingute** vahekaart, käivita **Majutatud agentide suitsutestimine** ja vali
   `tests_file` õppetunni jaoks, seejärel sisesta vastav `agent_name` ja
   `project_endpoint`.

## Kataloog → õppetund → agendi nimi

| Kataloog | Õppetund | Juuruta agent kujul |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Sissejuhatus tehisintellekti agentidesse](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tööriistade kasutamine](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentne RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Skaleeritavate agentide juurutamine](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Millistel õppetundidel on suitsutestid?

Suitsutestid on mõeldud õppetundidele, kus **juurutad agendi,** mille tekstilisi vastuseid saab
kontrollida teadaoleva sisu põhjal. Kontseptuaalsed õppetunnid ja ainult kohapeal käivitatavad õppetunnid
või need, mis annavad mitteterministlikku loomingulist väljundit, jäetakse teadlikult välja:

- **17. õppetund (Kohalike tehisintellektiagentide loomine)** töötab täielikult sinu tööjaamas, kasutades
  Foundry Localit ega **ei** avalda Foundry Responsesi lõpp-punkti, seega see
  toiming ei kehti. Kontrolli seda märkmikku kohapeal käivitades.
- Disainimustrite ja teooria õppetunnid (02, 03, 06, 07, 09, 12) ei sisalda ühtki
  suitsutestimiseks juurutatavat agenti.

## Kataloogi skeem ((kiirülevaade))

Iga kataloog on JSON-dokument, mille tipptaseme `tests` massiiv sisaldab kirjeid. Iga kirje saadab POST-päringuga
ühe viiba ning kontrollib vastust:

| Väli | Tähendus |
|-------|---------|
| `id` | Unikaalne sammuidentifikaator, mis kuvatakse logis. |
| `description` | Inimloetav eesmärk. |
| `prompt` | Agendile saadetav sõnum. |
| `assertions.status` | Oodatav HTTP-olek ((vaikimisi 200)). |
| `assertions.contains_any` | Kontroll läbitakse, kui vastus sisaldab mõnda neist alamstringidest. |
| `assertions.contains_all` | Kontroll läbitakse, kui vastus sisaldab kõiki alamstringe. |
| `assertions.contains_none` | Kontroll läbitakse, kui vastus ei sisalda ühtegi neist alamstringidest. |
| `save_response_id_as` | Salvesta vastuse ID hilisema mitmevoorulise sammu jaoks. |
| `use_previous_response_id` | Saada see voor salvestatud vastuse ID-ga seotuna. |

Kontrollid otsivad alamstringe tõstutundlikkusest sõltumata. Vt
[toimingu dokumentatsiooni](https://github.com/marketplace/actions/ai-smoke-test) täieliku skeemi kohta, sealhulgas
Foundry hallatavaid vestlusressursse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->