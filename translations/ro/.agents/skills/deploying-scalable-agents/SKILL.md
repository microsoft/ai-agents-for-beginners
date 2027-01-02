---
name: deploying-scalable-agents
license: MIT
---
# Implementarea agenților scalabili cu Microsoft Foundry

> Skill însoțitor pentru [Lecția 16 – Implementarea agenților scalabili](../../../16-deploying-scalable-agents/README.md).
> Folosește-l pentru a ajuta un cursant să mute un agent de la prototip la o implementare scalabilă și observabilă
> în producție. Fundamentează fiecare recomandare în conținutul lecției și în
> notebook-ul executabil; nu inventa API-uri Foundry.

## Declanșatori

Activează acest skill când un cursant dorește să:
- implementeze un agent în Microsoft Foundry ca **agent găzduit** și să-l versioneze, făcându-l/observabil.
- aleagă dintre modelele de implementare **găzduită la client, agent găzduit și flux de lucru pentru agenți** .
- adauge **rutarea modelelor**, **memorarea în cache a răspunsurilor**, sau **concurența limitată** pentru a controla latența și costurile.
- adauge un **filtru de evaluare** astfel încât să nu poată fi lansată o versiune slabă a agentului.
- adauge un pas de **aprobare cu intervenție umană** pentru acțiunile cu risc ridicat.
- instrumenteze un agent cu **tracing OpenTelemetry** pentru observabilitate în producție.
- **testeze sumar** un agent implementat, ca verificare rapidă după implementare.

## Model mental de bază

Un agent de producție constă în principal din scheletul operațional *din jurul* modelului (~80%),
nu din modelul în sine. Asociază fiecare recomandare cu una dintre aceste preocupări:

| Preocupare | Prototip → Producție |
|---------|------------------------|
| Găzduire | notebook → serviciu găzduit cu versiuni |
| Identitate | ta `az login` → identitate gestionată + RBAC cu domeniu restrâns |
| Stare | în memorie → fir de conversație externalizat/magazin de memorie |
| Erori | urmă de execuție → reîncercări, soluții de rezervă, alerte |
| Cost | „câțiva cenți” → monitorizat, rutat, memorat în cache, bugetat |
| Calitate | evaluare vizuală → filtru de evaluare automatizat |
| Încredere | aprobi tu → politică + intervenție umană |

## Modele de implementare (alege unul sau combină-le)

1. **Găzduit la client** — bucla de raționament rulează în procesul tău. Control maxim; tu gestionezi scalarea/și starea.
2. **Agent găzduit (Foundry Agent Service)** — Foundry găzduiește bucla, stochează firele de conversație și impune RBAC/și siguranța conținutului; agentul este afișat în portal. Mai puțin control, mult mai puține operațiuni de gestionat.
3. **Flux de lucru pentru agenți** — mai mulți agenți/și instrumente compuse într-un graf cu ramificări, noduri de aprobare și puncte de control durabile.

## Ciclul de viață (bucla care duce un agent în producție)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Evaluarea offline este un filtru de control, nu un lucru de lăsat pe ultimul moment** — o versiune nu este lansată
decât dacă depășește pragul. Observabilitatea online readuce eșecurile reale
în setul de teste offline.

## Pârghii pentru scalare și costuri (în ordinea priorității)

1. **Alege modelul de dimensiunea potrivită** — folosește cel mai mic model care trece de filtrul de evaluare.
2. **Rutează în funcție de complexitate** — un model mic/și rapid pentru solicitări simple, un model mare pentru raționament real (clasificator DIY sau Foundry Model Router).
3. **Memorează în cache** — răspunde la solicitări aproape identice fără a apela un model.
4. **Proiectare fără stare + concurență limitată** — externalizează starea; reîncearcă cu întârzieri progresive.

## Modele-cheie de reprodus

Îndrumă cursantul către acestea în notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Handler de solicitări**: cache → rutează în funcție de complexitate → urmărește intervalul → execută → cache.
- **Filtru de evaluare**: evaluează un set de teste offline; returnează `pass_rate >= threshold` și implementează numai dacă valoarea este true.
- **Aprobare umană**: `@tool(approval_mode="always_require")` pentru acțiuni precum rambursări mari.
- **Urmărire**: încadrează fiecare solicitare în `tracer.start_as_current_span(...)` și setează atribute precum `routed.model`, `customer.id`.

## Testarea sumară a unui agent implementat

După implementare, verifică dacă endpointul răspunde efectiv (o implementare reușită poate totuși să fie
silențioasă). Folosește [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
acțiunea prin [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
cu catalogul în [`tests/`](../../../tests/README.md). Runnerul trimite prin POST fiecare
prompt către `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
și verifică textul răspunsului. Folosește **Foundry Agent Consumer** pentru agent sau
pentru proiect, dacă există mai mulți agenți. Solicită un token pentru publicul Foundry.

Stivuiește filtrele de control: **testare smoke** (accesibil/și cu răspuns, la fiecare implementare) → **offline
evaluare** (suficient de bună pentru lansare, înainte de promovare) → **evaluare online** (cum
se descurcă în condiții reale, în mod continuu).

## Controale pentru companii

- **RBAC**: atribuie fiecărui agent găzduit o identitate gestionată cu privilegii minime.
- **MCP în producție**: tratează fiecare server MCP ca pe o limită de încredere — fixează versiunea, limitează domeniul identității, validează rezultatele, limitează frecvența solicitărilor și nu expune niciodată secrete.

## Măsuri de protecție pentru asistent

- Preferă modelul canonic `FoundryChatClient(...)` + `provider.as_agent(...)` utilizat pe parcursul cursului.
- Nu promite rezultate Azure în timp real pe care nu le-ai verificat; recomandă fluxul de testare smoke pentru a confirma o implementare.
- Menține recomandările privind evaluarea și costurile corelate: evaluarea stabilește pragul minim de calitate, iar rutarea/și memorarea în cache mențin costul aproape de acel prag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->