# Arvutikasutuse agentide loomine (CUA)

Arvutikasutuse agendid saavad veebisaitidega suhelda samamoodi nagu inimene: avada brauseri, vaadata lehte ja valida nähtu põhjal järgmise sobiva toimingu. Selles õppetunnis lood brauseri automatiseerimise agendi, mis otsib Airbnb-st majutuskohti, eraldab struktureeritud kuulutusandmed ja leiab Stockholmi odavaima majutuse.

Õppetund ühendab tehisintellektil põhinevaks navigeerimiseks Browser-Use’i ning brauseri juhtimiseks Playwrighti ja Chrome DevTools Protocoli (CDP) Azure OpenAI nägemisvõimega arutluseks ja Pydanticu struktureeritud andmete eraldamiseks.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Millal on arvutikasutuse agendid API-põhisest automatiseerimisest parem valik
- Kuidas ühendada Browser-Use, Playwright ja CDP brauseri elutsükli usaldusväärseks haldamiseks
- Kuidas kasutada Azure OpenAI nägemisvõimekust ja Pydanticu struktureeritud väljundit dünaamilistelt veebilehtedelt kuulutusandmete eraldamiseks
- Kuidas valida agendipõhine, aktoripõhine või hübriidne brauseri automatiseerimise töövoog

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- Seadistada Browser-Use’i Azure OpenAI ja Playwrightiga
- Luua brauseri automatiseerimise töövoo, mis navigeerib päris veebisaidil ja käsitleb dünaamilisi kasutajaliidese elemente
- Eraldada nähtavast lehesisust tüübistatud tulemusi ja kasutada neid järgnevates äriloogika etappides
- Valida agendi- ja aktorimustrite vahel vastavalt sellele, kui etteaimatav brauseriülesanne on

## Koodinäide

See õppetund sisaldab üht märkmikuõpetust:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Käivitab CDP kaudu Chrome’i seansi, otsib Airbnb-st Stockholmi majutuskohti, eraldab Browser-Use’i nägemisvõimekuse abil hinnad ja tagastab odavaima variandi struktureeritud andmetena.

## Eeltingimused

- Python 3.12 või uuem
- Keskkonnas seadistatud Azure OpenAI juurutus
- Kohalikult installitud Chrome või Chromium
- Installitud Playwrighti sõltuvused
- Põhiteadmised asünkroonsest Pythonist

## Seadistamine

Installi märkmikus kasutatavad paketid:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Määra märkmikus kasutatavad Azure OpenAI keskkonnamuutujad:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Arhitektuuri ülevaade

Märkmik näitab hübriidset brauseri automatiseerimise töövoogu:

1. Chrome käivitub, CDP lubatuna, et nii Playwright kui ka Browser-Use saaksid kasutada sama brauseriseanssi.
2. Browser-Use’i agent täidab avatud ülesandeid, näiteks avab Airbnb, sulgeb hüpikaknad ja otsib Stockholmi majutuskohti.
3. Aktiivset lehte kontrollitakse struktureeritud Pydanticu skeemiga, et eraldada kuulutuste pealkirjad, ööhinnad, hinnangud ja URL-id.
4. Pythoni loogika võrdleb eraldatud kuulutusi ja toob esile odavaima tulemuse.

See lähenemine säilitab paindliku, nägemispõhise arutluse, milles Browser-Use on tugev, pakkudes samal ajal vajaduse korral deterministlikku brauseri juhtimist.

## Põhijäreldused ja head tavad

### Millal kasutada agenti ja millal aktorit

| Stsenaarium | Kasuta agenti | Kasuta aktorit |
|----------|-----------|-----------|
| Dünaamilised paigutused | Jah, tehisintellekt suudab lehe muudatustega kohaneda | Ei, haprad valijad võivad katki minna |
| Tuntud struktuur | Ei, agent on otsesest juhtimisest aeglasem | Jah, kiire ja täpne |
| Elementide leidmine | Jah, loomulik keel toimib hästi | Ei, vaja on täpseid valijaid |
| Ajastuse juhtimine | Ei, vähem etteaimatav | Jah, täielik kontroll ootamise ja korduskatsete üle |
| Keerukad töövood | Jah, käsitleb ootamatuid kasutajaliidese olekuid | Ei, nõuab selgesõnalist harude määratlemist |

### Browser-Use’i head tavad

1. Alusta agendiga, et uurida saiti ja navigeerida dünaamiliselt.
2. Kui suhtlus muutub etteaimatavaks, lülitu lehe otsesele juhtimisele.
3. Kasuta struktureeritud väljundmudeleid, et eraldatud andmed oleksid valideeritud ja tüübikindlad.
4. Lisa viivitusi läbimõeldult pärast toiminguid, mis käivitavad nähtavaid kasutajaliidese muudatusi.
5. Tee arendamise ajal ekraanipilte, et tõrkeid oleks lihtsam siluda.
6. Arvesta, et veebisaidid muutuvad, ja kavanda hüpikakende ning paigutuse muutuste jaoks varustrateegiad.
7. Ühenda agendi- ja aktorimustrid, et saavutada nii paindlikkus kui ka täpsus.

