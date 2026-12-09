[![Agentne RAG](../../../translated_images/et/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Selle tunni video vaatamiseks klõpsake ülaloleval pildil)_

# Agentne RAG

Selles õppetunnis antakse põhjalik ülevaade agentsest otsinguga täiendatud genereerimisest (Agentic RAG) – esilekerkivast tehisintellekti paradigmast, kus suured keelemudelid (LLM-id) kavandavad välisest teabest pärides autonoomselt oma järgmisi samme. Erinevalt staatilistest otsi-ja-see-järel-loe mustritest hõlmab Agentic RAG korduvaid LLM-i väljakutseid, mille vahel kutsutakse tööriistu või funktsioone ning väljastatakse struktureeritud tulemusi. Süsteem hindab tulemusi, täpsustab päringuid, kutsub vajaduse korral täiendavaid tööriistu ja jätkab seda tsüklit, kuni saavutatakse rahuldav lahendus.

## Sissejuhatus

[Pythoni märkmiku](./code_samples/05-python-agent-framework.ipynb) jaoks täitke [Foundry märkmiku seadistamine](../00-course-setup/README.md#verify-your-setup). Selle teadmistebaas asub mälus: Azure AI Searchi teenust, indeksit ega võtit pole vaja.

Selles õppetunnis käsitletakse järgmist

- **Mõistke agentset RAG-i:**  Tutvuge esilekerkiva tehisintellekti paradigmaga, kus suured keelemudelid (LLM-id) kavandavad välisest andmeallikast pärides autonoomselt oma järgmisi samme.
- **Mõistke iteratiivset tegija-kontrollija stiili:** Saage aru LLM-i korduvate väljakutsete tsüklist, mille vahel kutsutakse tööriistu või funktsioone ning väljastatakse struktureeritud tulemusi; selle eesmärk on parandada õigsust ja käsitleda vigaselt vormistatud päringuid.
- **Uurige praktilisi rakendusi:** Tehke kindlaks olukorrad, kus agentne RAG paistab silma, näiteks õigsust esikohale seadvad keskkonnad, keerukad andmebaasipäringud ja pikad töövood.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate/mõistate järgmist:

- **Agense RAG-i mõistmine:** Tutvuge esilekerkiva tehisintellekti paradigmaga, kus suured keelemudelid (LLM-id) kavandavad välisest andmeallikast pärides autonoomselt oma järgmisi samme.
- **Iteratiivne tegija-kontrollija stiil:** Saage aru LLM-i korduvate väljakutsete tsükli kontseptsioonist, mille vahel kutsutakse tööriistu või funktsioone ning väljastatakse struktureeritud tulemusi; selle eesmärk on parandada õigsust ja käsitleda vigaselt vormistatud päringuid.
- **Arutlusprotsessi omamine:** Saage aru süsteemi võimest oma arutlusprotsessi juhtida ja otsustada, kuidas probleemidele läheneda, ilma et tuginetaks etteantud tegevuskäikudele.
- **Töövoog:** Mõistke, kuidas agentne mudel otsustab iseseisvalt hankida turusuundumuste aruandeid, leida teavet konkurentide kohta, võrrelda ettevõttesiseseid müügimõõdikuid, sünteesida leiud ja hinnata strateegiat.
- **Iteratiivsed tsüklid, tööriistade integreerimine ja mälu:** Saage teada, kuidas süsteem kasutab korduvat suhtlusmustrit ning säilitab sammude vahel oleku ja mälu, et vältida korduvaid tsükleid ja teha teadlikke otsuseid.
- **Tõrgete käsitlemine ja eneseparandus:** Uurige süsteemi töökindlaid eneseparandusmehhanisme, sealhulgas kordamist ja uue päringu tegemist, diagnostikatööriistade kasutamist ning vajaduse korral inimjärelevalvele üleminekut.
- **Agentsuse piirid:** Mõistke agense RAG-i piiranguid, keskendudes valdkonnapõhisele autonoomiale, sõltuvusele taristust ja kaitsepiirete järgimisele.
- **Praktilised kasutusjuhtumid ja väärtus:** Tehke kindlaks olukorrad, kus agentne RAG paistab silma, näiteks õigsust esikohale seadvad keskkonnad, keerukad andmebaasipäringud ja pikad töövood.
- **Juhtimine, läbipaistvus ja usaldus:** Tutvuge juhtimise ja läbipaistvuse olulisusega, sealhulgas selgitatava arutluskäigu, kallutatuse ohjamise ja inimjärelevalvega.

## Mis on agentne RAG?

Agentne otsinguga täiendatud genereerimine (Agentic RAG) on esilekerkiv tehisintellekti paradigma, kus suured keelemudelid (LLM-id) kavandavad välisest teabest pärides autonoomselt oma järgmisi samme. Erinevalt staatilistest otsi-ja-see-järel-loe mustritest hõlmab Agentic RAG korduvaid LLM-i väljakutseid, mille vahel kutsutakse tööriistu või funktsioone ning väljastatakse struktureeritud tulemusi. Süsteem hindab tulemusi, täpsustab päringuid, kutsub vajaduse korral täiendavaid tööriistu ja jätkab seda tsüklit, kuni saavutatakse rahuldav lahendus. See iteratiivne „tegija-kontrollija“ stiil parandab õigsust, käsitleb vigaselt vormistatud päringuid ja tagab kvaliteetsed tulemused.

Süsteem juhib aktiivselt oma arutlusprotsessi: kirjutab ebaõnnestunud päringud ümber, valib teistsuguseid otsingumeetodeid ja ühendab mitu tööriista – näiteks vektorotsingu Azure AI Searchis, SQL-andmebaase või kohandatud API-sid – enne vastuse lõplikku vormistamist. Agentse süsteemi eristab võime oma arutlusprotsessi ise juhtida. Traditsioonilised RAG-i teostused tuginevad etteantud tegevuskäikudele, kuid agentne süsteem määrab leitud teabe kvaliteedi põhjal autonoomselt sammude järjekorra.

## Agense otsinguga täiendatud genereerimise (Agentic RAG) määratlus

Agentne otsinguga täiendatud genereerimine (Agentic RAG) on tehisintellekti arenduses esilekerkiv paradigma, kus LLM-id ei piirdu välisest andmeallikast teabe hankimisega, vaid kavandavad autonoomselt ka oma järgmisi samme. Erinevalt staatilistest otsi-ja-see-järel-loe mustritest või hoolikalt skriptitud viibajajadadest hõlmab Agentic RAG LLM-i korduvate väljakutsete tsüklit, mille vahel kutsutakse tööriistu või funktsioone ning väljastatakse struktureeritud tulemusi. Igal sammul hindab süsteem saadud tulemusi, otsustab, kas päringuid täpsustada, kutsub vajaduse korral lisatööriistu ja jätkab seda tsüklit, kuni jõuab rahuldava lahenduseni.

Selle iteratiivse „tegija-kontrollija“ tööstiili eesmärk on parandada õigsust, käsitleda struktureeritud andmebaasidele suunatud vigaselt vormistatud päringuid (nt NL2SQL) ning tagada tasakaalustatud ja kvaliteetsed tulemused. Selle asemel et tugineda üksnes hoolikalt kavandatud viibajadalatele, juhib süsteem aktiivselt oma arutlusprotsessi. See suudab ebaõnnestunud päringud ümber kirjutada, valida teistsuguseid otsingumeetodeid ja ühendada mitu tööriista – näiteks vektorotsingu Azure AI Searchis, SQL-andmebaase või kohandatud API-sid – enne vastuse lõplikku vormistamist. Nii pole vaja liialt keerukaid orkestreerimisraamistikke. Selle asemel võib suhteliselt lihtne tsükkel „LLM-i kutse → tööriista kasutamine → LLM-i kutse → …“ anda keerukaid ja hästi põhjendatud tulemusi.

![Agense RAG-i põhitsükkel](../../../translated_images/et/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Arutlusprotsessi omamine

Süsteemi „agentsena“ määratlev eripära on võime oma arutlusprotsessi ise juhtida. Traditsioonilised RAG-i teostused sõltuvad sageli sellest, et inimesed määravad mudelile tegevuskäigu ette: mõttekäigu, mis kirjeldab, mida ja millal otsida.
Kui süsteem on aga tõeliselt agentne, otsustab see ise, kuidas probleemile läheneda. See ei täida lihtsalt skripti, vaid määrab leitud teabe kvaliteedi põhjal autonoomselt sammude järjekorra.
Näiteks kui tal palutakse koostada toote turuletoomise strateegia, ei toetu see üksnes viibale, mis kirjeldab kogu uurimis- ja otsustusprotsessi. Selle asemel otsustab agentne mudel iseseisvalt teha järgmist:

1. Hankida praegused turusuundumuste aruanded Bing Web Groundingi abil
2. Leida Azure AI Searchi abil asjakohased konkurendiandmed.
3.	Võrrelda Azure SQL Database'i abil ettevõttesiseseid ajaloolisi müügimõõdikuid.
4. Sünteesida leiud terviklikuks strateegiaks, mida orkestreeritakse Azure OpenAI Service'i kaudu.
5.	Hinnata strateegiat lünkade või vastuolude leidmiseks ning vajaduse korral algatada uus otsinguring.
Kõik need sammud – päringute täpsustamine, allikate valimine ja kordamine, kuni vastusega ollakse „rahul“ – otsustab mudel, mitte inimene etteantud skripti põhjal.

## Iteratiivsed tsüklid, tööriistade integreerimine ja mälu

![Tööriistade integreerimise arhitektuur](../../../translated_images/et/tool-integration.0f569710b5c17c10.webp)

Agentne süsteem tugineb korduvale suhtlusmustrile:

- **Esialgne kutse:** LLM-ile esitatakse kasutaja eesmärk (ehk kasutaja viip).
- **Tööriista käivitamine:** Kui mudel tuvastab puuduva teabe või mitmetimõistetavad juhised, valib see tööriista või otsingumeetodi – näiteks vektorandmebaasi päringu (nt privaatsete andmete hübriidotsing Azure AI Searchis) või struktureeritud SQL-päringu –, et koguda lisakonteksti.
- **Hindamine ja täpsustamine:** Pärast tagastatud andmete ülevaatamist otsustab mudel, kas teabest piisab. Kui mitte, täpsustab see päringut, proovib teist tööriista või muudab lähenemisviisi.
- **Kordamine, kuni tulemus rahuldab:** Tsükkel jätkub, kuni mudel leiab, et tal on lõpliku, hästi põhjendatud vastuse andmiseks piisavalt selgust ja tõendeid.
- **Mälu ja olek:** Kuna süsteem säilitab sammude vahel oleku ja mälu, saab see meenutada varasemaid katseid ja nende tulemusi, vältida korduvaid tsükleid ning teha edenedes teadlikumaid otsuseid.

Aja jooksul tekib nii areneva arusaamise tunne, mis võimaldab mudelil lahendada keerukaid, mitmest sammust koosnevaid ülesandeid, ilma et inimene peaks pidevalt sekkuma või viipa ümber kujundama.

## Tõrgete käsitlemine ja eneseparandus

Agentse RAG-i autonoomsusega kaasnevad ka töökindlad eneseparandusmehhanismid. Kui süsteem satub ummikusse – näiteks hangib ebaolulisi dokumente või puutub kokku vigaselt vormistatud päringutega –, saab see teha järgmist:

- **Korrata ja teha uus päring:** Väheväärtuslike vastuste tagastamise asemel proovib mudel uusi otsingustrateegiaid, kirjutab andmebaasipäringud ümber või uurib alternatiivseid andmekogumeid.
- **Kasutada diagnostikatööriistu:** Süsteem võib käivitada lisafunktsioone, mis aitavad arutluse etappe siluda või kontrollida hangitud andmete õigsust. Töökindla jälgitavuse ja seire võimaldamisel on tähtsad sellised tööriistad nagu Azure AI Tracing.
- **Lülituda inimjärelevalvele:** Suure riskiga või korduvalt ebaõnnestuvate olukordade korral võib mudel anda märku ebakindlusest ja küsida inimeselt juhiseid. Kui inimene annab parandavat tagasisidet, saab mudel seda edaspidi arvesse võtta.

Selline iteratiivne ja dünaamiline lähenemine võimaldab mudelil pidevalt paraneda, tagades, et tegemist pole ühekordse süsteemiga, vaid süsteemiga, mis õpib konkreetse seansi jooksul tehtud vigadest.

![Eneseparanduse mehhanism](../../../translated_images/et/self-correction.da87f3783b7f174b.webp)

## Agensuse piirid

Hoolimata ülesande piires toimivast autonoomsusest ei ole agentne RAG võrreldav üldise tehisintellektiga. Selle „agentsed“ võimed piirduvad tööriistade, andmeallikate ja eeskirjadega, mille inimarendajad on ette andnud. See ei saa ise uusi tööriistu luua ega väljudes valdkonna piiridest tegutseda. Selle tugevus seisneb hoopis olemasolevate ressursside dünaamilises orkestreerimises.
Peamised erinevused arenenumatest tehisintellekti vormidest on järgmised:

1. **Valdkonnapõhine autonoomia:** Agense RAG-i süsteemid keskenduvad kasutaja määratud eesmärkide saavutamisele tuntud valdkonnas ning kasutavad tulemuste parandamiseks selliseid strateegiaid nagu päringute ümberkirjutamine või tööriistade valimine.
2. **Sõltuvus taristust:** Süsteemi võimekus sõltub arendajate integreeritud tööriistadest ja andmetest. Ilma inimese sekkumiseta ei saa see neist piiridest kaugemale minna.
3. **Kaitsepiirete järgimine:** Eetilised juhised, vastavusreeglid ja ärieeskirjad on endiselt väga olulised. Agendi vabadust piiravad alati turvameetmed ja järelevalvemehhanismid (loodetavasti?)

## Praktilised kasutusjuhtumid ja väärtus

Agentne RAG paistab silma olukordades, kus on vaja iteratiivset täpsustamist ja täpsust:

1. **Õigsust esikohale seadvad keskkonnad:** Vastavuskontrollide, regulatiivse analüüsi või õigusuuringute puhul saab agentne mudel fakte korduvalt kontrollida, tutvuda mitme allikaga ja päringuid ümber kirjutada, kuni koostab põhjalikult kontrollitud vastuse.
2. **Keerukad andmebaasipäringud:** Struktureeritud andmetega töötades, kui päringud võivad sageli ebaõnnestuda või vajada kohandamist, saab süsteem oma päringuid Azure SQL-i või Microsoft Fabric OneLake'i abil autonoomselt täpsustada ning tagada, et lõplikult hangitud teave vastab kasutaja kavatsusele.
3. **Pikad töövood:** Pikemaajalised seansid võivad uue teabe ilmnemisel muutuda. Agentne RAG saab pidevalt uusi andmeid kaasata ja strateegiaid kohandada, kui ta probleemi kohta rohkem teada saab.

## Juhtimine, läbipaistvus ja usaldus

Kuna need süsteemid muutuvad arutlemisel autonoomsemaks, on juhtimine ja läbipaistvus üliolulised:

- **Selgitatav arutluskäik:** Mudel saab esitada kontrolljälje tehtud päringute, kasutatud allikate ja järelduseni jõudmiseks läbitud arutlusetappide kohta. Läbipaistvust aitavad säilitada ja riske maandada sellised tööriistad nagu Azure AI Content Safety ning Azure AI Tracing / GenAIOps.
- **Kallutatuse ohjamine ja tasakaalustatud otsing:** Arendajad saavad otsingustrateegiaid kohandada, et arvesse võetaks tasakaalustatud ja esinduslikke andmeallikaid, ning kontrollida väljundeid regulaarselt kallutatuse või moonutatud mustrite tuvastamiseks, kasutades Azure Machine Learningut täiustatud andmeteadusega tegelevates organisatsioonides loodud kohandatud mudeleid.
- **Inimjärelevalve ja vastavus:** Tundlike ülesannete puhul on inimeste ülevaatus endiselt hädavajalik. Agentne RAG ei asenda suure kaaluga otsustes inimese hinnangut, vaid täiendab seda, pakkudes põhjalikumalt kontrollitud valikuid.

Selge tegevusjälje esitavate tööriistade olemasolu on hädavajalik. Ilma nendeta võib mitmest sammust koosneva protsessi silumine olla väga keeruline. Vaadake järgmist näidet ettevõttelt Literal AI (Chainliti taga olev ettevõte) agendi käivitamise kohta:

![Agendi käivitamise näide](../../../translated_images/et/AgentRunExample.471a94bc40cbdc0c.webp)

## Kokkuvõte

Agentne RAG kujutab endast loomulikku arengut selles, kuidas tehisintellekti süsteemid keerukaid ja andmemahukaid ülesandeid käsitlevad. Korduvale suhtlusmustrile tuginedes, tööriistu autonoomselt valides ja päringuid kvaliteetse tulemuseni jõudmiseni täpsustades liigub süsteem staatilisest viibajärgimisest edasi kohanemisvõimelisemaks ja konteksti arvestavaks otsustajaks. Kuigi nende agentsed võimed on endiselt piiratud inimeste määratud taristu ja eetiliste juhistega, võimaldavad need ettevõtetele ja lõppkasutajatele rikkalikumat, dünaamilisemat ja lõpuks kasulikumat suhtlust tehisintellektiga.

### Kas teil on agense RAG-i kohta veel küsimusi?

Liituge [Microsoft Foundry Discordi serveriga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsiooniaegadel ja saada vastuseid oma tehisintellekti agentide kohta käivatele küsimustele.

## Lisateave

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Otsinguga täiendatud genereerimise (RAG) rakendamine Azure OpenAI Service'i abil: õppige kasutama Azure OpenAI Service'is oma andmeid. See Microsoft Learn moodul annab põhjalikud juhised RAG-i rakendamiseks</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Hindamine ja jälgitavus Microsoft Foundrys</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Mis on agentne RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentne RAG: täielik juhend agendipõhise otsinguga täiendatud genereerimise kohta – uudised RAG-i genereerimisest</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentne RAG: täiusta oma RAG-i päringu ümberformuleerimise ja isepäringutega! Hugging Face'i avatud lähtekoodiga tehisintellekti kokaraamat</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentsete kihtide lisamine RAG-ile</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Teadmuseassistentide tulevik: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kuidas luua agentseid RAG-süsteeme</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Microsoft Foundry Agent Service'i kasutamine tehisintellekti agentide skaleerimiseks</a>

### Akadeemilised artiklid

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteratiivne täiustamine enesetagasiside abil</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: keeleagendid verbaalse tugevdatud õppimisega</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: suured keelemudelid saavad end tööriistade abil interaktiivse kriitika toel parandada</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentne otsinguga täiendatud genereerimine: ülevaade agentsest RAG-ist</a>

## Selle agendi suitsutestimine (valikuline)

Pärast seda, kui oled õppinud [16. õppetunnis](../16-deploying-scalable-agents/README.md) agente juurutama, saad selle õppetunni `TravelRAGAgent` suitsutestida — kontrollida, kas vastused põhinevad endiselt teadmusbaasil — kasutades [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Vaata [`tests/README.md`](../tests/README.md), kuidas seda käivitada.

## Eelmine õppetund

[Tööriistade kasutamise kujundusmuster](../04-tool-use/README.md)

## Järgmine õppetund

[Usaldusväärsete tehisintellekti agentide loomine](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->