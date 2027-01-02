# Tehisintellekti agendid algajatele – õppejuhend

Kasuta seda juhendit praktilise kaaslasena kursuse läbimisel. See
ei ole mõeldud õppetundide asendamiseks. See aitab otsustada, kust alustada, mida
igast õppetunnist otsida ja kuidas ideed siduda väikeseks töötavaks agendi
demoks.

Kui oled siin esimest korda, alusta lihtsalt:

1. Loe läbi [kursuse seadistamise juhend](./00-course-setup/README.md).
2. Läbi õppetunnid 01–06 järjekorras.
3. Mõtle õppimise ajal ühele väikesele demoideele.
4. Küsi pärast iga õppetundi: „Mida suudab mu agent nüüd teha, mida ta varem ei suutnud
   teha?”

## Lihtne demo, mida silmas pidada

Hea viis agentide õppimiseks on jälgida kursuse jooksul üht demoideed.

Näidisdemo: **kursuseabilise agent**.

Kasutaja küsib:

> „Soovin õppida, kuidas agendid tööriistu kasutavad. Leia sobivad õppetunnid, tee kokkuvõte sellest, mida
> peaksin kõigepealt lugema, ja anna mulle lühike harjutusülesanne.”

Tavaline vestlusrobot saab vastata selle põhjal, mida ta juba teab. Agent suudab enamat:

1. **Loeb või otsib kursuse faile** sobivate õppetundide leidmiseks.
2. **Kasutab tööriistu** õppetundide linkide, näidete või lisamaterjalide leidmiseks.
3. **Koostab plaani** lühikese õppeteekonna jaoks, selle asemel et anda üks pikk vastus.
4. **Kasutab konteksti** käimasolevast vestlusest, et hoida fookus õppija
   eesmärgil.
5. **Jätab kasulikud eelistused meelde** kui rakendus toetab mälu kasutamist.
6. **Näitab jälgi, viiteid või logisid** et kasutaja saaks aru, mis juhtus.
7. **Rakendab kaitsepiirdeid** enne riskantsete toimingute tegemist või tundlike andmete kasutamist.

Iga õppetunni õppimise ajal pöördu selle demo juurde tagasi ja küsi: millise uue võimekuse
see õppetund lisaks?

## Mille poole püüdled

Kursuse lõpuks peaksid suutma selgitada ja luua agendisüsteeme,
mis ühendavad järgmised osad:

| Osa | Tähendus lihtsas keeles | Demo näide |
|------|------------------------|-------------|
| Mudel | Arutlusmootor, mis tõlgendab kasutaja päringut | Mõistab, et õppija soovib õppetunde tööriistade kasutamise kohta |
| Tööriistad | Funktsioonid, API-d, failid, brauserid või teenused, mida agent saab kasutada | Otsib hoidlast või hangib õppetunni sisu |
| Teadmised | Vastuse aluseks olevad dokumendid või andmed | Kursuse README-failid ja õppetundide materjalid |
| Kontekst | Teave, mis lisatakse järgmisele mudelikutsele | Kasutaja eesmärk ja tööriistade tulemused |
| Mälu | Hiljem kasutamiseks salvestatud teave | Õppija eelistab praktilisi Pythoni näiteid |
| Planeerimine | Suurema eesmärgi jagamine väiksemateks sammudeks | Õppetundide leidmine, nende kokkuvõtte tegemine ja harjutuse soovitamine |
| Orkestreerimine | Töö suunamine eri tööriistade, sammude või agentide vahel | Planeerija kutsub otsingutööriista ja seejärel kokkuvõtte tegija |
| Usaldusväärsus | Ohutus, turvalisus, hindamine ja jälgitavus | Logib tööriistakutseid ja küsib enne suure mõjuga toiminguid luba |

## Mudelid, pakkujad ja sisselogimine

