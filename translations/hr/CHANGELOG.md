# Dnevnik promjena

Sve značajne promjene za **AI Agents for Beginners** tečaj zabilježene su u ovoj datoteci.

## [Released] — 2026-12-07

### Dodano

- **Upute za prijavu na Azure osobnim računom** u [Course Setup](./00-course-setup/README.md), uključujući odabir klijenta, neobavezno fiksiranje klijenta, pristup projektu Foundry, provjeru postavljanja i otklanjanje poteškoća s provjerom autentičnosti.
- **Primjeri agenta za upite Foundry i Copilot harness koji se mogu pokrenuti** u Lekciji 02, uz smjernice za usporedbu agenata s upitima, hostiranih agenata i drugih vrsta agenata tvrtke Microsoft.
- **Neobavezne udaljene A2A ovisnosti** u [Lekciji 11](./11-agentic-protocols/README.md), odvojene od zadane instalacije tečaja jer bilježnica tijeka rada prikazuje suradnju unutar procesa.
- **Ispravljen je primjer istodobnog planiranja putovanja u Lekciji 08** tako da planer radi neovisno, svaki se odgovor u toku označava ID-om izvršitelja, a vodič odgovara grafu paralelnog grananja u bilježnici i objašnjava kada upotrijebiti sekvencijalnu ovisnost.

### Promijenjeno

