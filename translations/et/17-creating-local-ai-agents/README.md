# Kohalike tehisintellektiagentide loomine Microsoft Foundry Localit ja Qweni kasutades

![Kohalike tehisintellektiagentide loomine](../../../translated_images/et/lesson-17-thumbnail.f86434c595a408fc.webp)

Eelmises õppetükis viisime agendid *üles* pilve. Selles toome need *alla* ühele masinale. Õppetüki lõpuks on sul töötav inseneriassistent, mis arutleb, kasutab tööriistu, loeb sinu faile ja otsib dokumentatsioonist — **ilma ühegi pilves tehtava järelduskutsungita.**

Miks seda vaja võiks olla? Inseneritöös tuleb pidevalt ette kolm põhjust:

- **Privaatsus.** Kood ja dokumendid ei lahku kunagi masinast. Ükski viip, koodilõik ega kliendiandmed ei läbi võrgu piiri.
- **Kulu.** Kohaliku järeldamise eest ei pea iga tokeni põhist tasu maksma. Saad terve päeva katsetada elektrikulu hinnaga.
- **Võrguühenduseta kasutamine.** Lennukis, turvalises asutuses või katkestuse ajal töötab agent endiselt.

Paraku vahetad pilves kasutatava tipptasemel mudeli **väikese keelemudeli (SLM-i)** vastu, mis töötab sinu protsessoril, graafikaprotsessoril või NPU-l. Selles õppetükis õpid looma agente, mis on nende piirangute raames *tõhusad* selle asemel et teeselda, nagu neid piiranguid poleks.

## Sissejuhatus

Selles õppetükis käsitleme järgmist:

- **Väikesed keelemudelid (SLM-id)** — mis need on, milles nad head on ja milles mitte.
- **Microsoft Foundry Local** — käituskeskkond, mis laadib mudelid alla ja pakub neid seadmes **OpenAI-ga ühilduva API kaudu**.
- **Qweni funktsioonikutsete mudelid** — SLM-id, mis väljastavad usaldusväärselt tööriistakutseid, tänu millele on kohalikud *agendid* (rohkem kui lihtsalt kohalik vestlus) võimalikud.
- **Kohalikud tööriistad, kohalik RAG ja kohalik MCP** — agent saab võimalusi juurde ilma pilveta.
- **Hübriidmustrite** — millal jääda kohaliku lahenduse juurde ja millal kasutada pilve.

## Õpieesmärgid

Pärast selle õppetüki läbimist oskad:

- selgitada SLM-ide eeliseid ja puudusi ning valida kohalikele agentidele sobivaid kasutusjuhtumeid.
- pakkuda Qweni mudelit Foundry Localiga kohalikult ning luua sellega ühenduse OpenAI-ga ühilduva lõpp-punkti kaudu.
- luua tööriistakutseid kasutava agendi, mis töötab täielikult sinu tööjaamas.
- lisada enda dokumentidele kohaliku RAG-i, kasutades kohalikku vektorandmebaasi (Chroma).
- ühendada agent kohaliku MCP-serveriga ja arutleda hübriidsete kohalike ja/pilvelahenduste üle.

## Eeldused

Eeldame, et oled varasemad õppetükid läbinud ja tunned end mugavalt järgmistes teemades:

- [Tööriistade kasutamine](../04-tool-use/README.md) (4. õppetükk) ja [Agentne RAG](../05-agentic-rag/README.md) (5. õppetükk).
- [Agendiprotokollid / MCP](../11-agentic-protocols/README.md) (11. õppetükk).
- Microsofti [agendiraamistik](../14-microsoft-agent-framework/README.md) (14. õppetükk).

Vaja läheb ka järgmist:

- Arendaja tööjaama. **8 GB RAM-i on realistlik miinimum**; 16 GB või rohkem on mugav. Graafikaprotsessor või NPU on abiks, aga pole kohustuslik.
- **Microsoft Foundry Local** installitud (vt allpool seadistamise jaotist).
- Python 3.12 või uuem ja hoidlas loetletud paketid [`requirements.txt`](../../../requirements.txt), lisaks `foundry-local-sdk` (2.x), `openai`ja `chromadb` selle õppetüki jaoks.

## Väikesed keelemudelid: õige tööriist kohalikuks kasutuseks

Pilves töötaval tipptasemel mudelil on sadu miljardeid parameetreid ja selle taga andmekeskus. SLM-il on mõni miljard parameetrit ning see peab mahtuma sinu sülearvuti RAM-i. See erinevus aitab ootusi paigas hoida.

**SLM-id sobivad hästi järgmisteks ülesanneteks:**

- Struktureeritud ja piiritletud ülesanded — klassifitseerimine, eraldamine ja tuntud dokumendi kokkuvõtte tegemine.
- **Tööriistakutsed** — otsustamine, millist funktsiooni ja milliste argumentidega kutsuda.
- Oma andmetega kiire, odav ja privaatne katsetamine.

**SLM-id on nõrgemad järgmistes ülesannetes:**

- Avatud lõpuga mitmeetapiline arutlus suure konteksti põhjal.
- Laiad maailmateadmised (nad on vähem näinud ja unustavad rohkem).

Seega on kohalike agentide puhul parim strateegia järgmine: **lase SLM-il töö koordineerida ja tööriistadel raske töö ära teha.** Mudel ei pea *tundma* sinu koodibaasi — ta peab teadma, millal kutsuda `read_file` ja `search_docs`. See sobib hästi SLM-i tugevustega.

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

**Microsoft Foundry Local** on kerge käituskeskkond, mis laadib mudelid alla, haldab neid ja pakub neid täielikult sinu masinas. Meie jaoks on selle tähtsaim omadus see, et see pakub **OpenAI-ga ühilduvat HTTP-lõpp-punkti** — see tähendab, et OpenAI SDK ja Microsoft Agendiraamistiku OpenAI klient töötavad sellega, kui muudad vaid `base_url`. Kõik, mida agentide loomise kohta õppisid, on otse kasutatav; muutub vaid lõpp-punkt, mis liigub pilvest `localhost`.

Foundry Local valib automaatselt ka sinu riistvarale sobivaima mudeliversiooni — protsessoriversiooni, CUDA/graafikaprotsessoriversiooni või NPU-versiooni — nii et sa ei pea iga masina jaoks käsitsi optimeerima.

### Seadistamine