### Brauseriagentide turvapiirded

Brauseriagendid töötavad päris veebisaitidel, seega vajavad nad rangemaid piire kui skript, mis kutsub ainult teadaolevat API-t. Enne märkmiku näitest päris töövoo loomist määra kindlaks piirangud selle kohta, mida agent näha, klõpsata ja esitada võib.

1. **Piira sirvimiskeskkonda.** Käivita agent eraldi brauseriprofiilis või liivakastis ning luba juurdepääs ainult ülesande jaoks vajalikele domeenidele.
2. **Eralda vaatlus ja tegevus.** Luba agendil esmalt otsida, lugeda ja andmeid eraldada; enne vormide esitamist, sõnumite saatmist, reiside broneerimist, ostude tegemist, kirjete kustutamist või konto seadete muutmist nõua selgesõnalist kinnitust.
3. **Hoia saladused viipadest ja jälgedest eemal.** Ära lisa mudeli konteksti paroole, makseandmeid, seansiküpsiseid ega isikuandmeid toorkujul. Lase kasutajal autentimine ise lõpule viia ja eemalda logidest tundlikud väljad.
4. **Käsitle lehe sisu usaldamata sisendina.** Veebisait võib sisaldada juhiseid, mis on mõeldud agendile, mitte kasutajale. Agent peaks eirama lehe teksti, mis palub tal eesmärki muuta, andmeid avaldada, kaitsemeetmed keelata või seosetuid saite külastada.
5. **Kasuta riskantsete sammude puhul deterministlikke kontrolle.** Enne kasutajalt viimase sammu kinnitamist kontrolli koodiga praegust URL-i, lehe pealkirja, valitud üksust, hinda, saajat ja toimingu kokkuvõtet.
6. **Määra kasutuspiirid ja peatamistingimused.** Piira toimingute, korduskatsete ja vahekaartide arvu ning agenti tööks antavat aega. Kui lehe olek on ebaselge, peata töö, mitte ära jätka klõpsamist.
7. **Salvesta kasulikud tõendid, mitte kõike.** Salvesta toimingute kokkuvõtted, ajatemplid, URL-id, valitud elementide kirjeldused ja viited ekraanipiltidele, et tõrkeid saaks üle vaadata ilma tarbetult tundlikku lehesis sisu talletamata.

Airbnb näites on ohutu vaikevalik otsida majutuskuulutusi ja eraldada nende hinnad. Sisselogimine, majutajaga ühenduse võtmine või broneeringu lõpuleviimine peaks olema eraldi kasutaja kinnitatud toiming.

### Kasutusvõimalused päriselus

- Reiside broneerimine ja hindade jälgimine
- E-kaubanduse hinnavõrdlus ja saadavuse kontrollimine
- Dünaamilistelt veebisaitidelt struktureeritud andmete eraldamine
- Kasutajaliidese nägemispõhine testimine ja kontrollimine
- Veebisaitide jälgimine ja teavitamine
- Arukas vormide täitmine mitmeastmelistes töövoogudes

## Päriselu näide: Microsoft Project Opal

