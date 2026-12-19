# Tehisintellekti agendid tootmiskeskkonnas: jälgitavus ja hindamine

[![Tehisintellekti agendid tootmiskeskkonnas](../../../translated_images/et/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kui tehisintellekti agendid liiguvad katseprototüüpidest pärisrakendustesse, muutub oluliseks oskus mõista nende käitumist, jälgida nende jõudlust ja hinnata süstemaatiliselt nende väljundeid.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate/mõista:
- Agentide jälgitavuse ja hindamise põhimõisteid
- Võtteid agentide jõudluse, kulude ja tõhususe parandamiseks
- Mida ja kuidas oma tehisintellekti agente süstemaatiliselt hinnata
- Kuidas kontrollida tehisintellekti agentide tootmiskeskkonda juurutamise kulusid
- Kuidas instrumenteerida Microsoft Agent Frameworkiga loodud agente

Eesmärk on anda teile teadmised, mille abil muuta oma „mustad kastid“ läbipaistvateks, hallatavateks ja töökindlateks süsteemideks.

_**Märkus:** Oluline on juurutada ohutuid ja usaldusväärseid tehisintellekti agente. Vaadake ka õppetundi [Usaldusväärsete tehisintellekti agentide loomine](../06-building-trustworthy-agents/README.md) samuti._

## Jäljed ja lõigud

Jälgitavuse tööriistad, näiteks [Langfuse](https://langfuse.com/) või [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) kujutavad agentide käivitusi tavaliselt jälgede ja lõikudena.

- **Jälg** tähistab täielikku agenti ülesannet algusest lõpuni (näiteks kasutaja päringule vastamist).
- **Lõigud** on jälje üksikud sammud (näiteks keelemudeli kutsumine või andmete toomine).

![Langfuse'i jäljepuu](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ilma jälgitavuseta võib tehisintellekti agent tunduda „musta kastina“ – selle sisemine olek ja arutluskäik on läbipaistmatud, mistõttu on probleeme raske diagnoosida või jõudlust optimeerida. Jälgitavusega muutuvad agendid „klaaskastideks“, mis pakuvad läbipaistvust. See on usalduse loomisel ja agentide kavakohase toimimise tagamisel hädavajalik. 

## Miks on jälgitavus tootmiskeskkondades oluline?

Tehisintellekti agentide tootmiskeskkonda viimisel tekib hulk uusi väljakutseid ja nõudeid. Jälgitavus pole enam lihtsalt tore lisavõimalus, vaid kriitilise tähtsusega võimekus:

*   **Silumine ja algpõhjuste analüüs**: Kui agent tõrgub või väljastab ootamatu tulemuse, annavad jälgitavuse tööriistad veateate allika täpselt kindlaks tegemiseks vajalikud jäljed. See on eriti oluline keerukate agentide puhul, kus võib olla mitu LLM-i kutset, tööriistadega suhtlemist ja tingimusloogikat.
*   **Latentsuse ja kulude haldamine**: Tehisintellekti agendid sõltuvad sageli LLM-idest ja muudest välistest API-dest, mille eest esitatakse arve tokeni või kutse kaupa. Jälgitavus võimaldab neid kutseid täpselt jälgida ja aitab tuvastada toiminguid, mis on liiga aeglased või kulukad. Nii saavad meeskonnad viipasid optimeerida, valida tõhusamaid mudeleid või töövooge ümber kujundada, et hallata tegevuskulusid ja tagada hea kasutuskogemus.
*   **Usaldus, ohutus ja nõuetele vastavus**: Paljudes rakendustes on oluline tagada, et agendid käituksid ohutult ja eetiliselt. Jälgitavus annab agentide toimingutest ja otsustest auditeeritava jälje. Seda saab kasutada selliste probleemide tuvastamiseks ja leevendamiseks nagu viipadesse peidetud käskude süstimine, kahjuliku sisu loomine või isikut tuvastada võimaldava teabe väärkasutus (PII). Näiteks saate jälgi vaadata, et mõista, miks agent andis teatud vastuse või kasutas konkreetset tööriista.
*   **Pideva täiustamise tsüklid**: Jälgitavuse andmed on iteratiivse arendusprotsessi alus. Jälgides agentide toimivust päriselus, saavad meeskonnad tuvastada täiustamist vajavaid kohti, koguda andmeid mudelite peenhäälestuseks ja kontrollida muudatuste mõju. Nii tekib tagasisideahel, kus võrgukeskkonnas tehtud hindamise tootmiskeskkonnast saadud teadmised suunavad võrguväliseid katseid ja täiustamist, parandades järk-järgult agentide jõudlust.

## Peamised jälgitavad mõõdikud

Agentide käitumise jälgimiseks ja mõistmiseks tuleb jälgida mitmesuguseid mõõdikuid ja signaale. Kuigi konkreetsed mõõdikud võivad olenevalt agendi eesmärgist erineda, on mõned neist alati olulised.

Siin on mõned levinumad mõõdikud, mida jälgitavuse tööriistad jälgivad:

**Latentsus:** Kui kiiresti agent vastab? Pikad ooteajad halvendavad kasutuskogemust. Mõõtke jälgede abil agentide käivituste ülesannete ja üksikute sammude latentsust. Näiteks saab agenti, mille kõik mudelikutsed võtavad kokku 20 sekundit, kiirendada kiirema mudeli kasutamise või mudelikutsete paralleelse käivitamisega.

**Kulud:** Kui palju maksab üks agendi käivitus? Tehisintellekti agendid kasutavad LLM-i kutseid, mille eest võetakse tasu tokeni kaupa, või väliseid API-sid. Sage tööriistade kasutamine või mitu viipa võivad kulusid kiiresti suurendada. Näiteks kui agent kutsub LLM-i viis korda, et kvaliteeti vaid veidi parandada, tuleb hinnata, kas kulu on põhjendatud või saaks kutsete arvu vähendada või kasutada odavamat mudelit. Reaalajas jälgimine aitab tuvastada ka ootamatuid hüppeid (näiteks liigseid API-päringuahelaid põhjustavaid vigu).

**Päringute vead:** Kui palju päringuid agent ebaõnnestunult töötles? Siia võivad kuuluda API vead või nurjunud tööriistakutsed. Agendi tootmiskeskkonnas töökindlamaks muutmiseks saate seadistada varuvariandid või korduskatsed. Näiteks kui LLM-i pakkuja A on maas, lülitute varuvariandina LLM-i pakkuja B peale.

**Kasutajate tagasiside:** Otsese kasutajapoolse hindamise rakendamine annab väärtuslikku teavet. See võib hõlmata selgesõnalisi hinnanguid (👍 pöial üles/👎 pöial alla, ⭐ 1–5 tärni) või tekstilisi kommentaare. Pidev negatiivne tagasiside peaks tähelepanu äratama, sest see näitab, et agent ei tööta ootuspäraselt. 

**Kaudne kasutajate tagasiside:** Kasutajate käitumine annab kaudset tagasisidet ka ilma otseste hinnanguteta. Näiteks võib kasutaja küsimuse kohe ümber sõnastada, esitada päringuid korduvalt või vajutada korduskatse nuppu. Kui märkate, et kasutajad esitavad sama küsimuse korduvalt, näitab see, et agent ei tööta ootuspäraselt.

**Täpsus:** Kui sageli annab agent õigeid või soovitud väljundeid? Täpsuse määratlused erinevad (näiteks ülesande lahendamise õigsus, teabeotsingu täpsus, kasutajate rahulolu). Esimene samm on määratleda, mida agendi edu tähendab. Täpsust saab jälgida automaatkontrollide, hindamistulemuste või ülesande täitmise siltide abil. Näiteks märkides jäljed „õnnestunuks“ või „ebaõnnestunuks“. 

**Automaatse hindamise mõõdikud:** Saate seadistada ka automaatseid hindamisi. Näiteks saate lasta LLM-il hinnata agendi väljundit, näiteks seda, kas see on abistav ja täpne või mitte. On ka mitu avatud lähtekoodiga teeki, mis aitavad hinnata agendi eri tahke. Näiteks [RAGAS](https://docs.ragas.io/) RAG-agentide jaoks või [LLM Guard](https://github.com/protectai/llm-guard) kahjuliku keelekasutuse või viipadesse peidetud käskude tuvastamiseks. 

Praktikas annab nende mõõdikute kombinatsioon parima ülevaate tehisintellekti agendi seisundist. Selles peatükis [näidismärkmikus](./code_samples/10-expense_claim-demo.ipynb)näitame, kuidas need mõõdikud pärisnäidetes välja näevad, kuid kõigepealt vaatame, milline on tüüpiline hindamise töövoog.

## Instrumenteerige oma agent

Jälgede andmete kogumiseks peate oma koodi instrumenteerima. Eesmärk on instrumenteerida agendi kood nii, et see väljastaks jälgi ja mõõdikuid, mida jälgitavusplatvorm saab koguda, töödelda ja visualiseerida.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) on kujunenud LLM-ide jälgitavuse valdkonna standardiks. See pakub API-sid, SDK-sid ja tööriistu telemeetriaandmete loomiseks, kogumiseks ja eksportimiseks. 

Olemas on palju instrumenteerimisteeke, mis ümbritsevad olemasolevaid agentide raamistikke ja hõlbustavad OpenTelemetry lõikude eksportimist jälgitavuse tööriista. Microsoft Agent Framework sisaldab OpenTelemetry tuge natiivsel kujul. Allpool on näide MAF-agendi instrumenteerimisest:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Selles [näidismärkmikus](./code_samples/10-expense_claim-demo.ipynb) näete, kuidas selles peatükis oma MAF-agent instrumenteerida.

**Lõikude käsitsi loomine:** Kuigi instrumenteerimisteegid pakuvad hea lähtekoha, tuleb sageli ette olukordi, kus on vaja üksikasjalikumat või kohandatud teavet. Rakenduse kohandatud loogika lisamiseks saate lõike käsitsi luua. Veelgi olulisem on see, et saate automaatselt või käsitsi loodud lõike rikastada kohandatud atribuutidega (mida nimetatakse ka siltideks või metaandmeteks). Need atribuudid võivad sisaldada ärispetsiifilisi andmeid, vahearvutusi või silumiseks või analüüsiks vajalikku konteksti, näiteks `user_id`, `session_id`, või `model_version`.

Näide jälgede ja lõikude käsitsi loomisest [Langfuse'i Pythoni SDK-ga](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentide hindamine

Jälgitavus annab meile mõõdikud, kuid hindamine on nende andmete analüüsimise protsess (ja testide tegemine) selle kindlakstegemiseks, kui hästi tehisintellekti agent toimib ja kuidas seda täiustada. Teisisõnu, kui jäljed ja mõõdikud on olemas, kuidas nende abil agenti hinnata ja otsuseid teha? 

Regulaarne hindamine on oluline, sest tehisintellekti agendid on sageli mittedeterministlikud ja võivad muutuda (uuenduste või mudeli käitumise nihkumise tõttu) – hindamiseta ei tea, kas teie „nutikas agent“ teeb oma tööd hästi või on selle toimivus halvenenud.

Tehisintellekti agentide hindamisel on kaks kategooriat: **veebihindamine** ja **võrguväline hindamine**. Mõlemad on väärtuslikud ja täiendavad teineteist. Tavaliselt alustame võrguvälise hindamisega, sest see on minimaalne vajalik samm enne mis tahes agendi juurutamist.

### Võrguväline hindamine

![Andmestiku kirjed Langfuse'is](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

See hõlmab agendi hindamist kontrollitud keskkonnas, tavaliselt testandmestike, mitte reaalsete kasutajapäringute abil. Kasutatakse koostatud andmestikke, kus oodatav väljund või õige käitumine on teada, ja seejärel käivitatakse agent nende peal. 

Näiteks kui olete loonud matemaatiliste tekstülesannete lahendamise agendi, võib teil olla [testandmestik](https://huggingface.co/datasets/openai/gsm8k) 100 teadaoleva vastusega ülesandega. Võrguvälist hindamist tehakse sageli arenduse käigus (ning selle võib kaasata CI- ja/CD-konveieritesse) täiustuste kontrollimiseks või tagasilanguste vältimiseks. Selle eelis on **korratavus ja selged täpsusmõõdikud, sest tegelikud vastused on teada**. Samuti saate simuleerida kasutajapäringuid ja võrrelda agendi vastuseid ideaalsete vastustega või kasutada eespool kirjeldatud automaatseid mõõdikuid. 

Võrguvälise hindamise peamine väljakutse on tagada, et testandmestik oleks põhjalik ja ajakohane – agent võib fikseeritud testikomplektiga hästi toime tulla, kuid tootmiskeskkonnas kohata väga teistsuguseid päringuid. Seetõttu tuleks testikomplekte täiendada uute erijuhtude ja pärismaailma stsenaariume kajastavate näidetega. Kasulik on kombineerida väikeseid suitsuteste ja suuremaid hindamiskomplekte: väikesed komplektid kiireks kontrolliks ja suuremad laiemate jõudlusnäitajate hindamiseks.

### Veebihindamine 

![Jälgitavuse mõõdikute ülevaade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

See tähendab agendi hindamist aktiivses päriskeskkonnas, s.t selle tegeliku kasutamise ajal tootmiskeskkonnas. Veebihindamine hõlmab agendi toimivuse jälgimist reaalsete kasutajasuhtluste korral ja tulemuste pidevat analüüsimist. 

Näiteks võite jälgida edukuse määra, kasutajate rahulolu hinnanguid või muid aktiivse liikluse mõõdikuid. Veebihindamise eelis on see, et see **toob esile asju, mida te ei pruugi laborikeskkonnas ette näha** – saate aja jooksul jälgida mudeli käitumise muutumist (kui sisendmustrid muutuvad ja agendi tõhusus väheneb) ning avastada ootamatuid päringuid või olukordi, mida testandmetes polnud. See annab tõetruu pildi agendi käitumisest päris maailmas. 

Veebihindamine hõlmab sageli kaudse ja otsese kasutajate tagasiside kogumist, nagu eespool käsitletud, ning võib sisaldada varjatud teste või A/B-/teste (kus agendi uus versioon töötab paralleelselt vana versiooniga, et neid võrrelda). Väljakutse seisneb selles, et reaalsete suhtluste usaldusväärseid silte või hinnanguid võib olla keeruline saada – tugineda võib kasutajate tagasisidele või järgneva etapi mõõdikutele (näiteks sellele, kas kasutaja klõpsas tulemusel). 

### Nende kahe ühendamine

Veebi- ja võrguväline hindamine ei välista teineteist, vaid täiendavad teineteist suurepäraselt. Veebiseirest saadud teadmisi (näiteks uut tüüpi kasutajapäringuid, millega agent halvasti toime tuleb) saab kasutada võrguväliste testandmestike täiendamiseks ja täiustamiseks. Võrguvälistes testides hästi toimivaid agente saab omakorda kindlamalt juurutada ja veebis jälgida. 

Paljud meeskonnad kasutavadki sellist tsüklit: 

_hinda võrguväliselt –> juuruta –> jälgi veebis –> kogu uusi ebaõnnestumisjuhtumeid –> lisa need võrguvälisesse andmestikku –> täiusta agenti –> korda_.

## Levinud probleemid

Tehisintellekti agentide tootmiskeskkonda juurutamisel võib ette tulla mitmesuguseid probleeme. Siin on mõned levinud probleemid ja nende võimalikud lahendused:

| **Probleem**    | **Võimalik lahendus**   |
| ------------- | ------------------ |
| Tehisintellekti agent ei täida ülesandeid järjepidevalt | - Täpsustage tehisintellekti agendile antud viipa ja sõnastage eesmärgid selgelt.<br>- Tehke kindlaks, kus aitab ülesannete jagamine alamülesanneteks ja nende täitmine mitme agendi abil. |
| Tehisintellekti agent jääb lõputusse tsüklisse  | - Määratlege selged lõpetamise tingimused, et agent teaks, millal protsess peatada.<br>- Kasutage arutlemist ja planeerimist nõudvate keerukate ülesannete jaoks suuremat, arutlusülesannetele spetsialiseerunud mudelit. |
| Tehisintellekti agendi tööriistakutsed ei toimi hästi   | - Testige ja kontrollige tööriista väljundit väljaspool agendisüsteemi.<br>- Täpsustage tööriistade määratletud parameetreid, viipasid ja nimesid.  |
| Mitme agendiga süsteem ei toimi järjepidevalt | - Täpsustage igale agendile antud viipasid, et need oleksid konkreetsed ja üksteisest eristatavad.<br>- Looge hierarhiline süsteem, kus „marsruutimisagent“ või kontrolleragent otsustab, milline agent ülesandega kõige paremini sobib. |

Paljusid neist probleemidest saab jälgitavuse abil tõhusamalt tuvastada. Eespool käsitletud jäljed ja mõõdikud aitavad täpselt kindlaks teha, kus agendi töövoos probleemid tekivad, muutes silumise ja optimeerimise palju tõhusamaks.

## Kulude haldamine

Siin on mõned strateegiad tehisintellekti agentide tootmiskeskkonda juurutamise kulude haldamiseks:

**Väiksemate mudelite kasutamine:** Väikesed keelemudelid (SLM-id) saavad teatud agendipõhistes kasutusjuhtudes hästi toimida ja vähendavad märkimisväärselt kulusid. Nagu varem mainitud, on hindamissüsteemi loomine parim viis suuremate mudelitega võrreldes jõudluse määramiseks ja võrdlemiseks ning selle mõistmiseks, kui hästi SLM teie kasutusjuhul toimib. Kaaluge SLM-ide kasutamist lihtsamate ülesannete, näiteks kavatsuse klassifitseerimise või parameetrite eraldamise jaoks, jättes suuremad mudelid keerukate arutlusülesannete jaoks.

**Marsruuterimudeli kasutamine:** Sarnane strateegia on kasutada eri suurusega mudeleid. Saate kasutada LLM-i,/SLM-i või serverless-funktsiooni, et suunata päringud nende keerukuse põhjal kõige sobivamatele mudelitele. See aitab vähendada kulusid ja tagada samal ajal sobivate ülesannete puhul hea jõudluse. Näiteks suunake lihtsad päringud väiksematele ja kiirematele mudelitele ning kasutage kalleid suuri mudeleid ainult keerukate arutlusülesannete jaoks.

**Vastuste vahemällu salvestamine:** Levinud päringute ja ülesannete tuvastamine ning vastuste andmine enne nende jõudmist agendipõhisesse süsteemi on hea viis sarnaste päringute hulga vähendamiseks. Võite rakendada ka töövoo, mis tuvastab lihtsamate tehisintellektimudelite abil, kui sarnane on päring vahemällu salvestatud päringutega. See strateegia võib korduma kippuvate küsimuste või levinud töövoogude puhul kulusid märkimisväärselt vähendada.

## Vaatame, kuidas see praktikas toimib

Käivitamaks [Foundry hindamis märkmikku](./code_samples/10-python-agent-framework.ipynb), läbige [kursuse seadistus](../00-course-setup/README.md#verify-your-setup). Hindaja kasutab sama mudeli juurutust ega vaja välist telemeetriateenust.

Selle jaotise [näidismärkmikus](./code_samples/10-expense_claim-demo.ipynb)näeme näiteid selle kohta, kuidas saame oma agendi jälgimiseks ja hindamiseks kasutada jälgitavuse tööriistu.


### Kas teil on AI-agentide kohta tootmiskeskkonnas veel küsimusi?

Liituge [Microsoft Foundry Discordi serveriga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsiooniaegadel ja saada vastused oma AI-agentidega seotud küsimustele.

## Kas olete valmis juurutama?

Nüüd teate, kuidas jälgida agenti jälgede, lõikude ja mõõdikute abil ning kuidas seda võrguühenduseta ja võrgus hinnata. Neid ideid arendatakse edasi järgmistes õppetundides, sealhulgas 16. õppetunnis, mis käsitleb juurutamist suurel skaalal. Kui soovite eraldi terviklikku kursust, mis koondab tootmiskeskkonna tavad ühe agendi ümber, vaadake:

**[AI-agentide loomine nullist tootmiskeskkonnani](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on mõeldud läbimiseks kindlas järjekorras, kasutades üht näidet: **arendajate sisseelamisagent**. See käsitleb agendi kogu elutsüklit:

- **Kavandage**, ja seejärel **looge** Microsoft Agent Frameworki abil.
- **Hinnake** Microsoft Foundrys, rakendades selles õppetunnis käsitletud võrguühenduseta ja võrgus hindamise ideid.
- **Juurutage** majutatud agendina ja valmistage see tootmiskeskkonnaks ette: haldus, mälu, MCP-põhine tööriistakast ja A2A.

See kursus tutvustab tootmiskeskkonna põhimõtteid mitmes õppetunnis, kuid Zero To Production koondab need ühe agendiga terviklikuks teekonnaks.

## Eelmine õppetund

[Metakognitsiooni kujundusmuster](../09-metacognition/README.md)

## Järgmine õppetund

[Agendiprotokollid](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->