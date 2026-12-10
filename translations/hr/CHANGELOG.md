# Dnevnik promjena

Sve značajne promjene u tečaju **AI Agents for Beginners** dokumentirane su u ovoj datoteci.

## [Objavljeno] — 2026-12-07

### Dodano

- **Upute za prijavu osobnim računom za Azure** u [Postavljanju tečaja](./00-course-setup/README.md), uključujući odabir klijenta, neobavezno fiksiranje klijenta, pristup projektu Foundry, provjeru postavljanja i otklanjanje poteškoća s autentifikacijom.
- **Primjeri pokretljivih agenta s promptom Foundry i okvira za Copilot** u Lekciji 02, uz upute za usporedbu agenata s promptom, hostanih agenata i drugih vrsta agenata tvrtke Microsoft.
- **Neobavezne udaljene ovisnosti za A2A** u [Lekciji 11](./11-agentic-protocols/README.md), odvojene od zadane instalacije tečaja jer bilježnica tijeka rada prikazuje suradnju unutar procesa.
- **Ispravljen je primjer paralelnog planiranja putovanja u Lekciji 08** tako da planer radi neovisno, svaki strujani odgovor ima oznaku ID-a izvršitelja, a vodič odgovara grafu grananja bilježnice te objašnjava kada upotrijebiti sekvencijalnu ovisnost.

### Promijenjeno

- **Osvježene su upute za pregled tečaja i učenje** u glavnom README-u i [Vodiču za učenje](./STUDY_GUIDE.md), uz pojašnjenje mogućnosti Foundry, izravnog Azure OpenAI-ja i lokalnih pružatelja usluga te poveznice na preduvjete za lekcije.
- **Standardizirana je autentifikacija za bilježnice Python Agent Frameworka koje koriste Foundry** uz vjerodajnice Azure CLI-ja, neobavezno ciljanje klijenta i korisne predprovjere. Nisu uključene nikakve aktivne postavke ni vjerodajnice za Azure.
- **Ažurirane su zadane verzije ovisnosti SDK-a** i u `11-agentic-protocols/code_samples/requirements-a2a.txt` je dokumentiran neobavezni adapter A2A i SDK.
- **Poslužitelj MCP-a u Lekciji 11 migriran je na API MCP SDK-a 2.x `MCPServer`**, izravni klijent osvježen je za `streamable_http_client`, a skup ovisnosti MCP-a 1.x za demonstraciju Chainlita izdvojen. Primjer protokola prikazuje napredak i prikupljanje podataka bez zastarjelog uzorkovanja koje pokreće poslužitelj ni obavijesti zapisivanja.
- **Ispravljene su upute za autorizaciju testova dima** tako da za identitet radnog opterećenja koriste Foundry Agent Consumer, a ne ulogu Foundry User razvojnog inženjera.

### Provjera valjanosti i ograničenja

- Trenutačni skupovi ovisnosti za korijenski projekt i izdvojeni Chainlit uspješno su razriješeni uz `pip install --dry-run`; objavljeni indeksi paketa potvrdili su da su fiksirane verzije Agent Frameworka, Azurea i MCP-a aktualne.
- Uspješno je prošlo šest testova spremišta događaja MCP-a. Integracijsko pokretanje preko loopbacka na MCP SDK-u 2.3.0 izlistalo je alate, prihvatilo prikupljanje podataka, pokrenulo sva tri alata poslužitelja i primilo povratne pozive napretka; graf paralelnog planiranja putovanja također je prošao na Agent Framework Coreu 1.26.0 s lokalnim testnim agentima.
- Ranijom provjerom uživo obuhvaćeno je deset ključnih bilježnica Python Agent Frameworka i primjeri agenta s promptom i okvira iz Lekcije 02, a uspješno je prošlo pet ciljanih testova autentifikacije. Ta je provjera provedena prije aktualnog osvježavanja ovisnosti i ne potvrđuje da se sve bilježnice uspješno pokreću uz trenutačne fiksirane verzije.
- Neobavezni par paketa A2A prošao je provjere ovisnosti i lokalno stvaranje klijenta. Interoperabilnost udaljenog A2A nije testirana.
- Prijava osobnim računom, izvršavanje hostanog Foundryja, pokretanja bilježnica povezanih s Azureom, tijek rada povezivanja s Bingom u Lekciji 08 i implementacija hostanog agenta nisu testirani uživo; tijek rada u Lekciji 08 isproban je s lokalnim testnim agentima.
- Nisu dodane aktivne postavke ni vjerodajnice projekta, a datoteke prijevoda nisu mijenjane.

## [Objavljeno] — 2026-12-02