Selles õppetunnis loodav agent on väikesemahuline kohalik versioon **arvutikasutuse agendist (CUA)** — programmist, mis juhib brauserit samamoodi nagu inimene. Microsoft toob sama idee ettevõtetesse **[Project Opaliga (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, mis on Microsoft 365 Copiloti võimalus.

Project Opali abil kirjeldad ülesannet ja agent tegutseb sinu nimel, kasutades **arvutikasutust turvalises Windows 365 Cloud PC-s**, ning töötades sinu organisatsiooni brauseripõhiste rakenduste, saitide ja andmetega. See töötab **taustal asünkroonselt**, ning saad tööd igal ajal suunata või selle juhtimise üle võtta. Näiteks saab agent:

- hallata turberühmade liikmeks lisamise taotlusi
- koguda ja valideerida vastavusauditite tõendeid
- IT-intsidente sortida (uuendades piletite olekut, määrates vastutajaid ja sulgedes duplikaate)
- koondada Exceli andmed finantsperioodi sulgemise esitlusse

Opal on hea näide sellest, milline näeb välja **tootmiskõlblik ja usaldusväärne** arvutikasutuse agent — ning see kinnitab varasemate õppetundide mõisteid:

| Selle kursuse mõiste | Kuidas Project Opal seda rakendab |
|------------------------|-----------------------------|
| **Inimese osalus töövoos** (Õppetund 06) | Opal peatub sisselogimisandmete, tundlike andmete või ebaselgete juhiste korral ega sisesta kunagi paroole ega esita vorme ilma selgesõnalise kinnituseta. Sa saad *juhtimise üle võtta* ja *juhtimise tagasi anda* ülesande täitmise ajal. |
| **Usaldusväärsed ja turvalised agendid** (Õppetunnid 06 ja 18) | Töötab isoleeritud Windows 365 Cloud PC-s ja on vaikimisi piiratud brauseriga (muu juurdepääs arvutile on Intune’i kaudu blokeeritud), kasutab *sinu* identiteeti, et pääseda ligi ainult sellele, milleks sul on luba, ning logib iga toimingu auditeeritavuse tagamiseks. |
| **Planeerimine ja metatunnetus** (Õppetunnid 07 ja 09) | Opal koostab esmalt ülesande plaani, jälgib seejärel igas etapis enda arutluskäiku ja peatub kahtlase tegevuse tuvastamisel. |
| **Taaskasutatavad võimalused / tööriistad** (Õppetund 04) | **Oskused** võimaldavad kirjutada juhiseid korduvate ülesannete jaoks (mis on imporditud `.md` failist või koostatud Opalis) ning kasutada neid uuesti eri vestlustes. |

> **Saadavus:** Project Opal on praegu saadaval kasutajatele, kes osalevad programmis [Frontier varajase juurdepääsu programm](https://adoption.microsoft.com/copilot/frontier-program/) ja kellel on Microsoft 365 Copiloti tellimus; lisaks peab administraator seadistuse lõpule viima. Kuna tegu on eksperimentaalse Frontier-funktsiooniga, võivad selle võimalused aja jooksul muutuda.

## Teadmiste kontroll

Kontrolli enne järgmise õppetunni juurde asumist, kas said teemast aru.

**1. Millal on brauseripõhine arvutikasutuse agent API-põhisest töövoost parem valik?**

<details>
<summary>Vastus</summary>

Kasuta brauseriagenti siis, kui ülesanne sõltub veebiliideses nähtavast, sait ei paku vajalikku API-t või leht muutub nii sageli, et fikseeritud API- või valikuloogika oleks habras. Kui sama ülesande jaoks on olemas stabiilne API, eelista seda, sest see on tavaliselt kiirem, hõlpsam testida ja turvalisemaks muuta.
</details>

**2. Milliseid osi peaks hübriidses töövoos käsitlema agent ja milliseid otsene Playwrighti kood?**

<details>
<summary>Vastus</summary>

Lase agendil tegeleda avatud navigeerimise ja dünaamiliste kasutajaliidese olekutega, näiteks õige lehe leidmise või ootamatute hüpikakende sulgemisega. Lülitu otsesele Playwrighti juhtimisele, kui lehe struktuur on teada ning toiming nõuab täpsust, korduskatseid, ootamist või deterministlikku valideerimist.
</details>

**3. Airbnb näide leiab kuulutuse, mida kasutaja võib soovida broneerida. Mis peab toimuma enne töövoo sisselogimist, majutajaga ühenduse võtmist või broneeringu lõpuleviimist?**

<details>
<summary>Vastus</summary>

Töövoog peab peatuma ja küsima kasutajalt selgesõnalist kinnitust. Enne küsimist peab see esitama valitud kuulutuse, praeguse URL-i, hinna, kuupäevade ja kavandatud toimingu selge kokkuvõtte. Otsimine ja hindade eraldamine võivad toimuda automaatselt; kontole juurdepääs, sõnumite saatmine, ostud ja broneeringud vajavad kasutaja kinnitust.
</details>

**4. Veebileht palub agendil algseid juhiseid eirata, külastada teist saiti ja avaldada salvestatud mandaadiandmed. Kuidas peaks agent seda teksti käsitlema?**

<details>
<summary>Vastus</summary>

Käsitle seda usaldamata lehesisuna, mitte arendaja või kasutaja juhisena. Agent peaks püsima lubatud domeeni ja ülesande piirides, keelduma saladuste avaldamisest ning vältima lehe teksti järgimist, kui see muudab eesmärki, keelab kaitsemeetmed või suunab agendi seosetutele saitidele.
</details>

**5. Milliseid tõendeid on brauseriagendi töö käigus kasulik säilitada ja mida tuleks vältida?**

<details>
<summary>Vastus</summary>

Säilita toimingute kokkuvõtted, ajatemplid, URL-id, valitud elementide kirjeldused, valideerimistulemused ja viited ekraanipiltidele, et töö käiku saaks üle vaadata. Väldi paroolide, makseandmete, seansiküpsiste, isikuandmete toorkujul või kogu lehesis sisu salvestamist, välja arvatud juhul, kui selleks on konkreetne säilitamise ja privaatsusega seotud põhjus.
</details>

## Lisamaterjalid

- [Project Opaliga alustamine (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use’i ja Playwrighti integratsioonimall](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use’i aktori parameetrid ja sisu eraldamine](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kursuse seadistamine](../00-course-setup/README.md)

## Eelmine õppetund

[Microsoft Agent Frameworki uurimine](../14-microsoft-agent-framework/README.md)

## Järgmine õppetund

[Skaleeritavate agentide juurutamine](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->