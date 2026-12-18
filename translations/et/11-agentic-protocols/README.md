# Agentipõhised protokollid (MCP, A2A ja NLWeb)

[![Agentipõhised protokollid](../../../translated_images/et/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

Tehisintellekti agentide kasutamise kasvades suureneb ka vajadus protokollide järele, mis tagavad standardimise ja turvalisuse ning toetavad avatud innovatsiooni. Selles õppetunnis käsitleme kolme protokolli, mis püüavad sellele vajadusele vastata: Model Context Protocol (MCP), Agent to Agent (A2A) ja Natural Language Web (NLWeb).

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

• Kuidas **MCP** võimaldab tehisintellekti agentidel kasutaja ülesannete täitmiseks kasutada väliseid tööriistu ja andmeid.

• Kuidas **A2A** võimaldab eri tehisintellekti agentidel suhelda ja koostööd teha.

• Kuidas **NLWeb** toob loomuliku keele liidesed igale veebisaidile, võimaldades tehisintellekti agentidel sisu leida ja sellega suhelda.

## Õpieesmärgid

• **Tuvastada** MCP, A2A ja NLWeb-i põhieesmärk ja eelised tehisintellekti agentide kontekstis.

• **Selgitada** kuidas iga protokoll hõlbustab LLM-ide, tööriistade ja teiste agentide vahelist suhtlust ja koostööd.

• **Mõista** millist eri rolli iga protokoll keerukate agentpõhiste süsteemide loomisel täidab.

## Model Context Protocol

Protokoll **Model Context Protocol (MCP)** on avatud standard, mis pakub standarditud viisi, kuidas rakendused saavad LLM-idele konteksti ja tööriistu pakkuda. See võimaldab luua eri andmeallikate ja tööriistadega ühenduse universaalse adapteri abil, millega tehisintellekti agendid saavad ühtsel viisil ühenduda.

Vaatame MCP komponente, selle eeliseid võrreldes API-de otsese kasutamisega ning näidet selle kohta, kuidas tehisintellekti agendid võiksid MCP-serverit kasutada.

### MCP põhikomponendid

MCP kasutab **klient-server-arhitektuuri** ning selle põhikomponendid on järgmised:

• **Hostid** on LLM-rakendused (näiteks koodiredaktor nagu VSCode) mis algatavad ühendused MCP-serveriga.

• **Kliendid** on hostrakenduse komponendid, mis hoiavad serveritega üks-ühele ühendusi.

• **Serverid** on kerged programmid, mis pakuvad konkreetseid funktsioone.

Protokoll hõlmab kolme põhiprimitiivi ehk MCP-serveri pakutavat funktsiooni:

• **Tööriistad**: Need on konkreetsed toimingud või funktsioonid, mida tehisintellekti agent saab toimingu tegemiseks välja kutsuda. Näiteks võib ilmateenus pakkuda tööriista „get weather“ või e-kaubanduse server tööriista „purchase product“. MCP-serverid reklaamivad oma võimaluste loendis iga tööriista nime, kirjeldust ja sisendi/ning väljundi skeemi.

• **Ressursid**: Need on kirjutuskaitstud andmeüksused või dokumendid, mida MCP-server saab pakkuda ja mida kliendid saavad vajaduse korral hankida. Näiteks failide sisu, andmebaasikirjed või logifailid. Ressursid võivad olla tekstilised (näiteks kood või JSON) või binaarsed (näiteks pildid või PDF-id).

• **Viibad**: Need on eelmääratletud mallid, mis pakuvad soovituslikke viipasid ja võimaldavad keerukamaid töövooge.

### MCP eelised

MCP pakub tehisintellekti agentidele olulisi eeliseid:

• **Tööriistade dünaamiline leidmine**: Agendid saavad serverilt dünaamiliselt loendi saadaolevatest tööriistadest koos nende kirjeldustega. See erineb tavapärastest API-dest, mille integreerimiseks tuleb sageli koodis staatilisi määratlusi kasutada, mistõttu iga API muudatus nõuab koodi uuendamist. MCP pakub lähenemist „integreeri üks kord“, mis muudab süsteemi kohanemisvõimelisemaks.

• **Koostalitlusvõime eri LLM-ide vahel**: MCP töötab eri LLM-idega, võimaldades paindlikult põhimudeleid vahetada, et hinnata ja leida parema jõudlusega mudel.

• **Standarditud turvalisus**: MCP sisaldab standardset autentimismeetodit, mis parandab skaleeritavust täiendavatele MCP-serveritele juurdepääsu lisamisel. See on lihtsam kui eri tavapäraste API-de erinevate võtmete ja autentimistüüpide haldamine.

### MCP näide

![MCP diagramm](../../../translated_images/et/mcp-diagram.e4ca1cbd551444a1.webp)

Kujutlege, et kasutaja soovib broneerida lennu MCP-toega tehisintellekti assistendi abil.

1. **Ühenduse loomine**: Tehisintellekti assistent (MCP klient) ühendub lennufirma pakutava MCP-serveriga.

2. **Tööriistade leidmine**: Klient küsib lennufirma MCP-serverilt: „Millised tööriistad on saadaval?“ Server vastab näiteks tööriistadega „search flights“ ja „book flights“.

3. **Tööriista käivitamine**: Seejärel palud tehisintellekti assistendil: „Palun otsi lendu Portlandist Honolulusse.“ Tehisintellekti assistent tuvastab oma LLM-i abil, et peab käivitama tööriista „search flights“, ning edastab asjakohased parameetrid (lähtekoht, sihtkoht) MCP-serverile.

4. **Täitmine ja vastus**: MCP-server toimib vahendajana ja teeb tegeliku päringu lennufirma sisemisele broneerimis-API-le. Seejärel saab server lennuandmed (nt JSON-andmed) ning saadab need tehisintellekti assistendile tagasi.

5. **Edasine suhtlus**: Tehisintellekti assistent esitab lennuvalikud. Kui oled lennu valinud, võib assistent broneeringu lõpuleviimiseks kutsuda samas MCP-serveris esile tööriista „book flight“.

## Agentidevaheline protokoll (A2A)

Kui MCP keskendub LLM-ide tööriistadega ühendamisele, siis **Agent-to-Agent (A2A) protokoll** läheb sammu võrra kaugemale, võimaldades eri tehisintellekti agentidel suhelda ja koostööd teha. A2A ühendab tehisintellekti agente eri organisatsioonides, keskkondades ja tehnoloogiaplatvormidel, et täita ühist ülesannet.

Vaatleme A2A komponente ja eeliseid ning näidet selle kohta, kuidas seda meie reisirakenduses kasutada saaks.

Märkmik [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) vahendab agentide vahel sõnumeid ühes Pythoni protsessis. See kasutab [kursuse standardset seadistust](../00-course-setup/README.md), mitte A2A klienti ega serverit.

Selle asemel et luua ühendus kaugasuv A2A agendiga, installi [valikulised A2A sõltuvused](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) samas keskkonnas. Käivita hoidla juurkataloogis `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. See installib Microsofti eelvaateversiooni `agent-framework-a2a` adapteri ja ühilduva `a2a-sdk` protokolliteegi. Vt [A2A agendiga ühenduse loomine](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) kliendi näidet.

### A2A põhikomponendid

A2A keskendub agentidevahelise suhtluse võimaldamisele ja sellele, et nad teeksid koostööd kasutaja alamülesande täitmiseks. Iga protokolli komponent aitab sellele kaasa:

#### Agendikaart

Sarnaselt sellele, kuidas MCP-server jagab tööriistade loendit, sisaldab agendikaart järgmist:
- agendi nimi.
- Üldiste ülesannete **kirjeldus** , mida agent täidab.
- Konkreetsete oskuste **loend** koos kirjeldustega, mis aitavad teistel agentidel (või isegi inimestel) mõista, millal ja miks nad võiksid seda agenti kasutada.
- Agendi **praegune lõpp-punkti URL** .
- Agendi **versioon** ja **võimalused** , näiteks voogvastused ja tõuketeavitused.

#### Agendi täitur

Agendi täitur vastutab selle eest, et **edastada kasutaja vestluse kontekst kaugagendile**, . Kaugagent vajab seda täidetava ülesande mõistmiseks. A2A-serveris kasutab agent sissetulevate päringute analüüsimiseks ja ülesannete täitmiseks oma suurt keelemudelit (LLM-i) ning sisemisi tööriistu.

#### Artefakt

Kui kaugagent on taotletud ülesande täitnud, luuakse selle töö tulemus artefaktina. Artefakt **sisaldab agendi töö tulemust**, , **tehtud töö kirjeldust**, ja **tekstikonteksti** , mis protokolli kaudu saadetakse. Pärast artefakti saatmist suletakse ühendus kaugagendiga, kuni seda jälle vaja läheb.

#### Sündmuste järjekord

Seda komponenti kasutatakse **uuenduste haldamiseks ja sõnumite edastamiseks**. . See on tootmiskeskkonna agentpõhistes süsteemides eriti oluline, et vältida agentidevahelise ühenduse sulgemist enne ülesande täitmist, eriti kui ülesande täitmine võib võtta kaua aega.

### A2A eelised

• **Tõhustatud koostöö**: See võimaldab eri tarnijate ja platvormide agentidel suhelda, konteksti jagada ja koostööd teha, hõlbustades sujuvat automatiseerimist süsteemides, mis muidu omavahel ühendatud pole.

• **Paindlik mudelivalik**: Iga A2A agent saab ise otsustada, millist LLM-i oma päringute teenindamiseks kasutada, võimaldades valida agendipõhiselt optimeeritud või peenhäälestatud mudeleid. See erineb mõnest MCP kasutusjuhtumist, kus ühendus on ühe LLM-iga.

• **Sisseehitatud autentimine**: Autentimine on integreeritud otse A2A protokolli, pakkudes agentidevahelisele suhtlusele tugevat turberaamistikku.

### A2A näide

![A2A diagramm](../../../translated_images/et/A2A-Diagram.8666928d648acc26.webp)

Vaatame reisibroneeringu näidet edasi, kuid seekord A2A abil.

1. **Kasutaja päring mitmele agendile**: Kasutaja suhtleb „Travel Agent“ A2A kliendiga/agendiga, öeldes näiteks: „Palun broneeri mulle järgmiseks nädalaks kogu reis Honolulusse, sealhulgas lennud, hotell ja rendiauto.“

2. **Reisiagendi koordineerimine**: Reisiagent saab selle keeruka päringu. Ta kasutab oma LLM-i ülesande analüüsimiseks ja otsustab, et peab suhtlema teiste spetsialiseeritud agentidega.

3. **Agentidevaheline suhtlus**: Seejärel kasutab reisiagent A2A protokolli ühenduse loomiseks järgnevate agentidega, näiteks lennufirmaagendi, hotelliagendi ja autorendiagendiga, mille on loonud eri ettevõtted.

4. **Ülesannete delegeeritud täitmine**: Reisiagent saadab spetsialiseeritud agentidele konkreetsed ülesanded (nt „Leia lennud Honolulusse“, „Broneeri hotell“, „Rendi auto“). Iga spetsialiseeritud agent kasutab oma LLM-i ja tööriistu (mis võivad ise olla MCP-serverid)ning täidab broneeringu vastava osa.

5. **Koondatud vastus**: Kui kõik järgnevad agendid on oma ülesanded täitnud, koondab reisiagent tulemused (lennuandmed, hotelli kinnitus, autorendibroneering) ning saadab kasutajale põhjaliku vestlusvormis vastuse.

## Loomuliku keele veeb (NLWeb)

Veebisaidid on pikka aega olnud peamine viis, kuidas kasutajad internetis teabele ja andmetele ligi pääsevad.

Vaatame NLWeb-i erinevaid komponente ja eeliseid ning näidet selle kohta, kuidas NLWeb töötab, kasutades meie reisirakendust.

### NLWeb-i komponendid

- **NLWeb-i rakendus (põhiteenuse kood)**: Süsteem, mis töötleb loomulikus keeles esitatud küsimusi. See ühendab platvormi eri osad vastuste loomiseks. Seda võib pidada veebisaidi loomuliku keele funktsioone käitavaks **mootoriks** .

- **NLWeb-i protokoll**: See on **loomulikus keeles veebisaidiga suhtlemise põhireeglistik** . See saadab vastused tagasi JSON-vormingus (sageli Schema.org-i kasutades). Selle eesmärk on luua lihtne alus „tehisintellekti veebile“, samamoodi nagu HTML võimaldas dokumente veebis jagada.

- **MCP-server (Model Context Protocoli lõpp-punkt)**: Iga NLWeb-i seadistus toimib ka **MCP-serverina**. . See tähendab, et see saab **tööriistu jagada (näiteks „ask“-meetodit) ja andmeid** teiste tehisintellekti süsteemidega. Praktikas võimaldab see tehisintellekti agentidel veebisaidi sisu ja võimalusi kasutada, muutes saidi osaks laiemast „agentide ökosüsteemist“.

- **Manustamismudelid**: Neid mudeleid kasutatakse selleks, et **teisendada veebisaidi sisu arvulisteks esitusteks, mida nimetatakse vektoriteks** (ehk manusteks). Need vektorid kajastavad tähendust viisil, mis võimaldab arvutitel neid võrrelda ja otsida. Vektorid salvestatakse spetsiaalsesse andmebaasi ning kasutajad saavad valida, millist manustamismudelit kasutada.

- **Vektorandmebaas (Otsingumehhanism)**: See andmebaas **salvestab veebisaidi sisu manused**. . Kui keegi esitab küsimuse, otsib NLWeb vektorandmebaasist kiiresti kõige asjakohasema teabe. See esitab võimalike vastuste loendi, mis on sarnasuse järgi järjestatud. NLWeb töötab eri vektorsalvestussüsteemidega, näiteks Qdrant, Snowflake, Milvus, Azure AI Search ja Elasticsearch.

### NLWeb näite varal

![NLWeb](../../../translated_images/et/nlweb-diagram.c1e2390b310e5fe4.webp)

Mõelge taas meie reisibroneeringute veebisaidile, mis töötab seekord NLWeb-i toel.

1. **Andmete sissevõtt**: Reisiveebisaidi olemasolevad tootekataloogid (nt lennupakkumised, hotellikirjeldused, reisipaketid) vormindatakse Schema.org-i abil või laaditakse RSS-kanalite kaudu. NLWeb-i tööriistad võtavad need struktureeritud andmed sisse, loovad manused ja salvestavad need kohalikku või kaugasuvasse vektorandmebaasi.

2. **Loomulikus keeles päring (inimene)**: Kasutaja külastab veebisaiti ja kirjutab menüüdes liikumise asemel vestlusliidesesse: „Leia mulle järgmiseks nädalaks Honolulus peresõbralik hotell, kus on bassein.“

3. **NLWeb-i töötlus**: NLWeb-i rakendus saab selle päringu. See saadab päringu mõistmiseks LLM-ile ning otsib samal ajal vektorandmebaasist asjakohaseid hotellipakkumisi.

4. **Täpsed tulemused**: LLM aitab andmebaasi otsingutulemusi tõlgendada, leida parimad vasted kriteeriumide „peresõbralik“, „bassein“ ja „Honolulu“ põhjal ning koostada seejärel loomulikus keeles vastuse. Oluline on, et vastuses viidatakse veebisaidi kataloogis olevatele päris hotellidele, vältides väljamõeldud teavet.

5. **Tehisintellekti agendi suhtlus**: Kuna NLWeb toimib MCP-serverina, saab väline tehisintellekti reisiagent samuti selle veebisaidi NLWeb-i eksemplariga ühenduda. Seejärel saab tehisintellekti agent kasutada `ask` MCP-meetodit veebisaidi otsepäringuks: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-i eksemplar töötleks päringu, kasutades oma restoraniandmebaasi (kui see on laaditud)ning tagastaks struktureeritud JSON-vastuse.

### Kas sul on veel küsimusi MCP/A2A/või NLWeb-i kohta?

Liitu [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D) , et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentidega seotud küsimustele.

## Ressursid

- [MCP algajatele](https://aka.ms/mcp-for-beginners)  
- [Agent Frameworki MCP-tööriistad](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [MCP SDK 2.x-ile üleminek](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWebi hoidla](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Eelmine õppetund

[Tehisintellektiagendid tootmises](../10-ai-agents-production/README.md)

## Järgmine õppetund

[Kontekstiinseneeria tehisintellektiagentidele](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->