### Dodano

- **Pregled vrsta agenata tvrtke Microsoft** u [Lekciji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): usporedne tablice za deklarativne agente i agente prilagođenog pogona za Microsoft 365 Copilot te agente s promptom, glasovnim promptom i hostane agente za Microsoft Foundry; upute za izvršavanje s okvirom Microsoft Copilot (pretpregled); vodič za odabir i tri pitanja za provjeru znanja.
- **Poveznice** iz [Lekcije 01](./01-intro-to-ai-agents/README.md), [Lekcije 14](./14-microsoft-agent-framework/README.md) i [Lekcije 16](./16-deploying-scalable-agents/README.md), uz poveznice na inženjerstvo konteksta i memoriju u Lekcijama 12 i 13.

### Promijenjeno

- **Upute o usluzi u Lekciji 02** sada koriste Microsoft Foundry Agent Service (ranije Azure AI Agent Service), uklanjaju opću tvrdnju da je usluga u javnom pretpregledu, razlikuju skup V2 ovog tečaja od naslijeđenih primjera SDK-a s nitima i izvođenjima te vode na aktualnu dokumentaciju.
- **Upute za hostanje u Lekciji 16** sada razlikuju orkestraciju koju vodi korisnik u hostanom agentu od orkestracije kojom upravlja Foundry u agentu s promptom. Pretpregled okvira Microsoft Copilot ne preporučuje se za produkcijska radna opterećenja.
- **Ispravci prema aktualnim izvorima** uključuju Work IQ Dev Tools kao preporučeni put za profesionalni razvoj za podržane scenarije deklarativnih agenata za Microsoft 365 te mogućnost u Copilot Studiju da se stvori agent s podrškom okvira iz agenta sa standardnim okvirom.

### Napomene i poznata ograničenja

- Deklarativni tijekovi rada Foundryja (pretpregled) povučeni su **1. prosinca 2026.**; pregled upućuje na orkestraciju temeljenu na kodu u Microsoft Agent Frameworku i upute za migraciju.
- Izvori su provjereni **2. prosinca 2026.** Primjeri koda, bilježnice, ovisnosti i CI nisu promijenjeni. Prijevode i prevedene slike Co-op Translator će obraditi nakon spajanja.

## [Objavljeno] — 2026-07-14

Ovo izdanje prebacuje tečaj s dva upravo zastarjela modela, migrira preostale bilježnice lekcija na stabilni API Microsoft Agent Frameworka i provjerava Python bilježnice u odnosu na aktivnu implementaciju Microsoft Foundryja.

### Promijenjeno

- **Uklonjeni su zastarjeli modeli (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** I `gpt-4.1` i `gpt-4.1-mini` sada su zastarjeli (objavljeni datum povlačenja: **14. listopada 2026.**). Sve reference u tečaju (dokumentacija, `.env.example`, Python/.NET bilježnice i primjeri) zamijenjene su nezastarjelim modelom `gpt-5-mini`. Primjer usmjeravanja modela u Lekciji 16 zadržava usporedbu malog i velikog modela uz `gpt-5-nano` (mali) i `gpt-5-mini` (veliki). Datoteke trećih strana koje su uključene u repozitorij ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), povijesni tekst GitHub Modelsa i bilješke o mogućnostima vještine `azure-openai-to-responses` namjerno su ostavljeni nepromijenjeni.
- **Bilježnica za predaju u Lekciji 14 migrirana je na stabilni API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) sada koristi `agent_framework.orchestrations.HandoffBuilder` s `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, strujanjem temeljenim na `event.type` i `FoundryChatClient` (zamjenjujući uklonjene simbole `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` iz verzija prije 1.0).
- **Bilježnica s osobom u petlji u Lekciji 14 migrirana je na stabilni API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) sada se pauzira putem `ctx.request_info(...)` + `@response_handler` (zamjenjujući uklonjene `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), gradi se pomoću `WorkflowBuilder(start_executor=..., output_executors=[...])`, pokreće strukturirani izlaz putem `default_options={"response_format": ...}` i koristi skriptirani odgovor kako bi se bilježnica pokretala bez nadzora (bez blokirajućeg `input()`).
- **Konfiguracija okruženja** ([.env.example](../../.env.example)): nazivi implementacija modela promijenjeni su u `gpt-5-mini`; dodani su `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (usmjeravanje u Lekciji 16) i ranije nedostajući `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (upotreba preglednika u Lekciji 15).
- **Ovisnosti** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` i `agent-framework-openai` fiksirani su na `~=1.10.0` radi dosljednog i provjerenog skupa (verzija 1.11.0 donosi eksperimentalne promjene koje narušavaju kompatibilnost sučelja koja koriste ove lekcije).

### Napomene i poznata ograničenja

- **Provjereno u odnosu na aktivni Microsoft Foundry.** Python bilježnice izvršene su bez sučelja uz `nbconvert` u projektu Microsoft Foundry koji koristi `gpt-5-mini` (i `gpt-5-nano` za usmjeravanje u Lekciji 16). U vlastitom projektu implementirajte ekvivalentne, nezastarjele modele; bilježnice čitaju naziv implementacije iz `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Za neke lekcije i dalje su potrebni dodatni resursi.** Za Lekciju 05 potreban je Azure AI Search; za tijek rada utemeljen na Bingu u Lekciji 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) potrebni su veza s Bingom i hostani alati usluge Microsoft Foundry Agent Service; za Lekciju 13 (Cognee) i Lekciju 17 (Foundry Local) potrebna su njihova vlastita okruženja za izvršavanje.

