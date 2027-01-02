# Dnevnik sprememb

Vse pomembne spremembe tečaja **AI Agents for Beginners** so dokumentirane v tej datoteki.

## [Released] — 2026-12-07

### Dodano

- **Navodila za prijavo v Azure z osebnim računom** v [Course Setup](./00-course-setup/README.md), vključno z izbiro najemnika, neobvezno določitvijo najemnika, dostopom do projekta Foundry, preverjanjem nastavitve in odpravljanjem težav pri preverjanju pristnosti.
- **Primeri izvajanja agenta s pozivom Foundry in ogrodja Copilot** v lekciji 02, skupaj z navodili za primerjavo agentov s pozivi, gostovanih agentov in drugih vrst Microsoftovih agentov.
- **Neobvezne oddaljene odvisnosti A2A** v [lekciji 11](./11-agentic-protocols/README.md), ločene od privzete namestitve tečaja, ker zvezek poteka dela prikazuje sodelovanje znotraj procesa.
- **Popravljen primer vzporednega načrtovanja potovanja v lekciji 08** tako da načrtovalnik deluje neodvisno, je vsak pretočni odgovor označen z ID-jem izvajalnika, vodnik pa se ujema z grafom razvejanja zvezka in pojasnjuje, kdaj uporabiti zaporedno odvisnost.

### Spremenjeno

