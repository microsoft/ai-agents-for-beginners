# Teste rapide pentru agenți

Acest folder conține **cataloage de teste rapide** pentru agenții pe care îi creați în cadrul cursului.
Un test rapid este o verificare simplă și rapidă prin care se confirmă că un **agent găzduit
și implementat în Microsoft Foundry** este accesibil, răspunde și respectă cele mai elementare
așteptări privind prompturile. Este o primă etapă de verificare — nu înlocuiește întregul flux de
evaluare pe care îl învățați în [Lecția 10](../10-ai-agents-production/README.md) și
[Lecția 16](../16-deploying-scalable-agents/README.md).

Cataloagele sunt utilizate de acțiunea GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
prin fluxul de lucru [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Cum se rulează

1. **Implementați agentul lecției** în Microsoft Foundry ca agent găzduit (consultați
   Lecția 16 pentru fluxul de lucru de implementare). Notați **numele agentului** și
   **punctul final al proiectului Foundry**.
2. Adăugați aceste secrete în depozit (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Identitatea federată
   invocă doar agentul implementat; atribuiți rolul **Foundry Agent Consumer**
   la nivelul agentului sau la nivelul proiectului dacă testează mai mulți agenți. Nu
   are nevoie de rolul **Foundry User** al dezvoltatorului. Consultați [RBAC în Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Din fila **Actions**, rulați **Smoke-test hosted agents** și alegeți
   `tests_file` pentru lecție, apoi furnizați valorile corespunzătoare pentru `agent_name` și
   `project_endpoint`.

## Catalog → lecție → numele agentului

| Catalog | Lecție | Implementați agentul cu numele |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introducere în agenții AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Utilizarea instrumentelor](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG agentic](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implementarea agenților scalabili](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Pentru ce lecții există teste rapide?

Testele rapide se aplică lecțiilor în care **implementați un agent** ale cărui răspunsuri text pot
fi verificate în raport cu un conținut cunoscut. Lecțiile care sunt conceptuale, se execută doar local
sau generează rezultate creative nedeterministe sunt excluse în mod intenționat:

- **Lecția 17 (Crearea agenților AI locali)** se desfășoară integral pe stația dvs. de lucru cu
  Foundry Local și nu expune un punct final Foundry Responses, așa că această
  acțiune nu se aplică. Validați-o rulând notebookul local.
- Lecțiile despre tipare de proiectare și teorie (02, 03, 06, 07, 09, 12) nu includ un singur
  agent care să poată fi implementat și testat rapid.

## Schema catalogului (referință rapidă)

Fiecare catalog este un document JSON cu un tablou `tests` la nivelul superior. Fiecare intrare trimite o cerere POST
cu un prompt și verifică răspunsul:

| Câmp | Semnificație |
|-------|---------|
| `id` | Identificator unic al pasului, afișat în jurnal. |
| `description` | Scop exprimat într-un limbaj ușor de înțeles. |
| `prompt` | Mesajul trimis agentului. |
| `assertions.status` | Codul de stare HTTP așteptat (implicit 200). |
| `assertions.contains_any` | Reușește dacă răspunsul conține oricare dintre aceste subșiruri. |
| `assertions.contains_all` | Reușește dacă răspunsul conține fiecare subșir. |
| `assertions.contains_none` | Reușește dacă răspunsul nu conține niciunul dintre aceste subșiruri. |
| `save_response_id_as` | Stochează ID-ul răspunsului pentru un pas ulterior cu mai multe ture. |
| `use_previous_response_id` | Trimite această tură legată de un ID de răspuns salvat. |

Verificările aserțiunilor nu țin cont de majuscule și minuscule și caută subșiruri. Consultați
[documentația acțiunii](https://github.com/marketplace/actions/ai-smoke-test) pentru
schema completă, inclusiv resursele de conversație gestionate de Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->