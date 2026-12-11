# Tehisintellektiagendid tootmiskeskkonnas: jälgitavus ja hindamine

[![Tehisintellektiagendid tootmiskeskkonnas](../../../translated_images/et/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kui tehisintellektiagendid liiguvad katseprototüüpidest pärisrakendustesse, muutub oluliseks oskus mõista nende käitumist, jälgida jõudlust ja süstemaatiliselt hinnata nende väljundeid.

## Õpieesmärgid

Pärast selle õppetüki läbimist oskad/mõista:
- agentide jälgitavuse ja hindamise põhimõisteid
- meetodeid agentide jõudluse, kulude ja tõhususe parandamiseks
- mida ja kuidas oma tehisintellektiagente süstemaatiliselt hinnata
- kuidas tehisintellektiagentide tootmiskeskkonda juurutamisel kulusid kontrolli all hoida
- kuidas instrumenteerida Microsoft Agent Frameworkiga loodud agente

Eesmärk on anda sulle teadmised, et muuta oma „musta kasti” agendid läbipaistvateks, hallatavateks ja töökindlateks süsteemideks.

_**Märkus:** Oluline on juurutada turvalisi ja usaldusväärseid tehisintellektiagente. Tutvu ka õppetükiga [Usaldusväärsete tehisintellektiagentide loomine](../06-building-trustworthy-agents/README.md) samuti._

## Jäljed ja lõigud

Jälgitavustööriistad, näiteks [Langfuse](https://langfuse.com/) või [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) kujutavad agentide käivitusi tavaliselt jälgede ja lõikudena.

- **Jälg** esitab agendi ülesannet tervikuna algusest lõpuni (näiteks kasutaja päringule vastamist).
- **Lõigud** on jälje üksikud etapid (näiteks keelemudeli kutsumine või andmete toomine).

![Jälgede puu Langfuse'is](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ilma jälgitavuseta võib tehisintellektiagent tunduda „musta kastina” – selle sisemine olek ja arutluskäik on varjatud, mistõttu on probleeme raske diagnoosida või jõudlust optimeerida. Jälgitavuse korral muutuvad agendid „klaaskastideks”, pakkudes läbipaistvust, mis on usalduse loomiseks ja ootuspärase toimimise tagamiseks hädavajalik. 

## Miks on jälgitavus tootmiskeskkondades oluline

Tehisintellektiagentide tootmiskeskkonda üleviimine toob kaasa uued väljakutsed ja nõuded. Jälgitavus pole enam lihtsalt tore lisavõimalus, vaid kriitilise tähtsusega võimekus:

*   **Silumine ja algpõhjuse analüüs**: Kui agent ebaõnnestub või väljastab ootamatu tulemuse, aitavad jälgitavustööriistad jälgede abil vea allika täpselt kindlaks teha. See on eriti oluline keerukate agentide puhul, mis võivad hõlmata mitut LLM-i kutset, tööriistade kasutamist ja tingimusloogikat.
*   **Latentsuse ja kulude haldamine**: Tehisintellektiagendid sõltuvad sageli LLM-idest ja muudest välistest API-dest, mille kasutamise eest esitatakse arve tokeni või kutse kaupa. Jälgitavus võimaldab neid kutseid täpselt jälgida ning aitab tuvastada toiminguid, mis on ülemäära aeglased või kulukad. See võimaldab meeskondadel viipasid optimeerida, valida tõhusamaid mudeleid või töövooge ümber kujundada, et hallata tegevuskulusid ja tagada hea kasutuskogemus.
*   **Usaldus, ohutus ja nõuetele vastavus**: Paljudes rakendustes on oluline tagada, et agendid käituksid ohutult ja eetiliselt. Jälgitavus annab agentide tegevuste ja otsuste kohta auditeerimisjälje. Seda saab kasutada probleemide tuvastamiseks ja leevendamiseks, näiteks viipade süstimise, kahjuliku sisu genereerimise või isikut tuvastada võimaldava teabe väärkasutamise korral (PII). Näiteks saad jälgi üle vaadata, et mõista, miks agent andis teatud vastuse või kasutas kindlat tööriista.
*   **Pideva täiustamise tsüklid**: Jälgitavusandmed on iteratiivse arendusprotsessi alus. Jälgides agentide toimivust pärismaailmas, saavad meeskonnad tuvastada täiustamist vajavaid valdkondi, koguda andmeid mudelite peenhäälestuseks ja valideerida muudatuste mõju. Nii tekib tagasisideahel, kus võrgus toimuva hindamise käigus saadud tootmiskeskkonna ülevaated suunavad võrguvälist katsetamist ja täiustamist ning aitavad agentide jõudlust järk-järgult parandada.

## Peamised jälgitavad mõõdikud

Agentide käitumise jälgimiseks ja mõistmiseks tuleks jälgida mitmesuguseid mõõdikuid ja signaale. Kuigi konkreetsed mõõdikud võivad olenevalt agendi eesmärgist erineda, on mõned neist universaalselt olulised.

Siin on mõned levinumad mõõdikud, mida jälgitavustööriistad jälgivad:

**Latentsus:** Kui kiiresti agent vastab? Pikad ooteajad halvendavad kasutuskogemust. Mõõda latentsust ülesannete ja üksikute etappide kaupa, jälgides agentide käivitusi. Näiteks saab agenti, mille kõigi mudelikutsete tegemiseks kulub 20 sekundit, kiirendada kiirema mudeli kasutamise või mudelikutsete paralleelselt käivitamisega.

**Kulud:** Kui palju maksab üks agendi käivitus? Tehisintellektiagendid kasutavad LLM-i kutseid, mille eest esitatakse arve tokeni kaupa, või väliseid API-sid. Sagedane tööriistade kasutamine või mitu viipa võivad kulusid kiiresti suurendada. Näiteks kui agent kutsub LLM-i viis korda, et kvaliteeti vaid veidi parandada, tuleb hinnata, kas kulu on põhjendatud või kas kutsete arvu saaks vähendada või kasutada odavamat mudelit. Reaalajas jälgimine aitab tuvastada ka ootamatuid kulude hüppeid (nt vead, mis põhjustavad liigseid API-päringute tsükleid).

**Päringute vead:** Kui palju päringuid agent ebaõnnestunult töötles? See võib hõlmata API-vigu või ebaõnnestunud tööriistakutseid. Et muuta agent nende probleemide suhtes tootmiskeskkonnas vastupidavamaks, saad seadistada varuvariante või korduskatseid. Näiteks kui LLM-i pakkuja A pole saadaval, saad varuvariandina kasutada LLM-i pakkujat B.

**Kasutajate tagasiside:** Kasutajate otsese tagasiside kogumine annab väärtuslikku teavet. See võib hõlmata selgesõnalisi hinnanguid (👍 pöial üles/👎 pöial alla, ⭐ 1–5 tärni) või tekstilisi kommentaare. Pidev negatiivne tagasiside peaks sind hoiatama, sest see viitab sellele, et agent ei tööta ootuspäraselt. 

**Kaudne kasutajate tagasiside:** Kasutajate käitumine annab kaudset tagasisidet ka selgesõnaliste hinnanguteta. Selle hulka võivad kuuluda küsimuse kohe ümber sõnastamine, korduvad päringud või korduskatse nupul klõpsamine. Näiteks kui märkad, et kasutajad esitavad korduvalt sama küsimuse, viitab see sellele, et agent ei tööta ootuspäraselt.

**Täpsus:** Kui sageli väljastab agent õigeid või soovitud tulemusi? Täpsuse määratlused on erinevad (nt probleemide lahendamise korrektsus, teabeotsingu täpsus, kasutajate rahulolu). Esimene samm on määratleda, milline näeb agendi edu välja. Täpsust saab jälgida automaatkontrollide, hindamistulemuste või ülesande täitmise märgendite abil. Näiteks saab jälgi märkida „õnnestunuks” või „ebaõnnestunuks”. 

**Automaatsed hindamismõõdikud:** Saad seadistada ka automaatseid hindamisi. Näiteks saad kasutada LLM-i agendi väljundi hindamiseks, et kontrollida, kas see on abivalmis, täpne või mitte. Samuti on mitu avatud lähtekoodiga teeki, mis aitavad hinnata agendi eri aspekte. Näiteks [RAGAS](https://docs.ragas.io/) RAG-agentide jaoks või [LLM Guard](https://github.com/protectai/llm-guard) kahjuliku keelekasutuse või viipade süstimise tuvastamiseks. 

Praktikas annab nende mõõdikute kombinatsioon tehisintellektiagendi seisundist kõige terviklikuma pildi. Selles peatükis olevas [näidismärkmikus](./code_samples/10-expense_claim-demo.ipynb)näitame, kuidas need mõõdikud päris näidetes välja näevad, kuid esmalt uurime, milline on tüüpiline hindamistöövoog.

## Instrumenteeri oma agent

Jälgede andmete kogumiseks tuleb oma kood instrumenteerida. Eesmärk on instrumenteerida agendi kood nii, et see väljastaks jälgi ja mõõdikuid, mida jälgitavusplatvorm saab koguda, töödelda ja visualiseerida.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) on kujunenud LLM-ide jälgitavuse valdkonnas tööstusstandardiks. See pakub API-sid, SDK-sid ja tööriistu telemeetriaandmete genereerimiseks, kogumiseks ja eksportimiseks. 

Olemas on palju instrumenteerimisteeke, mis ümbritsevad olemasolevaid agendiraamistikke ja hõlbustavad OpenTelemetry lõikude eksportimist jälgitavustööriista. Microsoft Agent Framework toetab OpenTelemetryt loomupäraselt. Allpool on näide MAF-agendi instrumenteerimisest:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Selles peatükis olev [näidismärkmik](./code_samples/10-expense_claim-demo.ipynb) näitab, kuidas oma MAF-agent instrumenteerida.

**Lõikude käsitsi loomine:** Instrumenteerimisteegid pakuvad hea lähtekoha, kuid sageli on vaja üksikasjalikumat või kohandatud teavet. Kohandatud rakendusloogika lisamiseks saad lõike käsitsi luua. Veelgi olulisem on see, et need saavad automaatselt või käsitsi loodud lõike rikastada kohandatud atribuutidega (mida nimetatakse ka siltideks või metaandmeteks). Need atribuudid võivad sisaldada konkreetse ärivaldkonnaga seotud andmeid, vahearvutusi või silumiseks või analüüsimiseks kasulikku konteksti, näiteks `user_id`, `session_id`, või `model_version`.

Näide jälgede ja lõikude käsitsi loomisest, kasutades [Langfuse'i Python SDK-d](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentide hindamine

Jälgitavus annab meile mõõdikud, kuid hindamine tähendab nende andmete analüüsimist (ja testide tegemist) et teha kindlaks, kui hästi tehisintellektiagent toimib ja kuidas seda parandada. Teisisõnu: kui jäljed ja mõõdikud on olemas, siis kuidas neid kasutada agendi hindamiseks ja otsuste tegemiseks? 

Regulaarne hindamine on oluline, sest tehisintellektiagendid on sageli mittedeterministlikud ja võivad muutuda (uuenduste või mudeli käitumise triivi tõttu) – ilma hindamiseta ei teaks sa, kas sinu „nutikas agent” täidab oma ülesannet hästi või on selle toimivus halvenenud.

Tehisintellektiagentide hindamised jagunevad kahte kategooriasse: **võrgus hindamine** ja **võrguväline hindamine**. Mõlemad on väärtuslikud ja täiendavad teineteist. Tavaliselt alustame võrguvälise hindamisega, kuna see on enne agendi juurutamist hädavajalik miinimum.

### Võrguväline hindamine

![Andmestiku üksused Langfuse'is](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

See hõlmab agendi hindamist kontrollitud tingimustes, tavaliselt testandmestike, mitte päris kasutajapäringute abil. Kasutatakse kureeritud andmestikke, mille puhul on oodatav väljund või õige käitumine teada, ja seejärel käivitatakse agent nende peal. 

Näiteks kui lõid matemaatiliste tekstülesannete lahendamiseks agendi, võiks sul olla [testandmestik](https://huggingface.co/datasets/openai/gsm8k) 100 ülesandega, mille vastused on teada. Võrguvälist hindamist tehakse sageli arenduse käigus (ja see võib olla osa CI-/CD-töövoogudest) täiustuste kontrollimiseks või regressioonide vältimiseks. Selle eelis on see, et hindamine on **korratav ning saad selged täpsusmõõdikud, sest õiged vastused on teada**. Samuti võid simuleerida kasutajapäringuid ja võrrelda agendi vastuseid ideaalsete vastustega või kasutada eespool kirjeldatud automaatseid mõõdikuid. 

Võrguvälise hindamise peamine väljakutse on tagada, et testandmestik oleks kõikehõlmav ja püsiks asjakohane – agent võib fikseeritud testandmestikul hästi toimida, kuid tootmiskeskkonnas kohata väga teistsuguseid päringuid. Seetõttu tuleks testandmestikke täiendada uute erijuhtude ja päriselu olukordi kajastavate näidetega. Kasulik on kasutada nii väikseid „suitsutestide” kogumeid kiireks kontrolliks kui ka suuremaid hindamiskogumeid põhjalikumate jõudlusmõõdikute saamiseks.

### Võrgus hindamine 

![Jälgitavusmõõdikute ülevaade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

See tähendab agendi hindamist aktiivses päriskeskkonnas, st tootmiskeskkonnas tegeliku kasutamise ajal. Võrgus hindamine hõlmab agendi toimivuse jälgimist päris kasutajasuhtluses ja tulemuste pidevat analüüsimist. 

Näiteks võid jälgida edukuse määra, kasutajate rahuloluhinnanguid või muid mõõdikuid aktiivse liikluse põhjal. Võrgus hindamise eelis on see, et see **toob esile asju, mida sa laboritingimustes ette ei näinud** – saad jälgida mudeli triivi aja jooksul (kui agendi tõhusus sisendmustrite muutudes halveneb) ning märgata ootamatuid päringuid või olukordi, mida testandmestikus polnud. See annab tõese pildi sellest, kuidas agent päriselus käitub. 

Võrgus hindamine hõlmab sageli kaudse ja selgesõnalise kasutajate tagasiside kogumist, nagu eespool kirjeldatud, ning võib hõlmata ka varjatud teste või A/B-teste (kus agendi uus versioon töötab paralleelselt, et võrrelda seda vana versiooniga). Väljakutse seisneb selles, et aktiivse suhtluse kohta võib olla keeruline saada usaldusväärseid silte või hindeid – tugineda võib kasutajate tagasisidele või järgnevatele mõõdikutele (näiteks sellele, kas kasutaja klõpsas tulemusel). 

### Nende kahe ühendamine

Võrgus ja võrguväline hindamine ei välista teineteist, vaid täiendavad teineteist olulisel määral. Võrgus jälgimisest saadud teadmisi (nt uusi kasutajapäringute tüüpe, mille puhul agent kehvasti toimib) saab kasutada võrguväliste testandmestike täiendamiseks ja parandamiseks. Samas saab võrguvälistes testides hästi toimivaid agente kindlamalt juurutada ning võrgus jälgida. 

Paljud meeskonnad kasutavadki sellist tsüklit: 

_hinda võrguväliselt –> juuruta –> jälgi võrgus –> kogu uusi ebaõnnestumisjuhtumeid –> lisa need võrguvälisesse andmestikku –> täiusta agenti –> korda_.

## Levinud probleemid

Tehisintellektiagentide tootmiskeskkonda juurutamisel võid kohata mitmesuguseid probleeme. Siin on mõned levinumad mured ja võimalikud lahendused:

| **Probleem**    | **Võimalik lahendus**   |
| ------------- | ------------------ |
| Tehisintellektiagent ei täida ülesandeid järjepidevalt | - Täpsusta tehisintellektiagendile antud viipa; sõnasta eesmärgid selgelt.<br>- Selgita välja, kas ülesannete jagamine alamülesanneteks ja nende lahendamine mitme agendi abil võiks aidata. |
| Tehisintellektiagent jääb pidevasse tsüklisse  | - Määra selged lõpetamistingimused, et agent teaks, millal protsess peatada.<br>- Arutlemist ja planeerimist nõudvate keerukate ülesannete jaoks kasuta suuremat mudelit, mis on arutlusülesannete jaoks spetsialiseeritud. |
| Tehisintellektiagendi tööriistakutsed ei toimi hästi   | - Testi ja valideeri tööriista väljundit väljaspool agendisüsteemi.<br>- Täpsusta tööriistade määratletud parameetreid, viipasid ja nimetusi.  |
| Mitme agendiga süsteem ei toimi järjepidevalt | - Täpsusta igale agendile antud viipasid, et need oleksid konkreetsed ja üksteisest eristatavad.<br>- Loo hierarhiline süsteem, kus marsruutimis- või juhtagent otsustab, milline agent on sobiv. |

Paljusid neist probleemidest saab jälgitavuse abil tõhusamalt tuvastada. Varem käsitletud jäljed ja mõõdikud aitavad täpselt kindlaks teha, kus agendi töövoos probleemid tekivad, muutes silumise ja optimeerimise palju tõhusamaks.

## Kulude haldamine

Siin on mõned strateegiad tehisintellektiagentide tootmiskeskkonda juurutamise kulude haldamiseks:

**Väiksemate mudelite kasutamine:** Väikesed keelemudelid (SLM-id) võivad teatud agendipõhistes kasutusjuhtudes hästi toimida ja kulusid märkimisväärselt vähendada. Nagu varem mainitud, on parim viis mõista, kui hästi SLM teie kasutusjuhtumi puhul toimib, luua hindamissüsteem, mis võimaldab selle jõudlust suuremate mudelitega võrrelda. Kaaluge SLM-ide kasutamist lihtsamate ülesannete jaoks, näiteks kavatsuste klassifitseerimiseks või parameetrite eraldamiseks, ning jätke keerukaks arutluseks alles suuremad mudelid.

**Marsruutermudeli kasutamine:** Sarnane strateegia on kasutada erinevaid mudeleid ja mudelisuurusi. Võite kasutada LLM-i/SLM-i või serverita funktsiooni, et suunata päringud keerukuse alusel kõige sobivamatele mudelitele. See aitab vähendada kulusid ja tagada samal ajal jõudluse õigete ülesannete puhul. Näiteks suunake lihtsad päringud väiksematele ja kiirematele mudelitele ning kasutage kulukaid suuri mudeleid ainult keerukate arutlusülesannete jaoks.

**Vastuste vahemällu salvestamine:** Levinud päringute ja ülesannete tuvastamine ning neile vastuste andmine enne nende jõudmist teie agendipõhisesse süsteemi on hea viis sarnaste päringute hulga vähendamiseks. Võite rakendada ka töövoo, mis tuvastab lihtsamate tehisintellektimudelite abil, kui sarnane on päring vahemällu salvestatud päringutega. See strateegia võib korduma kippuvate küsimuste või levinud töövoogude puhul kulusid märkimisväärselt vähendada.

## Vaatame, kuidas see praktikas toimib

Selle käivitamiseks [Foundry hindamise märkmik](./code_samples/10-python-agent-framework.ipynb), tehke läbi [kursuse seadistus](../00-course-setup/README.md#verify-your-setup). Hindaja kasutab sama mudelijuurutust ega vaja välist telemeetriateenust.

Selle jaotise [näidismärkmikus](./code_samples/10-expense_claim-demo.ipynb)näeme näiteid, kuidas saame kasutada jälgitavustööriistu oma agendi jälgimiseks ja hindamiseks.


### Kas teil on veel küsimusi tehisintellekti agentide kohta tootmiskeskkonnas?

Liituge [Microsoft Foundry Discordi serveriga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda vastuvõtuaegadel ja saada vastused tehisintellekti agentide kohta tekkinud küsimustele.

## Kas olete valmis juurutama?

Nüüd teate, kuidas jälgida agenti jälgede, span'ide ja mõõdikute abil ning kuidas seda võrguväliselt ja võrgus hinnata. Neid ideid käsitletakse edasi ka järgnevates tundides, sealhulgas 16. tunnis, mis käsitleb juurutamist suures mahus. Kui soovite eraldi terviklikku kursust, kus tootmiskeskkonna tavad rakendatakse ühele agendile, tutvuge kursusega:

**[Tehisintellekti agentide loomine algusest tootmiskeskkonnani](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on mõeldud järjest läbimiseks, kasutades üht näidet: **Developer Onboarding agent**. Selles käsitletakse agendi kogu elutsüklit:

- **kavandamine**, ning seejärel **loomine** Microsoft Agent Frameworkiga.
- **hindamine** Microsoft Foundrys, rakendades selles tunnis käsitletud võrguvälise ja võrgus hindamise põhimõtteid.
- **juurutamine** hostitud agendina ja selle tootmiskeskkonnaks ettevalmistamine: haldus, mälu, MCP-põhine tööriistakast ja A2A.

See kursus tutvustab tootmiskeskkonna põhimõtteid mitmes tunnis, kuid Zero To Production koondab need ühe agendiga terviklikuks teekonnaks.

## Eelmine tund

[Metatunnetuse kujundusmuster](../09-metacognition/README.md)

## Järgmine tund

[Agendipõhised protokollid](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->