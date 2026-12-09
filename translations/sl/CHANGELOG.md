# Dnevnik sprememb

Vse pomembne spremembe tečaja **AI Agents for Beginners** so dokumentirane v tej datoteki.

## [Izdano] — 2026-12-07

### Dodano

- **Navodila za prijavo v Azure z osebnim računom** v [Nastavitvi tečaja](./00-course-setup/README.md), vključno z izbiro najemnika, izbirno določitvijo najemnika, dostopom do projekta Foundry, preverjanjem nastavitve in odpravljanjem težav pri preverjanju pristnosti.
- **Izvedljivi primeri agenta s pozivom Foundry in ogrodja Copilot** v lekciji 02, skupaj z navodili za primerjavo agentov s pozivi, gostovanih agentov in drugih vrst Microsoftovih agentov.
- **Izbirne oddaljene odvisnosti A2A** v [lekciji 11](./11-agentic-protocols/README.md), ločene od privzete namestitve tečaja, ker zvezek poteka dela prikazuje sodelovanje znotraj procesa.
- **Popravljen sočasni primer potovanja v lekciji 08**, tako da načrtovalnik deluje neodvisno, je vsak pretočni odgovor označen z ID-jem izvajalnika, vodnik pa ustreza grafu razvejanja zvezka in pojasnjuje, kdaj uporabiti zaporedno odvisnost.

### Spremenjeno

- **Posodobljen pregled tečaja in učna navodila** v glavnem README-ju in [Učnem vodniku](./STUDY_GUIDE.md), z jasnejšo razlago možnosti Foundry, neposrednega Azure OpenAI in lokalnega ponudnika ter povezavami do predpogojev za lekcije.
- **Poenoteno preverjanje pristnosti za zvezke Python Agent Framework, ki uporabljajo Foundry**, z uporabo poverilnic Azure CLI, z izbirnim ciljanjem najemnika in uporabnimi predhodnimi preverjanji. Nastavitve za Azure v živo in poverilnice niso vključene.
- **Posodobljene privzete različice odvisnosti SDK-ja** in v `11-agentic-protocols/code_samples/requirements-a2a.txt` ločeno dokumentirana izbirna prilagojevalnik A2A in SDK.
- **Strežnik MCP v lekciji 11 je bil preseljen na API MCP SDK 2.x `MCPServer`**, neposredni odjemalec pa je bil posodobljen za `streamable_http_client`; nabor odvisnosti MCP 1.x za predstavitev Chainlit je ločen. Primer protokola prikazuje napredek in pridobivanje pojasnil brez zastarelih obvestil za vzorčenje ali beleženje, ki jih sproži strežnik.
- **Popravljena navodila za pooblastitev preizkusa delovanja**, tako da za identiteto delovne obremenitve uporabljajo vlogo Foundry Agent Consumer namesto razvijalčeve vloge Foundry User.

### Preverjanje in omejitve

- Trenutni korenski nabor odvisnosti in ločeni nabor odvisnosti Chainlit sta bila uspešno razrešena z `pip install --dry-run`; objavljeni indeksi paketov so potrdili, da so določene različice Agent Framework, Azure in MCP aktualne.
- Uspešno je opravilo preizkuse šestih shramb dogodkov MCP. Integracijski preizkus z zanko povratne zanke na MCP SDK 2.3.0 je prikazal orodja, sprejel zahtevo za pojasnilo, zagnal vsa tri strežniška orodja in prejel povratne klice za napredek; sočasni graf potovanja je uspešno opravil preizkus tudi v Agent Framework Core 1.26.0 z lokalnimi preizkusnimi agenti.
- Zgodnejše preverjanje v živo je zajelo deset osnovnih zvezkov Python Agent Framework ter primere agenta s pozivom in ogrodja iz lekcije 02; uspešno je opravilo pet osredotočenih preizkusov preverjanja pristnosti. To preverjanje je bilo izvedeno pred trenutno posodobitvijo odvisnosti in ne potrjuje, da se vsi zvezki uspešno izvajajo s trenutnimi določenimi različicami.
- Izbirni par paketov A2A je uspešno opravil preverjanje odvisnosti in lokalno ustvarjanje odjemalca. Združljivost z oddaljenim A2A ni bila preizkušena.
- Prijava z osebnim računom, izvajanje gostovanega Foundryja, izvajanje zvezkov, ki uporabljajo Azure, potek dela povezave Bing v lekciji 08 in uvajanje gostovanega agenta niso bili preizkušeni v živo; potek dela v lekciji 08 je bil preizkušen z lokalnimi preizkusnimi agenti.
- Nastavitve projekta v živo in poverilnice niso bile dodane, prevajalske datoteke pa niso bile spremenjene.