- **Osvježeni pregled tečaja i smjernice za učenje** u glavnom README-ju i dokumentu [Study Guide](./STUDY_GUIDE.md), uz pojašnjenje putova za Foundry, izravni Azure OpenAI i lokalne pružatelje te poveznice na preduvjete za lekcije.
- **Standardizirana je provjera autentičnosti za bilježnice Python Agent Frameworka koje koriste Foundry** na vjerodajnice Azure CLI-ja s neobaveznim određivanjem klijenta i korisnim provjerama prije pokretanja. Nisu uključene aktivne postavke ni vjerodajnice za Azure.
- **Ažurirani su zadani prikvačeni paketi SDK-a** a neobavezni adapter i SDK za A2A zasebno su dokumentirani u `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Poslužitelj MCP-a u Lekciji 11 prebačen je na MCP SDK 2.x `MCPServer` API**, i ažuriran je njegov izravni klijent za `streamable_http_client`, a skup ovisnosti MCP-a 1.x za demonstraciju Chainlita izoliran je. Primjer protokola prikazuje napredak i traženje dodatnih informacija bez zastarjelog uzorkovanja koje pokreće poslužitelj ili obavijesti zapisivanja u zapisnik.
- **Ispravljene su smjernice za autorizaciju testova rada** tako da identitet radnog opterećenja koristi Foundry Agent Consumer umjesto uloge Foundry User razvojnog inženjera.

### Provjera valjanosti i ograničenja

- Trenutačni korijenski skup ovisnosti i izolirani skup za Chainlit uspješno su razriješeni s `pip install --dry-run`; indeksi objavljenih paketa potvrdili su da su prikvačene verzije Agent Frameworka, Azurea i MCP-a aktualne.
- Prošlo je šest testova pohrane događaja MCP-a. Integracijsko pokretanje preko povratne petlje s MCP SDK-om 2.3.0 izlistalo je alate, prihvatilo traženje dodatnih informacija, pokrenulo sva tri poslužiteljska alata i primilo povratne pozive o napretku; graf istodobnog planiranja putovanja prošao je i na Agent Framework Coreu 1.26.0 uz lokalne testne agente.
- Ranija provjera valjanosti uživo obuhvatila je deset osnovnih bilježnica Python Agent Frameworka te primjere agenta za upite i harness iz Lekcije 02, a prošlo je i pet ciljanih testova provjere autentičnosti. Prethodi trenutačnom osvježavanju ovisnosti i ne dokazuje da sve bilježnice prolaze s trenutačno prikvačenim verzijama.
- Neobavezni par paketa A2A prošao je provjere ovisnosti i izradu lokalnog klijenta. Interoperabilnost udaljenog A2A sustava nije testirana.
- Prijava osobnim računom, izvršavanje hostiranog Foundryja, pokretanje bilježnica uz Azure, tijek rada Bing veze u Lekciji 08 i implementacija hostiranog agenta nisu testirani uživo; tijek rada u Lekciji 08 isproban je s lokalnim testnim agentima.
- Nisu dodane aktivne postavke ni vjerodajnice projekta, a datoteke prijevoda nisu mijenjane.

## [Released] — 2026-12-02

### Dodano

- **Pregled vrsta agenata tvrtke Microsoft** u [Lekciji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): usporedne tablice za deklarativne agente Microsoft 365 Copilota/s prilagođenim mehanizmom te agente Microsoft Foundry s upitima, glasovnim upitima i hostirane agente; pregled Microsoft Copilot harness (pregleda) smjernice za vrijeme izvođenja; vodič za odabir i tri pitanja za provjeru znanja.
- **Unakrsne poveznice** između [Lekcije 01](./01-intro-to-ai-agents/README.md), [Lekcije 14](./14-microsoft-agent-framework/README.md), i [Lekcije 16](./16-deploying-scalable-agents/README.md), uz poveznice na inženjerstvo konteksta i memoriju u Lekcijama 12 i 13.

### Promijenjeno

- **Smjernice za usluge u Lekciji 02** sada koriste Microsoft Foundry Agent Service (ranije Azure AI Agent Service), uklanjaju opću tvrdnju o javnom pretpregledu, razlikuju skup V2 ovog tečaja od primjera SDK-a za zastarjele dretve/pokretanja i povezuju s aktualnom dokumentacijom.
- **Smjernice za hosting u Lekciji 16** sada razlikuju upravljanje orkestracijom u hostiranom agentu od orkestracije kojom upravlja Foundry u agentu s upitima. Pretpregled Microsoft Copilot harness ne preporučuje se za produkcijska radna opterećenja.
- **Ispravci prema aktualnim izvorima** uključuju Work IQ Dev Tools kao preporučeni put za profesionalno pisanje koda u podržanim scenarijima deklarativnih agenata Microsoft 365 te mogućnost u Copilot Studiju da se stvori agent koji koristi harness iz agenta sa standardnim harnessom.

### Napomene i poznata ograničenja

- Deklarativni tijekovi rada Foundryja (pretpregleda) ukinuti su **1. prosinca 2026.**; pregled upućuje na orkestraciju utemeljenu na kodu Microsoft Agent Frameworka i smjernice za migraciju.
- Izvori provjereni **2. prosinca 2026.**. Primjeri koda, bilježnice, ovisnosti i CI nisu mijenjani. Prijevodi i prevedene slike prepušteni su alatu Co-op Translator nakon spajanja.

## [Released] — 2026-07-14

Ovo izdanje prebacuje tečaj s dva novozastarjela modela, migrira preostale bilježnice Lekcija na stabilni API Microsoft Agent Frameworka i provjerava valjanost Python bilježnica u aktivnoj implementaciji Microsoft Foundryja.

### Promijenjeno

- **Uklonjeni zastarjeli modeli (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Oba `gpt-4.1` i `gpt-4.1-mini` sada su zastarjela (objavljeni datum povlačenja **14. listopada 2026.**). Zamijenjena je svaka referenca u tečaju (dokumentaciji, `.env.example`, bilježnicama i primjerima za Python/.NET) nezastarjelim `gpt-5-mini`. Primjer usmjeravanja modela u Lekciji 16 zadržava malu/i veliku usporedbu uz korištenje `gpt-5-nano` (malog) i `gpt-5-mini` (velikog). Datoteke trećih strana uključene u repozitorij ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), povijesni tekst GitHub Modelsa i `azure-openai-to-responses` napomene o mogućnostima vještine namjerno su ostavljeni neizmijenjeni.
- **Bilježnica za predaju u Lekciji 14 migrirana je na stabilni API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) sada koristi `agent_framework.orchestrations.HandoffBuilder` s `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`strujanjem koje se temelji na, a `FoundryChatClient` (zamjenjujući uklonjene elemente `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` iz verzija prije 1.0).
- **Bilježnica s ljudskom intervencijom u Lekciji 14 migrirana je na stabilni API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) sada pauzira putem `ctx.request_info(...)` + `@response_handler` (zamjenjujući uklonjeni `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), gradi se pomoću `WorkflowBuilder(start_executor=..., output_executors=[...])`, usmjerava strukturirani izlaz kroz `default_options={"response_format": ...}`, a odgovor se unosi skriptom kako bi se bilježnica pokrenula bez nadzora (bez blokiranja `input()`).
- **Konfiguracija okruženja** ([.env.example](../../.env.example)): promijenjeni su nazivi implementacija modela u `gpt-5-mini`; dodani su `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (usmjeravanje u Lekciji 16) i prethodno nedostajući `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (korištenje preglednika u Lekciji 15).
- **Ovisnosti** ([requirements.txt](../../requirements.txt)): prikvačen `agent-framework`, `agent-framework-foundry`, a `agent-framework-openai` na `~=1.10.0` radi dosljednog skupa čija je valjanost provjerena (verzija 1.11.0 donosi eksperimentalne promjene koje narušavaju kompatibilnost na površinama koje ove lekcije koriste).