- **Posodobljen pregled tečaja in učna navodila** v glavnem README ter v [Study Guide](./STUDY_GUIDE.md), z dodatnimi pojasnili glede možnosti Foundry, neposrednega Azure OpenAI in lokalnih ponudnikov ter povezavami do predpogojev za lekcije.
- **Poenoteno preverjanje pristnosti za zvezke Python Agent Framework, ki uporabljajo Foundry** z uporabo poverilnic Azure CLI, z možnostjo določitve najemnika in uporabnimi preverjanji pred zagonom. Nastavitve Azure v živo in poverilnice niso vključene.
- **Posodobljene privzete pripete različice odvisnosti SDK** ter ločeno dokumentirana neobvezna prilagojevalnik A2A in SDK v `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Strežnik MCP v lekciji 11 je bil preseljen na MCP SDK 2.x `MCPServer` API**, osvežen njegov neposredni odjemalec za `streamable_http_client`, odvisnosti MCP 1.x v predstavitvi Chainlit pa so bile ločene. Vzorec protokola prikazuje obvestila o napredku in pridobivanje podatkov, ne da bi uporabljal zastarelo vzorčenje ali beleženje, ki ga sproži strežnik.
- **Popravljena navodila za pooblastitev preizkusa delovanja** tako da za identiteto delovne obremenitve uporabljajo vlogo Foundry Agent Consumer namesto razvijalčeve vloge Foundry User.

### Preverjanje in omejitve

- Trenutni korenski nabor odvisnosti in ločeni nabor odvisnosti Chainlit sta bila uspešno razrešena z `pip install --dry-run`; indeksi objavljenih paketov so potrdili, da so pripete različice Agent Framework, Azure in MCP aktualne.
- Šest preizkusov shrambe dogodkov MCP je bilo uspešnih. Integracijski preizkus prek zanke na MCP SDK 2.3.0 je prikazal orodja, sprejel pridobivanje podatkov, zagnal vsa tri strežniška orodja in prejel povratne klice o napredku; vzporedni graf potovanja je uspešno prestal tudi preizkus z lokalnimi testnimi agenti v Agent Framework Core 1.26.0.
- Prejšnje preverjanje v živo je zajelo deset osrednjih zvezkov Python Agent Framework ter primere agenta s pozivom in ogrodja v lekciji 02; uspešnih je bilo tudi pet ciljno usmerjenih preizkusov preverjanja pristnosti. Preverjanje je bilo izvedeno pred trenutno posodobitvijo odvisnosti in ne dokazuje, da vsi zvezki delujejo s trenutnimi pripetimi različicami.
- Izbirni par paketov A2A je uspešno prestal preverjanje odvisnosti in lokalno ustvarjanje odjemalca. Združljivost oddaljene interoperabilnosti A2A ni bila preizkušena.
- Prijava z osebnim računom, izvajanje gostovanega Foundry, izvajanje zvezkov, ki uporabljajo Azure, potek dela povezave Bing v lekciji 08 in uvedba gostovanega agenta niso bili preizkušeni v živo; potek dela v lekciji 08 je bil preizkušen z lokalnimi testnimi agenti.
- Nastavitve projekta v živo in poverilnice niso bile dodane, prevajalske datoteke pa niso bile spremenjene.

## [Released] — 2026-12-02

### Dodano

- **Pregled Microsoftovih vrst agentov** v [lekciji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): primerjalne tabele za deklarativne agente Microsoft 365 Copilot/z mehanizmom po meri ter agente Microsoft Foundry s pozivom, glasovnim pozivom in gostovanjem; ogrodje Microsoft Copilot (predogled) navodila za izvajalno okolje; vodnik za izbiro in tri vprašanja za preverjanje znanja.
- **Navzkrižne povezave** iz [lekcije 01](./01-intro-to-ai-agents/README.md), [lekcije 14](./14-microsoft-agent-framework/README.md), in [lekcije 16](./16-deploying-scalable-agents/README.md), ter povezave do konstruiranja konteksta in pomnilnika v lekcijah 12 in 13.

### Spremenjeno

- **Navodila za storitve v lekciji 02** zdaj uporabljajo Microsoft Foundry Agent Service (prej Azure AI Agent Service), odstranijo splošno trditev o javnem predogledu, razlikujejo sklad V2 v tečaju od primerov SDK za starejše niti/in izvajanja ter povezujejo do aktualne dokumentacije.
- **Navodila za gostovanje v lekciji 16** zdaj razlikujejo med upravljanjem orkestracije v gostovanem agentu in orkestracijo, ki jo upravlja Foundry v agentu s pozivom. Predogled ogrodja Microsoft Copilot ni priporočen za produkcijske delovne obremenitve.
- **Popravki na podlagi aktualnih virov** vključujejo Work IQ Dev Tools kot priporočeno profesionalno kodno pot za podprte scenarije deklarativnih agentov Microsoft 365 ter možnost Copilot Studio, da iz agenta s standardnim ogrodjem ustvari agenta, ki uporablja ogrodje.

### Opombe in znane omejitve

- Deklarativni poteki dela Foundry v (predogledu) so bili umaknjeni **1. decembra 2026**; ; pregled zdaj usmerja k orkestraciji na podlagi kode z Microsoft Agent Framework in navodilom za selitev.
- Viri preverjeni **2. decembra 2026**. Vzorci kode, zvezki, odvisnosti in CI so nespremenjeni. Prevajanje in prevedene slike po združitvi prepustimo orodju Co-op Translator.

## [Released] — 2026-07-14

Ta izdaja opušča dva na novo zastarela modela, preostale zvezke lekcij seli na stabilni API Microsoft Agent Framework ter preverja zvezke Python glede na aktivno uvedbo Microsoft Foundry.

### Spremenjeno

- **Opuščena uporaba zastarelih modelov (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Oba `gpt-4.1` in `gpt-4.1-mini` sta zdaj zastarela (objavljeni datum ukinitve **14. oktober 2026**). Zamenjane so vse omembe v tečaju (dokumentacija, `.env.example`, zvezki Python/in primeri .NET) z nezastarelim `gpt-5-mini`. Primer usmerjanja modelov v lekciji 16 ohranja majhno/in veliko primerjavo z uporabo `gpt-5-nano` (majhnega) in `gpt-5-mini` (velikega). Datoteke zunanjih ponudnikov ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), zgodovinsko besedilo GitHub Models in `azure-openai-to-responses` opombe o zmožnostih spretnosti so bile namenoma nespremenjene.
- **Zvezek za predajo v lekciji 14 je preseljen na stabilni API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) zdaj uporablja `agent_framework.orchestrations.HandoffBuilder` s pretakanjem na osnovi `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`in `FoundryChatClient` (zamenjuje odstranjene simbole iz različic pred 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simbolov).
- **Zvezek za človeško posredovanje v lekciji 14 je preseljen na stabilni API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) zdaj začasno ustavi izvajanje prek `ctx.request_info(...)` + `@response_handler` (in nadomešča odstranjeno `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), gradi z uporabo `WorkflowBuilder(start_executor=..., output_executors=[...])`, vodi strukturirani izhod prek `default_options={"response_format": ...}`ter uporablja skriptiran odgovor, da se zvezek izvede brez nadzora (brez blokiranja `input()`).
- **Konfiguracija okolja** ([.env.example](../../.env.example)): imena uvedb modelov so bila zamenjana z `gpt-5-mini`; dodano `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (usmerjanje v lekciji 16) in prej manjkajoči `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (uporabi brskalnika v lekciji 15).
- **Odvisnosti** ([requirements.txt](../../requirements.txt)): pripeto `agent-framework`, `agent-framework-foundry`, in `agent-framework-openai` na `~=1.10.0` za notranje usklajen in preverjen nabor (1.11.0 prinaša eksperimentalne nezdružljive spremembe v površinah, ki jih uporabljajo te lekcije).