## [Izdano] — 2026-12-02

### Dodano

- **Pregled vrst Microsoftovih agentov** v [lekciji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): primerjalne tabele deklarativnih agentov in agentov z mehanizmom po meri v Microsoft 365 Copilot ter agentov s pozivi, glasovnimi pozivi in gostovanih agentov v Microsoft Foundry; navodila za izvajalno okolje Microsoft Copilot harness (predogled); vodnik za izbiro in tri vprašanja za preverjanje znanja.
- **Navzkrižne povezave** iz [lekcije 01](./01-intro-to-ai-agents/README.md), [lekcije 14](./14-microsoft-agent-framework/README.md) in [lekcije 16](./16-deploying-scalable-agents/README.md), poleg povezav do inženiringa konteksta in pomnilnika v lekcijah 12 in 13.

### Spremenjeno

- **Navodila za storitve v lekciji 02** zdaj uporabljajo Microsoft Foundry Agent Service (prej Azure AI Agent Service), odstranijo splošno trditev, da je storitev v javnem predogledu, ločijo sklad V2 v tečaju od starejših primerov SDK-ja thread/run in vključujejo povezave do aktualne dokumentacije.
- **Navodila za gostovanje v lekciji 16** zdaj razlikujejo med lastnim upravljanjem orkestracije v gostovanem agentu in orkestracijo, ki jo upravlja Foundry, v agentu s pozivom. Predogled Microsoft Copilot harness ni priporočen za produkcijske delovne obremenitve.
- **Popravki na podlagi aktualnih virov** vključujejo Work IQ Dev Tools kot priporočeno pot za razvoj s kodo v podprtih scenarijih deklarativnih agentov Microsoft 365 ter možnost v Copilot Studio, da iz agenta s standardnim ogrodjem ustvarite agenta, ki uporablja ogrodje.

### Opombe in znane omejitve

- Deklarativni poteki dela Foundry (predogled) so bili ukinjeni **1. decembra 2026**; pregled zdaj napotuje na orkestracijo na podlagi kode v Microsoft Agent Framework in navodila za selitev.
- Viri so bili preverjeni **2. decembra 2026**. Vzorci kode, zvezki, odvisnosti in CI so nespremenjeni. Prevode in prevedene slike bo po združitvi obdelal Co-op Translator.

## [Izdano] — 2026-07-14

Ta izdaja tečaj odmakne od dveh na novo opuščenih modelov, preostale zvezke lekcij preseli na stabilni API Microsoft Agent Framework ter preveri zvezke Python glede na uvedbo Microsoft Foundry v živo.

### Spremenjeno

