# AI-agendid algajatele – õpijuhend

Kasuta seda juhendit kursuse läbimisel praktilise abivahendina. See
ei asenda õppetunde. See aitab otsustada, kust alustada, mida
igas õppetunnis tähele panna ja kuidas ühendada ideed väikeseks töötavaks agendi
demoks.

Kui oled siin esimest korda, alusta lihtsalt:

1. Loe [kursuse seadistusjuhendit](./00-course-setup/README.md).
2. Läbi õppetunnid 01–06 järjekorras.
3. Hoia õppimise ajal meeles üht väikest demoideed.
4. Pärast iga õppetundi küsi: „Mida saab mu agent nüüd teha, mida ta
   varem ei saanud?”

## Lihtne demo, mida meeles pidada

Hea viis agente tundma õppida on järgida üht demoideed kogu kursuse vältel.

Näidisidee: **kursuse abistajaagent**.

Kasutaja küsib:

> „Tahan õppida, kuidas agendid tööriistu kasutavad. Leia õiged õppetunnid, võta kokku,
> mida peaksin esimesena lugema, ja anna mulle lühike harjutusülesanne.”

Tavaline vestlusrobot saab vastata olemasolevate teadmiste põhjal. Agent suudab enamat:

1. **Lugeda kursuse faile või neist otsida** õigete õppetundide leidmiseks.
2. **Kasutada tööriistu** õppetundide linkide, näidete või abimaterjalide hankimiseks.
3. **Kavandada** lühikese õpitee ühe pika vastuse andmise asemel.
4. **Kasutada konteksti** käimasolevast vestlusest, et keskenduda õppija
   eesmärgile.
5. **Jätta meelde kasulikke eelistusi** kui rakendus toetab mälu.
6. **Näidata jälgi, viiteid või logisid** et kasutaja saaks juhtunust aru.
7. **Rakendada kaitsemeetmeid** enne riskantsete toimingute tegemist või tundlike andmete kasutamist.

Iga õppetunni läbimisel tule selle demo juurde tagasi ja küsi: millise uue võime
see õppetund lisaks?

## Mille poole liigud

Kursuse lõpuks peaksid suutma selgitada ja ehitada agendisüsteeme,
mis ühendavad järgmised osad:

| Osa | Lihtne selgitus | Demos |
|------|------------------------|-------------|
| Mudel | Arutlusmootor, mis tõlgendab kasutaja päringut | Mõistab, et õppija soovib tööriistade kasutamise õppetunde |
| Tööriistad | Funktsioonid, API-d, failid, brauserid või teenused, mida agent saab kasutada | Otsib repost või hangib õppetundide sisu |
| Teadmised | Dokumendid või andmed, millele vastus tugineb | Kursuse README-failid ja õppetundide materjal |
| Kontekst | Järgmisele mudelipäringule lisatud teave | Kasutaja eesmärk ja tööriistade tulemused |
| Mälu | Hilisemaks kasutamiseks salvestatud teave | Õppija eelistab praktilisi Pythoni näiteid |
| Planeerimine | Suurema eesmärgi jagamine väiksemateks sammudeks | Leia õppetunnid, võta need kokku ja soovita harjutust |
| Orkestreerimine | Töö suunamine tööriistade, sammude või agentide vahel | Planeerija kutsub välja otsingutööriista ja seejärel kokkuvõtja |
| Usaldus | Ohutus, turvalisus, hindamine ja jälgitavus | Logib tööriistakutsed ja küsib enne suure mõjuga toiminguid luba |

## Mudelid, teenusepakkujad ja sisselogimine

Enamik Pythoni pilvenäiteid kasutab raamistikku **Microsoft Agent Framework (MAF)** koos
`FoundryChatClient` ja mudelijuurutusega **Microsoft Foundry** projektis.
Agendi kood ja tööriistad töötavad sinu rakenduses või märkmiku kernelis;
`as_agent()` väljakutsumine ei loo salvestatud Foundry agenti. Mõned õppetunnid kasutavad Azure
OpenAI-d otse Responses API kaudu, samal ajal kui õppetund 17 töötab kohalikult
Foundry Localiga. Järgi iga õppetunni eeltingimusi ja [kursuse seadistusjuhendit](./00-course-setup/README.md).

Foundry jaoks logi sisse käsuga `az login` samas keskkonnas, kus töötab sinu Jupyteri
kernel. Toetatud on Azure’i tellimusega isiklik Microsofti konto;
töö- või koolikontot ega uut rentnikku pole vaja. Foundry projekt
peab asuma valitud rentnikus ja tellimuses ning sisselogitud kasutajal peab
olema **Foundry Useri** roll (varem **Azure AI User**) või samaväärsed andmetasandi
õigused projektis. Kursuse seadistusjuhend selgitab rentniku valikut, valikulist
`AZURE_TENANT_ID`, rolli määramist ja seadistuse kontrollimist.

