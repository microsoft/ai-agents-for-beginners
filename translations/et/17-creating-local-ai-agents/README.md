# Kohalike tehisintellekti agentide loomine Microsoft Foundry Locali ja Qweniga

![Kohalike tehisintellekti agentide loomine](../../../translated_images/et/lesson-17-thumbnail.f86434c595a408fc.webp)

Eelmine õppetund viis agendid *pilve*. See toob nad *alla* ühele arvutile. Lõpuks on sul töötav inseneri abilind, mis mõtleb, kutsub tööriistu, loeb su faile ja otsib sinu dokumentatsioonist — **ilma ühegi pilvepõhise järeldusteenuseta.**

Miks seda tahaks? Kolm põhjust, mis päriselt inseneritöös pidevalt esile kerkivad:

- **Privaatsus.** Kood ja dokumendid ei lahku kunagi masinast. Ükski päring, lõik ega kliendiandmed ei lähe võrgu kaudu välja.
- **Hind.** Kohalik järeldus ei maksa tokeni kohta. Võid terve päeva katsetada ainult elektriarve eest.
- **Võrgust sõltumatus.** Lennukis, turvalises rajatises või katkestuse ajal agent ikkagi töötab.

Püüad metsiku pilvemudeli vastu kaubelda **Väikese keelemudeliga (SLM)**, mis jookseb su protsessoris (CPU), graafikakaardil (GPU) või neuronuumprotsessoris (NPU). Selle õppetunni mõte on teha agente, kes on selles raamistikus *tublid*, mitte teeselda, et piiranguid pole.

## Sissejuhatus

See õppetund käsitleb:

- **Väikesed keelemudelid (SLMid)** — mis need on, kus nad säravad ja kus mitte.
- **Microsoft Foundry Local** — käituslagi, mis laeb mudelid alla ja teenindab neid seadmel **OpenAI-kompatibeilse API** kaudu.
- **Qweni funktsioonikõne mudelid** — SLMid, mis usaldusväärselt kutsuvad tööriistu, mis teeb võimalikuks kohaliku *agendi* (mitte ainult kohaliku kassi).
- **Kohalikud tööriistad, kohalik RAG ja kohalik MCP** — annavad agendile võimekuse ka ilma pilveta.
- **Hübriidlahendused** — millal asju kohapeal hoida ja millal pilve poole sirutada.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- Selgitada SLMide kompromisse ja valida sobivad kohalikud agentide kasutusjuhtumid.
- Teenindada Qweni mudelit kohapeal Foundry Localiga ja ühendada sellega läbi OpenAI-kompatibeilse otsapunkti.
- Ehitatud tööriistakutsetega agent, mis töötab täielikult su tööjaamas.
- Lisada kohalik RAG oma dokumentidele kohaliku vektorandmebaasi (Chroma) abil.
- Ühendada agent kohaliku MCP serveriga ja mõelda hübriidsete kohalike/pilvelahenduste peale.

## Eeltingimused

See õppetund eeldab, et oled eelnevad õppetunnid läbinud ja kaasaskäivad:

- [Tööriistade kasutus](../04-tool-use/README.md) (õppetund 4) ja [Agentlik RAG](../05-agentic-rag/README.md) (õppetund 5).
- [Agentlikud protokollid / MCP](../11-agentic-protocols/README.md) (õppetund 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (õppetund 14).

Vajad ka:

- Arendajatööjaama. **8 GB RAM on realistlik miinimum**; 16 GB+ on mugav. GPU või NPU aitab, kuid pole tingimata vajalik.
- **Microsoft Foundry Local** paigaldatud (vt allpool seadistuse osa).
- Python 3.12+ ja pakettide komplekt reposti [`requirements.txt`](../../../requirements.txt), ning `foundry-local-sdk` (2.x), `openai` ja `chromadb` selle õppetunni jaoks.

## Väikesed keelemudelid: õige tööriist kohalikuks tööks

Piiriäärne pilvemudel omab sadu miljardeid parameetreid ja selle taga on andmekeskus. SLM-il on paar miljardit parameetrit ja see peab mahtuma sinu sülearvuti RAM-i. See erinevus seab selged ootused.

**SLMid on head järgmistes valdkondades:**

- Struktureeritud, piiratud ülesanded — klassifitseerimine, ekstraheerimine, tuntud dokumendi kokkuvõtete tegemine.
- **Tööriistade kutsumine** — otsustamine, millist funktsiooni kutsuda ja milliste argumentidega.
- Kiire, odav ja privaatne iteratsioon sinu enda andmete peal.

**SLMid on nõrgemad järgmistes valdkondades:**

- Avatud lõputu, mitmehüppelise järeldamise tegemine suure konteksti ulatuses.
- Lai maailmateadmine (nad on vähem näinud ja unustavad rohkem).

Kohalike agentide võitjate strateegia on seega: **las SLM koordineerib ja lase tööriistadel teha raske töö.** Mudelil ei ole vaja *tunda* sinu koodibaasi — ta peab teadma, millal kutsuda `read_file` ja `search_docs`. See mängib otseselt SLM-i tugevustele.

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

**Microsoft Foundry Local** on kerge jooksutuskeskkond, mis laadib, haldab ja pakub mudeleid täielikult sinu masinas. Meie jaoks on selle kõige olulisem omadus see, et see avab **OpenAI-ga ühilduva HTTP lõpp-punkti** — mis tähendab, et OpenAI SDK ja Microsoft Agent Frameworki OpenAI klient töötavad selle vastu ainult ühe `base_url` muutusega. Kõik, mida sa oled õppinud agentide ehitamisest, kandub otse üle; ainult lõpp-punkt liigub pilvest kohalikku `localhost`.

Foundry Local valib automaatselt sinu riistvarale parima mudeli ehituse — kas CPU ehitus, CUDA/GPU ehitus või NPU ehitus — nii et sa ei pea igal masinal eraldi optimeerima.

### Seadistamine

Installi Foundry Local (vaata [dokumentatsiooni](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) oma OS-i jaoks) ja siis kinnita, et see töötab:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kui teenus töötab, on sul kohalik, OpenAI-ga ühilduv lõpp-punkt (tavaliselt `http://localhost:PORT/v1`). Märkmik kasutab mudeli allalaadimiseks ja laadimiseks ning lõpp-punkti käivitamiseks `foundry-local-sdk` rakendust, seejärel loeb SDK-st URL-i, nii et sul ei ole vaja porti käsitsi kodeerida.

## Qwen funktsioonikutsed: miks see on oluline

Agent on alles agent, kui ta saab tööriistu kutsuda. Paljud SLM-id oskavad vestelda, kuid toodavad ebausaldusväärseid, valesti vormistatud tööriistakutseid. **Qwen** mudelid on treenitud funktsioonide kutsumiseks ja toodavad järjepidevalt korrektselt vormistatud tööriistakutseid — just see muudab kohalikust vestlusmudelist kohaliku *agendi*.

Protsess on standardne tööriistakutse tsükkel, mida sa juba tead, lihtsalt jookseb seadmes:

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

Dokumentatsiooni otsing on koht, kus kohalikud agendid oma väärtust näitavad. Selle asemel, et loota, et SLM on su raamatu raamatu dokumente pähe õppinud, manustad need dokumendid **kohalikku vektandmebaasi** ja lased agendil vajadusel asjakohaseid fragmente otsida.

Me kasutame **Chromat**, manustatud vektoripoodi, mis töötab protsessis ega nõua serverit haldamiseks. Torujuhtme kõik osad on kohalikud: kohalik manustamismudel → kohalikud vektorid → kohalik otsing → kohalik SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

See on sama Agentic RAG muster nagu Loees 5 — ainus erinevus on see, et iga komponent töötab sinu arvutis.

## Kohalikud MCP serverid

[MCP](../11-agentic-protocols/README.md) on transpordiprotokoll, mitte pilveteenus. MCP server saab töötada kohalikus protsessis `stdio`, pakkudes agendile tööriistu standardprotokolli kaudu. See võimaldab tööriistade ökosüsteemi taaskasutamist — failisüsteemi ligipääs, git operatsioonid, andmebaasi päringud — täiesti võrguühenduseta.

Turvapostuur on pilvest erinev, kuid mitte puuduv: kohalik MCP server töötab ikkagi sinu kasutaja õigustega, seega määra, millele ta ligi pääseb (näiteks projekti kaust, mitte kogu kodukataloog) ja käsitle selle väljundeid sisenditena valideerimiseks.

## Hübriidpilve ja kohaliku mustrid

Kohalik-esmane ei tähenda ainult kohalikku. Küpsed süsteemid suunavad tundlikkuse ja raskuse järgi:

| Situatsioon | Kus see jookseb |
| --- | --- |
| Tundlik kood / andmed või võrguühenduseta | **Kohalik SLM** |
| Lihtne, piiratud ülesanne | **Kohalik SLM** (odav, kiire) |
| Raske mitmeastmeline järeldamine mitte-tundlike andmete üle | **Pilvemudel** |
| Kõik, katkestuse ajal | **Kohalik SLM** (sujuv degradeerumine) |

See peegeldab **mudelite marsruutimise** ideed Lesson 16-st — ainus vahe on see, et üks "mudelitest" on nüüd sinu enda masin. Vastupidav disain varundab pilve puudumisel kohalikku mudelisse, nii et agent degradeerub kvaliteedis, mitte ei ebaõnnestu täielikult.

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

## Praktiline labor: Kohalik inseneriabimees

Ava [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ja lahenda see läbi. Sa ehitad üles **kohaliku inseneriabimehe**, mis töötab täielikult sinu töökohal ja oskab:

1. **Kutsuda tööriistu** — Qweni funktsioonikutsete kaudu Foundry Locali kaudu.
2. **Teha kohalikke failitoiminguid** — loetleda ja lugeda faile projekti kaustas.
3. **Analüüsida koodi** — anda põhimeetrikaid lähtefaili kohta.
4. **Otsida dokumentatsioonist** — kohalik RAG dokumendikaustas Chromaga.
5. **Kasutada MCP-st** — ühendada kohaliku MCP serveriga (sujuva vahelejätmisega, kui ükski pole seadistatud).

Pilvealuse tehisintellekti järeldust ei kasutata.

### Läbivaatus

Abiüksus ühendub Foundry Localiga OpenAI-ga ühilduva lõpp-punkti kaudu, nii et agendi kood näeb peaaegu identne pilveõpetustega — ainult klient on vahetunud:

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

Tööriistad on tavalised Python funktsioonid, mis on piiratud projekti kaustaga:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Pane tähele liivakasti kontrolli — isegi kohapeal on tööriist, mis loeb suvalisi teid, riskantne. Märkmik hoiab iga tööriista piiratud ühele projektijuurele.

## Teadmiste kontroll

Testi oma arusaamist enne järgmist ülesannet.

**1. Too kaks konkreetset põhjust, miks käivitada agent kohapeal pilve asemel.**

<details>
<summary>Vastus</summary>

Suvalised kaks: **privaatsus** (kood ja andmed ei lahku masinast), **kulu** (puudub igatokeniline inference-tasu) ja **võrguühenduseta töövõime** (töötab ilma võrguta — lennukis, turvalises asutuses või katkestuse ajal). Reguleerivad/järgimispiirangud, mis keelavad andmete seadmevälise edastamise, on tavapärane privaatsusele tuginev põhjus.
</details>

**2. Kuidas jaotatakse töö SLM-i ja selle tööriistade vahel kohalikus agendis ning miks?**

<details>
<summary>Vastus</summary>

Lase SLM-il **orkestreerida** (otsustada, millist tööriista milliste argumentidega kutsuda) ja lase **tööriistadel teha raske töö** (failide lugemine, dokumentide hankimine, tulemuste arvutamine). SLM-id on head piiratud otsustes nagu tööriista valik, kuid nõrgemad laialdases teadmises ja pika mitmeastmelise järeldamisega, nii et tööriistade kasutamine mängib nende tugevustele.
</details>

**3. Mis teeb pilveagendi koodi taaskasutamise Foundry Localiga võimalikuks?**

<details>
<summary>Vastus</summary>

Foundry Local pakub välja **OpenAI-ga ühilduva HTTP lõpp-punkti**. OpenAI SDK ja Agent Frameworki OpenAI klient töötavad sellega, muutes ainult `base_url` (kasutades kohalikku kohatäite API võtit). Kõik muu agendi koodi juures jääb samaks.
</details>

**4. Miks me kasutame spetsiaalselt Qweni funktsioonikutsude mudelit, mitte ühtegi SLM-i?**

<details>
<summary>Vastus</summary>

Sellepärast, et agent peab tootma usaldusväärseid, korrektselt vormitud **tööriistakutseid**. Paljud SLM-id oskavad vestelda, kuid annavad valesti vormistatud või ebaühtlaseid tööriistakutseid. Qwen mudelid on treenitud funktsioonikutsed tegema ja toodavad järjepidevaid tööriistakutseid, mis muudab kohaliku vestlusmudeli töötavaks kohalikuks agendiks.
</details>

**5. Millised komponendid töötavad masinas kohalikus RAG torujuhtmes?**

<details>
<summary>Vastus</summary>

Kõik: manustamismudel, vektandmebaas (Chroma, kettal), otsingu samm ja SLM. Dokumendid manustatakse kohapeal, salvestatakse kohapeal, otsitakse kohapeal ja neid analüüsitakse kohaliku mudeli poolt — ükski komponent ei puutu pilve.
</details>

**6. Kohalik MCP server töötab sinu masinas. Kas see teeb selle automaatselt turvaliseks? Milliseid ettevaatusabinõusid peaksid ikkagi kasutama?**

<details>
<summary>Vastus</summary>

Ei ole. Kohalik MCP server töötab sinu kasutaja õigustega, nii et ta pääseb ligi kõigile, millele sina pääsed. Piira tema ligipääs vajalikule (näiteks ühe projekti kataloog, mitte kogu kodukataloog) ja käsitle selle väljundeid enne kasutamist sisenditena validaatori jaoks.
</details>

**7. Kirjelda mõistlikku hübriidmarsruutimise reeglit, mis sisaldab kohalikku mudelit.**

<details>
<summary>Vastus</summary>

Saada tundlikud või võrguühenduseta päringud kohalikule SLM-ile; saada lihtsad piiratud ülesanded kohalikule SLM-ile kiiruse ja kulu tõttu; saada raske mitmeastmeline järeldamine mitte-tundlike andmete põhjal pilvemudelile; ja varunda kohaliku SLM-iga, kui pilv pole saadaval, nii et agent degradeerub sujuvalt ebaõnnestumise asemel. See on mudelite marsruutimine (Lesson 16), kus kohalik masin on üks mudelitest.
</details>

**8. Milline on realistlik minimaalne RAM maht selle tunni kohaliku agendi käivitamiseks ja mida rohkem RAM-i annab?**

<details>
<summary>Vastus</summary>

Umbes **8 GB** on realistlik miinimum; 16 GB+ on mugav. Rohkem RAM-i võimaldab käitada suuremaid, võimekamaid mudeleid ning hoida rohkem konteksti mälus. GPU või NPU kiirendab järeldamist, kuid pole kohustuslik — Foundry Local valib CPU ülesande, kui kiirendajat pole.
</details>

## Ülesanne

Laienda kohalikku inseneriabilist **kohalikuks dokumentatsiooni ülevaatajaks** väikesele sinu valitud projektile (kasuta selle hoidla mõnda lesonmapakku, kui soovid).

Sinu esituses peaks olema:

1. **Indekseeri tõeline dokumentide/koodi kaust** Chromasse (vähemalt viis faili).
2. **Lisa `find_todos` tööriist**, mis skaneerib projekti `TODO`/`FIXME` kommentaaride leidmiseks ja tagastab need koos faili ja reanumbriga — hoides sama liivakasti kontrolli nagu `read_file`.
3. **Esita agendile kolm küsimust**, mis sunnivad seda tööriistu kombineerima: üks puhas RAG küsimus, üks, mis nõuab konkreetse faili lugemist, ja üks, mis nõuab TODOde leidmist.
4. **Mõõda seda**: aja iga kolme vastuse aeg ja märgi need üles markdown-rakku. Kommenteeri, kas latentsus on sinu kavandatud töövoo jaoks vastuvõetav.

Seejärel kirjuta lühike lõik selle kohta, **mida sa selle vaatleja jaoks pilve viiksid ja mida kohapeal hoiaksid**, ning miks. Sind hinnatakse selle järgi, kas kohalikud komponendid on õigesti ühendatud ja kas sinu hübriidlahendus on mõistlik — mitte mudelipõhise kvaliteedi järgi.

## Kokkuvõte

Selles õppetükis ehitasid agendi, mis töötab täielikult sinu enda masinal:

- **SLMid** vahetavad ulatuse privaatsuse, hinna ja võrguvälise töö vastu — ning säravad siis, kui nad **orkestreerivad tööriistu**, mitte ei kanna kogu teadmistepagasit ise.
- **Foundry Local** teenindab mudeleid seadmel OpenAI-ga ühilduva lõpp-punkti taga, nii et sinu pilveagendi kood on lihtsalt ühe reaga teisendatav.
- **Qweni funktsioonikõne mudelid** võimaldavad usaldusväärset kohalikku tööriistakõnet — ja seega kohalikke *agente*.
- **Kohalik RAG** (Chroma) ja **kohalik MCP** annavad agendile võimekuse ilma masinat lahkumata.
- **Hübriidmudelid** lubavad marsruutimist tundlikkuse ja keerukuse järgi, kus kohalik on sujuv tagavaralahendus.

See lõpetab juurutuse arengu: õppetükk 16 skaleeris agente Microsoft Foundrysse ja see õppetükk viis nad tagasi ühe tööjaamani. Järgmine õppetükk keskendub juurutatud agentide turvalisusele.

## Lisamaterjalid

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local dokumentatsioon</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentatsioon</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agendi raamistik</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen funktsioonikõnede dokumentatsioon</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorandmebaas</a>

## Eelmine õppetükk

[Skaleeritavate agentide juurutamine](../16-deploying-scalable-agents/README.md)

## Järgmine õppetükk

[Tehisintellekti agentide turvamine](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->