- **Prehod z opuščenih modelov (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Tako `gpt-4.1` kot `gpt-4.1-mini` sta zdaj opuščena (objavljeni datum ukinitve je **14. oktober 2026**). Vse omembe v tečaju (dokumentacija, `.env.example`, zvezki in primeri Python/.NET) so bile zamenjane z modelom `gpt-5-mini`, ki ni opuščen. Primer usmerjanja med modeli v lekciji 16 ohranja razliko med manjšim in večjim modelom z uporabo `gpt-5-nano` (manjši) in `gpt-5-mini` (večji). Datoteke tretjih oseb, vključene v repozitorij ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), zgodovinsko besedilo GitHub Models in opombe o zmožnostih veščine `azure-openai-to-responses` so bili namerno nespremenjeni.
- **Zvezek o predaji v lekciji 14 je bil preseljen na stabilni API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) zdaj uporablja `agent_framework.orchestrations.HandoffBuilder` z `.with_start_agent(...)`, pretočnim izvajanjem na osnovi `HandoffAgentUserRequest.create_response(...)` in `event.type` ter `FoundryChatClient` (ki nadomešča odstranjene simbole `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` iz obdobja pred različico 1.0).
- **Zvezek human-in-the-loop v lekciji 14 je bil preseljen na stabilni API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) zdaj začasno ustavi izvajanje z `ctx.request_info(...)` + `@response_handler` (ki nadomeščata odstranjene `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), se sestavi z `WorkflowBuilder(start_executor=..., output_executors=[...])`, vodi strukturirani izhod prek `default_options={"response_format": ...}` in uporablja skriptiran odgovor, da se zvezek izvede brez nadzora (brez blokiranja z `input()`).
- **Konfiguracija okolja** ([.env.example](../../.env.example)): imena uvedb modelov so bila zamenjana z `gpt-5-mini`; dodana sta bila `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (usmerjanje v lekciji 16) in prej manjkajoči `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (uporaba brskalnika v lekciji 15).
- **Odvisnosti** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` in `agent-framework-openai` so bili pripeti na `~=1.10.0` za medsebojno združljiv, preverjen nabor (različica 1.11.0 vsebuje eksperimentalne nezdružljive spremembe površin API-ja, ki jih uporabljajo te lekcije).

### Opombe in znane omejitve

- **Preverjeno glede na Microsoft Foundry v živo.** Zvezki Python so bili izvedeni brez grafičnega vmesnika z `nbconvert` v projektu Microsoft Foundry z uporabo `gpt-5-mini` (in `gpt-5-nano` za usmerjanje v lekciji 16). V svojem projektu uvedite enakovredne modele, ki niso opuščeni; zvezki preberejo ime uvedbe iz `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Za nekatere lekcije so še vedno potrebna dodatna sredstva.** Lekcija 05 potrebuje Azure AI Search; potek dela z Bingovo podlago v lekciji 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) potrebuje povezavo Bing in gostovana orodja Microsoft Foundry Agent Service; lekcija 13 (Cognee) in lekcija 17 (Foundry Local) potrebujeta lastni izvajalni okolji.

## [Izdano] — 2026-07-13

Ta izdaja dodaja dve novi lekciji, ki dopolnjujeta vsebino o uvajanju — povečanje obsega agentov do Microsoft Foundry in zmanjšanje do ene delovne postaje — ter cevovod za preizkus delovanja, osveženo navigacijo po tečaju, nove veščine za udeležence in posodobljeno podobo.

### Dodano

- **Lekcija 16 — Uvajanje razširljivih agentov z Microsoft Foundry.** Nova lekcija [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) in izvedljivi zvezek [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), ki gradi produkcijskega agenta za podporo strankam (orodja, RAG, pomnilnik, usmerjanje med modeli, predpomnjenje odgovorov, odobritev človeka, ocenjevalni prehod in sledenje OpenTelemetry), z diagrami Mermaid za razvoj/uvajanje/izvajalno okolje, preverjanjem znanja, nalogo in izzivom.
- **Lekcija 17 — Ustvarjanje lokalnih agentov UI z Foundry Local in Qwen.** Nova lekcija [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) in zvezek [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), ki gradi popolnoma lokalnega pomočnika za inženirstvo (klicanje funkcij Qwen prek Foundry Local, orodja za datoteke v peskovniku, lokalni RAG s Chroma, izbirni lokalni MCP), z diagrami za samo lokalno izvajanje/lokalni RAG/klicanje orodij, preverjanjem znanja, nalogo in izzivom.
- **Cevovod za preizkus delovanja.** Nov potek dela [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ter katalogi za posamezne lekcije v [tests/](./tests/README.md) za agente, ki jih je mogoče uvesti, v lekcijah 01, 04, 05 in 16, z indeksnim README-jem, ki vsak katalog povezuje z ustrezno lekcijo in imenom gostovanega agenta. Lekcija 16 dobi razdelek »Preverjanje uvedenega agenta s preizkusi delovanja«; lekcije 01/04/05 dobijo izbirno povezavo do preizkusa delovanja.
- **Veščine za udeležence.** Nove veščine Agent Skills v `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (ki združuje navodila iz lekcij 16 in 17) in [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kako preveriti vzorce zvezkov glede na delujočo nastavitev Microsoft Foundry / Azure OpenAI).
- **Orodje za preverjanje zvezkov.** Nov [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), ki brez grafičnega vmesnika izvede vsak zvezek Python z `nbconvert` in izpiše matriko PASS/FAIL (ter `results.json`). Samodejno zazna korensko mapo repozitorija in Python, privzeto izloči zvezke, ki niso del tečaja (`.venv`, `site-packages`, `translations`, sredstva predlog veščin) in zvezke `.NET` ter podpira `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` in `-Python`.
- **Navigacija po tečaju.** Lekcijam 11–15 so bile dodane povezave do prejšnje/naslednje lekcije (ki so prej manjkale), da so vse lekcije tečaja povezane v obe smeri od 00 do 18.
- **Nove sličice.** Sličici lekcij 16 in 17 ter posodobljena družabna slika repozitorija [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ki zdaj oglašuje dve novi lekciji in URL `aka.ms/ai-agents-beginners`).
- **Odvisnosti** ([requirements.txt](../../requirements.txt)): za lekcijo 17 sta bila dodana `foundry-local-sdk` in `chromadb`.

### Spremenjeno

- **Tabela lekcij v glavnem [README.md](./README.md)**: lekciji 16 in 17 zdaj vodita do svoje vsebine (prej je pisalo »Kmalu«); slika repozitorija je bila posodobljena na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lekciji 16 in 17 sta bili dodani v vodnik po posameznih lekcijah in učnih poteh ter dodan je bil razdelek »Preverjanje uvedenih agentov s preizkusi delovanja«.
- **[AGENTS.md](./AGENTS.md)**: posodobljena sta bila število lekcij in njihov opis (00–18), dodan razdelek o preverjanju s preizkusi delovanja ter dodani primeri poimenovanja vzorcev za lekciji 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: povezava »Prejšnja lekcija« zdaj vodi do lekcije 17 (prej do lekcije 15), s čimer je povezava zaključena.
- **Poenotene reference na modele, ki niso opuščeni.** Vse reference na `gpt-4o` / `gpt-4o-mini` v celotnem tečaju (dokumentaciji, `.env.example`, zvezkih Python/zvezkih in primerih .NET) so bile zamenjane z `gpt-4.1-mini` — `gpt-4o` (vse različice) se leta 2026 ukinja. Primer usmerjanja med modeli v 16. lekciji ohranja manjšo primerjavo med majhnim/velikim modelom z uporabo `gpt-4.1-mini` (majhen) in `gpt-4.1` (velik). Zvezki Python zdaj izbirajo model iz okoljskih spremenljivk (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) namesto da bi bilo ime modela zapisano neposredno v kodi.

### Opombe in znane omejitve

- **Avtorizacija za osnovni preizkus.** Konfigurirajte skrivnosti Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) in identiteti delovne obremenitve dodelite vlogo **Foundry Agent Consumer** za vsakega ciljnega agenta ali na ravni projekta, če preizkušate več agentov. Identiteta poteka dela ne potrebuje razvijalske vloge **Foundry User** . Glejte [tests/README.md](./tests/README.md).
- **Lekcija 17 deluje samo lokalno.** Nima končne točke Foundry Responses, zato dejanje za osnovni preizkus zanjo ne velja; preverite jo tako, da zvezek zaženete na svoji delovni postaji.