Kursuse põhiliste SDK-sõltuvuste versioonid on fikseeritud failis [`requirements.txt`](../../requirements.txt).
Mõnel õppetunnil on eraldi eeltingimused. Näiteks õppetunni 11 töövoog
demonstreerib protsessisisest koostööd ega vaja A2A SDK-d; installi
eraldi fikseeritud versioonidega [valikulised A2A sõltuvused](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
ainult siis, kui lood ühenduse kaug-A2A-agendiga.

Vali teenusepakkuja õppetunni ja oma keskkonna järgi:

- **Microsoft Foundry** — agent-frameworki märkmike peamine pilvelahendus.
- **Azure OpenAI** — seda kasutavad otse kindlad näited; selle lõpp-punkti ja juurutuse
  seaded on Foundry projekti seadetest eraldi.
- **Foundry Local** — käitab mudeleid seadmes OpenAI-ga ühilduva API kaudu
  ilma pilveprojektita. Vaata [kursuse seadistusjuhendit](./00-course-setup/README.md).
- **MiniMax** — valikuline OpenAI-ga ühilduv teenusepakkuja teatud näidete jaoks.

Kursuse näited ei kasuta enam GitHub Modelsi, mille kasutus lõpetati 2026. aasta juulis ja mis
ei toeta Responses API-t. Varasemates väljalaskemärkmetes võidakse
üleminekut endiselt mainida.

Et võrrelda **Foundry viibaagente**, **majutatud agente**, ja valikulist
**Microsoft Copilot harnessi** käituskeskkonda, alusta [õppetunni 02 agenditüüpide
ülevaatest](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness on viibaagendi käituskeskkonna valik, mitte eraldi agenditüüp;
see on endiselt eelvaates ja seda ei soovitata tootmiskoormuste jaoks.

## Vali oma õpitee

Võid läbida kogu kursuse järjekorras või valida õpitee selle järgi, mida soovid
ehitada.

| Kui soovid... | Alusta neist | Seejärel õpi |
|-----------------------|------------|------------|
| Mõista, mis on agendid | 01, 02, 03 | 04, 05, 06 |
| Ehitada tööriistu kasutava agendi | 04 | 05, 07, 14 |
| Ehitada RAG-il põhineva agendi | 05 | 04, 06, 12 |
| Kavandada mitmeetapilisi töövooge | 07 | 08, 09, 14 |
| Mõista mitme agendiga süsteeme | 08 | 07, 09, 11 |
| Valmistada agendid tootmiseks ette | 06, 10 | 12, 13, 16, 18 |
| Juurutada ja skaleerida agente Foundrys | 10, 16 | 06, 13, 18 |
| Ehitada kohalikke / esmajoones võrguühenduseta töötavaid agente | 17 | 04, 05, 11 |
| Uurida protokolle ja brauseri automatiseerimist | 11, 15 | 10, 18 |

Nõuanne: kui agendid on sulle uued, ära jäta õppetunde 01–06 vahele. Need annavad sulle
ülejäänud kursuse jaoks vajaliku sõnavara.

## Õppetundide juhend

| Õppetund | Mida õpid | Proovi pärast õppetundi |
|--------|----------------|---------------------------|
| [01 – AI-agentide sissejuhatus](./01-intro-to-ai-agents/README.md) | Mille poolest erineb agent tavalisest vestlusrobotist. | Selgita oma demoideed agendi, mitte lihtsalt vestlusrakendusena. |
| [02 – Agendiraamistikud](./02-explore-agentic-frameworks/README.md) | Kuidas raamistikud aitavad hallata mudeleid, tööriistu, olekut ja töövooge ning millised on Microsofti agenditüüpide erinevused. | Vali, kas sinu demo vajab protsessisisest agenti, salvestatud viibaagenti, eelvaates harnessi käituskeskkonda või majutatud agenti. |
| [03 – Agentide disainimustrid](./03-agentic-design-patterns/README.md) | Levinud mustrid agentide käitumise kavandamiseks. | Visanda kasutaja teekond enne koodi kirjutamist. |
| [04 – Tööriistade kasutamine](./04-tool-use/README.md) | Kuidas agendid kutsuvad tööriistu välja andmete saamiseks või toimingute tegemiseks. | Määra üks tööriist, mida sinu demoagent vajaks. |
| [05 – Agendipõhine RAG](./05-agentic-rag/README.md) | Kuidas teabehange seob agendi vastused dokumentide või andmetega. | Otsusta, millisest teadmiste allikast peaks sinu demo otsima. |
| [06 – Usaldusväärsed agendid](./06-building-trustworthy-agents/README.md) | Kuidas lisada kaitsemeetmeid, järelevalvet ja turvalisemat käitumist. | Lisa üks reegel selle kohta, millal agent peaks esmalt kasutajalt küsima. |
| [07 – Planeerimise kavandamine](./07-planning-design/README.md) | Kuidas agendid jagavad suuremad eesmärgid väiksemateks sammudeks. | Kirjuta oma demopäringu jaoks kolmeastmeline plaan. |
| [08 – Mitme agendi süsteemide kavandamine](./08-multi-agent/README.md) | Kuidas järjestikuste sõltuvuste ja paralleelse hargnemise/tulemuste koondamise töövood koordineerivad spetsialiseeritud agente. | Otsusta, kas agendid saavad töötada iseseisvalt või peab üks saama teise väljundi. |
| [09 – Metakognitsioon](./09-metacognition/README.md) | Kuidas agendid saavad oma väljundit üle vaadata ja parandada. | Lisa lõplik enesekontroll enne agendi vastust. |
| [10 – AI-agendid tootmises](./10-ai-agents-production/README.md) | Mis muutub, kui agent liigub demost tootmisesse. | Loetle, mida jälgiksid: kvaliteet, kulu, latentsus, tõrked. |
| [11 – Agentide protokollid](./11-agentic-protocols/README.md) | Kuidas MCP, A2A ja NLWeb ühendavad agente tööriistade, andmete ja teiste agentidega. MCP näited kasutavad praegust 2.x Pythoni SDK-d; märkmiku töövoog on protsessisisene ja kaug-A2A sõltuvused on valikulised. | Tee kindlaks, kus standardprotokoll võiks integratsiooni lihtsustada, ning erista kohalikku koostööd kaug-A2A suhtlusest. |
| [12 – Konteksti kujundamine](./12-context-engineering/README.md) | Kuidas valida, kärpida, eraldada ja hallata konteksti. | Otsusta, mis kuulub viipa ja mis tuleks välja jätta. |
| [13 – Agendi mälu](./13-agent-memory/README.md) | Kuidas agendid saavad kasulikku teavet eri suhtluskordade vahel salvestada. | Vali üks ohutu eelistus, mida sinu demo võiks meelde jätta. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Raamistikupõhised ehitusplokid agentide ja töövoogude jaoks ning LangChaini/LangGraphi agentide majutamine Microsoft Foundrys. | Seo oma demo sammud raamistiku mõistetega. |
| [15 – Arvutit kasutavad agendid](./15-browser-use/README.md) | Kuidas agendid saavad suhelda brauseri või kasutajaliidese kaudu, sealhulgas päriselulised näited nagu Microsoft Project Opal. | Vali üks brauseritoiming, mis peaks endiselt nõudma kasutaja kinnitust. |
| [16 – Skaleeritavate agentide juurutamine](./16-deploying-scalable-agents/README.md) | Kuidas viia agent prototüübist skaleeritava ja jälgitava tootmisjuurutuseni Microsoft Foundrys (majutatud agendid, mudelite suunamine, vahemälu, hindamisväravad, suitsutestid). | Loetle tootmisküsimused, mis sinu demos veel lahendamist vajavad: majutus, suunamine, kulu, hindamine. |
| [17 – Kohalike AI-agentide loomine](./17-creating-local-ai-agents/README.md) | Kuidas ehitada esmalt kohalikuks kasutuseks mõeldud agente, mis töötavad täielikult sinu seadmes Foundry Locali ja Qweniga (kohalikud tööriistad, kohalik RAG, kohalik MCP). | Otsusta, millised demo osad peaksid jääma privaatseks ja töötama kohalikult. |
| [18 – AI-agentide turvamine](./18-securing-ai-agents/README.md) | Kuidas muuta agentide toimingud paremini auditeeritavaks ja võltsimise ilmsiks. | Otsusta, millised demo toimingud tuleks logida või kinnitusega dokumenteerida. |

## Juurutatud agentide valideerimine suitsutestidega

Agendi juurutamisel (õppetund 16)on **suitsutest** kõige odavam esimene
kontroll veendumaks, et juurutus tõepoolest vastab. See repo sisaldab käitamiseks valmis
katalooge kaustas [tests/](./tests/README.md) õppetundide juurutatavate agentide jaoks:
01, 04, 05 ja 16. Need on ühendatud
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHubi
Actioniga. Käivita need vahekaardilt **Actions** pärast õppetunni agendi juurutamist.
Suitsutestid on esimene kontroll — võrguühenduseta ja võrguühendusega hindamine (õppetunnid 10 ja 16)
näitab, kui *hea* agent on.

## Põhimõisted algajale arusaadavalt

### Tööriistad

Tööriist on miski, mida agent saab välja kutsuda töö tegemiseks väljaspool mudelit. Heal tööriistal
on selge nimi, kitsas ülesanne, tüübistatud sisendid, ennustatav väljund ja ohutu viis
tõrkuda.

Kursuse abistajaagendi demos võiks tööriist olla näiteks:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ja teadmised

RAG aitab agendil vastata oletamise asemel algmaterjali põhjal. Sellel
kursusel võib algmaterjaliks olla õppetundide README-failid, koodinäited või välised
materjalid, millele õppetunnid viitavad.

Kasuta RAG-i siis, kui vastus peab tuginema dokumentidele, andmetele või projekti
praegustele failidele.

### Planeerimine

Planeerimine on kasulik, kui päringul on mitu sammu. Hoia plaanid lühikesed ja
piisavalt nähtavad, et arendaja või kasutaja saaks neid kontrollida.

Demo plaan võiks olla järgmine:

1. Leia tööriistade kasutamisega seotud õppetunnid.
2. Tee kõige asjakohasematest õppetundidest kokkuvõte.
3. Soovita üht harjutusülesannet.

### Kontekst

Kontekst on see, mida mudel parajasti näeb. Liiga vähese konteksti korral võib agent
olulised üksikasjad märkamata jätta. Liiga palju konteksti võib muuta agendi aeglasemaks, kulukamaks
või kergemini segadusse aetavaks.

Hea konteksti kujundamine tähendab õige teabe valimist järgmiseks mudeli
väljakutseks.

### Mälu

Mälu on hilisemaks salvestatud teave. Ära salvesta kõike. Salvesta teavet
ainult siis, kui see on kasulik, ohutu ja kergesti uuendatav või kustutatav.

Näiteks võib olla kasulik meeles pidada, et „õppija eelistab Pythoni näiteid”.
Tundlike isikuandmete meelespidamine tavaliselt ei ole.

### Hindamine ja vaadeldavus

Hindamine küsib: kas agent tegi õigesti?

Vaadeldavus küsib: kas näeme, kuidas see juhtus?

Tootmiskeskkonna agentide puhul jälgige mudeli- ja tööriistakutseid, hangitud konteksti,
latentsust, kulu, tõrkeid ja kasutajate tagasisidet.

### Usaldus ja turvalisus

Usaldusväärsed agendid vajavad enamat kui abistavat prompti. Kasutage vähimate õiguste põhimõtet järgivaid tööriistu,
nõudke suure mõjuga toiminguteks inimese heakskiitu, vajadusel redigeerige andmeid ning kasutage logisid või
tõendeid toimingute kohta, mida tuleb auditeerida.

## 15-minutiline ülevaatusrutiin

Kasutage seda rutiini pärast iga õppetundi:

1. **Võtke õppetund kokku ühe lausega.**
2. **Nimetage agendi uus võimekus.** Näiteks tööriistade kasutamine, teabeotsing,
   planeerimine, mälu, vaadeldavus või turvalisus.
3. **Lisage see kursuse abidemo juurde.** Mis demos nüüd muutub?
4. **Leidke risk.** Mis võib valesti minna, kui seda võimekust väärkasutatakse?
5. **Kirjutage üks testküsimus.** Kuidas kontrolliksite, kas agent käitub hästi?

## Kiire enesekontroll

Enne jätkamist proovige vastata järgmistele küsimustele:

1. Mida saab agent teha, mida tavaline vestlusrobot ise teha ei saa?
2. Millist tööriista vajaks sinu agent kõigepealt ja miks?
3. Millisest teadmiste allikast peaks agendi vastus lähtuma?
4. Milline kontekst tuleks lisada järgmisele mudelikutsele?
5. Mida peaks agent meeles pidama ja mida ta ei tohiks salvestada?
6. Millal peaks agent küsima inimese heakskiitu?
7. Millised logid, jäljed või tõendid aitaksid sul agenti hiljem siluda või auditeerida?

## Soovitatav lõputöö

Kursuse lõpus ehita väike agent, mis aitab õppijal selles
hoidlas orienteeruda.

Minimaalne versioon:

- Võtab kasutajalt vastu teema.
- Leiab kõige asjakohasemad õppetunnid.
- Teeb kokkuvõtte sellest, mida kõigepealt lugeda.
- Pakub välja ühe praktilise ülesande.
- Näitab, milliseid õppetundide faile või linke kasutati.

Laiendatud versioon:

- Jätab meelde õppija eelistatud programmeerimiskeele.
- Kasutab enne vastamist lihtsat plaani.
- Lisab enne lõplikku vastust enesekontrolli etapi.
- Logib tööriistakutsed ja hangitud allikad.
- Küsib enne brauseri või kasutajaliidese automatiseerimise ülesande alustamist kinnitust.

See annab sulle ühes projektis väikese, kuid realistliku võimaluse harjutada tööriistade kasutamist, RAG-i, planeerimist,
konteksti, mälu, vaadeldavust ja usaldust.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->