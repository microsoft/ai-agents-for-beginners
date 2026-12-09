---
name: deploying-scalable-agents
license: MIT
description: 'Duceți un prototip funcțional de agent la o implementare de producție
  scalabilă și observabilă pe Microsoft Foundry. Acoperă modelele de implementare
  (găzduire pe client, agenți găzduiți, fluxuri de lucru pentru agenți), ciclul de
  viață al agentului, rutarea modelelor, memorarea în cache a răspunsurilor, porțile
  de evaluare, aprobarea cu implicarea unui operator uman, observabilitatea cu OpenTelemetry,
  optimizarea costurilor și testarea rapidă a agenților implementați cu acțiunea AI
  Smoke Test. Se bazează pe Lecția 16 din AI Agents for Beginners. USE FOR: implementarea
  unui agent în producție, scalarea unui agent, agent găzduit în Microsoft Foundry,
  Foundry Agent Service, rutarea modelelor, memorarea în cache a răspunsurilor, poartă
  de evaluare, poartă de lansare, flux de lucru pentru aprobarea de către un operator
  uman, observabilitatea agenților, urmărirea agenților, optimizarea costurilor agenților,
  testarea rapidă a unui agent găzduit, agent de asistență pentru clienți în producție.
  DO NOT USE FOR: crearea primului agent (începeți cu Lecția 01), rularea agenților
  local, pe dispozitiv (folosiți local-ai-agents / Lecția 17), furnizarea de infrastructură
  Azure fără legătură cu agenții, ținte de implementare care nu sunt Foundry.'
---
# Implementarea agenților scalabili cu Microsoft Foundry

> Abilitate complementară pentru [Lecția 16 – Implementarea agenților scalabili](../../../16-deploying-scalable-agents/README.md).
> Folosește-o pentru a ajuta un cursant să treacă un agent de la prototip la o
> implementare în producție scalabilă și observabilă. Fundamentează fiecare recomandare pe conținutul lecției și
> pe notebookul executabil; nu inventa API-uri Foundry.

## Declanșatori

Activează această abilitate când un cursant dorește să:
- Implementeze un agent în Microsoft Foundry ca **agent găzduit** și să-l facă versionat/observabil.
- Aleagă între modelele de implementare **găzduit de client, agent găzduit și flux de lucru pentru agenți**.
- Adauge **rutarea modelelor**, **memorarea în cache a răspunsurilor** sau **concurența limitată** pentru a controla latența și costurile.
- Adauge un **prag de evaluare** astfel încât o versiune necorespunzătoare a agentului să nu poată fi lansată.
- Adauge un pas de **aprobare cu intervenție umană** pentru acțiuni cu risc ridicat.
- Instrumenteze un agent cu trasare **OpenTelemetry** pentru observabilitate în producție.
- **Testeze rapid** un agent implementat, ca verificare rapidă după implementare.

## Model mental de bază

Un agent de producție este în mare parte scheletul operațional *din jurul* modelului (~80%),
nu modelul în sine. Asociază fiecare recomandare cu una dintre aceste preocupări:

| Preocupare | Prototip → Producție |
|---------|------------------------|
| Găzduire | notebook → serviciu găzduit cu versiuni |
| Identitate | propriul tău `az login` → identitate gestionată + RBAC cu domeniu de aplicare limitat |
| Stare | în memorie → stocare externă pentru fire de conversație/memorie |
| Eșec | traceback → reîncercări, soluții de rezervă, alerte |
| Cost | „câțiva cenți” → urmărit, rutat, memorat în cache, bugetat |
| Calitate | evaluare vizuală → prag de evaluare automatizat |
| Încredere | aprobi tu → politică + intervenție umană |

## Modele de implementare (alege unul sau combină-le)

1. **Găzduit de client** — bucla de raționare rulează în procesul tău. Control maxim; tu gestionezi scalarea/starea.
2. **Agent găzduit (Foundry Agent Service)** — Foundry găzduiește bucla, stochează firele de conversație, aplică RBAC/siguranța conținutului și afișează agentul în portal. Mai puțin control, mult mai puține operațiuni de gestionat.
3. **Flux de lucru pentru agenți** — mai mulți agenți/instrumente compuși într-un graf cu ramificări, noduri de aprobare și puncte de control persistente.

## Ciclu de viață (bucla prin care se lansează un agent)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Evaluarea offline este un prag de trecere, nu un detaliu ulterior** — o versiune nu este lansată
decât dacă depășește pragul. Observabilitatea online introduce eșecurile reale înapoi
în setul de teste offline.

## Pârghii pentru scalare și cost (în ordinea priorității)

1. **Alege dimensiunea potrivită a modelului** — folosește cel mai mic model care trece pragul de evaluare.
2. **Rutează în funcție de complexitate** — model mic/rapid pentru cereri simple, model mare pentru raționamente complexe (clasificator DIY sau Foundry Model Router).
3. **Memorează în cache** — procesează cereri aproape identice fără a apela un model.
4. **Proiectare fără stare + concurență limitată** — stochează starea extern; reîncearcă cu pauze progresive.

## Modele-cheie de reprodus

Orientează cursantul către acestea din notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Gestionarea cererilor**: cache → rutare după complexitate → span de trasare → execuție → cache.
- **Prag de evaluare**: evaluează un set de teste offline; returnează `pass_rate >= threshold` și implementează numai dacă valoarea este true.
- **Aprobare umană**: `@tool(approval_mode="always_require")` pentru acțiuni precum rambursările mari.
- **Trasare**: încadrează fiecare cerere în `tracer.start_as_current_span(...)` și setează atribute precum `routed.model`, `customer.id`.

## Testarea rapidă a unui agent implementat

După implementare, verifică dacă punctul final răspunde efectiv (o implementare reușită poate totuși să
nu răspundă). Folosește acțiunea [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
prin [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
cu catalogul din [`tests/`](../../../tests/README.md). Instrumentul de execuție trimite prin POST fiecare
solicitare la `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
și verifică textul răspunsului. Folosește **Foundry Agent Consumer** pentru agent sau
pentru proiect dacă există mai mulți agenți. Solicită un token pentru publicul Foundry.

Suprapune pragurile: **test rapid** (accesibil/răspunde, la fiecare implementare) → **evaluare
offline** (suficient de bun pentru lansare, înainte de promovare) → **evaluare online** (cum
se comportă în condiții reale, în mod continuu).

## Controale pentru întreprinderi

- **RBAC**: acordă fiecărui agent găzduit o identitate gestionată cu privilegiile minime necesare.
- **MCP în producție**: tratează fiecare server MCP ca pe o limită de încredere nesigură — fixează versiunea, limitează domeniul de aplicare al identității, validează ieșirile, limitează rata și nu expune niciodată secrete.

## Măsuri de protecție pentru asistent

- Preferă modelul canonic `FoundryChatClient(...)` + `provider.as_agent(...)` folosit în întregul curs.
- Nu promite rezultate Azure în timp real pe care nu le-ai verificat; recomandă fluxul de lucru pentru testarea rapidă, ca să confirmi o implementare.
- Leagă recomandările privind evaluarea de cele privind costurile: evaluarea stabilește nivelul minim de calitate, iar rutarea/memorarea în cache mențin costurile aproape de acel nivel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->