## [Released] — 2026-07-06

Ta izdaja seli tečaj na **Azure OpenAI Responses API**, poenoti poimenovanje izdelkov na **Microsoft Foundry** in **Microsoft Agent Framework (MAF)**, ukinja GitHub Models, posodablja različice SDK in dodaja novo vsebino o lokalnih modelih ter gostovanju drugih ogrodij na Foundry.

### Dodano

- **Veščina za migracijo** — Nameščena je bila [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) veščina za agenta (iz [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) v `.agents/skills/`, vključno z referencami in skriptom za pregledovanje.
- **Foundry Local (izvajanje modelov v napravi)** — Nov razdelek »Alternativni ponudnik: Foundry Local« v [00-course-setup/README.md](./00-course-setup/README.md) obravnava namestitev (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`in povezavo `FoundryLocalManager` z Microsoft Agent Framework prek `OpenAIChatClient`.
- **Gostovanje agentov LangChain / LangGraph v Microsoft Foundry** — Nov razdelek v [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ter izvedljiv primer [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) z uporabo `langchain-azure-ai[hosting]` in `ResponsesHostServer` (protokol `/responses` protokol), na podlagi [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nov razdelek »Primer iz resničnega sveta: Microsoft Project Opal« v [15-browser-use/README.md](./15-browser-use/README.md) predstavlja Opal kot poslovnega agenta za uporabo računalnika in ga povezuje s koncepti tečaja (človek v zanki, zaupanje/varnost, načrtovanje, veščine).
- **Drugi primer Python za lekcijo 02** — Dodan je bil [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (glejte »Spremenjeno« — preneseno iz nekdanjega zvezka Semantic Kernel) in povezan v datoteki README za lekcijo.
- **Modeli in ponudniki** razdelek je bil dodan v [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Spremenjeno

- **Chat Completions → Responses API (Python).** Primeri, ki so model klicali neposredno, so bili preseljeni s Chat Completions na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), pri čemer uporabljajo odjemalca `OpenAI` za stabilno končno točko Azure OpenAI `/openai/v1/` končna točka (brez `api_version`). Med zadevnimi primeri so:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — celoten vodič za klicanje funkcij (shema orodij je poenostavljena v obliko Responses, rezultati orodij so vrnjeni kot `function_call_output`, `max_output_tokens`, itd.).
- **GitHub Models → Azure OpenAI.** GitHub Models je opuščen (ukinitev **julija 2026**) in ne podpira Responses API. Vse poti kode GitHub Models so bile v primerih Python in .NET pretvorjene v Azure OpenAI / Microsoft Foundry:
  - Python: zvezki potekov dela za lekcijo 08 (`01`–`03`), lekcija 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + pripadajoča dokumentacija `.md` in zvezki potekov dela dotNET za lekcijo 08/`.md` (`01`–`03`) zdaj uporabljajo `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` z `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Nekdanji `02-semantic-kernel.ipynb` je bil prepisan za uporabo Microsoft Agent Framework z Azure OpenAI (Responses API) in preimenovan v `02-python-agent-framework-azure-openai.ipynb`.
- **Poenoteno na `FoundryChatClient` + `as_agent`.** Koda v datotekah README in zvezkih, ki se je sklicevala na `AzureAIProjectAgentProvider` je bila poenotena po kanoničnem vzorcu iz lekcije 01 in primerov samega ogrodja: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` z `provider.as_agent(...)`. Posodobljeno v datotekah README in zvezkih za lekcije 02–14 (npr. pomnilnik v lekciji 13, vsi zvezki lekcije 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Poimenovanje izdelkov.** Preimenovano v celotni angleški vsebini:
  - »Azure AI Foundry« / »Azure AI Studio« → **Microsoft Foundry**
  - »Azure AI Agent Service« → **Microsoft Foundry Agent Service**
  - (Nespremenjeno: »Azure OpenAI«, »Azure AI Search«, »Azure AI Inference« in imena okoljskih spremenljivk.)
- **Odvisnosti** ([requirements.txt](../../requirements.txt)):
  - Določena različica za `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Določena različica za `openai>=1.108.1` (najnižja zahtevana različica za Responses API).
  - Odstranjeno `azure-ai-inference` (uporabljali so ga samo preseljeni primeri GitHub Models).
- **Konfiguracija okolja** ([.env.example](../../.env.example)): odstranjene so bile spremenljivke GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); dodani so bili `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, in izbirni `AZURE_OPENAI_API_KEY`; poimenovanje je bilo posodobljeno na Microsoft Foundry.
- **Dokumentacija** — Posodobljene so bile datoteke [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)in [STUDY_GUIDE.md](./STUDY_GUIDE.md) glede na zgornje spremembe (nastavitev okoljskih spremenljivk, izsek za preverjanje, smernice za ponudnike, poimenovanje).

### Odstranjeno

- Koraki za začetno nastavitev GitHub Models in okoljske spremenljivke iz dokumentacije za nastavitev (nadomeščeno z Azure OpenAI / Microsoft Foundry).

### Varnost / Zasebnost (čiščenje za javno deljenje)

- Počiščeni so bili izhodi izvajanja zvezkov Jupyter, ki so razkrivali resničen **ID naročnine Azure**, skupine virov / imena virov in ID povezave Bing ter razvijalske **lokalne poti datotek in uporabniška imena**, v:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Preverjeno je bilo, da v sledeni angleški vsebini ni več ključev API, žetonov, ID-jev naročnin ali osebnih poti (preostale reference na `GITHUB_TOKEN` so žeton GitHub Actions v potekih dela in PAT strežnika GitHub MCP v nastavitvah lekcije 11 — oboje je legitimno in ni povezano z GitHub Models).

### Opombe in znane omejitve

- **Ni izvedeno/prevedeno.** To so učni primeri, posodobljeni zaradi pravilnosti API-ja/poimenovanja; niso bili zagnani proti dejanskim virom Azure, primeri .NET pa v tem okolju niso bili prevedeni. Preverite jih v lastni namestitvi Microsoft Foundry / Azure OpenAI.
- **Namestitev modela mora podpirati Responses API.** Uporabite namestitev, kot je `gpt-4.1-mini`, `gpt-4.1`, ali model `gpt-5.x` . Starejši modeli podpirajo osnovne funkcije Responses, vendar ne vseh zmožnosti.
- **Različica ogrodja za agente.** Primeri so namenjeni najnovejši različici MAF (`>=1.10.0`). Kanonični klic za ustvarjanje agenta je `client.as_agent(...)`; API-ji so bili preverjeni glede na objavljeno dokumentacijo ogrodja in nameščeno gradnjo. Če določite drugo različico, preverite razpoložljivost metod (`as_agent` v primerjavi z `create_agent`).
- **Zvezek poteka dela 04 za lekcijo 08** namenoma ohranja `AzureAIAgentClient` (iz `agent-framework-azure-ai`) ker uporablja gostovana orodja Microsoft Foundry Agent Service (utemeljevanje z Bingom, tolmač kode); že temelji na Responses.
- **.NET privzeta namestitev.** Dva primera potekov dela dotNET za lekcijo 08 sta imela prej v kodi neposredno naveden določen model; zdaj je privzeta vrednost `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Če primer uporablja multimodalni/vizualni vhod, nastavite `AZURE_OPENAI_DEPLOYMENT` na ustrezen model.
- **Foundry Local** zagotavlja z OpenAI združljivo končno točko **Chat Completions** in je namenjen lokalnemu razvoju; za celoten nabor funkcij Responses API uporabite Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->