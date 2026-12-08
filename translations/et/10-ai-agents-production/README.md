# Tehisintellekti agendid tootmiskeskkonnas: jälgitavus ja hindamine

[![Tehisintellekti agendid tootmiskeskkonnas](../../../translated_images/et/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kui tehisintellekti agendid liiguvad katseprototüüpidest pärisrakendustesse, muutub oluliseks oskus mõista nende käitumist, jälgida nende jõudlust ja nende väljundeid süstemaatiliselt hinnata.

## Õpieesmärgid

Pärast selle õppetüki läbimist oskad/mõistad järgmist:
- Agendi jälgitavuse ja hindamise põhimõisted
- Agendi jõudluse, kulude ja tõhususe parandamise meetodid
- Mida ja kuidas oma tehisintellekti agente süstemaatiliselt hinnata
- Kuidas tehisintellekti agentide tootmiskeskkonda juurutamisel kulusid hallata
- Kuidas Microsoft Agent Frameworkiga loodud agente instrumenteerida

Eesmärk on anda sulle teadmised, mille abil muuta oma „mustad kastid“ läbipaistvateks, hallatavateks ja töökindlateks süsteemideks.

_**Märkus:** Oluline on juurutada turvalisi ja usaldusväärseid tehisintellekti agente. Tutvu ka õppetükiga [Usaldusväärsete tehisintellekti agentide loomine](../06-building-trustworthy-agents/README.md)._

## Jäljed ja lõigud

Jälgitavustööriistad, nagu [Langfuse](https://langfuse.com/) või [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), kujutavad agendi käivitusi tavaliselt jälgede ja lõikudena.

- **Jälg** tähistab agendi kogu ülesannet algusest lõpuni (näiteks kasutaja päringule vastamist).
- **Lõigud** on jälje üksikud sammud (näiteks keelemudeli kutsumine või andmete hankimine).

![Jälgede puu Langfuse'is](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ilma jälgitavuseta võib tehisintellekti agent tunduda „musta kastina“ – selle sisemine olek ja arutluskäik on läbipaistmatud, mistõttu on probleeme keeruline diagnoosida ja jõudlust optimeerida. Jälgitavuse abil muutuvad agendid „klaaskastideks“, mis pakuvad läbipaistvust, mis on oluline usalduse loomiseks ja selle tagamiseks, et nad töötaksid kavandatud viisil.

## Miks on jälgitavus tootmiskeskkondades oluline?

Tehisintellekti agentide tootmiskeskkondadesse viimine toob kaasa uued väljakutsed ja nõuded. Jälgitavus pole enam lihtsalt tore lisavõimalus, vaid kriitilise tähtsusega võimekus:

*   **Silumine ja algpõhjuse analüüs**: kui agent ebaõnnestub või annab ootamatu väljundi, aitavad jälgitavustööriistad leida jäljed, mille abil vea allikas kindlaks teha. See on eriti oluline keerukate agentide puhul, mis võivad hõlmata mitut LLM-i kutset, tööriistade kasutamist ja tingimusloogikat.
*   **Latentsuse ja kulude haldamine**: tehisintellekti agendid toetuvad sageli LLM-idele ja muudele välistele API-dele, mille eest võetakse tasu tokeni või kutse alusel. Jälgitavus võimaldab neid kutseid täpselt jälgida ning aitab tuvastada toiminguid, mis on ülemäära aeglased või kallid. Nii saavad meeskonnad optimeerida viipasid, valida tõhusamaid mudeleid või kujundada töövood ümber, et hallata töökulusid ja tagada hea kasutajakogemus.
*   **Usaldus, ohutus ja nõuetele vastavus**: paljudes rakendustes on oluline tagada, et agendid käituksid turvaliselt ja eetiliselt. Jälgitavus annab agentide tegevuste ja otsuste kohta auditeerimisjälje. Seda saab kasutada probleemide (nt viibamanipulatsiooni, kahjuliku sisu loomise või isikut tuvastava teabe (PII) väärkäitlemise) avastamiseks ja leevendamiseks. Näiteks saad jälgi läbi vaadata, et mõista, miks agent andis teatud vastuse või kasutas kindlat tööriista.
*   **Pideva täiustamise tsüklid**: jälgitavusandmed on iteratiivse arendusprotsessi alus. Jälgides agentide toimivust pärismaailmas, saavad meeskonnad leida täiustamist vajavaid valdkondi, koguda andmeid mudelite peenhäälestamiseks ja kontrollida muudatuste mõju. Nii tekib tagasisidetsükkel, kus võrgus hindamisest saadud tootmiskeskkonna ülevaated suunavad võrguvälist katsetamist ja täiustamist ning viivad agentide jõudluse järkjärgulise paranemiseni.

## Peamised jälgitavad mõõdikud

Agendi käitumise jälgimiseks ja mõistmiseks tuleks jälgida mitmesuguseid mõõdikuid ja signaale. Kuigi konkreetsed mõõdikud võivad agendi eesmärgist olenevalt erineda, on mõned neist üldiselt olulised.

Siin on mõned levinumad mõõdikud, mida jälgitavustööriistad jälgivad:

**Latentsus:** Kui kiiresti agent vastab? Pikad ooteajad halvendavad kasutajakogemust. Mõõda latentsust ülesannete ja üksikute sammude puhul, jälgides agendi käivitusi. Näiteks saab agenti, mille kõigi mudelikutsete tegemiseks kulub 20 sekundit, kiirendada kiirema mudeli kasutamise või mudelikutsete paralleelse käivitamisega.

**Kulud:** Kui palju maksab üks agendi käivitus? Tehisintellekti agendid toetuvad LLM-i kutsetele, mille eest võetakse tasu tokeni alusel, või välistele API-dele. Sage tööriistade kasutamine või mitu viipa võivad kulusid kiiresti suurendada. Näiteks kui agent kutsub LLM-i viis korda, et kvaliteeti vaid vähesel määral parandada, tuleb hinnata, kas kulu on põhjendatud või kas kutsete arvu saaks vähendada või kasutada odavamat mudelit. Reaalajas jälgimine aitab tuvastada ka ootamatuid kulutõuse (nt vead, mis põhjustavad liigseid API-päringute tsükleid).

**Päringutõrked:** Kui palju päringuid agent ebaõnnestunult töötles? See võib hõlmata API-vigu või ebaõnnestunud tööriistakutseid. Et agent oleks tootmiskeskkonnas nende suhtes töökindlam, saad seadistada varuvariandid või uuesti proovimise. Näiteks kui LLM-i pakkuja A on maas, saad varuvariandina kasutada LLM-i pakkujat B.

**Kasutajate tagasiside:** Kasutajate otsese tagasiside kogumine annab väärtuslikku teavet. See võib hõlmata selgesõnalisi hinnanguid (👍 pöial üles/👎 pöial alla, ⭐ 1–5 tärni) või tekstilisi kommentaare. Järjepidev negatiivne tagasiside peaks sind hoiatama, sest see on märk sellest, et agent ei tööta ootuspäraselt.

**Kaudne kasutajate tagasiside:** Kasutajate käitumine annab kaudselt tagasisidet ka ilma selgesõnaliste hinnanguteta. See võib hõlmata küsimuse kohest ümbersõnastamist, korduvaid päringuid või uuesti proovimise nupul klõpsamist. Näiteks kui märkad, et kasutajad küsivad korduvalt sama küsimust, on see märk sellest, et agent ei tööta ootuspäraselt.

**Täpsus:** Kui sageli annab agent õigeid või soovitud väljundeid? Täpsuse määratlused on erinevad (nt probleemide lahendamise korrektsus, teabeotsingu täpsus, kasutajate rahulolu). Esimene samm on määratleda, milline tulemus tähendab sinu agendi puhul edu. Täpsust saab jälgida automatiseeritud kontrollide, hindamistulemuste või ülesande lõpetamise siltide abil. Näiteks märgistades jäljed „õnnestunuks“ või „ebaõnnestunuks“.

**Automaatse hindamise mõõdikud:** Saad seadistada ka automaatseid hindamisi. Näiteks võid kasutada LLM-i agendi väljundi hindamiseks – näiteks kontrollida, kas see on kasulik, täpne või mitte. Samuti on olemas mitu avatud lähtekoodiga teeki, mis aitavad hinnata agendi eri aspekte. Näiteks [RAGAS](https://docs.ragas.io/) RAG-agentide jaoks või [LLM Guard](https://github.com/protectai/llm-guard) kahjuliku keelekasutuse või viibamanipulatsiooni tuvastamiseks.

Praktikas annab nende mõõdikute kombinatsioon tehisintellekti agendi seisundist parima ülevaate. Selles peatükis [näidismärkmikus](./code_samples/10-expense_claim-demo.ipynb) näitame, kuidas need mõõdikud päris näidetes välja näevad, kuid kõigepealt õpime, milline on tüüpiline hindamise töövoog.

## Agendi instrumenteerimine

Jälgimisandmete kogumiseks tuleb oma kood instrumenteerida. Eesmärk on instrumenteerida agendi kood nii, et see väljastaks jälgi ja mõõdikuid, mida jälgitavusplatvorm saab koguda, töödelda ja visualiseerida.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) on kujunenud LLM-ide jälgitavuse valdkonna standardiks. See pakub API-de, SDK-de ja tööriistade komplekti telemeetriaandmete genereerimiseks, kogumiseks ja eksportimiseks.

Paljud instrumenteerimisteegid ümbritsevad olemasolevaid agendiraamistikke ja muudavad OpenTelemetry lõikude jälgitavustööriista eksportimise lihtsaks. Microsoft Agent Framework integreerub algupäraselt OpenTelemetryga. Allpool on näide MAF-agendi instrumenteerimisest:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Selle peatüki [näidismärkmikust](./code_samples/10-expense_claim-demo.ipynb) näed, kuidas oma MAF-agent instrumenteerida.

**Lõikude käsitsi loomine:** Kuigi instrumenteerimisteegid pakuvad head lähtekohta, tuleb sageli ette olukordi, kus on vaja üksikasjalikumat või kohandatud teavet. Rakenduse kohandatud loogika lisamiseks saad lõike käsitsi luua. Veelgi olulisem on see, et nende abil saab rikastada automaatselt või käsitsi loodud lõike kohandatud atribuutidega (mida tuntakse ka siltide või metaandmetena). Need atribuudid võivad sisaldada ettevõttepõhiseid andmeid, vahepealseid arvutusi või mis tahes konteksti, mis võib olla silumiseks või analüüsiks kasulik, näiteks `user_id`, `session_id` või `model_version`.

Näide jälgede ja lõikude käsitsi loomisest [Langfuse'i Python SDK-ga](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentide hindamine

Jälgitavus annab meile mõõdikud, kuid hindamine on nende andmete analüüsimise (ja testide tegemise) protsess, mille eesmärk on teha kindlaks, kui hästi tehisintellekti agent töötab ja kuidas seda parandada. Teisisõnu, kui sul on jäljed ja mõõdikud olemas, siis kuidas neid agendi hindamiseks ja otsuste tegemiseks kasutada?

Regulaarne hindamine on oluline, sest tehisintellekti agendid pole sageli deterministlikud ja võivad areneda (uuenduste või muutuva mudelikäitumise tõttu) – hindamiseta ei teaksid, kas sinu „nutikas agent“ teeb oma tööd hästi või on selle jõudlus halvenenud.

Tehisintellekti agentide hindamisi on kahte tüüpi: **võrguväline hindamine** ja **võrgus hindamine**. Mõlemad on väärtuslikud ja täiendavad teineteist. Tavaliselt alustame võrguvälisest hindamisest, sest see on enne mis tahes agendi juurutamist minimaalne vajalik samm.

### Võrguväline hindamine

![Andmestiku elemendid Langfuse'is](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

See tähendab agendi hindamist kontrollitud keskkonnas, kasutades tavaliselt testandmestikke, mitte päris kasutajate päringuid. Kasutad kureeritud andmestikke, mille puhul tead oodatavat väljundit või õiget käitumist, ja käivitad agenti nende peal.

Näiteks kui lõid matemaatika tekstülesannete lahendamiseks agendi, võiks sul olla [testandmestik](https://huggingface.co/datasets/openai/gsm8k), mis sisaldab 100 teadaoleva vastusega ülesannet. Võrguväline hindamine toimub sageli arenduse ajal (ja võib olla osa CI/CD-konveieritest), et kontrollida täiustusi või vältida tagasilangusi. Selle eelis on **korratavus ja selged täpsusmõõdikud, sest olemas on tõeväärtuseks võetavad vastused**. Samuti võid simuleerida kasutajate päringuid ja võrrelda agendi vastuseid ideaalsete vastustega või kasutada eespool kirjeldatud automaatseid mõõdikuid.

Võrguvälise hindamise peamine probleem on tagada, et testandmestik oleks põhjalik ja asjakohane – agent võib fikseeritud testkomplekti põhjal hästi toimida, kuid tootmiskeskkonnas kohata väga erinevaid päringuid. Seetõttu tuleks testkomplekte uute erijuhtude ja pärismaailma olukordi kajastavate näidetega ajakohasena hoida. Kasulik on kasutada nii väikeseid „suitsutesti“ juhtumeid kui ka suuremaid hindamiskogumeid: väikesed komplektid sobivad kiireteks kontrollideks, suuremad aga üldisemate jõudlusmõõdikute kogumiseks.

### Võrgus hindamine

![Jälgitavuse mõõdikute ülevaade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

See tähendab agendi hindamist elavas pärismaailma keskkonnas, st selle tegeliku kasutamise ajal tootmiskeskkonnas. Võrgus hindamine hõlmab agendi jõudluse jälgimist päris kasutajatega suhtlemisel ja tulemuste pidevat analüüsimist.

Näiteks võid jälgida edumäärasid, kasutajate rahuloluhinnanguid või muid mõõdikuid tegeliku liikluse põhjal. Võrgus hindamise eelis on see, et **see toob esile asjaolud, mida sa ei pruugi laboritingimustes ette näha** – saad märgata aja jooksul toimuvat mudeli triivi (kui agendi tõhusus sisendmustrite muutudes väheneb) ning tabada ootamatuid päringuid või olukordi, mida sinu testandmetes polnud. See annab tõetruu pildi sellest, kuidas agent tegelikes tingimustes käitub.

Võrgus hindamine hõlmab sageli kaudse ja selgesõnalise kasutajate tagasiside kogumist, nagu eespool kirjeldatud, ning võimalik, et ka varjatud teste või A/B-teste (kus agendi uus versioon töötab vana versiooniga võrdlemiseks paralleelselt). Probleem seisneb selles, et päris suhtlusele usaldusväärseid silte või hindeid saada võib olla keeruline – sõltuda tuleb kasutajate tagasisidest või järgneva etapi mõõdikutest (näiteks sellest, kas kasutaja tulemusel klõpsas).

### Nende kahe ühendamine

Võrgus ja võrguväline hindamine ei välista teineteist, vaid täiendavad teineteist suurepäraselt. Võrgus jälgimisest saadud ülevaateid (nt uut tüüpi kasutajapäringuid, mille puhul agent halvasti toimib) saab kasutada võrguväliste testandmestike täiendamiseks ja parandamiseks. Samuti saab võrguvälistes testides hästi toiminud agente seejärel kindlamalt juurutada ja võrgus jälgida.

Paljud meeskonnad kasutavadki sellist tsüklit:

_hinda võrguväliselt -> juuruta -> jälgi võrgus -> kogu uusi tõrkejuhtumeid -> lisa need võrguvälisesse andmestikku -> täiusta agenti -> korda_.

## Levinud probleemid

Tehisintellekti agentide tootmiskeskkonda juurutamisel võib ette tulla mitmesuguseid probleeme. Siin on mõned levinud probleemid ja nende võimalikud lahendused:

| **Probleem**    | **Võimalik lahendus**   |
| ------------- | ------------------ |
| Tehisintellekti agent ei täida ülesandeid järjepidevalt | - Täpsusta tehisintellekti agendile antud viipa; sõnasta eesmärgid selgelt.<br>- Tee kindlaks, kus aitab ülesannete jagamine alaülesanneteks ja nende lahendamine mitme agendi abil. |
| Tehisintellekti agent jääb lõputusse tsüklisse | - Määra selged lõpetamise tingimused, et agent teaks, millal protsess peatada.<br>- Arutlemist ja planeerimist nõudvate keerukate ülesannete jaoks kasuta suuremat mudelit, mis on arutlusülesannetele spetsialiseerunud. |
| Tehisintellekti agendi tööriistakutsed ei toimi hästi | - Testi ja valideeri tööriista väljundit väljaspool agendisüsteemi.<br>- Täpsusta tööriistade määratletud parameetreid, viipasid ja nimetusi. |
| Mitme agendiga süsteem ei toimi järjepidevalt | - Täpsusta igale agendile antud viipasid, et need oleksid konkreetsed ja üksteisest erinevad.<br>- Loo hierarhiline süsteem, kasutades „marsruutimise“ või kontrolleragenti, mis otsustab, milline agent on sobiv. |

Paljusid neist probleemidest on jälgitavuse abil lihtsam tuvastada. Varem käsitletud jäljed ja mõõdikud aitavad täpselt kindlaks teha, kus agendi töövoos probleemid tekivad, muutes silumise ja optimeerimise palju tõhusamaks.

## Kulude haldamine

Siin on mõned strateegiad tehisintellekti agentide tootmiskeskkonda juurutamise kulude haldamiseks:

**Väiksemate mudelite kasutamine:** Väikesed keelemudelid (SLM-id) võivad teatud agentsetes kasutusjuhtudes hästi toimida ja kulusid märkimisväärselt vähendada. Nagu varem mainitud, on hindamissüsteemi loomine, et määrata kindlaks ja võrrelda jõudlust suuremate mudelitega, parim viis mõista, kui hästi SLM teie kasutusjuhtumi puhul toimib. Kaaluge SLM-ide kasutamist lihtsamate ülesannete jaoks, näiteks kavatsuste klassifitseerimiseks või parameetrite eraldamiseks, ning jätke suuremad mudelid keerukaks arutluseks.

**Mudelruuteri kasutamine:** Sarnane strateegia on kasutada erinevaid mudeleid ja suurusi. Taotluste keerukuse põhjal sobivaimatele mudelitele suunamiseks saate kasutada LLM-i/SLM-i või serverita funktsiooni. See aitab samuti kulusid vähendada ja tagab samal ajal sobivate ülesannete puhul hea jõudluse. Näiteks suunake lihtsad päringud väiksematele ja kiirematele mudelitele ning kasutage kalleid suuri mudeleid ainult keerukate arutlusülesannete jaoks.

**Vastuste vahemällu salvestamine:** Levinud taotluste ja ülesannete tuvastamine ning neile vastuste andmine enne, kui need läbivad teie agentse süsteemi, on hea viis sarnaste taotluste hulga vähendamiseks. Võite rakendada ka töövoo, mis tuvastab lihtsamate tehisintellekti mudelite abil, kui sarnane on taotlus teie vahemällu salvestatud taotlustega. See strateegia võib sageli esitatavate küsimuste või levinud töövoogude puhul kulusid märkimisväärselt vähendada.

## Vaatame, kuidas see praktikas toimib

[Foundry hindamismärkmiku](./code_samples/10-python-agent-framework.ipynb) käivitamiseks tehke [kursuse seadistus](../00-course-setup/README.md#verify-your-setup). Selle hindaja kasutab sama mudelijuurutust ega vaja välist telemeetriateenust.

[Selle jaotise näidismärkmikus](./code_samples/10-expense_claim-demo.ipynb) vaatame näiteid selle kohta, kuidas saame oma agendi jälgimiseks ja hindamiseks kasutada jälgitavuse tööriistu.


### Kas teil on veel küsimusi tehisintellekti agentide kohta tootmiskeskkonnas?

Liituge [Microsoft Foundry Discordi serveriga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agente puudutavatele küsimustele.

## Eelmine õppetund

[Metatunnetuse kujundusmuster](../09-metacognition/README.md)

## Järgmine õppetund

[Agentsed protokollid](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->