### Napomene i poznata ograničenja

- **Provjereno u aktivnom okruženju Microsoft Foundry.** Python bilježnice pokrenute su bez sučelja pomoću `nbconvert` u projektu Microsoft Foundry koji koristi `gpt-5-mini` (i `gpt-5-nano` za usmjeravanje u Lekciji 16). U vlastitom projektu implementirajte ekvivalentne nezastarjele modele; bilježnice čitaju naziv implementacije iz `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Za neke lekcije i dalje su potrebni dodatni resursi.** Za Lekciju 05 potreban je Azure AI Search; tijeku rada Bing Grounding u Lekciji 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) potrebni su Bingova veza i hostirani alati usluge Microsoft Foundry Agent Service; za Lekciju 13 (Cognee) i Lekciju 17 (Foundry Local) potrebna su vlastita okruženja za izvršavanje.

## [Released] — 2026-07-13

Ovo izdanje dodaje dvije nove lekcije koje upotpunjuju put implementacije — skaliranje agenata do Microsoft Foundryja i svođenje na jedno radno računalo — kao i cjevovod za testove rada, osvježenu navigaciju tečaja, nove vještine za polaznike i ažurirano vizualno oblikovanje.

### Dodano

- **Lekcija 16 — Implementacija skalabilnih agenata uz Microsoft Foundry.** Nova lekcija [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) i bilježnica koja se može pokrenuti [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) za izradu produkcijskog agenta za korisničku podršku (s alatima, RAG-om, memorijom, usmjeravanjem modela, predmemoriranjem odgovora, ljudskim odobrenjem, evaluacijskim vratima i praćenjem OpenTelemetryja), uz dijagrame Mermaid za razvojno okruženje/implementaciju/i vrijeme izvođenja, provjeru znanja, zadatak i izazov.
- **Lekcija 17 — Izrada lokalnih agenata umjetne inteligencije uz Foundry Local i Qwen.** Nova lekcija [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) i bilježnica [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) za izradu inženjerskog asistenta koji se u potpunosti izvodi na uređaju (s pozivanjem funkcija Qwena putem Foundry Local, izoliranim alatima za datoteke, lokalnim RAG-om uz Chroma i neobaveznim lokalnim MCP-om), uz dijagrame samo za lokalni rad / lokalni RAG / i pozivanje alata, provjeru znanja, zadatak i izazov.
- **Cjevovod za testove rada.** Novi tijek rada [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) u [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) te katalozi za pojedinačne lekcije pod [tests/](./tests/README.md) za agente koji se mogu implementirati u Lekcijama 01, 04, 05 i 16, s indeksnim README-jem koji povezuje svaki katalog s njegovom lekcijom i nazivom hostiranog agenta. U Lekciju 16 dodan je odjeljak „Provjera valjanosti implementiranog agenta testovima rada”; Lekcije 01/04/i 05 dobivaju neobaveznu poveznicu na testove rada.
- **Vještine za polaznike.** Nove vještine agenata pod `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (obuhvaćaju upute iz Lekcija 16 i 17), a [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (opisuje kako provjeriti valjanost primjera iz bilježnica u aktivnom okruženju Microsoft Foundry / i postavljanja Azure OpenAI).
- **Pokretač za provjeru valjanosti bilježnica.** Nova skripta [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) koja izvršava svaku Python bilježnicu bez sučelja pomoću `nbconvert` i ispisuje matricu PROLAZ/PAD (te `results.json`). Automatski otkriva korijenski direktorij repozitorija i Python, prema zadanim postavkama izuzima bilježnice koje nisu dio tečaja (`.venv`, `site-packages`, `translations`, predloške resursa za vještine) i `.NET` bilježnice te podržava `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, kao i `-Python`.
- **Navigacija tečaja.** Dodane su poveznice na prethodnu/i sljedeću lekciju za Lekcije 11–15 (koje su prethodno nedostajale) tako da se cijeli tečaj povezuje od 00 do 18 u oba smjera.
- **Nove minijature.** Minijature za Lekcije 16 i 17 te osvježena društvena slika repozitorija [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (sada promovira dvije nove lekcije i `aka.ms/ai-agents-beginners` URL).
- **Ovisnosti** ([requirements.txt](../../requirements.txt)): dodani su `foundry-local-sdk` i `chromadb` za Lekciju 17.

### Promijenjeno

- **Glavni [README.md](./README.md)** tablica lekcija: Lekcije 16 i 17 sada vode na svoje sadržaje (prethodno označene kao „Uskoro”); ažurirana je slika repozitorija na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: dodane su Lekcije 16 i 17 u vodič po lekcijama i putove učenja te odjeljak „Provjera valjanosti implementiranih agenata testovima rada”.
- **[AGENTS.md](./AGENTS.md)**: ažuriran je broj lekcija/i opis (00–18), dodan je odjeljak za provjeru valjanosti testiranjem rada te primjeri imenovanja uzoraka za Lekcije 16/i 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "„Prethodna lekcija” sada upućuje na Lekciju 17 (umjesto na Lekciju 15), čime je lanac zatvoren.
- **Standardizirane su reference na modele koji nisu zastarjeli.** Zamijenjene su sve `gpt-4o` / `gpt-4o-mini` reference u cijelom tečaju (dokumentaciji, `.env.example`, Python/.NET bilježnicama i primjerima) s `gpt-4.1-mini` — `gpt-4o` (svim verzijama) povlači se 2026. Primjer usmjeravanja modela u lekciji 16 zadržava malen/i velik kontrast pomoću `gpt-4.1-mini` (malog) i `gpt-4.1` (velikog). Python bilježnice sada odabiru model iz varijabli okruženja (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) umjesto da naziv modela bude izravno upisan u kod.

### Napomene i poznata ograničenja

- **Test autorizacije.** Konfigurirajte tajne za Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) i dodijelite identitetu radnog opterećenja ulogu **Foundry Agent Consumer** za svakog ciljnog agenta ili na razini projekta pri testiranju više agenata. Identitetu tijeka rada nije potrebna uloga **Foundry User** . Pogledajte [testni/README.md](./tests/README.md).
- **Lekcija 17 dostupna je samo lokalno.** Nema krajnju točku Foundry Responses pa se radnja testiranja autorizacije ne primjenjuje; provjerite je tako da pokrenete bilježnicu na svojoj radnoj stanici.

## [Released] — 2026-07-06

Ovim se izdanjem tečaj prebacuje na **Azure OpenAI Responses API**, standardiziraju se nazivi proizvoda prema **Microsoft Foundry** i **Microsoft Agent Framework (MAF)**, ukida se GitHub Models, ažuriraju se verzije SDK-a i dodaje se novi sadržaj o lokalnim modelima i hostanju drugih okvira na Foundryju.

### Dodano

- **Vještina za migraciju** — Instalirana je [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) vještina agenta (iz [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) u `.agents/skills/`, uključujući njezine reference i skriptu za skeniranje.
- **Foundry Local (pokretanje modela na uređaju)** — Novi odjeljak „Alternativni davatelj: Foundry Local” u [00-course-setup/README.md](./00-course-setup/README.md) s uputama za instalaciju (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`te povezivanje `FoundryLocalManager` s Microsoft Agent Frameworkom putem `OpenAIChatClient`.
- **Hostanje LangChain / agenata LangGraph na Microsoft Foundryju** — Novi odjeljak u [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) uz primjer koji se može pokrenuti [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) koji upotrebljava `langchain-azure-ai[hosting]` i `ResponsesHostServer` (protokol `/responses` protokol), na temelju [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Novi odjeljak „Primjer iz stvarnog svijeta: Microsoft Project Opal” u [15-browser-use/README.md](./15-browser-use/README.md) koji Opal predstavlja kao korporacijskog agenta za upravljanje računalom i povezuje ga s konceptima tečaja (čovjeka u petlji, povjerenje/sigurnost, planiranje, vještine).
- **Drugi Python primjer za lekciju 02** — Dodan je [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (pogledajte odjeljak „Promijenjeno” — migriran iz prethodne bilježnice Semantic Kernel) i povezan u README-u lekcije.
- **Modeli i davatelji** odjeljak dodan u [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Promijenjeno

- **Chat Completions → Responses API (Python).** Primjeri koji su izravno pozivali model prebačeni su s Chat Completions API-ja na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), uz upotrebu klijenta `OpenAI` za stabilnu krajnju točku Azure OpenAI `/openai/v1/` krajnja točka (nema `api_version`). Obuhvaćeni su, među ostalima, sljedeći primjeri:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — cjelovit vodič za pozivanje funkcija (shema alata prilagođena je formatu Responses, rezultati alata vraćaju se kao `function_call_output`, `max_output_tokens`, itd.).
- **GitHub Models → Azure OpenAI.** GitHub Models je zastario (povlači se u **srpnju 2026.**) i ne podržava Responses API. Sve putanje koda za GitHub Models prebačene su na Azure OpenAI / Microsoft Foundry u Python i .NET primjerima:
  - Python: bilježnice tijekova rada lekcije 08 (`01`–`03`), lekcija 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + popratna `.md` dokumentacija i .NET bilježnice tijekova rada lekcije 08/`.md` (`01`–`03`) sada upotrebljavaju `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` s `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Prethodni `02-semantic-kernel.ipynb` prerađen je tako da upotrebljava Microsoft Agent Framework s Azure OpenAI (Responses API-jem) i preimenovan je u `02-python-agent-framework-azure-openai.ipynb`.
- **Standardizirano prema `FoundryChatClient` + `as_agent`.** README i kod bilježnica koji su upućivali na `AzureAIProjectAgentProvider` standardizirani su prema kanonskom obrascu iz lekcije 01 i vlastitih primjera okvira: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` s `provider.as_agent(...)`. Ažurirano u README datotekama i bilježnicama lekcija 02–14 (npr. memorija u lekciji 13, sve bilježnice lekcije 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nazivi proizvoda.** Preimenovano u cijelom sadržaju na engleskom jeziku:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Neizmijenjeno: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” i nazivi varijabli okruženja.)
- **Ovisnosti** ([requirements.txt](../../requirements.txt)):
  - Verzija je fiksirana `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Verzija je fiksirana `openai>=1.108.1` (na minimalnu verziju potrebnu za Responses API).
  - Uklonjen `azure-ai-inference` (upotrebljavao se samo u migriranim primjerima za GitHub Models).
- **Konfiguracija okruženja** ([.env.example](../../.env.example)): uklonjene su varijable za GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); dodani su `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, i neobavezni `AZURE_OPENAI_API_KEY`; nazivi su ažurirani prema Microsoft Foundryju.
- **Dokumentacija** — Ažurirani su [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), i [STUDY_GUIDE.md](./STUDY_GUIDE.md) za prethodno navedeno (varijable okruženja za postavljanje, isječak za provjeru, upute za davatelje i nazivi).

### Uklonjeno

- Koraci za uvođenje u GitHub Models i varijable okruženja iz dokumentacije za postavljanje (zamijenjeno Azure OpenAIjem / Microsoft Foundryjem).

### Sigurnost / Privatnost (čišćenje sadržaja za javno dijeljenje)

- Uklonjeni su izlazni rezultati izvršavanja iz bilježnica Jupyter koji su otkrivali stvarni **ID pretplate na Azure**, grupe resursa / nazive resursa i ID veze za Bing, kao i lokalne **putanje datoteka i korisnička imena razvojnog programera**, u:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Provjereno je da u praćenom sadržaju na engleskom jeziku više nema API ključeva, tokena, ID-jeva pretplata ni osobnih putanja (jedine preostale `GITHUB_TOKEN` reference odnose se na token GitHub Actionsa u tijekovima rada i PAT poslužitelja GitHub MCP u postavljanju lekcije 11 — oboje je legitimno i nepovezano s GitHub Modelsom).

### Napomene i poznata ograničenja

- **Nije izvršeno/niti prevedeno.** Ovo su obrazovni primjeri ažurirani radi ispravnosti API-ja/i naziva; nisu pokrenuti na aktivnim resursima Azurea, a primjeri za .NET nisu prevedeni u ovom okruženju. Provjerite ih prema vlastitoj implementaciji servisa Microsoft Foundry / Azure OpenAI.
- **Implementacija modela mora podržavati Responses API.** Upotrijebite implementaciju kao što je `gpt-4.1-mini`, `gpt-4.1`, ili neki `gpt-5.x` model. Stariji modeli podržavaju osnovne funkcije Responses API-ja, ali ne i sve značajke.
- **Verzija okvira za agente.** Primjeri ciljaju najnoviju verziju MAF-a (`>=1.10.0`). Kanonski poziv za stvaranje agenta glasi `client.as_agent(...)`; API-ji su provjereni prema objavljenoj dokumentaciji okvira i instaliranoj verziji. Ako upotrebljavate drugu verziju, provjerite dostupnost metoda (`as_agent` u odnosu na `create_agent`).
- **Bilježnica tijeka rada 04 lekcije 08** namjerno zadržava `AzureAIAgentClient` (od `agent-framework-azure-ai`) jer upotrebljava hostane alate servisa Microsoft Foundry Agent Service (utemeljenje na Bingu, tumač koda); već se temelji na Responses API-ju.
- **.Zadana implementacija za .NET.** Dva primjera tijeka rada za .NET iz lekcije 08 prethodno su izravno navodila određeni model; sada je zadana vrijednost `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ako se u primjeru upotrebljava višemodalni unos/vida, postavite `AZURE_OPENAI_DEPLOYMENT` na odgovarajući model.
- **Foundry Local** izlaže krajnju točku kompatibilnu s OpenAI API-jem za **Chat Completions** i namijenjen je lokalnom razvoju; za puni skup značajki Responses API-ja upotrijebite Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->