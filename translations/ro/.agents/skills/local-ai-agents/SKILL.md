---
name: local-ai-agents
license: MIT
---
# Crearea agenților AI locali cu Foundry Local și Qwen

> Abilitate complementară pentru [Lecția 17 – Crearea agenților AI locali](../../../17-creating-local-ai-agents/README.md).
> Folosește-o pentru a ajuta un cursant să creeze un agent care raționează, apelează instrumente și caută în
> documentație, totul pe propriul calculator — fără inferență în cloud. Fundamentează fiecare
> recomandare în conținutul lecției și în notebookul care poate fi rulat.

## Declanșatoare

Activează această abilitate când un cursant dorește să:
- Ruleze un agent **complet pe dispozitiv** din motive de confidențialitate, cost sau pentru a lucra offline.
- Găzduiască un model local cu **Foundry Local** și să se conecteze prin endpointul compatibil cu OpenAI.
- Folosească un model **Qwen cu apelare de funcții** pentru a efectua în mod fiabil apeluri locale către instrumente.
- Adauge **RAG local** (Chroma) sau un server **MCP local**.
- Conceapă o strategie **hibridă** locală/de rutare către cloud.

## Modelul mental de bază

Un SLM sacrifică amploarea în favoarea confidențialității, a costurilor reduse și a funcționării offline. Strategia câștigătoare este să
lași **SLM-ul să orchestreze, iar instrumentele să facă munca grea.** Modelul
nu trebuie să *cunoască* baza de cod — trebuie să știe când să apeleze
`read_file` și `search_docs`. Asta valorifică punctele forte ale unui SLM: decizii bine delimitate (precum selecția instrumentelor
și evită punctele sale slabe:) cunoștințe vaste, raționament multi-hop (de lungă durată
și raționament).

## De ce au fost alese aceste componente

- **Foundry Local** expune un **endpoint HTTP compatibil cu OpenAI**, astfel încât codul agentului din cloud poate fi reutilizat modificând doar `base_url` (și folosind o cheie API locală fictivă). De asemenea, selectează automat cea mai potrivită variantă (CPU/GPU/NPU) pentru calculator.
- **Qwen** Modelele sunt antrenate pentru apelarea funcțiilor și emit în mod consecvent apeluri de instrumente bine formate — asta transformă un model local de *chat* într-un *agent*.
- **Chroma** rulează în proces și stochează vectorii pe disc, astfel încât întregul flux RAG (încorporare → stocare → regăsire → raționare) rămâne local.
- **MCP** este un protocol de transport, nu un serviciu cloud: un server MCP poate rula local prin `stdio`.

## Elemente esențiale pentru configurare

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB de RAM reprezintă un minim realist; un GPU sau un/NPU ajută, dar nu este obligatoriu.

## Modele-cheie de reprodus

Îndrumă cursantul către notebookul
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Instrumente izolate în sandbox**: fiecare instrument pentru fișiere rezolvă căile și respinge orice cale din afara unui singur director-rădăcină al proiectului — chiar și local, un instrument rulează cu permisiunile utilizatorului.
- **Bucla de apelare a instrumentelor**: înregistrează instrumentele folosind schema tools a OpenAI, execută local instrumentele solicitate, trimite rezultatele înapoi și repetă până la obținerea unui răspuns final.
- **RAG local**: inserează sau actualizează documentele într-o colecție Chroma; `search_docs` returnează cele mai relevante k fragmente.
- **MCP local**: conectează-te la un server local prin `stdio`; limitează-l la un director de proiect și validează rezultatele pe care le produce.

## Rutare hibridă (local ca unul dintre modele)

| Situație | Unde rulează |
|-----------|---------------|
| Date sensibile / offline | SLM local |
| Sarcină simplă, bine delimitată | SLM local (ieftin, rapid) |
| Raționament multi-hop dificil pe date nesensibile | Model cloud |
| Indisponibilitatea cloudului | SLM local (degradare elegantă) |

Aceasta reflectă ideea de rutare a modelelor din Lecția 16, având stația de lucru drept una
dintre rute. Preferă proiectele care revin la varianta locală, astfel încât agentul să scadă în
calitate, în loc să eșueze complet.

## Măsuri de protecție pentru asistent

- Limitează fiecare operație a instrumentelor pentru/fișiere la un director de proiect izolat în sandbox.
- Nu trimite cod sau date în cloud când obiectivul declarat de cursant este confidențialitatea/sau funcționarea offline — păstrează întregul flux de lucru local.
- Stabilește așteptări realiste privind calitatea SLM-urilor; bazează-te pe instrumente și RAG, nu pe cunoștințele memorate de model.
- Reține că Lecția 17 nu are un endpoint **Foundry** Responses, așadar acțiunea de testare rapidă în cloud nu se aplică — validează rulând notebookul local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->