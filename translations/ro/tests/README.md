# Teste smoke pentru agenți

## Verificări de regresie pentru rularea notebookurilor

Rulați `python -m unittest discover -s tests -p test_validate_notebooks.py` cu
PowerShell (`pwsh`) disponibil în PATH. Aceste verificări offline folosesc un interpretor substitut și
notebookuri temporare; nu execută celulele notebookurilor, nu utilizează acreditări Azure,
și nu necesită dependențe ale cursului. Ele verifică dacă executarea necesită încredere
explicită și selecție, în timp ce `-List` nu pornește niciodată Python. Executarea live a notebookurilor
este separată și necesită mai întâi examinarea runnerului și a notebookurilor selectate; consultați
ghidul de [validare](../.agents/skills/testing-course-samples/SKILL.md).

## Teste smoke pentru agenți găzduiți

Acest dosar conține **cataloage de teste smoke** pentru agenții pe care îi creați în curs.
Un test smoke este o verificare simplă și rapidă care confirmă că un **agent găzduit Microsoft Foundry
agent** este accesibil, răspunde și respectă cele mai elementare așteptări privind promptul
promptului. Este un prim prag — nu un înlocuitor pentru întregul flux
de evaluare pe care îl înveți în [Lecția 10](../10-ai-agents-production/README.md) și
[Lecția 16](../16-deploying-scalable-agents/README.md).

Cataloagele sunt utilizate de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action prin intermediul [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
fluxului de lucru.

## Cum se rulează

1. **Implementați agentul lecției** în Microsoft Foundry ca agent găzduit (consultați
   Lecția 16 pentru fluxul de lucru de implementare). Rețineți **numele agentului** și endpointul proiectului dvs. pentru
   **Foundry**.
2. Adăugați aceste secrete de depozit (Setări → Secrete și variabile → Acțiuni):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Identitatea federată
   doar invocă agentul implementat; atribuiți rolul **Foundry Agent Consumer**
   la nivel de agent sau la nivel de proiect dacă testează mai mulți agenți. Nu are
   nevoie de rolul de dezvoltator **Foundry User** . Consultați [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Din fila **Actions** , rulați **Smoke-test hosted agents** și alegeți
   `tests_file` pentru lecție, apoi furnizați valorile corespunzătoare `agent_name` și
   `project_endpoint`.

## Catalog → lecție → numele agentului

| Catalog | Lecție | Implementați agentul ca |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introducere în agenții IA](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Utilizarea instrumentelor](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG agentic](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implementarea agenților scalabili](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Ce lecții au teste smoke?

Testele smoke se aplică lecțiilor în care **implementați un agent** ale cărui răspunsuri text pot
fi verificate în raport cu un conținut cunoscut. Lecțiile care sunt conceptuale, rulează numai local,
sau generează rezultate creative nedeterministe sunt excluse intenționat:

- **Lecția 17 (Crearea agenților IA locali)** rulează în întregime pe stația dvs. de lucru cu
  Foundry Local și nu **expune** un endpoint Foundry Responses, așadar această
  acțiune nu se aplică. Validați-o rulând notebookul local.
- Lecțiile despre modele de proiectare și teorie (02, 03, 06, 07, 09, 12) nu includ un singur agent
  care să poată fi implementat și testat smoke.

## Schema catalogului (referință rapidă)

Fiecare catalog este un document JSON cu o `tests` matrice de nivel superior. Fiecare intrare trimite prin POST
o solicitare și verifică răspunsul:

| Câmp | Semnificație |
|-------|---------|
| `id` | Identificator unic al pasului, afișat în jurnal. |
| `description` | Scop descris într-un limbaj ușor de înțeles. |
| `prompt` | Mesajul trimis agentului. |
| `assertions.status` | Cod de stare HTTP așteptat (implicit 200). |
| `assertions.contains_any` | Trece dacă răspunsul conține oricare dintre aceste subșiruri. |
| `assertions.contains_all` | Trece dacă răspunsul conține toate subșirurile. |
| `assertions.contains_none` | Trece dacă răspunsul nu conține niciunul dintre aceste subșiruri. |
| `save_response_id_as` | Stochează ID-ul răspunsului pentru un pas ulterior cu mai multe ture. |
| `use_previous_response_id` | Trimite această tură înlănțuită la un ID de răspuns salvat. |

Verificările pentru subșiruri nu țin cont de majuscule și minuscule. Consultați
[documentația acțiunii](https://github.com/marketplace/actions/ai-smoke-test) pentru
schema completă, inclusiv resursele de conversație gestionate de Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->