Enamik pilvepõhiseid Pythoni näiteid kasutab **Microsoft Agent Frameworki (MAF-i)** koos
`FoundryChatClient` ja mudeli juurutusega **Microsoft Foundry** projektis.
Agendi kood ja tööriistad töötavad sinu rakenduses või märkmiku kernelis; selle kutsumine
`as_agent()` ei loo salvestatud Foundry agenti. Mõnes õppetunnis kasutatakse Azure
OpenAI-d otse Responses API kaudu, samas kui õppetund 17 töötab kohapeal Foundry
Localiga. Järgi iga õppetunni eeltingimusi ja [kursuse seadistamise juhendit](./00-course-setup/README.md).

Foundry kasutamiseks logi sisse käsuga `az login` samas keskkonnas, kus töötab sinu Jupyteri
kernel. Toetatud on Azure’i tellimusega isiklik Microsofti konto;
töö- ega koolikontot ega uut rentnikku pole vaja. Foundry projekt
peab asuma valitud rentnikus ja tellimuses ning sisseloginud kasutajal peab olema
projekti **Foundry Useri** roll (varasema nimega **Azure AI User**) või samaväärsed andmetasandi
õigused. Kursuse seadistamise juhendis selgitatakse rentniku valimist, valikulist
`AZURE_TENANT_ID`rolli määramist ja seadistuse kontrollimist.

