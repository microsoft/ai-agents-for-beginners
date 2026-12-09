# Kohalike tehisintellekti agentide loomine Microsoft Foundry Locali ja Qweni abil

![Kohalike tehisintellekti agentide loomine](../../../translated_images/et/lesson-17-thumbnail.f86434c595a408fc.webp)

Eelmises õppetunnis skaleerisime agendid *üles* pilve. See õppetund toob nad *alla* ühte masinasse. Õppetunni lõpuks on teil toimiv inseneriassistent, mis arutleb, kasutab tööriistu, loeb teie faile ja otsib dokumentatsioonist — **ilma ühegi pilvepõhise järelduskutsungita.**

Milleks seda vaja võiks olla? Kolm põhjust, mis päris inseneritöös pidevalt esile kerkivad:

- **Privaatsus.** Kood ja dokumendid ei lahku kunagi masinast. Ükski prompt, koodijupp ega kliendiandmed ei ületa võrgupiiri.
- **Kulu.** Kohaliku järeldamise eest ei esitata tokenipõhist arvet. Saate terve päeva katsetada elektrikulu hinnaga.
- **Võrguühenduseta töö.** Lennukis, turvalises asutuses või katkestuse ajal töötab agent endiselt.

Konks on selles, et vahetate tipptasemel pilvemudeli **väikese keelemudeli (SLM)** vastu, mis töötab teie protsessoril, graafikaprotsessoril või NPU-l. See õppetund käsitleb selliste agentide loomist, mis on nende piirangute raames *head*, mitte teesklemist, nagu piiranguid poleks.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- **Väikesed keelemudelid (SLM-id)** — mis need on, milles nad head on ja milles mitte.
- **Microsoft Foundry Local** — käituskeskkond, mis laadib mudeleid alla ja teenindab neid seadmes **OpenAI-ga ühilduva API** kaudu.
- **Qweni funktsioonikutsete mudelid** — SLM-id, mis genereerivad usaldusväärselt tööriistakutseid ja võimaldavad seega kasutada kohalikke *agente* (mitte ainult kohalikku vestlust).
- **Kohalikud tööriistad, kohalik RAG ja kohalik MCP** — agendile võimaluste andmine ilma pilveta.
- **Hübriidmustrid** — millal hoida asju kohalikuna ja millal kasutada pilve.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Selgitada SLM-ide kompromisse ja valida sobivad kohalike agentide kasutusjuhud.
- Teenindada Qweni mudelit Foundry Localiga kohalikult ja luua sellega ühendus OpenAI-ga ühilduva lõpp-punkti kaudu.
- Luua tööriistakutseid kasutav agent, mis töötab täielikult teie tööjaamas.
- Lisada oma dokumentidele kohaliku RAG-i, kasutades kohalikku vektorandmebaasi (Chroma).
- Ühendada agent kohaliku MCP-serveriga ning arutleda kohaliku ja pilvepõhise lahenduse hübriidkujunduse üle.

## Eeltingimused

Eeldame, et olete varasemad õppetunnid läbinud ja oskate järgmist:

- [Tööriistade kasutamine](../04-tool-use/README.md) (4. õppetund) ja [Agentipõhine RAG](../05-agentic-rag/README.md) (5. õppetund).
- [Agentipõhised protokollid / MCP](../11-agentic-protocols/README.md) (11. õppetund).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14. õppetund).

Teil läheb vaja ka järgmist:

- Arendaja tööjaama. **8 GB muutmälu on realistlik miinimum**; 16 GB või rohkem on mugav. Graafikaprotsessor või NPU aitab, kuid pole nõutav.
- Paigaldatud **Microsoft Foundry Local** (vt allolevat häälestusjaotist).
- Python 3.12+ ja hoidlas olevad paketid [`requirements.txt`](../../../requirements.txt), lisaks selle õppetunni jaoks `foundry-local-sdk` (2.x), `openai` ja `chromadb`.

## Väikesed keelemudelid: õige tööriist kohalikuks tööks

Tipptasemel pilvemudelil on sadu miljardeid parameetreid ja selle taga andmekeskus. SLM-il on mõni miljard parameetrit ja see peab mahtuma teie sülearvuti muutmällu. See erinevus seab selged ootused.

**SLM-id sobivad hästi järgmisteks ülesanneteks:**

- Piiritletud ja struktureeritud ülesanded — klassifitseerimine, eraldamine ja tuntud dokumendi kokkuvõtmine.
- **Tööriistakutsed** — otsustamine, millist funktsiooni ja milliste argumentidega kutsuda.
- Kiire, odav ja privaatne katsetamine teie enda andmetega.

**SLM-id on nõrgemad järgmistes valdkondades:**

- Avatud otsaga, mitmeastmeline arutlemine suure konteksti põhjal.
- Laiad üldteadmised (nad on vähem näinud ja unustavad rohkem).

