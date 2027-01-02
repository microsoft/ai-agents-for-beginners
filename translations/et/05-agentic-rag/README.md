[![Agentne RAG](../../../translated_images/et/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Video vaatamiseks klõpsake ülaloleval pildil)_

# Agentne RAG

Selles õppetunnis antakse põhjalik ülevaade agentse otsinguga täiendatud genereerimise (Agentne RAG)st kujunevast tehisintellekti paradigmast, kus suured keelemudelid (LLM-id) kavandavad väliseid allikaid kasutades autonoomselt oma järgmisi samme. Erinevalt staatilistest otsi-ja-see-järel-loe mustritest hõlmab agentne RAG korduvaid LLM-i päringuid, mille vahele põimitakse tööriista- või funktsioonikutseid ja struktureeritud väljundeid. Süsteem hindab tulemusi, täpsustab päringuid, kasutab vajaduse korral täiendavaid tööriistu ning jätkab seda tsüklit, kuni saavutatakse rahuldav lahendus.

## Sissejuhatus

Python [notebooki](./code_samples/05-python-agent-framework.ipynb), lõpetage [Foundry notebooki häälestamine](../00-course-setup/README.md#verify-your-setup). Teadmistebaas asub mälus: Azure AI Searchi teenust, indeksit ega võtit pole vaja.

Selles õppetunnis käsitletakse järgmist:

- **Saate aru agentsest RAG-ist:**  Tutvute tehisintellekti uue paradigmaga, kus suured keelemudelid (LLM-id) kavandavad väliseid andmeallikaid kasutades autonoomselt oma järgmisi samme.
- **Mõistate korduvat tegija-kontrollija mustrit:** Mõistate korduvate LLM-i päringute tsüklit, mille vahele põimitakse tööriista- või funktsioonikutseid ja struktureeritud väljundeid, et parandada õigsust ja käsitleda vigaselt vormistatud päringuid.
- **Tutvute praktiliste rakendustega:** Teete kindlaks olukorrad, kus agentne RAG on eriti kasulik, näiteks õigsust esikohale seadvas keskkonnas, keerukate andmebaasipäringute ja pikaajaliste töövoogude korral.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate/mõista järgmist:

- **Agense RAG-i mõistmine:** Tutvuge tehisintellekti uue paradigmaga, kus suured keelemudelid (LLM-id) kavandavad väliseid andmeallikaid kasutades autonoomselt oma järgmisi samme.
- **Korduv tegija-kontrollija muster:** Mõistke korduvate LLM-i päringute tsükli kontseptsiooni, mille vahele põimitakse tööriista- või funktsioonikutseid ja struktureeritud väljundeid, et parandada õigsust ja käsitleda vigaselt vormistatud päringuid.
- **Arutlusprotsessi juhtimine:** Mõistke süsteemi võimet juhtida oma arutlusprotsessi ja otsustada, kuidas probleemidele läheneda, ilma etteantud tegevuskäikudele toetumata.
- **Töövoog:** Mõistke, kuidas agentne mudel otsustab iseseisvalt hankida turutrendide aruandeid, tuvastada konkurentide andmeid, seostada neid ettevõttesiseste müügimõõdikutega, sünteesida tulemusi ja hinnata strateegiat.
- **Korduvad tsüklid, tööriistade integreerimine ja mälu:** Saage teada, kuidas süsteem kasutab korduvat suhtlusmustrit ning säilitab toimingute vahel oleku ja mälu, et vältida korduvaid tsükleid ja teha teadlikke otsuseid.
- **Tõrgete käsitlemine ja eneseparandus:** Tutvuge süsteemi töökindlate eneseparandusmehhanismidega, sealhulgas kordamise ja uue päringu tegemise, diagnostikatööriistade kasutamise ning inimjärelevalvele üleminekuga.
- **Agentsuse piirid:** Mõistke agentse RAG-i piiranguid, keskendudes valdkonnapõhisele autonoomiale, taristust sõltuvusele ja kaitsepiirangute järgimisele.
- **Praktilised kasutusjuhud ja väärtus:** Tehke kindlaks olukorrad, kus agentne RAG on eriti kasulik, näiteks õigsust esikohale seadvas keskkonnas, keerukate andmebaasipäringute ja pikaajaliste töövoogude korral.
- **Juhtimine, läbipaistvus ja usaldus:** Tutvuge juhtimise ja läbipaistvuse olulisusega, sealhulgas selgitatava arutluse, kallutatuse ohjamise ja inimjärelevalvega.

## Mis on agentne RAG?

Agენტne otsinguga täiendatud genereerimine (Agentne RAG) on kujunev tehisintellekti paradigma, kus suured keelemudelid (LLM-id) kavandavad väliseid allikaid kasutades autonoomselt oma järgmisi samme. Erinevalt staatilistest otsi-ja-see-järel-loe mustritest hõlmab agentne RAG korduvaid LLM-i päringuid, mille vahele põimitakse tööriista- või funktsioonikutseid ja struktureeritud väljundeid. Süsteem hindab tulemusi, täpsustab päringuid, kasutab vajaduse korral täiendavaid tööriistu ning jätkab seda tsüklit, kuni saavutatakse rahuldav lahendus. See korduv „tegija-kontrollija“ tööviis parandab õigsust, käsitleb vigaselt vormistatud päringuid ja tagab kvaliteetsed tulemused.

Süsteem juhib aktiivselt oma arutlusprotsessi, sõnastades ebaõnnestunud päringud ümber, valides teistsuguseid otsingumeetodeid ja kombineerides mitut tööriista (nt vektorotsingut Azure AI Searchis, SQL-andmebaase või kohandatud API-sid) enne vastuse lõplikku vormistamist. Agentse süsteemi eristab võime juhtida oma arutlusprotsessi. Traditsioonilised RAG-i teostused toetuvad etteantud tegevuskäikudele, kuid agentne süsteem määrab leitud teabe kvaliteedi põhjal autonoomselt sammude järjekorra.

## Agენტse otsinguga täiendatud genereerimise määratlus (Agentne RAG)

Agентne otsinguga täiendatud genereerimine (Agentne RAG) on tehisintellekti arenduses kujunev paradigma, kus LLM-id ei piirdu väliste andmeallikate kasutamisega, vaid kavandavad ka autonoomselt oma järgmisi samme. Erinevalt staatilistest otsi-ja-see-järel-loe mustritest või hoolikalt koostatud promptide jadadest hõlmab agentne RAG korduvate LLM-i päringute tsüklit, mille vahele põimitakse tööriista- või funktsioonikutseid ja struktureeritud väljundeid. Igas voorus hindab süsteem saadud tulemusi, otsustab, kas päringuid täpsustada, kasutab vajaduse korral lisatööriistu ning jätkab seda tsüklit, kuni saavutab rahuldava lahenduse.

See korduv „tegija-kontrollija“ tööviis on loodud õigsuse parandamiseks ja vigaselt vormistatud struktureeritud andmebaasipäringute käsitlemiseks (nt NL2SQL)ning tasakaalustatud ja kvaliteetsete tulemuste tagamiseks. Selle asemel et tugineda üksnes hoolikalt kavandatud promptide ahelatele, juhib süsteem aktiivselt oma arutlusprotsessi. See saab ebaõnnestunud päringud ümber sõnastada, valida teistsuguseid otsingumeetodeid ja kombineerida mitut tööriista (nt vektorotsingut Azure AI Searchis, SQL-andmebaase või kohandatud API-sid) enne vastuse lõplikku vormistamist. Nii pole enam vaja ülemäära keerukaid orkestreerimisraamistikke. Selle asemel võib suhteliselt lihtne tsükkel „LLM-i päring → tööriista kasutamine → LLM-i päring → …“ anda keerukaid ja hästi põhjendatud väljundeid.

![Agense RAG-i põhitsükkel](../../../translated_images/et/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Arutlusprotsessi juhtimine

Süsteemi „agentsena“ määratlev omadus on võime juhtida oma arutlusprotsessi. Traditsioonilised RAG-i teostused sõltuvad sageli sellest, et inimesed määravad mudelile tegevuskäigu ette: mõttekäigu, mis kirjeldab, mida ja millal otsida.
Tõeliselt agentse süsteemi korral otsustab see aga ise, kuidas probleemile läheneda. See ei täida lihtsalt skripti, vaid määrab leitud teabe kvaliteedi põhjal autonoomselt sammude järjekorra.
Näiteks kui tal palutakse koostada toote turuletoomise strateegia, ei toetu see üksnes promptile, kus on kirjas kogu uurimis- ja otsustusprotsess. Selle asemel otsustab agentne mudel iseseisvalt:

1. Hankida Bing Web Groundingu abil ajakohased turutrendide aruanded.
2. Tuvastada Azure AI Searchi abil asjakohased konkurendiandmed.
3.	Seostada Azure SQL Database'i abil ajaloolisi ettevõttesiseseid müüginäitajaid.
4. Sünteesida leiud sidusaks strateegiaks, kasutades orkestreerimiseks Azure OpenAI Service'i.
5.	Hinnata strateegiat puudujääkide või vastuolude suhtes ning vajaduse korral algatada uus otsinguring.
Kõik need sammud – päringute täpsustamine, allikate valimine ja kordamine, kuni vastus on „piisavalt hea“ – otsustab mudel, mitte inimene ette kirjutatud skriptis.

## Korduvad tsüklid, tööriistade integreerimine ja mälu

![Tööriistade integreerimise arhitektuur](../../../translated_images/et/tool-integration.0f569710b5c17c10.webp)

Agentne süsteem põhineb korduval suhtlusmustril:

- **Esialgne päring:** Kasutaja eesmärk (ehk kasutaja prompt) esitatakse LLM-ile.
- **Tööriista käivitamine:** Kui mudel tuvastab puuduva teabe või mitmetimõistetavad juhised, valib see tööriista või otsingumeetodi (nt vektorandmebaasi päringu), (nt Azure AI Searchi hübriidotsingu privaatandmetest) või struktureeritud SQL-päringu, et koguda rohkem konteksti.
- **Hindamine ja täpsustamine:** Pärast tagastatud andmete ülevaatamist otsustab mudel, kas teabest piisab. Kui ei, täpsustab see päringut, proovib teist tööriista või muudab lähenemisviisi.
- **Korratakse, kuni tulemus rahuldab:** Tsükkel jätkub, kuni mudel leiab, et tal on lõpliku, põhjalikult põhjendatud vastuse andmiseks piisavalt selgust ja tõendeid.
- **Mälu ja olek:** Kuna süsteem säilitab toimingute vahel oleku ja mälu, saab see eelmisi katseid ja nende tulemusi meenutada, vältida korduvaid tsükleid ning teha töö käigus teadlikumaid otsuseid.

Aja jooksul loob see areneva arusaamise mulje, võimaldades mudelil liikuda keerukates mitmeetapilistes ülesannetes, ilma et inimene peaks pidevalt sekkuma või prompti ümber kujundama.

## Tõrgete käsitlemine ja eneseparandus

Agense RAG-i autonoomia hõlmab ka töökindlaid eneseparandusmehhanisme. Kui süsteem satub ummikusse (näiteks hangib ebaolulisi dokumente või kohtab vigaselt vormistatud päringuid), saab see:

- **Korrata ja teha uue päringu:** Väärtusetu vastuse tagastamise asemel proovib mudel uusi otsingustrateegiaid, sõnastab andmebaasipäringud ümber või uurib alternatiivseid andmekogumeid.
- **Kasutada diagnostikatööriistu:** Süsteem võib käivitada lisafunktsioone, mis aitavad arutlusetappe siluda või hangitud andmete õigsust kinnitada. Töökindla jälgitavuse ja seire võimaldamiseks on olulised sellised tööriistad nagu Azure AI Tracing.
- **Lülituda inimjärelevalvele:** Suure riskiga või korduvalt ebaõnnestuvate stsenaariumide korral võib mudel ebakindlusest märku anda ja paluda inimeselt juhiseid. Kui inimene annab parandavat tagasisidet, saab mudel seda edaspidi arvesse võtta.

Selline korduv ja dünaamiline lähenemine võimaldab mudelil pidevalt täiustuda, tagades, et tegemist pole ühekordse süsteemiga, vaid süsteemiga, mis õpib konkreetse seansi jooksul oma eksimustest.

![Eneseparanduse mehhanism](../../../translated_images/et/self-correction.da87f3783b7f174b.webp)

## Agentsuse piirid

Vaatamata ülesande piires toimivale autonoomiale ei ole agentne RAG samaväärne tehisüldintellektiga. Selle „agentsed“ võimed piirduvad tööriistade, andmeallikate ja reeglitega, mille inimarendajad on ette andnud. See ei saa ise tööriistu luua ega väljuda määratud valdkonna piiridest. Selle tugevus on hoopis olemasolevate ressursside dünaamiline orkestreerimine.
Peamised erinevused arenenumatest tehisintellekti vormidest on järgmised:

1. **Valdkonnapõhine autonoomia:** Agense RAG-i süsteemid keskenduvad kasutaja määratletud eesmärkide saavutamisele tuntud valdkonnas, kasutades tulemuste parandamiseks näiteks päringute ümberkirjutamist või tööriistade valimist.
2. **Sõltuvus taristust:** Süsteemi võimekus sõltub arendajate integreeritud tööriistadest ja andmetest. Ilma inimese sekkumiseta ei saa see neist piiridest üle astuda.
3. **Kaitsepiirangute järgimine:** Eetilised suunised, nõuetele vastavuse reeglid ja äripoliitikad on endiselt väga olulised. Agendi vabadust piiravad alati turvameetmed ja järelevalvemehhanismid (loodetavasti?)

## Praktilised kasutusjuhud ja väärtus

Agentne RAG on eriti kasulik olukordades, mis nõuavad korduvat täpsustamist ja täpsust:

1. **Õigsust esikohale seadvad keskkonnad:** Nõuetele vastavuse kontrollis, regulatiivses analüüsis või õigusuuringutes saab agentne mudel fakte korduvalt kontrollida, mitut allikat uurida ja päringuid ümber sõnastada, kuni jõuab põhjalikult kontrollitud vastuseni.
2. **Keerukad andmebaasipäringud:** Struktureeritud andmetega töötamisel, kus päringud võivad sageli ebaõnnestuda või vajada kohandamist, saab süsteem Azure SQL-i või Microsoft Fabric OneLake'i abil neid autonoomselt täpsustada, tagades, et lõplik päring vastab kasutaja kavatsusele.
3. **Pikaajalised töövood:** Pikema aja jooksul toimuvad seansid võivad uue teabe ilmudes areneda. Agentne RAG saab uusi andmeid pidevalt arvesse võtta ja probleemivaldkonna kohta rohkem teada saades strateegiat muuta.

## Juhtimine, läbipaistvus ja usaldus

Kuna need süsteemid muutuvad arutluses autonoomsemaks, on juhtimine ja läbipaistvus üliolulised:

- **Selgitatav arutlus:** Mudel saab esitada auditijälje tehtud päringute, kasutatud allikate ja järelduseni jõudmiseks läbitud arutlusetappide kohta. Tööriistad nagu Azure AI Content Safety ja Azure AI Tracing / ning GenAIOps aitavad säilitada läbipaistvust ja vähendada riske.
- **Kallutatuse ohjamine ja tasakaalustatud otsing:** Arendajad saavad otsingustrateegiaid häälestada nii, et arvesse võetaks tasakaalustatud ja esinduslikke andmeallikaid, ning väljundeid regulaarselt auditeerida, et tuvastada kallutatust või moonutatud mustreid. Azure Machine Learningu abil saavad seda teha ka täiustatud andmeteadusega tegelevad organisatsioonid, kasutades kohandatud mudeleid.
- **Inimjärelevalve ja nõuetele vastavus:** Tundlike ülesannete korral on inimeste kontroll endiselt hädavajalik. Agentne RAG ei asenda suure mõjuga otsuste puhul inimlikku otsustusvõimet, vaid täiendab seda, pakkudes põhjalikumalt kontrollitud valikuid.

Oluline on kasutada tööriistu, mis annavad toimingutest selge ülevaate. Ilma nendeta võib mitmeetapilise protsessi silumine olla väga keeruline. Vaadake alljärgnevat näidet Literal AI-lt, (Chainliti taga olevalt ettevõttelt,) agendi käivituse kohta:

![AgentRunExample](../../../translated_images/et/AgentRunExample.471a94bc40cbdc0c.webp)

## Kokkuvõte

Agentne RAG on tehisintellektisüsteemide loomulik edasiareng keerukate ja andmemahukate ülesannete lahendamisel. Korduvat suhtlusmustrit rakendades, tööriistu autonoomselt valides ja päringuid kvaliteetse tulemuseni täpsustades liigub süsteem staatilisest promptide järgimisest kohanemisvõimelisema ja konteksti arvestava otsustajani. Kuigi neid võimeid piiravad endiselt inimeste määratud taristu ja eetilised suunised, võimaldavad need pakkuda nii ettevõtetele kui ka lõppkasutajatele rikkalikumat, dünaamilisemat ja kasulikumat suhtlust tehisintellektiga.

### Kas teil on agentse RAG-i kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsiooniaegadel ja saada vastused tehisintellekti agentide kohta tekkivatele küsimustele.

## Lisaressursid

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Otsinguga täiendatud genereerimise rakendamine (RAG) Azure OpenAI Service'iga: õppige, kuidas kasutada Azure OpenAI Service'is enda andmeid. See Microsoft Learn moodul annab põhjaliku juhendi RAG-i rakendamiseks.</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Hindamine ja jälgitavus Microsoft Foundrys</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Mis on agentne RAG? | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentne RAG: täielik juhend agendipõhise otsinguga täiendatud genereerimise kohta – RAG-i genereerimise uudised</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentne RAG: täiusta RAG-i päringute ümbervormistamise ja isepäringutega! Hugging Face’i avatud lähtekoodiga tehisintellekti kokaraamat</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentsete kihtide lisamine RAG-ile</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Teadmisteassistentide tulevik: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kuidas luua agentseid RAG-süsteeme</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Tehisintellekti agentide skaleerimine Microsoft Foundry Agent Service’i abil</a>

### Teadustööd

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteratiivne täiustamine enesetagasiside abil</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: keeleagendid verbaalse tugevdusõppega</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: suured keelemudelid saavad end tööriistadega suhtleva kriitika abil ise parandada</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentne otsinguga täiendatud genereerimine: agentse RAG-i ülevaade</a>

## Selle agendi suitsutestimine (Valikuline)

Kui oled õppinud agente juurutama jaotises [16. õppetund](../16-deploying-scalable-agents/README.md), saad selle õppetunni `TravelRAGAgent` — kontrollides, kas selle vastused on jätkuvalt teadmistebaasis põhjendatud — koos [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Vaata [`tests/README.md`](../tests/README.md) teavet selle käivitamise kohta.

## Eelmine õppetund

[Tööriistakasutuse kujundusmuster](../04-tool-use/README.md)

## Järgmine õppetund

[Usaldusväärsete tehisintellekti agentide loomine](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->