### Opombe in znane omejitve

- **Preverjeno z aktivnim Microsoft Foundry.** Zvezki Python so bili izvedeni brez uporabniškega vmesnika z `nbconvert` v projektu Microsoft Foundry, pri čemer sta bila uporabljena `gpt-5-mini` (in `gpt-5-nano` za usmerjanje v lekciji 16). V svojem projektu uvedite enakovredne nezastarele modele; zvezki preberejo ime uvedbe iz `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Nekatere lekcije še vedno zahtevajo dodatne vire.** Lekcija 05 potrebuje Azure AI Search; potek dela Bing-grounding v lekciji 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) potrebuje povezavo Bing in gostovana orodja Microsoft Foundry Agent Service; lekcija 13 (Cognee) in lekcija 17 (Foundry Local) potrebujejo svoja izvajalna okolja.

## [Released] — 2026-07-13

Ta izdaja dodaja dve novi lekciji, ki zaokrožujeta pot uvajanja — od skaliranja agentov z Microsoft Foundry do njihovega izvajanja na eni delovni postaji — ter cevovod za preizkuse delovanja, osveženo navigacijo po tečaju, nove spretnosti za udeležence in posodobljeno podobo znamke.

### Dodano

- **Lekcija 16 — Uvajanje razširljivih agentov z Microsoft Foundry.** Nova lekcija [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) in zvezek, ki ga je mogoče izvajati [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) za izdelavo produkcijskega agenta za podporo strankam (z orodji, RAG, pomnilnikom, usmerjanjem modelov, predpomnjenjem odgovorov, človeško potrditvijo, ocenjevalnim preverjanjem in sledenjem OpenTelemetry), z diagrami Mermaid za razvoj/uvedbo/in izvajalno okolje, preverjanjem znanja, nalogo ter izzivom.
- **Lekcija 17 — Ustvarjanje lokalnih agentov UI z Foundry Local in Qwen.** Nova lekcija [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) in zvezek [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) za izdelavo povsem lokalnega pomočnika za inženiring (s klicanjem funkcij Qwen prek Foundry Local, izoliranimi orodji za datoteke, lokalnim RAG s Chroma in neobveznim lokalnim MCP), z diagrami samo za lokalno izvajanje / lokalnim RAG / in klicanjem orodij, preverjanjem znanja, nalogo ter izzivom.
- **Cevovod za preizkuse delovanja.** Nov [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) potek dela [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ter katalogi za posamezne lekcije v [tests/](./tests/README.md) za agente, ki jih je mogoče uvesti, v lekcijah 01, 04, 05 in 16, skupaj z indeksnim README, ki vsak katalog povezuje z ustrezno lekcijo in imenom gostovanega agenta. Lekcija 16 dobi razdelek »Preverjanje uvedenega agenta s preizkusi delovanja«; lekcije 01/04/in 05 dobita povezavo do neobveznega preizkusa delovanja.
- **Spretnosti za udeležence.** Nove spretnosti agentov v `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (za združevanje navodil iz lekcij 16 in 17), ter [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (za preverjanje vzorcev zvezkov glede na aktivni Microsoft Foundry / in nastavitev Azure OpenAI).
- **Izvajalnik za preverjanje zvezkov.** Nov [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) za izvajanje vsakega zvezka Python brez uporabniškega vmesnika z `nbconvert` in izpis matrike PASS// FAIL (ter `results.json`). Samodejno zazna koren projekta in Python, izključi zvezke, ki niso del tečaja (`.venv`, `site-packages`, `translations`, sredstva predlog spretnosti) in `.NET` zvezke, ter to privzeto podpira `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, ter `-Python`.
- **Navigacija po tečaju.** Dodane so povezave do prejšnje in/naslednje lekcije za lekcije 11–15 (ki so prej manjkale) tako da se celoten tečaj v obeh smereh poveže od 00 do 18.
- **Nove sličice.** Sličice lekcij 16 in 17 ter osvežena družabna slika repozitorija [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (zdaj predstavljata dve novi lekciji in `aka.ms/ai-agents-beginners` URL).
- **Odvisnosti** ([requirements.txt](../../requirements.txt)): dodana `foundry-local-sdk` in `chromadb` za lekcijo 17.

### Spremenjeno

- **Glavna datoteka [README.md](./README.md)** ; tabela lekcij: lekciji 16 in 17 zdaj povezujeta do svoje vsebine (prej »Kmalu na voljo«); slika repozitorija je posodobljena na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: dodani sta lekciji 16 in 17 v vodnik po posameznih lekcijah in učnih poteh ter razdelek »Preverjanje uvedenih agentov s preizkusi delovanja«.
- **[AGENTS.md](./AGENTS.md)**: posodobljeno je število lekcij/opis (00–18), dodan razdelek o preverjanju s preizkusi delovanja ter primera poimenovanja vzorcev za lekciji 16/in 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "»Prejšnja lekcija« zdaj kaže na lekcijo 17 (prej na lekcijo 15), s čimer je zaporedje sklenjeno.
- **Standardizirana sklicevanja na modele, ki niso zastareli.** Zamenjali smo vse `gpt-4o` / `gpt-4o-mini` sklice v celotnem tečaju (dokumentaciji, `.env.example`,/.NET zvezkih in vzorcih) z `gpt-4.1-mini` — `gpt-4o` (vse različice) bo ukinjen leta 2026. Primer usmerjanja modelov v lekciji 16 ohranja majhen/kontrast z velikim z uporabo `gpt-4.1-mini` (majhnega) in `gpt-4.1` (velikega). Pythonovi zvezki zdaj izbirajo model iz spremenljivk okolja (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) namesto da bi ime modela določili neposredno v kodi.

### Opombe in znane omejitve

- **Preizkus avtorizacije.** Konfigurirajte skrivnosti Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) in dodelite identiteti delovne obremenitve vlogo **Foundry Agent Consumer** za vsakega ciljnega agenta ali na ravni projekta, kadar preizkušate več agentov. Identiteta poteka dela ne potrebuje vloge razvijalca **Foundry User** Glejte [README/testov](./tests/README.md).
- **Lekcija 17 je namenjena samo lokalni uporabi.** Nima končne točke Foundry Responses, zato se dejanje preizkusa avtorizacije ne uporablja; preverite jo tako, da zaženete zvezek na svoji delovni postaji.

## [Released] — 2026-07-06

Ta izdaja tečaj seli na **Azure OpenAI Responses API**, poenoti poimenovanje izdelkov na **Microsoft Foundry** in **Microsoft Agent Framework (MAF)**, opušča GitHub Models, posodablja različice SDK-jev ter dodaja novo vsebino o lokalnih modelih in gostovanju drugih ogrodij v Foundry.

### Dodano

- **Veščina za migracijo** — Nameščena je bila [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (iz [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) v `.agents/skills/`, vključno z referenčnimi gradivi in skriptom za pregledovanje.
- **Foundry Local (zaganjanje modelov v napravi)** — Nov razdelek »Alternativni ponudnik: Foundry Local« v datoteki [00-course-setup/README.md](./00-course-setup/README.md) z navodili za namestitev (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`ter povezavo `FoundryLocalManager` z Microsoft Agent Framework prek `OpenAIChatClient`.
- **Gostovanje LangChain / agentov LangGraph v Microsoft Foundry** — Nov razdelek v datoteki [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ter vzorec, ki ga je mogoče zagnati [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) z uporabo `langchain-azure-ai[hosting]` in `ResponsesHostServer` (protokola `/responses` protokola), ki temelji na [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nov razdelek »Primer iz resničnega sveta: Microsoft Project Opal« v datoteki [15-browser-use/README.md](./15-browser-use/README.md) predstavlja Opal kot poslovnega agenta za uporabo računalnika ter ga povezuje s koncepti tečaja (človek v zanki, zaupanje/varnost, načrtovanje, veščine).
- **Drugi vzorec za lekcijo 02 v Pythonu** — Dodana je datoteka [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (glejte »Spremenjeno« — preneseno iz prejšnjega zvezka Semantic Kernel) in povezana v datoteki README lekcije.
- **Modeli in ponudniki** razdelek dodan v [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Spremenjeno

- **Chat Completions → Responses API (Python).** Vzorci, ki so model klicali neposredno, so bili preneseni s Chat Completions na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), pri čemer uporabljajo odjemalca `OpenAI` za stabilno končno točko Azure OpenAI `/openai/v1/` končno točko (ne `api_version`). Zadevni vzorci vključujejo:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — celoten vodnik za klicanje funkcij (shema orodja je bila prilagojena obliki Responses, rezultati orodij pa se vrnejo kot `function_call_output`, `max_output_tokens`, itn.).
- **GitHub Models → Azure OpenAI.** GitHub Models je zastarel (ki bo ukinjen **julija 2026**) in ne podpira Responses API. Vse poti kode GitHub Models so bile pretvorjene v Azure OpenAI / Microsoft Foundry v vzorcih za Python in .NET:
  - Python: zvezki poteka dela lekcije 08 (`01`–`03`), lekcija 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + spremljevalna `.md` dokumentacija in zvezki poteka dela dotNET za lekcijo 08/`.md` (`01`–`03`) zdaj uporabljajo `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` z `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Prejšnja različica `02-semantic-kernel.ipynb` je bila predelana za uporabo Microsoft Agent Framework z Azure OpenAI (Responses API) in preimenovana v `02-python-agent-framework-azure-openai.ipynb`.
- **Poenoteno na `FoundryChatClient` + `as_agent`.** Datoteke README in koda v zvezkih, ki so se sklicevale na `AzureAIProjectAgentProvider` so bile poenotene na kanonični vzorec, uporabljen v lekciji 01 in vzorcih samega ogrodja: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` z `provider.as_agent(...)`. Posodobljeno v datotekah README in zvezkih lekcij 02–14 (npr. pomnilnik v lekciji 13, vsi zvezki lekcije 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Poimenovanje izdelkov.** Preimenovano v celotni angleški vsebini:
  - »Azure AI Foundry« / »Azure AI Studio« → **Microsoft Foundry**
  - »Azure AI Agent Service« → **Microsoft Foundry Agent Service**
  - (Nespremenjeno: »Azure OpenAI«, »Azure AI Search«, »Azure AI Inference« in imena spremenljivk okolja.)
- **Odvisnosti** ([requirements.txt](../../requirements.txt)):
  - Zaklenjeno na določeno različico `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Zaklenjeno na določeno različico `openai>=1.108.1` (najmanjša različica za Responses API).
  - Odstranjeno `azure-ai-inference` (uporabljeno je bilo samo v prenesenih vzorcih GitHub Models).
- **Konfiguracija okolja** ([.env.example](../../.env.example)): odstranjene so bile spremenljivke GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); dodani sta bili `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`in neobvezna `AZURE_OPENAI_API_KEY`; poimenovanje posodobljeno na Microsoft Foundry.
- **Dokumentacija** — Posodobljeno [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)in [STUDY_GUIDE.md](./STUDY_GUIDE.md) za zgoraj navedeno (spremenljivke okolja za nastavitev, delček za preverjanje, navodila za ponudnike, poimenovanje).

### Odstranjeno

- Koraki za uvajanje v GitHub Models in spremenljivke okolja iz dokumentacije za nastavitev (nadomeščeno z Azure OpenAI / Microsoft Foundry).

### Varnost / Zasebnost (čiščenje javno deljenih vsebin)

- Izbrisani so bili izhodni podatki izvajanja zvezkov Jupyter, ki so razkrivali resnični **ID naročnine Azure**, skupine virov / imena virov in ID povezave Bing ter razvijalčeve **lokalne poti do datotek in uporabniška imena**, v:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Preverjeno je bilo, da v spremljani angleški vsebini ni več ključev API, žetonov, ID-jev naročnin ali osebnih poti (preostali `GITHUB_TOKEN` sklici so žeton GitHub Actions v potekih dela in PAT strežnika GitHub MCP v nastavitvah lekcije 11 — oba sta upravičena in nista povezana z GitHub Models).

### Opombe in znane omejitve

- **Ni bilo izvedeno/prevedeno.** To so izobraževalni vzorci, posodobljeni zaradi pravilnosti API-jev/in poimenovanja; niso bili zagnani z aktivnimi viri Azure, vzorci .NET pa v tem okolju niso bili prevedeni. Preverite jih z lastno uvedbo v Microsoft Foundry / Azure OpenAI.
- **Uvedba modela mora podpirati Responses API.** Uporabite uvedbo, kot je `gpt-4.1-mini`, `gpt-4.1`, ali `gpt-5.x` model. Starejši modeli podpirajo osnovno funkcionalnost Responses, vendar ne vseh funkcij.
- **Različica agentnega ogrodja.** Vzorci so namenjeni najnovejši različici MAF (`>=1.10.0`). Kanonični klic za ustvarjanje agenta je `client.as_agent(...)`; razpoložljivost API-jev je bila preverjena v objavljeni dokumentaciji ogrodja in nameščeni gradnji. Če določite drugo različico, preverite, ali so metode na voljo (`as_agent` v primerjavi z `create_agent`).
- **Zvezek 04 poteka dela v lekciji 08** namenoma ohranja `AzureAIAgentClient` (iz `agent-framework-azure-ai`) ker uporablja gostovana orodja Microsoft Foundry Agent Service (utemeljevanje z Bingom, tolmač kode); že temelji na Responses.
- **.Privzeta uvedba .NET.** Dva vzorca dotNET poteka dela za lekcijo 08 sta prej določala določen model neposredno v kodi; zdaj privzeto uporabljata `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Če je v vzorcu potrebna večmodalna/vhodna slika, nastavite `AZURE_OPENAI_DEPLOYMENT` na ustrezen model.
- **Foundry Local** izpostavlja končno točko, združljivo z OpenAI **Chat Completions** in je namenjen lokalnemu razvoju; za celoten nabor funkcij Responses API uporabite Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->