Kursuse kesksete SDK sõltuvuste versioonid on fikseeritud failis [`requirements.txt`](../../requirements.txt).
Mõnel õppetunnil on eraldi eeltingimused. Näiteks õppetunni 11 töövoog
näitab samas protsessis toimuvat koostööd ega vaja A2A SDK-d; paigalda
eraldi fikseeritud versiooniga [valikulised A2A nõuded](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
ainult siis, kui ühendud kaug-A2A-agendiga.

Vali pakkuja õppetunni ja oma keskkonna põhjal:

- **Microsoft Foundry** — agendiraamistiku märkmike peamine pilvepõhine kasutusviis.
- **Azure OpenAI** — seda kasutavad otse konkreetsed näited; selle lõpp-punkti ja juurutuse
  seaded erinevad Foundry projekti seadetest.
- **Foundry Local** — käitab mudeleid seadmes OpenAI-ga ühilduva API kaudu,
  ilma pilveprojektita. Vaata [kursuse seadistamise juhendit](./00-course-setup/README.md).
- **MiniMax** — valitud näidete jaoks mõeldud valikuline OpenAI-ga ühilduv pakkuja.

Kursuse näited ei kasuta enam GitHub Modelsi, mille kasutus lõpetati 2026. aasta juulis ja mis
ei toeta Responses API-t. Varasemates väljalaskemärkmetes võidakse
migratsiooni siiski mainida.

Võrdlemiseks **Foundry prompt-agente,**, **hostitud agente,**, ning valikulist
**Microsoft Copiloti käituskihti** alusta [õppetunni 02 agentide tüüpide
ülevaatega](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Käituskiht on prompt-agendi kasutusviis, mitte eraldi agenditüüp;
see on endiselt eelvaates ja seda ei soovitata tootmiskoormuste jaoks.

## Vali oma õppeteekond

Võid läbida kogu kursuse järjekorras või valida teekonna selle põhjal, mida soovid
luua.

| Kui sinu eesmärk on... | Alusta siit | Seejärel õpi |
|-----------------------|------------|------------|
| Mõista, mis on agendid | 01, 02, 03 | 04, 05, 06 |
| Luua tööriistu kasutav agent | 04 | 05, 07, 14 |
| Luua RAG-põhine agent | 05 | 04, 06, 12 |
| Kavandada mitmeastmelisi töövooge | 07 | 08, 09, 14 |
| Mõista mitmeagendilisi süsteeme | 08 | 07, 09, 11 |
| Valmistada agente tootmiskasutuseks ette | 06, 10 | 12, 13, 16, 18 |
| Juurutada ja skaleerida agente Foundrys | 10, 16 | 06, 13, 18 |
| Luua kohalikke / võrguühenduseta toimimisele keskenduvaid agente | 17 | 04, 05, 11 |
| Tutvuda protokollide ja brauseri automatiseerimisega | 11, 15 | 10, 18 |

Nõuanne: kui oled agentide alal algaja, ära jäta õppetunde 01–06 vahele. Need annavad sulle
sõnavara, mida läheb vaja kursuse ülejäänud osas.

## Õppetundide kaupa juhend

| Õppetund | Mida õpid | Proovi seda pärast õppetundi |
|--------|----------------|---------------------------|
| [01 – Sissejuhatus tehisintellekti agentidesse](./01-intro-to-ai-agents/README.md) | Mis eristab agenti lihtsast vestlusrobotist. | Selgita oma demoideed agendina, mitte lihtsalt vestlusrakendusena. |
| [02 – Agendiraamistikud](./02-explore-agentic-frameworks/README.md) | Kuidas raamistikud toetavad mudeleid, tööriistu, olekut ja töövooge ning mille poolest erinevad Microsofti agenditüübid. | Otsusta, kas sinu demo vajab samas protsessis töötavat agenti, salvestatud prompt-agentu, eelvaates käituskihti või hostitud agenti. |
| [03 – Agentide kavandamise mustrid](./03-agentic-design-patterns/README.md) | Levinud mustrid agendi käitumise kavandamiseks. | Visanda kasutaja teekond enne koodi kirjutamist. |
| [04 – Tööriistade kasutamine](./04-tool-use/README.md) | Kuidas agendid andmete hankimiseks või toimingute tegemiseks tööriistu kasutavad. | Määra üks tööriist, mida sinu demoagent vajaks. |
| [05 – Agentne RAG](./05-agentic-rag/README.md) | Kuidas otsinguga hangitud materjal seob agendi vastused dokumentide või andmetega. | Otsusta, millisest teadmiste allikast sinu demo peaks otsima. |
| [06 – Usaldusväärsed agendid](./06-building-trustworthy-agents/README.md) | Kuidas lisada kaitsepiirdeid, järelevalvet ja turvalisemat käitumist. | Lisa üks reegel selle kohta, millal agent peaks kõigepealt kasutajalt küsima. |
| [07 – Planeerimise kavandamine](./07-planning-design/README.md) | Kuidas agendid jagavad suuremad eesmärgid väiksemateks sammudeks. | Kirjuta oma demo päringu jaoks kolmeastmeline plaan. |
| [08 – Mitmeagendiline kavandamine](./08-multi-agent/README.md) | Kuidas järjestikused sõltuvused ja samaaegsed laiali suunamise/ning tulemuste koondamise töövood koordineerivad spetsialiseerunud agente. | Otsusta, kas agendid saavad töötada iseseisvalt või peab üks saama teise väljundi. |
| [09 – Metatunnetus](./09-metacognition/README.md) | Kuidas agendid saavad oma väljundit üle vaadata ja täiustada. | Lisa enne agendi vastust viimane enesekontroll. |
| [10 – Tehisintellekti agendid tootmiskasutuses](./10-ai-agents-production/README.md) | Mis muutub, kui agent liigub demost tootmiskasutusse. | Pane kirja, mida jälgiksid: kvaliteeti, kulu, latentsust ja tõrkeid. |
| [11 – Agentide protokollid](./11-agentic-protocols/README.md) | Kuidas MCP, A2A ja NLWeb ühendavad agente tööriistade, andmete ja teiste agentidega. MCP näidetes kasutatakse praegust Python SDK 2.x versiooni; märkmiku töövoog töötab samas protsessis ning kaug-A2A sõltuvused on valikulised. | Tuvasta, kus standardprotokoll võiks integratsiooni lihtsustada, ja erista kohalikku koostööd kaug-A2A-suhtlusest. |
| [12 – Konteksti kujundamine](./12-context-engineering/README.md) | Kuidas konteksti valida, kärpida, eraldada ja hallata. | Otsusta, mis kuulub prompti ja mis tuleks välja jätta. |
| [13 – Agentide mälu](./13-agent-memory/README.md) | Kuidas agendid saavad suhtluste vahel kasulikku teavet salvestada. | Vali üks turvaline eelistus, mida sinu demo võiks meelde jätta. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Raamistikupõhised agendide ja töövoogude ehitusplokid ning LangChaini agentide majutamine/ja LangGraphi agentide käitamine Microsoft Foundrys. | Seosta oma demo etapid raamistiku mõistetega. |
| [15 – Arvutit kasutavad agendid](./15-browser-use/README.md) | Kuidas agendid saavad brauseri või kasutajaliidese elementidega suhelda, sealhulgas pärismaailma näidete, näiteks Microsoft Project Opali abil. | Vali üks brauseriülesanne, mille puhul peaks kasutaja kinnitus siiski vajalik olema. |
| [16 – Skaleeritavate agentide juurutamine](./16-deploying-scalable-agents/README.md) | Kuidas viia agent prototüübist skaleeritava ja jälgitava tootmisjuurutuseni Microsoft Foundrys (hostitud agendid, mudelite suunamine, vahemällu salvestamine, hindamisväravad, suitsutestid). | Pane kirja tootmiskeskkonna vajadused, mis sinu demol veel puuduvad: majutus, suunamine, kulu ja hindamine. |
| [17 – Kohalike tehisintellekti agentide loomine](./17-creating-local-ai-agents/README.md) | Kuidas luua kohaliku käitamise esikohale seadvaid agente, mis töötavad täielikult sinu arvutis Foundry Locali ja Qweniga (kohalikud tööriistad, kohalik RAG, kohalik MCP). | Otsusta, millised demo osad peaksid jääma privaatseks ja töötama kohapeal. |
| [18 – Tehisintellekti agentide turvamine](./18-securing-ai-agents/README.md) | Kuidas muuta agentide toimingud paremini auditeeritavaks ja võltsimiskindlaks. | Otsusta, millised demo toimingud tuleks logida või kviitungiga tõendada. |

## Juurutatud agentide valideerimine suitsutestidega

Agendi juurutamisel (õppetunnis 16)on **suitsutest** kõige odavam esimene
kontroll, millega veenduda, et juurutus tõesti vastab. See hoidla sisaldab kasutusvalmis
katalooge kaustas [tests/](./tests/README.md) õppetundide juurutatavate agentide jaoks:
01, 04, 05 ja 16; need on ühendatud
[AI suitsutesti](https://github.com/marketplace/actions/ai-smoke-test) GitHubi
toiminguga. Käivita testid **Toimingud** vahekaardilt pärast õppetunni agendi juurutamist.
Suitsutestid on esimene kontrollvärav — võrguühenduseta ja võrgupõhine hindamine (õppetundides 10 ja 16)
näitab, kui *hea* agent on.

## Põhimõisted algajasõbralikult

### Tööriistad

Tööriist on midagi, mida agent saab kutsuda, et teha tööd väljaspool mudelit. Heal tööriistal
on selge nimi, kitsas ülesanne, tüübitud sisendid, etteaimatav väljund ja turvaline
tõrkeolukordade käsitlemise viis.

Kursuseabilise demo jaoks võiks tööriist olla näiteks:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ja teadmised

RAG aitab agendil vastata lähtematerjalide põhjal, mitte oletada. Sellel
kursusel võivad lähtematerjalideks olla õppetundide README-failid, koodinäited või õppetundidesse lingitud välised
ressursid.

Kasuta RAG-i, kui vastus peab põhinema dokumentidel, andmetel või ajakohastel
projektifailidel.

### Planeerimine

Planeerimine on kasulik, kui päringul on mitu sammu. Hoia plaanid lühikesed ja
piisavalt nähtavad, et arendaja või kasutaja saaks neid kontrollida.

Demo plaan võiks olla näiteks:

1. Leia tööriistade kasutamisega seotud õppetunnid.
2. Tee kõige asjakohasematest õppetundidest kokkuvõte.
3. Soovita üht harjutusülesannet.

### Kontekst

Kontekst on see, mida mudel näeb praegu. Liiga vähene kontekst võib panna agendi
olulisi üksikasju märkamata jätma. Liigne kontekst võib muuta agendi aeglasemaks ja kulukamaks
või suurendada segadusse sattumise ohtu.

Hea konteksti kujundamine tähendab järgmise mudelikutse jaoks õige teabe
valimist.

### Mälu

Mälu on hilisemaks kasutamiseks salvestatud teave. Ära salvesta kõike. Salvesta teavet
ainult siis, kui see on kasulik, turvaline ning hõlpsasti muudetav või kustutatav.

Näiteks võib olla kasulik meeles pidada, et „õppija eelistab Pythoni näiteid”.
Tundlikke isikuandmeid pole tavaliselt mõistlik meelde jätta.

### Hindamine ja jälgitavus

Hindamise käigus küsitakse: kas agent tegi õigesti?

Jälgitavuse puhul küsitakse: kas näeme, kuidas see juhtus?

Tootmiskeskkonnas töötavate agentide puhul jälgi mudeli- ja tööriistakutseid ning hangitud konteksti,
viivitust, kulu, tõrkeid ja kasutajate tagasisidet.

### Usaldus ja turvalisus

Usaldusväärse agendi jaoks on vaja enamat kui abistavat viipa. Kasuta minimaalsete õigustega tööriistu,
suure mõjuga toimingute puhul inimese heakskiitu, vajaduse korral andmete redigeerimist ning logisid või
tõendeid toimingute kohta, mida tuleb auditeerida.

## 15-minutiline ülevaatusrutiin

Kasuta seda rutiini pärast iga õppetundi:

1. **Võta õppetund ühe lausega kokku.**
2. **Nimeta agendi uus võimekus.** Näiteks: tööriistade kasutamine, otsing,
   planeerimine, mälu, jälgitavus või turvalisus.
3. **Lisa see kursuse abilise demosse.** Mis demos nüüd muutub?
4. **Leia risk.** Mis võib valesti minna, kui seda võimekust väärkasutatakse?
5. **Kirjuta üks testküsimus.** Kuidas kontrolliksid, kas agent käitub hästi?

## Kiire enesekontroll

Enne jätkamist proovi neile küsimustele vastata:

1. Mida saab agent teha, mida tavaline vestlusrobot ise teha ei saa?
2. Millist tööriista vajaks sinu agent kõigepealt ja miks?
3. Milline teadmiste allikas peaks andma agendi vastusele aluse?
4. Milline kontekst tuleks lisada järgmisele mudelikutsele?
5. Mida peaks agent meeles pidama ja mida salvestamist vältima?
6. Millal peaks agent küsima inimese heakskiitu?
7. Millised logid, jäljed või tõendid aitaksid sul hiljem agenti siluda või auditeerida?

## Soovituslik lõputöö

Kursuse lõpus loo väike agent, mis aitab õppijal selles
hoidlas navigeerida.

Miinimumversioon:

- Võta kasutajalt vastu teema.
- Leia kõige asjakohasemad õppetunnid.
- Tee kokkuvõte sellest, mida esimesena lugeda.
- Paku välja üks praktiline ülesanne.
- Näita, milliseid õppetundide faile või linke kasutati.

Laiendatud versioon:

- Jäta meelde õppija eelistatud programmeerimiskeel.
- Koosta enne vastamist lihtne plaan.
- Lisa enne lõplikku vastust enesekontrolli etapp.
- Logi tööriistakutsed ja hangitud allikad.
- Küsi kinnitust enne brauseri või kasutajaliidese automatiseerimise ülesannete käivitamist.

See annab sulle väikese, kuid realistliku võimaluse harjutada tööriistu, RAG-i ja planeerimist,
konteksti, mälu, jälgitavust ja usaldust ühes projektis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->