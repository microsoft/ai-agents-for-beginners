---
name: local-ai-agents
license: MIT
---
# Crearea de Agenți AI Locali cu Foundry Local și Qwen

> Competență complementară pentru [Lecția 17 – Crearea de Agenți AI Locali](../../../17-creating-local-ai-agents/README.md).
> Folosește-o pentru a ajuta un cursant să construiască un agent care raționează, apelează unelte și caută
> documentație complet pe propriul său calculator — fără inferență în cloud. Fundamentează fiecare
> recomandare în conținutul lecției și în notebook-ul executabil.

## Declanșatori

Activează această competență când un cursant dorește să:
- Ruleze un agent **complet pe dispozitiv** pentru motive de confidențialitate, cost sau offline.
- Servească un model local cu **Foundry Local** și să se conecteze prin endpoint-ul compatibil OpenAI.
- Folosească un model **Qwen cu apel de funcții** pentru a conduce apeluri locale de unelte fiabile.
- Adauge **RAG local** (Chroma) sau un **server MCP local**.
- Proiecteze o strategie **hibridă** de rutare locală/cloud.

## Model mental de bază

Un SLM face un schimb între acoperirea largă și confidențialitate, cost și funcționare offline. Strategia câștigătoare:
**lasă SLM-ul să orchestreze și uneltele să facă munca grea.** Modelul
nu trebuie să *cunoască* codul sursă — trebuie să știe când să apeleze
`read_file` și `search_docs`. Aceasta exploatează punctul forte al SLM-ului (decizii limitate
precum selecția uneltei) și evită slăbiciunea lui (cunoaștere largă, raționament multi-hop lung).


## De ce aceste componente specifice

- **Foundry Local** expune un **endpoint HTTP compatibil OpenAI**, astfel încât codul agentului din cloud se transferă schimbând doar `base_url` (și folosind o cheie API locală fictivă). Selectează automat și cea mai bună construcție (CPU/GPU/NPU) pentru mașină.
- Modelele **Qwen** sunt antrenate pentru apelarea funcțiilor și emit apeluri de unelte bine formate în mod constant — asta transformă un model local de *chat* într-un *agent* local.
- **Chroma** rulează în proces și stochează vectori pe disc, deci întreg fluxul RAG (embed → stocare → preluare → raționare) rămâne local.
- **MCP** este un transport, nu un serviciu cloud: un server MCP poate rula local peste `stdio`.

## Esențialul pentru configurare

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

~8 GB RAM este un minim realist; un GPU/NPU ajută, dar nu este necesar.

## Modele-cheie de urmat

Indică cursantului notebook-ul
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Unelte în sandbox**: fiecare unealtă de fișiere rezolvă căi și respinge orice în afara unui singur rădăcină de proiect — chiar și local, o unealtă rulează cu permisiunile utilizatorului.
- **Bucla apelului de unelte**: înregistrează uneltele cu schema OpenAI tools, execută uneltele cerute local, returnează rezultatele, repetă până la un răspuns final.
- **RAG local**: inserează documente într-o colecție Chroma; `search_docs` returnează top-k fragmente.
- **MCP local**: conectează-te la un server local prin `stdio`; limitează-l la un director de proiect și validează ieșirile sale.

## Rutare hibridă (locală ca unul dintre modele)

| Situație | Unde rulează |
|-----------|---------------|
| Date sensibile / offline | SLM local |
| Sarcină simplă, limitată | SLM local (ieftin, rapid) |
| Raționament complex multi-hop pe date nesensibile | Model cloud |
| Pană cloud | SLM local (degradare grațioasă) |

Aceasta oglindește ideea de rutare a modelului din Lecția 16, cu stația de lucru ca una dintre rute. Preferă designuri care să revină la local astfel încât agentul să degradeze
calitatea în loc să eșueze complet.


## Reguli de siguranță pentru asistent

- Păstrează fiecare operațiune de fișiere/unelte în limitele unui director de proiect sandboxed.
- Nu trimite cod sau date către cloud când scopul declarat al cursantului este confidențialitatea/offline — păstrează întregul flux local.
- Setează așteptări realiste pentru calitatea SLM; bazează-te pe unelte și RAG mai degrabă decât pe cunoștințele memorate ale modelului.
- Reține că Lecția 17 nu are un endpoint Foundry Responses, deci acțiunea de testare în cloud nu se aplică — validează rulând notebook-ul local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->