## [Objavljeno] — 2026-07-13

Ovo izdanje dodaje dvije nove lekcije koje zaokružuju put implementacije — skaliranje agenata do Microsoft Foundryja i svođenje na jednu radnu stanicu — uz cjevovod testova dima, osvježenu navigaciju tečaja, nove vještine za polaznike i ažurirano brendiranje.

### Dodano

- **Lekcija 16 — Implementacija skalabilnih agenata uz Microsoft Foundry.** Nova lekcija [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) i pokretljiva bilježnica [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) za izradu agenta za korisničku podršku spremnog za produkciju (alati, RAG, memorija, usmjeravanje modela, predmemoriranje odgovora, ljudsko odobrenje, evaluacijski prag i praćenje OpenTelemetryjem), s Mermaid dijagramima razvoja/implementacije/izvršavanja, provjerom znanja, zadatkom i izazovom.
- **Lekcija 17 — Izrada lokalnih agenata umjetne inteligencije uz Foundry Local i Qwen.** Nova lekcija [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) i bilježnica [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) za izradu potpuno lokalnog pomoćnika za inženjering (pozivanje funkcija Qwena putem Foundry Local, alati za datoteke u izoliranom okruženju, lokalni RAG s Chroma i neobavezni lokalni MCP), s dijagramima rada samo lokalno / lokalnog RAG-a / pozivanja alata, provjerom znanja, zadatkom i izazovom.
- **Cjevovod testova dima.** Novi tijek rada [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) i katalozi za svaku lekciju u [tests/](./tests/README.md) za agente koji se mogu implementirati u Lekcijama 01, 04, 05 i 16, uz indeksnu datoteku README koja povezuje svaki katalog s njegovom lekcijom i nazivom hostanog agenta. U Lekciji 16 dodan je odjeljak „Provjera implementiranog agenta testovima dima”; u Lekcijama 01/04/05 dodana je neobavezna uputa na testove dima.
- **Vještine za polaznike.** Nove vještine agenata u `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (objedinjuju upute iz Lekcija 16 i 17) i [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (upute za provjeru primjera iz bilježnica u odnosu na aktivno okruženje Microsoft Foundry / Azure OpenAI).
- **Pokretač provjere bilježnica.** Nova skripta [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) koja izvršava svaku Python bilježnicu bez sučelja uz `nbconvert` i ispisuje matricu PASS/FAIL (uz `results.json`). Automatski otkriva korijenski direktorij repozitorija i Python, prema zadanim postavkama isključuje bilježnice koje nisu dio tečaja (`.venv`, `site-packages`, `translations`, imovinu predložaka vještina) i bilježnice `.NET` te podržava `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` i `-Python`.
- **Navigacija tečaja.** Lekcijama 11–15 dodane su poveznice na prethodnu/sljedeću lekciju (ranije su nedostajale) kako bi cijeli tečaj povezivao 00 → 18 u oba smjera.
- **Nove minijature.** Minijature za Lekcije 16 i 17 te osvježena društvena slika repozitorija [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (sada promovira dvije nove lekcije i URL `aka.ms/ai-agents-beginners`).
- **Ovisnosti** ([requirements.txt](../../requirements.txt)): dodani su `foundry-local-sdk` i `chromadb` za Lekciju 17.

### Promijenjeno

- **Tablica lekcija u glavnom [README.md](./README.md)**: Lekcije 16 i 17 sada povezuju sa svojim sadržajem (prije je pisalo „Uskoro”); slika repozitorija ažurirana je na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Lekcije 16 i 17 dodane su u vodič po lekcijama i putove učenja te je dodan odjeljak „Provjera implementiranih agenata testovima dima”.
- **[AGENTS.md](./AGENTS.md)**: ažurirani su broj i opis lekcija (00–18), dodan je odjeljak za provjeru testovima dima te primjeri imenovanja uzoraka za Lekcije 16 i 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: „Prethodna lekcija” sada upućuje na Lekciju 17 (prije je upućivala na Lekciju 15), čime je niz zaokružen.
- **Standardizirane reference na modele koji nisu zastarjeli.** Sve reference na `gpt-4o` / `gpt-4o-mini` u cijelom tečaju (dokumentaciji, `.env.example`, bilježnicama i primjerima za Python/.NET) zamijenjene su s `gpt-4.1-mini` — `gpt-4o` (sve verzije) povlači se 2026. Primjer usmjeravanja modela u lekciji 16 zadržava usporedbu malog/velikog modela s pomoću `gpt-4.1-mini` (mali) i `gpt-4.1` (veliki). Bilježnice za Python sada odabiru model iz varijabli okruženja (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) umjesto da naziv modela bude ugrađen u kod.

### Napomene i poznata ograničenja

- **Autorizacija provjere osnovne funkcionalnosti.** Konfigurirajte Azure OIDC tajne (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) i identitetu radnog opterećenja dodijelite ulogu **Foundry Agent Consumer** za svakog ciljnog agenta ili na razini projekta pri testiranju više agenata. Identitetu tijeka rada nije potrebna razvojna uloga **Foundry User** Pogledajte [tests/README.md](./tests/README.md).
- **Lekcija 17 radi samo lokalno.** Nema krajnju točku Foundry Responses, pa se radnja za provjeru osnovne funkcionalnosti ne primjenjuje; provjerite je pokretanjem bilježnice na svojem računalu.

## [Released] — 2026-07-06

Ovo izdanje prebacuje tečaj na **Azure OpenAI Responses API**, standardizira naziv proizvoda na **Microsoft Foundry** i **Microsoft Agent Framework (MAF)**, ukida GitHub Models, ažurira verzije SDK-a i dodaje novi sadržaj o lokalnim modelima i ugošćivanju drugih okvira na platformi Foundry.

### Dodano

- **Vještina za migraciju** — Instalirana je [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) vještina za agente (iz [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) u `.agents/skills/`, uključujući njezine referentne materijale i skriptu za skeniranje.
- **Foundry Local (pokretanje modela na uređaju)** — Novi odjeljak „Alternativni pružatelj usluga: Foundry Local” u [00-course-setup/README.md](./00-course-setup/README.md) koji obuhvaća instalaciju (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`i povezivanje `FoundryLocalManager` s okvirom Microsoft Agent Framework putem `OpenAIChatClient`.
- **Ugošćivanje agenata LangChain / LangGraph na platformi Microsoft Foundry** — Novi odjeljak u [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) i izvršivi primjer [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) koji upotrebljava `langchain-azure-ai[hosting]` i `ResponsesHostServer` (protokol `/responses` u), na temelju [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Novi odjeljak „Primjer iz stvarnog svijeta: Microsoft Project Opal” u [15-browser-use/README.md](./15-browser-use/README.md) koji prikazuje Opal kao poslovnog agenta za upotrebu računala i povezuje ga s konceptima tečaja (čovjek u petlji, povjerenje/sigurnost, planiranje, vještine).
- **Drugi primjer za Python u lekciji 02** — Dodan je [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (pogledajte „Promijenjeno” — migriran iz prethodne bilježnice Semantic Kernel) i povezan u datoteci README lekcije.
- **Modeli i pružatelji usluga** odjeljak dodan u [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Promijenjeno

- **Chat Completions → Responses API (Python).** Primjeri koji su izravno pozivali model prebačeni su s Chat Completions na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), uz upotrebu klijenta `OpenAI` sa stabilnom krajnjom točkom Azure OpenAI `/openai/v1/` krajnjom točkom (bez `api_version`). Obuhvaćeni primjeri uključuju:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — cjeloviti vodič za pozivanje funkcija (shema alata prilagođena je ravnom formatu Responses, rezultati alata vraćaju se kao `function_call_output`, `max_output_tokens`, itd.).
- **GitHub Models → Azure OpenAI.** GitHub Models je zastario (povlači se **u srpnju 2026.**) i ne podržava Responses API. Sve putanje koda za GitHub Models prebačene su na Azure OpenAI / Microsoft Foundry u primjerima za Python i .NET:
  - Python: bilježnice tijeka rada u lekciji 08 (`01`–`03`), lekcija 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + pripadajuća dokumentacija `.md` i bilježnice tijeka rada za dotNET u lekciji 08/`.md` (`01`–`03`) sada upotrebljavaju `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` s `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Prethodni `02-semantic-kernel.ipynb` prepisan je za upotrebu okvira Microsoft Agent Framework s Azure OpenAI (Responses API) i preimenovan u `02-python-agent-framework-azure-openai.ipynb`.
- **Standardizirano na `FoundryChatClient` + `as_agent`.** Kod u datotekama README i bilježnicama koji se pozivao na `AzureAIProjectAgentProvider` standardiziran je prema kanonskom obrascu koji se upotrebljava u lekciji 01 i vlastitim primjerima okvira: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` s `provider.as_agent(...)`. Ažurirano u datotekama README i bilježnicama lekcija 02–14 (npr. memorija u lekciji 13, sve bilježnice lekcije 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nazivi proizvoda.** Preimenovano u cijelom sadržaju na engleskom jeziku:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Nepromijenjeno: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” i nazivi varijabli okruženja.)
- **Ovisnosti** ([requirements.txt](../../requirements.txt)):
  - Fiksirana verzija za `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fiksirana verzija za `openai>=1.108.1` (minimalna verzija za Responses API).
  - Uklonjen `azure-ai-inference` (upotrebljavao se samo u migriranim primjerima za GitHub Models).
- **Konfiguracija okruženja** ([.env.example](../../.env.example)): uklonjene varijable za GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); dodani `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`i neobavezni `AZURE_OPENAI_API_KEY`; naziv ažuriran na Microsoft Foundry.
- **Dokumentacija** — Ažurirane datoteke [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)i [STUDY_GUIDE.md](./STUDY_GUIDE.md) radi navedenih promjena (postavljanje varijabli okruženja, isječak za provjeru, smjernice za pružatelje usluga, nazivi).

### Uklonjeno

- Koraci za početak rada s GitHub Models i varijable okruženja iz dokumentacije za postavljanje (zamijenjeno s Azure OpenAI / Microsoft Foundry).

### Sigurnost / Privatnost (čišćenje za javnu objavu)

- Uklonjeni su izlazi izvršavanja Jupyter bilježnica koji su otkrivali stvarni **ID pretplate za Azure**, nazive grupe resursa / resursa i ID veze za Bing te razvojne **lokalne putanje datoteka i korisnička imena**, u:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Provjereno je da u praćenom sadržaju na engleskom jeziku nisu ostali API ključevi, tokeni, ID-ovi pretplata ni osobne putanje (preostale reference na `GITHUB_TOKEN` odnose se na token GitHub Actions u tijekovima rada i PAT poslužitelja GitHub MCP u postavkama lekcije 11 — oba su legitimna i nisu povezana s GitHub Models).

### Napomene i poznata ograničenja

- **Nije izvršeno/kompilirano.** Ovo su obrazovni primjeri ažurirani radi ispravnosti API-ja/naziva; nisu pokrenuti na stvarnim resursima Azurea, a primjeri za .NET nisu kompilirani u ovom okruženju. Provjerite ih na vlastitoj implementaciji Microsoft Foundry / Azure OpenAI.
- **Implementacija modela mora podržavati Responses API.** Upotrijebite implementaciju kao što je `gpt-4.1-mini`, `gpt-4.1`ili model `gpt-5.x` . Stariji modeli podržavaju osnovne funkcije Responses, ali ne sve značajke.
- **Verzija okvira za agente.** Primjeri su namijenjeni najnovijem MAF-u (`>=1.10.0`). Kanonski poziv za stvaranje agenta je `client.as_agent(...)`; API-ji su provjereni prema objavljenoj dokumentaciji okvira i instaliranoj međuverziji. Ako fiksirate drugu verziju, provjerite dostupnost metoda (`as_agent` nasuprot `create_agent`).
- **Bilježnica tijeka rada 04 u lekciji 08** namjerno zadržava `AzureAIAgentClient` (iz `agent-framework-azure-ai`) jer upotrebljava alate ugošćene u Microsoft Foundry Agent Service (utemeljenje pomoću Binga, interpreter koda); već se temelji na Responses.
- **.NET zadana implementacija.** Dva primjera tijeka rada za dotNET u lekciji 08 prethodno su imala određeni model ugrađen u kod; sada je zadano `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ako se primjer oslanja na multimodalni/vizualni ulaz, postavite `AZURE_OPENAI_DEPLOYMENT` na odgovarajući model.
- **Foundry Local** pruža krajnju točku kompatibilnu s OpenAI-jem za **Chat Completions** i namijenjen je lokalnom razvoju; za potpuni skup značajki Responses API-ja upotrijebite Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->