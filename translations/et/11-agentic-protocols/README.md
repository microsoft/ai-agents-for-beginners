# Agentipõhiste protokollide kasutamine (MCP, A2A ja NLWeb)

[![Agentipõhised protokollid](../../../translated_images/et/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

AI-agentide kasutamise kasvades suureneb ka vajadus protokollide järele, mis tagavad standardiseerimise ja turvalisuse ning toetavad avatud innovatsiooni. Selles õppetunnis käsitleme kolme protokolli, mis püüavad seda vajadust rahuldada: Model Context Protocol (MCP), Agent to Agent (A2A) ja Natural Language Web (NLWeb).

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

• Kuidas **MCP** võimaldab AI-agentidel kasutajate ülesannete täitmiseks kasutada väliseid tööriistu ja andmeid.

• Kuidas **A2A** võimaldab eri AI-agentidel omavahel suhelda ja koostööd teha.

• Kuidas **NLWeb** toob loomuliku keele liidesed igale veebisaidile, võimaldades AI-agentidel sisu avastada ja sellega suhelda.

## Õpieesmärgid

• **Määratleda** MCP, A2A ja NLWebi põhieesmärk ja eelised AI-agentide kontekstis.

• **Selgitada**, kuidas iga protokoll hõlbustab LLM-ide, tööriistade ja teiste agentide vahelist suhtlust ja interaktsiooni.

• **Tunda ära**, millist eraldiseisvat rolli iga protokoll keerukate agentipõhiste süsteemide loomisel täidab.

## Model Context Protocol

**Model Context Protocol (MCP)** on avatud standard, mis pakub standardiseeritud viisi, kuidas rakendused saavad LLM-idele konteksti ja tööriistu edastada. See toimib universaalse adapterina erinevate andmeallikate ja tööriistadega, millega AI-agendid saavad ühtsel viisil ühenduse luua.

Vaatame MCP komponente, selle eeliseid võrreldes otsese API kasutamisega ning näidet selle kohta, kuidas AI-agendid võivad MCP-serverit kasutada.

### MCP põhikomponendid

MCP töötab **klient-server-arhitektuuril** ning selle põhikomponendid on järgmised:

• **Hostid** on LLM-rakendused (näiteks koodiredaktor nagu VSCode), mis alustavad ühendusi MCP-serveriga.

• **Kliendid** on hostrakenduse komponendid, mis hoiavad serveritega üks-ühele ühendusi.

• **Serverid** on kerged programmid, mis pakuvad kindlaid võimalusi.

Protokoll sisaldab kolme põhielementi, mis määratlevad MCP-serveri võimalused:

• **Tööriistad**: need on konkreetsed toimingud või funktsioonid, mida AI-agent saab toimingu tegemiseks välja kutsuda. Näiteks võib ilmateenuse server pakkuda tööriista „get weather“ või e-kaubanduse server tööriista „purchase product“. MCP-serverid kirjeldavad oma võimaluste loendis iga tööriista nime, kirjeldust ning sisendi ja väljundi skeemi.

• **Ressursid**: need on kirjutuskaitstud andmeüksused või dokumendid, mida MCP-server saab pakkuda ning mida kliendid saavad vajaduse korral hankida. Näited hõlmavad failide sisu, andmebaasikirjeid ja logifaile. Ressursid võivad olla teksti kujul (näiteks kood või JSON) või binaarkujul (näiteks pildid või PDF-failid).

• **Promptid**: need on eelmääratletud mallid, mis pakuvad soovitatud prompt'e ning võimaldavad keerukamaid töövooge.

### MCP eelised

MCP pakub AI-agentidele olulisi eeliseid:

• **Dünaamiline tööriistade avastamine**: agendid saavad serverilt dünaamiliselt nimekirja saadaolevatest tööriistadest koos nende kirjeldustega. See erineb traditsioonilistest API-dest, mis nõuavad integratsioonide jaoks sageli staatilist koodi, mistõttu tuleb iga API muudatuse korral koodi uuendada. MCP pakub „integreeri üks kord“ lähenemist, mis muudab süsteemi kohanemisvõimelisemaks.

• **Koostalitlusvõime eri LLM-ide vahel**: MCP töötab erinevate LLM-idega, pakkudes paindlikkust põhimudelite vahetamiseks ja nende jõudluse hindamiseks.

• **Standardiseeritud turvalisus**: MCP sisaldab standardset autentimismeetodit, mis lihtsustab laiendamist täiendavate MCP-serverite juurdepääsu lisamisel. See on lihtsam kui eri traditsiooniliste API-de jaoks erinevate võtmete ja autentimistüüpide haldamine.

### MCP näide

![MCP diagramm](../../../translated_images/et/mcp-diagram.e4ca1cbd551444a1.webp)

Kujutage ette, et kasutaja soovib broneerida AI-assistendi abil lennu, kasutades MCP-d.

1. **Ühenduse loomine**: AI-assistent (MCP-klient) loob ühenduse lennufirma pakutava MCP-serveriga.

2. **Tööriistade avastamine**: klient küsib lennufirma MCP-serverilt: „Millised tööriistad teil saadaval on?“ Server vastab tööriistadega nagu „search flights“ ja „book flights“.

3. **Tööriista väljakutsumine**: seejärel palute AI-assistendil: „Palun otsi lendu Portlandist Honolulusse.“ AI-assistent teeb oma LLM-i abil kindlaks, et peab välja kutsuma tööriista „search flights“, ning edastab MCP-serverile asjakohased parameetrid (lähtekoht, sihtkoht).

4. **Täitmine ja vastus**: MCP-server toimib ümbrisena ja teeb tegeliku päringu lennufirma sisemisse broneerimis-API-sse. Seejärel saab server lennuinfo (nt JSON-andmed) ja saadab selle AI-assistendile tagasi.

5. **Edasine suhtlus**: AI-assistent esitab lennuvariandid. Kui olete lennu valinud, võib assistent kutsuda samas MCP-serveris välja tööriista „book flight“, viies broneerimise lõpule.

## Agentidevaheline protokoll (A2A)

Kui MCP keskendub LLM-ide ühendamisele tööriistadega, siis **agentidevaheline protokoll (A2A)** läheb sammu võrra kaugemale, võimaldades eri AI-agentidel suhelda ja koostööd teha. A2A ühendab eri organisatsioonides, keskkondades ja tehnoloogiavirnades töötavad AI-agendid, et lahendada ühist ülesannet.

Vaatleme A2A komponente ja eeliseid ning näidet selle rakendamise kohta meie reisi rakenduses.

[Reisiagendi märkmik](./code_samples/11-a2a-agent-framework.ipynb) edastab sõnumeid agentide vahel ühes Pythoni protsessis. See kasutab [kursuse tavapärast seadistust](../00-course-setup/README.md), mitte A2A klienti ega serverit.

Selle asemel kaug-A2A-agendiga ühenduse loomiseks installige samasse keskkonda [valikulised A2A sõltuvused](../../../11-agentic-protocols/code_samples/requirements-a2a.txt). Käivitage hoidla juurkataloogist `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. See installib Microsofti eelvaate `agent-framework-a2a` adapteri ja sellega ühilduva `a2a-sdk` protokolliteegi. Kliendi näite leiate juhistest [Ühenduse loomine A2A-agendiga](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python).

### A2A põhikomponendid

A2A keskendub agentidevahelise suhtluse võimaldamisele ning sellele, et agendid saaksid kasutaja alamülesande lahendamiseks koostööd teha. Protokolli iga komponent aitab sellele kaasa:

#### Agent Card

Sarnaselt sellele, kuidas MCP-server jagab tööriistade loendit, sisaldab Agent Card järgmist:
- Agendi nimi.
- **Üldiste ülesannete kirjeldus**, mida agent täidab.
- **Konkreetsete oskuste loend** koos kirjeldustega, mis aitavad teistel agentidel (või isegi inimestel) mõista, millal ja miks nad sooviksid seda agenti välja kutsuda.
- Agendi **praegune lõpp-punkti URL**
- Agendi **versioon** ja **võimekused**, näiteks voogvastused ja tõuketeavitused.

#### Agendi täitja

Agendi täitja vastutab **kasutaja vestluse konteksti edastamise eest kaugagendile**; kaugagent vajab seda täidetava ülesande mõistmiseks. A2A-serveris kasutab agent sissetulevate päringute analüüsimiseks ja ülesannete täitmiseks oma suurt keelemudelit (LLM) ning sisemisi tööriistu.

#### Artefakt

Kui kaugagent on soovitud ülesande täitnud, luuakse selle töö tulemusest artefakt. Artefakt **sisaldab agendi töö tulemust**, **tehtud töö kirjeldust** ja **tekstilist konteksti**, mis protokolli kaudu edastatakse. Pärast artefakti saatmist suletakse ühendus kaugagendiga, kuni seda uuesti vaja läheb.

#### Sündmuste järjekord

Seda komponenti kasutatakse **uuenduste haldamiseks ja sõnumite edastamiseks**. See on agentipõhiste süsteemide töökeskkonnas eriti oluline, et vältida agentidevahelise ühenduse sulgemist enne ülesande täitmist, eriti kui ülesande täitmine võib võtta kauem aega.

### A2A eelised

• **Tõhusam koostöö**: see võimaldab eri teenusepakkujate ja platvormide agentidel suhelda, konteksti jagada ja koostööd teha, hõlbustades sujuvat automatiseerimist süsteemide vahel, mis tavapäraselt pole omavahel ühendatud.

• **Paindlikkus mudeli valikul**: iga A2A-agent saab ise otsustada, millist LLM-i oma päringute teenindamiseks kasutada, võimaldades agentide kaupa optimeeritud või peenhäälestatud mudeleid. See erineb mõnest MCP kasutusjuhtumist, kus ühendus luuakse ühe LLM-iga.

• **Sisseehitatud autentimine**: autentimine on integreeritud otse A2A protokolli, pakkudes agentidevahelisele suhtlusele tugevat turberaamistikku.

### A2A näide

![A2A diagramm](../../../translated_images/et/A2A-Diagram.8666928d648acc26.webp)

Laiendame oma reisibroneeringu stsenaariumi, kuid kasutame seekord A2A-d.

1. **Kasutaja päring mitmeagendilisele süsteemile**: kasutaja suhtleb „Reisiagendi“ A2A kliendi/agendiga, öeldes näiteks: „Palun broneeri mulle järgmiseks nädalaks terve reis Honolulusse, sealhulgas lennud, hotell ja rendiauto.“

2. **Reisiagendi orkestreerimine**: reisiagent saab selle keeruka päringu. Ta kasutab ülesande üle arutlemiseks oma LLM-i ja teeb kindlaks, et peab suhtlema teistele valdkondadele spetsialiseerunud agentidega.

3. **Agentidevaheline suhtlus**: reisiagent kasutab seejärel A2A protokolli, et luua ühendus järgnevate agentidega, näiteks „Lennufirma agendi“, „Hotelli agendi“ ja „Autorendi agendiga“, mille on loonud eri ettevõtted.

4. **Ülesannete delegeeritud täitmine**: reisiagent saadab neile spetsialiseerunud agentidele konkreetsed ülesanded (nt „Leia lennud Honolulusse“, „Broneeri hotell“, „Rendi auto“). Iga spetsialiseerunud agent, kes kasutab oma LLM-i ja tööriistu (mis võivad ise olla MCP-serverid), täidab oma osa broneerimisest.

5. **Koondvastus**: kui kõik järgnevad agendid on oma ülesanded täitnud, koondab reisiagent tulemused (lennuinfo, hotelli kinnitus, autorendi broneering) ja saadab kasutajale põhjaliku vestlusvormis vastuse.

## Natural Language Web (NLWeb)

Veebisaidid on pikka aega olnud peamine viis, kuidas kasutajad internetis teabele ja andmetele juurde pääsevad.

Vaatame NLWebi komponente ja eeliseid ning näidet, kuidas NLWeb töötab, kasutades meie reisi rakendust.

### NLWebi komponendid

- **NLWebi rakendus (põhiteenuse kood)**: süsteem, mis töötleb loomulikus keeles esitatud küsimusi. See ühendab platvormi eri osad vastuste loomiseks. Seda võib pidada **mootoriks, mis paneb veebisaidi loomuliku keele funktsioonid tööle**.

- **NLWebi protokoll**: see on **veebisaidiga loomulikus keeles suhtlemise põhireeglite kogum**. See saadab vastused tagasi JSON-vormingus (kasutades sageli Schema.orgi). Selle eesmärk on luua lihtne alus „AI-veebile“, nii nagu HTML võimaldas dokumente veebis jagada.

- **MCP-server (Model Context Protocoli lõpp-punkt)**: iga NLWebi seadistus toimib ka **MCP-serverina**. See tähendab, et see saab teiste AI-süsteemidega **jagada tööriistu (näiteks „ask“ meetodit) ja andmeid**. Praktikas muutuvad nii veebisaidi sisu kui ka võimalused AI-agentidele kasutatavaks, võimaldades saidil saada osaks laiemast „agentide ökosüsteemist“.

- **Manustusmudelid**: neid mudeleid kasutatakse **veebisaidi sisu teisendamiseks arvulisteks esitusteks, mida nimetatakse vektoriteks** (manustusteks). Need vektorid jäädvustavad tähenduse kujul, mida arvutid saavad võrrelda ja otsida. Neid hoitakse spetsiaalses andmebaasis ning kasutajad saavad valida, millist manustusmudelit kasutada.

- **Vektorandmebaas (otsingumehhanism)**: see andmebaas **salvestab veebisaidi sisu manustused**. Kui keegi esitab küsimuse, kontrollib NLWeb vektorandmebaasi, et leida kiiresti kõige asjakohasem teave. See esitab võimalike vastuste kiire nimekirja, mis on järjestatud sarnasuse järgi. NLWeb töötab erinevate vektorandmete salvestussüsteemidega, näiteks Qdrant, Snowflake, Milvus, Azure AI Search ja Elasticsearch.

### NLWeb näite varal

![NLWeb](../../../translated_images/et/nlweb-diagram.c1e2390b310e5fe4.webp)

Mõelge taas meie reisibroneeringu veebisaidile, kuid seekord kasutab see NLWebi.

1. **Andmete sisestamine**: reisiveebisaidi olemasolevad tootekataloogid (nt lennupakkumised, hotellikirjeldused ja reisipaketid) vormindatakse Schema.orgi abil või laaditakse RSS-kanalite kaudu. NLWebi tööriistad võtavad need struktureeritud andmed sisse, loovad manustused ja salvestavad need kohalikku või kaugvektorandmebaasi.

2. **Loomuliku keele päring (inimene)**: kasutaja külastab veebisaiti ja menüüdes liikumise asemel sisestab vestlusliidesesse: „Leia mulle järgmiseks nädalaks Honolulus peresõbralik hotell, kus on bassein.“

3. **NLWebi töötlemine**: NLWebi rakendus võtab selle päringu vastu. See saadab päringu mõistmiseks LLM-ile ning otsib samal ajal oma vektorandmebaasist asjakohaseid hotellipakkumisi.

4. **Täpsed tulemused**: LLM aitab andmebaasi otsingutulemusi tõlgendada, leida parimad vasted „peresõbralikkuse“, „basseini“ ja „Honolulu“ kriteeriumide põhjal ning seejärel vormindada loomulikus keeles vastuse. Oluline on see, et vastuses viidatakse veebisaidi kataloogis olevatele päris hotellidele, vältides väljamõeldud teavet.

5. **Suhtlus AI-agendiga**: kuna NLWeb toimib MCP-serverina, saab väline AI-reisiagent luua ühenduse ka selle veebisaidi NLWebi eksemplariga. Seejärel saab AI-agent kasutada veebisaidi otsepäringuks MCP meetodit `ask`: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWebi eksemplar töötleb päringu, kasutades oma restoraniteabe andmebaasi (kui see on laaditud), ja tagastab struktureeritud JSON-vastuse.

### Kas sul on MCP/A2A/NLWebi kohta veel küsimusi?

Liitu [Microsoft Foundry Discordi](https://discord.com/invite/ATgtXmAS5D) kogukonnaga, et kohtuda teiste õppijatega, osaleda vastuvõtuaegadel ja saada vastused oma AI-agentide küsimustele.

## Ressursid

- [MCP algajatele](https://aka.ms/mcp-for-beginners)  
- [Agent Frameworki MCP-tööriistad](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Üleminek MCP SDK 2.x-le](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWebi repositoorium](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Eelmine õppetund

[Tehisintellekti agendid tootmiskeskkonnas](../10-ai-agents-production/README.md)

## Järgmine õppetund

[Konteksti kujundamine tehisintellekti agentidele](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->