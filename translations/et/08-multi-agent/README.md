[![Mitmeagendiline disain](../../../translated_images/et/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klõpsake ülaloleval pildil, et vaadata selle õppetunni videot)_

# Mitmeagendilised disainimustrid

Niipea kui alustate mitut agenti hõlmava projektiga töötamist, peate arvestama mitmeagendilise disainimustriga. Siiski ei pruugi kohe selge olla, millal minna üle mitmele agendile ja millised on selle eelised.

## Sissejuhatus

Mitmeagendiline [märkmik](./code_samples/08-python-agent-framework.ipynb) kasutab kõigi agentide jaoks üht Foundry juurutust. Täitke [kursuse seadistus](../00-course-setup/README.md#verify-your-setup); selle märkmiku jaoks pole Bingi ühendust vaja.

Selles õppetunnis otsime vastuseid järgmistele küsimustele:

- Millistes olukordades on mitme agendi kasutamine asjakohane?
- Millised on mitme agendi kasutamise eelised võrreldes ühe agendiga, kes täidab mitu ülesannet?
- Millised on mitmeagendilise disainimustri rakendamise põhikomponendid?
- Kuidas saame näha, kuidas mitu agenti omavahel suhtlevad?

## Õpieesmärgid

Pärast seda õppetundi oskate:

- Tuvastada olukordi, kus mitme agendi kasutamine on asjakohane
- Mõista mitme agendi kasutamise eeliseid võrreldes ühe agendiga.
- Mõista mitmeagendilise disainimustri rakendamise põhikomponente.

Mis on laiem pilt?

*Mitmeagendilised süsteemid on disainimuster, mis võimaldab mitmel agendil ühise eesmärgi saavutamiseks koostööd teha*.

Seda mustrit kasutatakse laialdaselt mitmes valdkonnas, sealhulgas robootikas, autonoomsetes süsteemides ja hajusarvutuses.

## Olukorrad, kus mitme agendi kasutamine on asjakohane

Millistes olukordades on mitme agendi kasutamine mõistlik? Vastus on, et olukordi, kus mitme agendi kasutamine on kasulik, on palju, eriti järgmistel juhtudel:

- **Suured töökoormused**: Suured töökoormused saab jagada väiksemateks ülesanneteks ja määrata need eri agentidele, mis võimaldab paralleeltöötlust ja kiiremat lõpetamist. Näiteks võib tuua suure andmetöötlusülesande.
- **Keerukad ülesanded**: Keerukad ülesanded, nagu ka suured töökoormused, saab jagada väiksemateks alamülesanneteks ja määrata need eri agentidele, kellest igaüks on spetsialiseerunud ülesande kindlale aspektile. Hea näide on autonoomsed sõidukid, kus eri agendid haldavad navigeerimist, takistuste tuvastamist ja teiste sõidukitega suhtlemist.
- **Mitmekülgsed teadmised**: Agentidel võivad olla erinevad teadmised, mis võimaldab neil ülesande eri aspekte tõhusamalt täita kui ühel agendil. Hea näide on tervishoid, kus agendid võivad hallata diagnostikat, raviplaane ja patsientide jälgimist.

## Mitme agendi kasutamise eelised võrreldes ühe agendiga

Ühe agendiga süsteem võib lihtsate ülesannete puhul hästi toimida, kuid keerukamate ülesannete korral võib mitme agendi kasutamine pakkuda mitmeid eeliseid:

- **Spetsialiseerumine**: Iga agent saab spetsialiseeruda kindlale ülesandele. Kui üks agent pole spetsialiseerunud, suudab ta küll kõike teha, kuid võib keeruka ülesande korral segadusse sattuda ega tea, mida teha. Näiteks võib ta hakata täitma ülesannet, mille jaoks ta kõige sobivam ei ole.
- **Skaleeritavus**: Süsteemi on lihtsam skaleerida, lisades rohkem agente, selle asemel et üht agenti üle koormata.
- **Tõrketaluvus**: Kui üks agent tõrgub, saavad teised tööd jätkata, tagades süsteemi töökindluse.

Võtame näiteks kasutajale reisi broneerimise. Ühe agendiga süsteem peaks haldama kõiki reisi broneerimise aspekte alates lendude otsimisest kuni hotellide ja rendiautode broneerimiseni. Selleks vajaks agent tööriistu kõigi nende ülesannete täitmiseks. Tulemuseks võib olla keerukas ja monoliitne süsteem, mida on raske hooldada ja skaleerida. Mitmeagendilises süsteemis võiksid seevastu eri agendid spetsialiseeruda lendude otsimisele, hotellide broneerimisele ja rendiautode broneerimisele. Nii oleks süsteem modulaarsem, hõlpsamini hooldatav ja skaleeritav.

Võrdleme seda reisibürooga, mis tegutseb nagu pereäri, ja frantsiisina tegutseva reisibürooga. Pereäris tegeleks üks agent reisi broneerimise kõigi aspektidega, frantsiisis aga vastutaksid eri agendid reisi broneerimise eri aspektide eest.

## Mitmeagendilise disainimustri rakendamise põhikomponendid

Enne mitmeagendilise disainimustri rakendamist peate mõistma selle moodustavaid põhikomponente.

Teeme selle konkreetsemaks ja vaatame taas näidet kasutajale reisi broneerimisest. Sel juhul oleksid põhikomponendid järgmised:

- **Agentidevaheline suhtlus**: Lendude otsimise, hotellide broneerimise ja rendiautode broneerimisega tegelevad agendid peavad suhtlema ning jagama teavet kasutaja eelistuste ja piirangute kohta. Peate otsustama, milliseid protokolle ja suhtlusmeetodeid kasutada. Konkreetsemalt tähendab see, et lendude otsimise agent peab suhtlema hotellide broneerimise agendiga, et hotell broneeritaks lendudega samadeks kuupäevadeks. See tähendab, et agendid peavad jagama teavet kasutaja reisikuupäevade kohta, seega peate otsustama, *millised agendid teavet jagavad ja kuidas nad seda jagavad*.
- **Koordineerimismehhanismid**: Agendid peavad oma tegevust koordineerima, et tagada kasutaja eelistuste ja piirangute arvestamine. Kasutaja eelistuseks võib olla soov ööbida lennujaama lähedal, piiranguks aga asjaolu, et rendiautosid saab võtta ainult lennujaamast. See tähendab, et hotellide broneerimise agent peab tegema koostööd rendiautode broneerimise agendiga, et kasutaja eelistuste ja piirangutega arvestataks. Seega peate otsustama, *kuidas agendid oma tegevust koordineerivad*.
- **Agentide arhitektuur**: Agentidel peab olema sisemine struktuur otsuste tegemiseks ja kasutajaga suhtlemisest õppimiseks. See tähendab, et lendude otsimise agendil peab olema sisemine struktuur, mille abil otsustada, milliseid lende kasutajale soovitada. Seega peate otsustama, *kuidas agendid otsuseid teevad ja kasutajaga suhtlemisest õpivad*. Näiteks võib agent õppida ja end täiustada nii, et lendude otsimise agent kasutab masinõppemudelit, et soovitada kasutajale lende tema varasemate eelistuste põhjal.
- **Mitmeagendiliste interaktsioonide nähtavus**: Peate nägema, kuidas mitu agenti omavahel suhtlevad. Selleks on vaja tööriistu ja tehnikaid agentide tegevuse ja suhtluse jälgimiseks. Need võivad olla logimis- ja seiretööriistad, visualiseerimisvahendid ning jõudlusmõõdikud.
- **Mitmeagendilised mustrid**: Mitmeagendiliste süsteemide rakendamiseks on eri mustreid, näiteks tsentraliseeritud, detsentraliseeritud ja hübriidarhitektuurid. Peate valima oma kasutusjuhtumile kõige paremini sobiva mustri.
- **Inimene protsessis**: Enamasti osaleb protsessis inimene ning peate agentidele selgitama, millal küsida inimese sekkumist. Näiteks võib kasutaja küsida konkreetset hotelli või lendu, mida agendid pole soovitanud, või paluda enne lennu või hotelli broneerimist kinnitust.

## Mitmeagendiliste interaktsioonide nähtavus

Oluline on näha, kuidas mitu agenti omavahel suhtlevad. See nähtavus on hädavajalik silumiseks ja optimeerimiseks ning süsteemi üldise tõhususe tagamiseks. Selle saavutamiseks vajate tööriistu ja tehnikaid agentide tegevuse ja suhtluse jälgimiseks. Need võivad olla logimis- ja seiretööriistad, visualiseerimisvahendid ning jõudlusmõõdikud.

Näiteks võiks kasutajale reisi broneerimise korral olla armatuurlaud, kus kuvatakse iga agendi olek, kasutaja eelistused ja piirangud ning agentidevaheline suhtlus. Armatuurlaual võiks näha kasutaja reisikuupäevi, lennuagendi soovitatud lende, hotelliagendi soovitatud hotelle ning rendiautoagendi soovitatud rendiautosid. Nii saaksite selge ülevaate sellest, kuidas agendid omavahel suhtlevad ja kas kasutaja eelistusi ning piiranguid arvestatakse.

Vaatame kõiki neid aspekte lähemalt.

- **Logimis- ja seiretööriistad**: Iga agendi tehtud toiming tuleks logida. Logikirje võib sisaldada teavet toimingu teinud agendi, tehtud toimingu, selle toimumisaja ja tulemuse kohta. Seda teavet saab seejärel kasutada silumiseks, optimeerimiseks ja muuks.

- **Visualiseerimisvahendid**: Visualiseerimisvahendid aitavad agentidevahelist suhtlust intuitiivsemalt mõista. Näiteks võiks kasutada graafikut, mis näitab teabe liikumist agentide vahel. See võib aidata tuvastada süsteemi kitsaskohti, ebatõhusust ja muid probleeme.

- **Jõudlusmõõdikud**: Jõudlusmõõdikud aitavad jälgida mitmeagendilise süsteemi tõhusust. Näiteks võib mõõta ülesande täitmiseks kulunud aega, ajaühikus täidetud ülesannete arvu ja agentide antud soovituste täpsust. See teave aitab leida parenduskohti ja süsteemi optimeerida.

## Mitmeagendilised mustrid

Vaatame lähemalt konkreetseid mustreid, mida saame mitmeagendiliste rakenduste loomiseks kasutada. Siin on mõned huvitavad mustrid, mida tasub kaaluda:

### Rühmavestlus

See muster on kasulik, kui soovite luua rühmavestluse rakenduse, kus mitu agenti saavad omavahel suhelda. Selle mustri tüüpilised kasutusjuhud on meeskonnatöö, klienditugi ja suhtlusvõrgustikud.

Selle mustri puhul esindab iga agent üht rühmavestluse kasutajat ning agendid vahetavad sõnumeid sõnumsideprotokolli abil. Agendid saavad rühmavestlusse sõnumeid saata, neid sealt vastu võtta ja teiste agentide sõnumitele vastata.

Seda mustrit saab rakendada tsentraliseeritud arhitektuuriga, kus kõik sõnumid suunatakse läbi keskserveri, või detsentraliseeritud arhitektuuriga, kus sõnumeid vahetatakse otse.

![Rühmavestlus](../../../translated_images/et/multi-agent-group-chat.ec10f4cde556babd.webp)

### Üleandmine

See muster on kasulik, kui soovite luua rakenduse, kus mitu agenti saavad ülesandeid üksteisele üle anda.

Selle mustri tüüpilised kasutusjuhud on klienditugi, ülesannete haldamine ja töövoogude automatiseerimine.

Selle mustri puhul esindab iga agent töövoo ülesannet või etappi ning agendid saavad etteantud reeglite alusel ülesandeid teistele agentidele üle anda.

![Üleandmine](../../../translated_images/et/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Koostööl põhinev filtreerimine

See muster on kasulik, kui soovite luua rakenduse, kus mitu agenti saavad kasutajatele soovituste tegemiseks koostööd teha.

Mitme agendi koostöö on kasulik, sest igal agendil võivad olla erinevad teadmised ja igaüks saab soovituse koostamisse eri moel panustada.

Võtame näiteks olukorra, kus kasutaja soovib soovitust selle kohta, millist aktsiat börsilt osta.

- **Valdkonnaekspert**:. Üks agent võiks olla kindla tegevusala ekspert.
- **Tehniline analüüs**: Teine agent võiks olla tehnilise analüüsi ekspert.
- **Fundamentaalanalüüs**: ja veel üks agent võiks olla fundamentaalanalüüsi ekspert. Koostööd tehes saavad need agendid anda kasutajale põhjalikuma soovituse.

![Soovitus](../../../translated_images/et/multi-agent-filtering.d959cb129dc9f608.webp)

## Stsenaarium: tagastusprotsess

Kujutage ette olukorda, kus klient soovib toote eest raha tagasi saada. Selles protsessis võib osaleda üsna mitu agenti, kuid jaotame need selle protsessi jaoks mõeldud agentideks ja üldagentideks, keda saab kasutada ka muudes protsessides.

**Tagastusprotsessi jaoks mõeldud agendid**:

Tagastusprotsessis võivad osaleda järgmised agendid:

- **Kliendiagent**: See agent esindab klienti ja vastutab tagastusprotsessi algatamise eest.
- **Müüja agent**: See agent esindab müüjat ja vastutab tagasimakse töötlemise eest.
- **Maksete agent**: See agent esindab makseprotsessi ja vastutab kliendile makstud summa tagastamise eest.
- **Lahenduse agent**: See agent esindab probleemide lahendamise protsessi ja vastutab tagastusprotsessi käigus tekkivate probleemide lahendamise eest.
- **Vastavusagent**: See agent esindab vastavusprotsessi ja vastutab selle eest, et tagastusprotsess vastaks eeskirjadele ja põhimõtetele.

**Üldagendid**:

Neid agente saab kasutada ka muudes ettevõtte tegevusvaldkondades.

- **Tarneagent**: See agent esindab tarneprotsessi ja vastutab toote müüjale tagasisaatmise eest. Seda agenti saab kasutada nii tagastusprotsessis kui ka näiteks ostetud toote tavalisel tarnimisel.
- **Tagasisideagent**: See agent esindab tagasiside kogumise protsessi ja vastutab kliendilt tagasiside kogumise eest. Tagasisidet võib koguda igal ajal, mitte ainult tagastusprotsessi käigus.
- **Eskalatsiooniagent**: See agent esindab eskalatsiooniprotsessi ja vastutab probleemide suunamise eest kõrgema taseme toe juurde. Seda tüüpi agenti saab kasutada igas protsessis, kus probleem tuleb eskaleerida.
- **Teavituste agent**: See agent esindab teavituste saatmise protsessi ja vastutab kliendile tagastusprotsessi eri etappides teavituste saatmise eest.
- **Analüütikaagent**: See agent esindab analüütikaprotsessi ja vastutab tagastusprotsessiga seotud andmete analüüsimise eest.
- **Auditiagent**: See agent esindab auditiprotsessi ja vastutab tagastusprotsessi auditeerimise eest, et tagada selle korrektne läbiviimine.
- **Aruandlusagent**: See agent esindab aruandlusprotsessi ja vastutab tagastusprotsessi kohta aruannete koostamise eest.
- **Teadmiste agent**: See agent esindab teadmushalduse protsessi ja vastutab tagastusprotsessiga seotud teabebaasi haldamise eest. See agent võib olla kursis nii tagasimaksete kui ka ettevõtte muude tegevusvaldkondadega.
- **Turbeagent**: See agent esindab turbeprotsessi ja vastutab tagastusprotsessi turvalisuse tagamise eest.
- **Kvaliteediagent**: See agent esindab kvaliteediprotsessi ja vastutab tagastusprotsessi kvaliteedi tagamise eest.

Eespool loetlesime üsna palju agente, nii tagastusprotsessi jaoks mõeldud kui ka üldagente, keda saab kasutada ettevõtte muudes tegevusvaldkondades. Loodetavasti annab see aimu, kuidas otsustada, milliseid agente mitmeagendilises süsteemis kasutada.

## Ülesanne

Kavanda klienditoe protsessi jaoks mitmeagendiline süsteem. Tee kindlaks protsessis osalevad agendid, nende rollid ja kohustused ning see, kuidas nad omavahel suhtlevad. Arvesta nii klienditoe protsessile eriomaste agentidega kui ka üldotstarbeliste agentidega, mida saab kasutada ettevõtte muudes osades.

> Mõtle enne järgmise lahenduse lugemist järele – sul võib vaja minna rohkem agente, kui arvad.

> NÕUANNE: Mõtle klienditoe protsessi eri etappidele ja arvesta ka agentidega, mida võib vaja minna mis tahes süsteemi jaoks.

## Lahendus

[Lahendus](./solution/solution.md)

## Teadmiste kontroll

### 1. küsimus

Milline stsenaarium sobib kõige paremini mitmeagendilise süsteemi kasutamiseks?

- [ ] A1: Klienditoe vestlusrobot vastab levinud küsimustele, kasutades üht teadmistebaasi ja väikest hulka tööriistu.
- [ ] A2: Tagasimakse töövoog vajab eraldi pettuste tuvastamise, maksete ja nõuetele vastavuse rolle, millest igaühel on oma tööriistad, ning nende tulemusi tuleb koordineerida.
- [ ] A3: Tuhanded korrad tunnis saabub sama lihtne klassifitseerimispäring.

### 2. küsimus

Millal on tavaliselt parem valida üks agent?

- [ ] A1: Ülesandega saab hakkama ühe juhiste ja tööriistade komplekti abil, ilma et oleks vaja seda spetsialistidele edasi anda.
- [ ] A2: Agendil on juurdepääs rohkem kui ühele tööriistale.
- [ ] A3: Töövoog vajab eraldi rolle, millel on erinevad õigused ja sõltumatud auditijäljed.

[Viktoriini lahendus](./solution/solution-quiz.md)

## Kokkuvõte

Selles õppetunnis käsitlesime mitmeagendilist disainimustrit, sealhulgas olukordi, kus mitme agendi kasutamine on asjakohane, mitme agendi eeliseid ühe agendi ees, mitmeagendilise disainimustri rakendamise põhilisi ehitusplokke ning seda, kuidas jälgida agentide omavahelist suhtlust.

### Kas teil on mitmeagendilise disainimustri kohta veel küsimusi?

Liitu [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) iga, et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastuseid oma tehisintellekti agentide kohta käivatele küsimustele.

## Lisamaterjalid

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworki dokumentatsioon</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentide disainimustrid</a>


## Eelmine õppetund

[Planeerimise disain](../07-planning-design/README.md)

## Järgmine õppetund

[Metatunnetus tehisintellekti agentides](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->