Kohalike agentide võidustrateegia on seega järgmine: **laske SLM-il töö korraldada ja tööriistadel teha raske töö.** Mudel ei pea teie koodibaasi *tundma* — ta peab teadma, millal kutsuda `read_file` ja `search_docs`. See sobib hästi SLM-i tugevustega.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** on kerge käituskeskkond, mis laadib mudeleid alla, haldab ja teenindab neid täielikult teie masinas. Meie jaoks on selle tähtsaim omadus see, et see pakub **OpenAI-ga ühilduvat HTTP-lõpp-punkti** — see tähendab, et OpenAI SDK ja Microsoft Agent Frameworki OpenAI klient töötavad sellega, kui muudate vaid väärtust `base_url`. Kõik, mida agentide loomise kohta õppisite, kandub otse üle; muutub ainult lõpp-punkt, pilvest väärtusele `localhost`.

Foundry Local valib teie riistvarale automaatselt mudeli sobiva järgu — protsessori-, CUDA-/GPU- või NPU-järgu — nii et te ei pea iga masina jaoks eraldi optimeerima.

### Häälestus

Paigaldage Foundry Local (oma operatsioonisüsteemi kohta leiate teavet [dokumentatsioonist](https://learn.microsoft.com/azure/foundry-local/get-started)) ja seejärel kontrollige, kas see töötab:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kui teenus töötab, on teil kohalik, OpenAI-ga ühilduv lõpp-punkt (tavaliselt `http://localhost:PORT/v1`). Märkmik kasutab mudeli allalaadimiseks ja laadimiseks ning lõpp-punkti käivitamiseks `foundry-local-sdk`, seejärel loeb URL-i SDK-st, nii et te ei pea porti koodi sisse kirjutama.

## Qweni funktsioonikutsed: miks need on olulised

Agent on agent ainult siis, kui ta suudab tööriistu kutsuda. Paljud SLM-id oskavad vestelda, kuid genereerivad ebausaldusväärseid ja vigaseid tööriistakutseid. **Qweni** mudeleid on treenitud funktsioonikutsete jaoks ja need väljastavad järjepidevalt korrektselt vormindatud tööriistakutseid — just see muudab kohaliku vestlusmudeli kohalikuks *agendiks*.

Töövoog on tuttav standardne tööriistakutsete tsükkel, mis töötab lihtsalt seadmes:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Kohalik RAG

Dokumentatsiooniotsing on valdkond, kus kohalikud agendid oma väärtust tõestavad. Selle asemel et loota, et SLM on teie raamistiku dokumentatsiooni pähe õppinud, manustate dokumentatsiooni **kohalikku vektorandmebaasi** ja lasete agendil vajaduse korral asjakohased lõigud sealt tuua.

Kasutame **Chromat**, protsessi sees töötavat vektorihoidlat, mille haldamiseks pole serverit vaja. Töövoog on täielikult kohalik: kohalik manustamismudel → kohalikud vektorid → kohalik otsing → kohalik SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

See on sama agentipõhise RAG-i muster nagu 5. õppetunnis — ainsaks erinevuseks on see, et iga komponent töötab teie masinas.

## Kohalikud MCP-serverid

[MCP](../11-agentic-protocols/README.md) on edastusprotokoll, mitte pilveteenus. MCP-server võib töötada kohaliku protsessina `stdio`-is ning pakkuda teie agendile tööriistu standardprotokolli kaudu. Nii saate taaskasutada kasvavat MCP-serverite ökosüsteemi — failisüsteemile juurdepääs, git-toimingud, andmebaasipäringud — täielikult võrguühenduseta.

Turvameetmed erinevad pilve omadest, kuid need pole olematud: kohalik MCP-server töötab endiselt teie kasutajaõigustega, seega piirake, millele see ligi pääseb (projektikataloog, mitte kogu kodukaust), ja käsitlege selle väljundeid valideerimist vajavate sisenditena.

## Hübriidsed pilve- ja kohalikud mustrid

Kohalik lahendus ei tähenda ainult kohalikku lahendust. Küpsed süsteemid suunavad päringuid tundlikkuse ja keerukuse alusel:

| Olukord | Kus töötab |
| --- | --- |
| Tundlik kood / andmed või võrguühenduseta töö | **Kohalik SLM** |
| Lihtne, piiritletud ülesanne | **Kohalik SLM** (odav, kiire) |
| Keeruline mitmeastmeline arutlemine mittetundlike andmete põhjal | **Pilvemudel** |
| Kõik ülesanded katkestuse ajal | **Kohalik SLM** (sujuv degradeerumine) |

See peegeldab 16. õppetunnist tuttavat **mudelite suunamise** ideed — ainult et üks „mudelitest” on nüüd teie enda masin. Töökindel lahendus kasutab pilve kättesaamatuse korral varuvariandina kohalikku mudelit, nii et agenti kvaliteet langeb järk-järgult, mitte ei kao täielikult.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Praktiline labor: kohalik inseneriassistent

Avage [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ja läbige see. Loote **kohaliku inseneriassistendi**, mis töötab täielikult teie tööjaamas ja suudab:

1. **Kutsuda tööriistu** — Qweni funktsioonikutsete kaudu Foundry Localis.
2. **Teha kohalikke failitoiminguid** — loetleda ja lugeda faile projektikataloogis.
3. **Analüüsida koodi** — esitada lähtefaili kohta põhilisi mõõdikuid.
4. **Otsida dokumentatsioonist** — kohalik RAG dokumentatsioonikausta põhjal Chroma abil.
5. **Kasutada MCP-d** — luua ühendus kohaliku MCP-serveriga (kui server pole seadistatud, jätkatakse tõrgeteta).

Pilvepõhist järeldamist ei kasutata üheski etapis.

### Läbikäik

Assistent loob ühenduse Foundry Localiga OpenAI-ga ühilduva lõpp-punkti kaudu, seega näeb agendi kood välja peaaegu samasugune nagu pilveõppetundides — muutub ainult klient:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Tööriistad on tavalised Pythoni funktsioonid, mille kasutusala on piiratud projektikataloogiga:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Pange tähele liivakasti kontrolli — isegi kohalikus keskkonnas on suvalisi teid lugev tööriist risk. Märkmik piirab iga tööriista kasutusala ühe projektijuurega.

## Teadmiste kontroll

Kontrollige enne ülesande juurde asumist oma arusaamist.

**1. Tooge kaks konkreetset põhjust, miks agenti pilve asemel kohalikult käitada.**

<details>
<summary>Vastus</summary>

Valige neist kaks: **privaatsus** (kood ja andmed ei lahku kunagi masinast), **kulu** (puudub tokenipõhine järeldamise arve) ja **võrguühenduseta võimekus** (töötab ilma võrguta — lennukis, turvalises asutuses või katkestuse ajal). Privaatsuse vajaduse sagedaseks põhjuseks on regulatiivsed või vastavusnõuded, mis keelavad andmete saatmise seadmest välja.
</details>

**2. Milline on soovitatav tööjaotus SLM-i ja selle tööriistade vahel kohalikus agendis ning miks?**

<details>
<summary>Vastus</summary>

Laske SLM-il **töö korraldada** (otsustada, millist tööriista ja milliste argumentidega kutsuda) ning laske **tööriistadel teha raske töö** (faile lugeda, dokumente otsida, tulemusi arvutada). SLM-id on tugevad piiritletud otsustes, näiteks tööriista valimisel, kuid nõrgemad laiade teadmiste ja pika mitmeastmelise arutlemise puhul, seega kasutage nende tugevusi ja toetuge tööriistadele.
</details>

**3. Mis võimaldab pilveagentide koodi Foundry Localiga taaskasutada?**

<details>
<summary>Vastus</summary>

Foundry Local pakub **OpenAI-ga ühilduvat HTTP-lõpp-punkti**. OpenAI SDK ja Agent Frameworki OpenAI klient töötavad sellega, kui muudate ainult väärtust `base_url` (ja kasutate kohalikku kohatäite-API-võtit). Kõik muu agendi koodis jääb samaks.
</details>

**4. Miks kasutame just Qweni funktsioonikutsete mudelit, mitte suvalist SLM-i?**

<details>
<summary>Vastus</summary>

Sest agent peab genereerima usaldusväärseid ja korrektselt vormindatud **tööriistakutseid**. Paljud SLM-id oskavad vestelda, kuid väljastavad vigaseid või ebaühtlase struktuuriga tööriistakutseid. Qweni mudeleid on treenitud funktsioonikutsete jaoks ja need genereerivad järjepidevaid tööriistakutseid, mis muudab kohaliku vestlusmudeli toimivaks kohalikuks agendiks.
</details>

**5. Millised komponendid töötavad kohaliku RAG-i töövoos masinas?**

<details>
<summary>Vastus</summary>

Kõik komponendid: manustamismudel, vektorandmebaas (Chroma kettal), otsingusamm ja SLM. Dokumendid manustatakse kohalikult, salvestatakse kohalikult, otsitakse kohalikult ja nende põhjal arutleb kohalik mudel — ükski komponent ei kasuta pilve.
</details>

**6. Kohalik MCP-server töötab teie masinas. Kas see tähendab, et see on automaatselt turvaline? Milliseid ettevaatusabinõusid peaksite siiski rakendama?**

<details>
<summary>Vastus</summary>

Ei. Kohalik MCP-server töötab teie kasutajaõigustega, seega pääseb see ligi kõigele, millele teiegi. Piirake selle ligipääs vajaliku ulatusse (näiteks ühe projektikataloogiga, mitte kogu kodukaustaga) ja käsitlege selle väljundeid sisenditena, mida tuleb enne nende põhjal tegutsemist valideerida.
</details>

**7. Kirjeldage mõistlikku suunamisreeglit, mis hõlmab kohalikku mudelit.**

<details>
<summary>Vastus</summary>

Suunake tundlikud või võrguühenduseta päringud kohalikule SLM-ile; suunake lihtsad piiritletud ülesanded kiiruse ja kuluefektiivsuse huvides kohalikule SLM-ile; suunake keeruline mitmeastmeline arutlemine mittetundlike andmete põhjal pilvemudelile; ning kui pilv pole kättesaadav, kasutage varuvariandina kohalikku SLM-i, nii et agenti kvaliteet langeb sujuvalt, mitte ei lakka töötamast. See on mudelite suunamine (16. õppetund), kus üks mudelitest on kohalik masin.
</details>

**8. Kui palju muutmälu on selle õppetunni kohaliku agendi käitamiseks realistlikult vähemalt vaja ja mida annab suurem muutmälu?**

<details>
<summary>Vastus</summary>

Realistlik miinimum on umbes **8 GB**; 16 GB või rohkem on mugav. Suurem muutmälu võimaldab käitada suuremaid ja võimekamaid mudeleid ning hoida mälus rohkem konteksti. Graafikaprotsessor või NPU kiirendab järeldamist, kuid pole nõutav — Foundry Local valib protsessorijärgu, kui kiirendi pole saadaval.
</details>

## Ülesanne

Laiendage kohalik inseneriassistent enda valitud väikese projekti **kohalikuks dokumentatsiooniülevaatajaks** (soovi korral kasutage selle hoidla mõnda õppetunni kausta).

Teie esitus peaks:

1. **Indekseerima päris dokumentatsiooni-/koodikausta** Chromasse (vähemalt viis faili).
2. **Lisa `find_todos` tööriist**, mis otsib projektist `TODO`/`FIXME` kommentaare ja tagastab need koos faili ja reanumbriga — kasutades sama liivakasti kontrolli nagu `read_file`.
3. **Esita agendile kolm küsimust**, mis sunnivad seda tööriistu kombineerima: üks puhas RAG-küsimus, üks, mis nõuab konkreetse faili lugemist, ja üks, mis nõuab TODO-de leidmist.
4. **Mõõda seda**: mõõda iga kolme vastuse aega ja pane need kirja Markdowni lahtrisse. Kommenteeri, kas viiteaeg on sinu kavandatud töövoo jaoks vastuvõetav.

Seejärel kirjuta lühike lõik selle kohta, **mida sa selle ülevaataja puhul pilve viiksid ja mida kohapeale jätaksid** ning miks. Sind hinnatakse selle põhjal, kas kohalikud komponendid on õigesti ühendatud ja kas sinu hübriidlahenduse põhjendus on mõistlik — mitte mudeli kvaliteedi põhjal.

## Kokkuvõte

Selles õppetunnis lõid agendi, mis töötab täielikult sinu enda arvutis:

- **SLM-id** vahetavad laia võimekuse privaatsuse, kulude ja võrguühenduseta töötamise vastu — ning paistavad silma siis, kui nad **tööriistu orkestreerivad**, mitte kogu teadmist endas ei kanna.
- **Foundry Local** pakub mudeleid seadmes **OpenAI-ga ühilduva lõpp-punkti** kaudu, nii et sinu pilveagendi kood vajab üleviimiseks vaid üherealist muudatust.
- **Qweni funktsioonikutsega mudelid** võimaldavad usaldusväärset kohalikku tööriistade kasutamist — ja seega ka kohalike *agentide* loomist.
- **Kohalik RAG** (Chroma) ja **kohalik MCP** annavad agendile võimekuse arvutist lahkumata.
- **Hübriidmustrid** võimaldavad päringuid tundlikkuse ja keerukuse järgi suunata, kusjuures kohalik lahendus toimib sujuva varuvariandina.

Sellega jõuab juurutamise teekond lõpule: 16. õppetunnis skaleerisid agendid Microsoft Foundrysse ning selles õppetunnis vähendasid nende ulatuse ühe tööjaamani. Järgmises õppetunnis käsitleme juurutatud agentide turvalisuse tagamist.

## Lisamaterjalid

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Locali dokumentatsioon</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentatsioon</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qweni funktsioonikutsete dokumentatsioon</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorandmebaas</a>

## Eelmine õppetund

[Skaleeritavate agentide juurutamine](../16-deploying-scalable-agents/README.md)

## Järgmine õppetund

[AI-agentide turvalisuse tagamine](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->