Installi Foundry Local (vaata oma operatsioonisüsteemi jaoks [dokumentatsiooni](https://learn.microsoft.com/azure/foundry-local/get-started) ja)veendu seejärel, et see töötab:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kui teenus töötab, on sul kohalik OpenAI-ga ühilduv lõpp-punkt (tavaliselt `http://localhost:PORT/v1`). Märkmik kasutab `foundry-local-sdk` mudeli allalaadimiseks ja laadimiseks ning lõpp-punkti käivitamiseks, seejärel loeb URL-i SDK-st, nii et sa ei pea porti koodi sisse kirjutama.

## Qweni funktsioonikutsed: miks see on oluline

Agent on agent ainult siis, kui ta saab tööriistu kasutada. Paljud SLM-id oskavad vestelda, kuid nende tööriistakutsed on ebausaldusväärsed või vigase vorminguga. **Qweni** mudelid on treenitud funktsioonikutsete jaoks ning väljastavad järjepidevalt korrektselt vormindatud tööriistakutsete struktuure — just see muudab kohaliku vestlusmudeli kohalikuks *agendiks*.

Töövoog on tavaline, juba tuttav tööriistakutsete tsükkel, mis lihtsalt töötab seadmes:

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

Dokumentatsiooniotsing on koht, kus kohalikud agendid end tõestavad. Selle asemel et loota, et SLM on sinu raamistiku dokumentatsiooni pähe õppinud, põimi see dokumentatsioon **kohalikku vektorandmebaasi** ja lase agendil vajaduse korral asjakohased lõigud üles leida.

Kasutame **Chroma’t**, — protsessi sees töötavat vektorihoidlat, mille haldamiseks pole serverit vaja. Kogu töövoog on kohalik: kohalik põimimismudel → kohalikud vektorid → kohalik otsing → kohalik SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

See on sama agentse RAG-i muster nagu 5. õppetükis — ainus erinevus on see, et kõik komponendid töötavad sinu masinas.

## Kohalikud MCP-serverid

[MCP](../11-agentic-protocols/README.md) on andmevahetusprotokoll, mitte pilveteenus. MCP-server võib töötada kohaliku protsessina `stdio`, pakkudes sinu agendile tööriistu standardprotokolli kaudu. Nii saad kasutada üha laienevat MCP-serverite ökosüsteemi — juurdepääs failisüsteemile, Giti toimingud, andmebaasipäringud — täielikult võrguühenduseta.

Turvalisuse olukord erineb pilve omast, kuid turvalisus pole olematu: kohalik MCP-server töötab endiselt sinu kasutajaõigustega, seega piira selle ligipääsu (projektikataloogiga, mitte kogu kodukataloogiga) ning käsitle selle väljundeid kontrollimist vajavate sisenditena.

## Pilve ja kohaliku keskkonna hübriidmustrid

Kohalik lahendus esikohal ei tähenda ainult kohalikku lahendust. Küpsed süsteemid suunavad päringuid tundlikkuse ja keerukuse põhjal:

| Olukord | Kus see töötab |
| --- | --- |
| Tundlik kood / andmed või võrguühenduseta töö | **Kohalik SLM** |
| Lihtne, piiritletud ülesanne | **Kohalik SLM** (odav ja kiire) |
| Raske mitmeetapiline arutlus mittetundlike andmete põhjal | **Pilvemudel** |
| Kõik katkestuse ajal | **Kohalik SLM** (sujuv toime vähenemine) |

See peegeldab **mudelite suunamise** ideed 16. õppetükist — ainult et üks „mudelitest” on nüüd sinu enda masin. Vastupidav lahendus kasutab pilve kättesaamatuse korral kohalikku mudelit, nii et agendi kvaliteet langeb, mitte agent ei lakka töötamast.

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

## Praktiline ülesanne: kohalik inseneriassistent

Ava [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ja lahenda ülesanded. Ehitad **kohaliku inseneriassistendi** mis töötab täielikult sinu tööjaamas ja oskab:

1. **kasutada tööriistu** — Qweni funktsioonikutsete kaudu Foundry Localis.
2. **teha kohalikke failitoiminguid** — loetleda ja lugeda projektikataloogi faile.
3. **analüüsida koodi** — esitada lähtefaili põhistatistikat.
4. **otsida dokumentatsioonist** — teha dokumentatsioonikausta põhjal kohalikku RAG-i, kasutades Chroma’t.
5. **kasutada MCP-d** — luua ühendus kohaliku MCP-serveriga (ja jätta see viisakalt vahele, kui ühtegi pole seadistatud).

Pilves järeldamist ei kasutata kordagi.

### Läbikäik

Assistent loob Foundry Localiga ühenduse OpenAI-ga ühilduva lõpp-punkti kaudu, nii et agendi kood näeb välja peaaegu samasugune nagu pilveõppetükkides — muutub ainult klient:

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

Tööriistad on tavalised Pythoni funktsioonid, mille ligipääs on piiratud projektikataloogiga:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Pane tähele liivakasti kontrolli — ka kohalikult töötav suvalisi radu lugev tööriist on turvarisk. Märkmik piirab iga tööriista ühe projektijuurega.

## Teadmiste kontroll

Kontrolli enne ülesande juurde asumist, kas oled teemast aru saanud.

**1. Nimeta kaks konkreetset põhjust, miks agenti pilve asemel kohalikult käitada.**

<details>
<summary>Vastus</summary>

Sobivad ükskõik millised kaks järgmistest: **privaatsus** (kood ja andmed ei lahku kunagi masinast), **kulu** (iga tokeni põhist järeldamistasu pole), ja **võrguühenduseta kasutamise võimalus** (töötab ilma võrguühenduseta — lennukis, turvalises asutuses või katkestuse ajal). Regulatiivsed/nõuded, mis keelavad andmete seadmest välja saatmise, on privaatsuse kaalutluse levinud põhjus.
</details>

**2. Kuidas peaksid kohalikus agendis SLM ja selle tööriistad töö omavahel jagama ning miks?**

<details>
<summary>Vastus</summary>

Lase SLM-il **tööd koordineerida** (ja otsustada, millist tööriista ning milliste argumentidega kutsuda) ning lase **tööriistadel raske töö ära teha** (faile lugeda, dokumente otsida ja tulemusi arvutada). SLM-id on tugevad piiritletud otsustes, näiteks tööriista valikus, kuid nõrgemad laiade teadmiste ja pika mitmeetapilise arutluse puhul, seega kasutavad tööriistad nende tugevusi hästi ära.
</details>

**3. Mis võimaldab Foundry Localiga pilveagentide koodi taaskasutada?**

<details>
<summary>Vastus</summary>

Foundry Local pakub **OpenAI-ga ühilduvat HTTP-lõpp-punkti**. OpenAI SDK ja Agendiraamistiku OpenAI klient töötavad sellega, kui muuta ainult `base_url` (ning kasutada kohalikku asendus-API-võtit). Kõik muu agendi koodis jääb samaks.
</details>

**4. Miks kasutame suvalise SLM-i asemel just Qweni funktsioonikutsete mudelit?**

<details>
<summary>Vastus</summary>

Sest agent peab väljastama usaldusväärseid ja korrektselt vormindatud **tööriistakutseid**. Paljud SLM-id oskavad vestelda, kuid väljastavad vigase või ebaühtlase vorminguga tööriistakutseid. Qweni mudelid on treenitud funktsioonikutsete jaoks ning väljastavad järjepidevaid tööriistakutseid, mis muudab kohaliku vestlusmudeli toimivaks kohalikuks agendiks.
</details>

**5. Millised komponendid töötavad kohaliku RAG-i töövoos masinas?**

<details>
<summary>Vastus</summary>

Kõik komponendid: põimimismudel, vektorandmebaas (Chroma kettal), otsingusamm ja SLM. Dokumendid põimitakse, talletatakse ja leitakse kohalikult ning kohalik mudel arutleb nende põhjal — ükski komponent ei puutu pilve.
</details>

**6. Kohalik MCP-server töötab sinu masinas. Kas see tähendab, et see on automaatselt turvaline? Milliseid ettevaatusabinõusid peaksid ikkagi rakendama?**

<details>
<summary>Vastus</summary>

Ei. Kohalik MCP-server töötab sinu kasutajaõigustega, seega pääseb see ligi kõigele, millele sinagi. Piira selle ligipääsu vajalikuga (näiteks ühe projektikataloogiga kogu kodukataloogi asemel) ning kontrolli selle väljundeid enne nende põhjal tegutsemist.
</details>

**7. Kirjelda mõistlikku hübriidset suunamisreeglit, mis kasutab kohalikku mudelit.**

<details>
<summary>Vastus</summary>

Suunake tundlikud või võrguühenduseta päringud kohalikule SLM-ile; suunake lihtsad piiritletud ülesanded kiiruse ja väiksemate kulude nimel kohalikule SLM-ile; suunake keeruline mitmeetapiline arutlus mittetundlike andmete põhjal pilvemudelile; ning kasutage pilve kättesaamatuse korral varuvariandina kohalikku SLM-i, et agent saaks sujuvalt piiratumalt töötada, selle asemel et lakata töötamast. See on mudelite suunamine (16. õppetükk) kus üks mudelitest on kohalik masin.
</details>

**8. Kui palju RAM-i on realistlikult minimaalselt vaja selles õppetükis kasutatava kohaliku agendi käitamiseks ja mida lisamälu võimaldab?**

<details>
<summary>Vastus</summary>

Umbes **8 GB** on realistlik miinimum; 16 GB või rohkem on mugav. Rohkem RAM-i võimaldab käitada suuremaid ja võimekamaid mudeleid ning hoida mälus rohkem konteksti. Graafikaprotsessor või NPU kiirendab järeldamist, kuid pole vajalik — kui kiirendi pole saadaval, valib Foundry Local protsessoriversiooni.
</details>

## Ülesanne

Laienda kohalik inseneriassistent **kohalikuks dokumentatsiooniülevaatajaks** enda valitud väikeses projektis (soovi korral kasuta selle hoidla mõnda õppetükikausta).

Sinu esitus peab:

1. **indekseerima päris dokumentatsiooni- või/koodikausta** Chroma’sse (vähemalt viis faili).
2. **Lisa `find_todos` tööriist** mis otsib projektist `TODO`/`FIXME` kommentaare ja tagastab need koos faili- ja reanumbriga — säilitades sama liivakasti kontrolli nagu `read_file`.
3. **Esita agendile kolm küsimust** mis sunnivad seda tööriistu kombineerima: üks puhtalt RAG-i kohta, üks, mis nõuab kindla faili lugemist, ja üks, mis nõuab TODO-de leidmist.
4. **Mõõda seda**: mõõda iga kolme vastuse kestust ja märgi ajad Markdowni lahtrisse. Kommenteeri, kas latentsus on sinu kavandatud töövoo jaoks vastuvõetav.

Seejärel kirjuta lühike lõik selle kohta, **mida viiksid pilve ja mida hoiaksid kohapeal** selle ülevaataja jaoks ja miks. Hindamisel vaadatakse, kas kohalikud komponendid on õigesti ühendatud ja kas sinu hübriidne arutluskäik on põhjendatud — mitte mudeli kvaliteeti.

## Kokkuvõte

Selles õppetunnis ehitasid agendi, mis töötab täielikult sinu enda arvutis:

- **SLM-id** loovutavad laia teadmistepagasi privaatsuse, väiksemate kulude ja võrguühenduseta töötamise nimel — ning paistavad silma siis, kui nad **tööriistu orkestreerivad** selle asemel, et kogu teadmist endas kanda.
- **Foundry Local** pakub seadmes mudeleid **OpenAI-ga ühilduva lõpp-punkti kaudu**, nii et sinu pilveagendi kood töötab ka siin pärast ühe rea muutmist.
- **Qweni funktsioonikutsumise mudelid** muudavad usaldusväärse kohaliku tööriistakutse — ja seega ka kohalike *agentide* — võimalikuks.
- **Kohalik RAG** (Chroma) ja **kohalik MCP** annavad agendile võimalusi ilma, et see masinast lahkuks.
- **Hübriidmustrid** võimaldavad päringuid suunata tundlikkuse ja keerukuse järgi ning kasutada kohalikku lahendust sujuva varuvariandina.

Sellega jõuab juurutamise teekond lõpule: 16. õppetunnis viisid agendid suuremasse mõõtkavasse Microsoft Foundry abil, selles õppetunnis aga tõid need tagasi ühte tööjaama. Järgmises õppetunnis keskendume juurutatud agentide turvalisusele.

## Lisaressursid

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Locali dokumentatsioon</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentatsioon</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qweni funktsioonikutsumise dokumentatsioon</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Mudeli konteksti protokoll (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorandmebaas</a>

## Eelmine õppetund

[Skaleeritavate agentide juurutamine](../16-deploying-scalable-agents/README.md)

## Järgmine õppetund

[Tehisintellekti agentide turvamine](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->