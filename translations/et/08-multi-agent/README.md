[![Mitme agendi disain](../../../translated_images/et/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

# Mitme agendi disainimustrid

Niipea, kui hakkate töötama projektiga, mis hõlmab mitut agenti, peate arvestama mitme agendi disainimustriga. Siiski ei pruugi kohe selge olla, millal mitmele agendile üle minna ja mis eelised sellega kaasnevad.

## Sissejuhatus

[Mitme agendi märkmik](./code_samples/08-python-agent-framework.ipynb) kasutab kõigi agentide jaoks üht Foundry juurutust. Tehke [kursuse seadistus](../00-course-setup/README.md#verify-your-setup); selle märkmiku jaoks pole Bingi ühendust vaja.

Selles õppetunnis püüame vastata järgmistele küsimustele:

- Millistes olukordades on mitme agendi kasutamine asjakohane?
- Millised eelised on mitme agendi kasutamisel võrreldes üheainsa agendiga, kes täidab mitut ülesannet?
- Millised on mitme agendi disainimustri rakendamise põhikomponendid?
- Kuidas saame jälgida, kuidas mitu agenti omavahel suhtlevad?

## Õpieesmärgid

Pärast seda õppetundi peaksite suutma:

- Tuvastada olukordi, kus mitme agendi kasutamine on asjakohane
- Mõista mitme agendi kasutamise eeliseid võrreldes ühe agendiga.
- Mõista mitme agendi disainimustri rakendamise põhikomponente.

Milline on laiem pilt?

*Mitu agenti on disainimuster, mis võimaldab mitmel agendil ühise eesmärgi nimel koostööd teha*.

Seda mustrit kasutatakse laialdaselt mitmes valdkonnas, sealhulgas robootikas, autonoomsetes süsteemides ja hajusarvutuses.

## Olukorrad, kus mitme agendi kasutamine on asjakohane

Millistes olukordades on mitme agendi kasutamine hea lahendus? Vastus on, et neid olukordi on palju, eriti kasulik on kasutada mitut agenti järgmistel juhtudel:

- **Suured töökoormused**: Suured töökoormused saab jagada väiksemateks ülesanneteks ja määrata eri agentidele, mis võimaldab paralleelset töötlemist ja kiiremat lõpetamist. Näiteks võib tuua suure andmetöötlusülesande.
- **Keerukad ülesanded**: Keerukad ülesanded saab sarnaselt suurte töökoormustega jagada väiksemateks alamülesanneteks ja määrata eri agentidele, kellest igaüks spetsialiseerub ülesande kindlale aspektile. Hea näide on autonoomsed sõidukid, kus eri agendid tegelevad navigeerimise, takistuste tuvastamise ja teiste sõidukitega suhtlemisega.
- **Mitmekesine asjatundlikkus**: Eri agentidel võib olla mitmekesine asjatundlikkus, mis võimaldab neil käsitleda ülesande eri aspekte tõhusamalt kui ühel agendil. Hea näide on tervishoid, kus agendid saavad tegeleda diagnoosimise, raviplaanide ja patsientide jälgimisega.

## Mitme agendi kasutamise eelised võrreldes ühe agendiga

Ühe agendiga süsteem võib lihtsate ülesannete puhul hästi toimida, kuid keerukamate ülesannete korral võib mitme agendi kasutamine pakkuda mitmeid eeliseid:

- **Spetsialiseerumine**: Iga agent saab spetsialiseeruda kindlale ülesandele. Kui üks agent pole spetsialiseerunud, on tulemuseks agent, kes suudab kõike teha, kuid võib keeruka ülesandega silmitsi seistes segadusse sattuda. Näiteks võib juhtuda, et ta võtab ette ülesande, milleks ta kõige sobivam ei ole.
- **Skaleeritavus**: Süsteeme on lihtsam skaleerida, lisades agente, selle asemel et üht agenti üle koormata.
- **Tõrketaluvus**: Kui üks agent tõrgub, saavad teised tööd jätkata, tagades süsteemi töökindluse.

Võtame näiteks kasutajale reisi broneerimise. Ühe agendiga süsteem peaks tegelema reisi broneerimise kõigi aspektidega alates lendude leidmisest kuni hotellide ja rendiautode broneerimiseni. Selle saavutamiseks peaks ühel agendil olema tööriistad kõigi nende ülesannetega tegelemiseks. Selle tulemusena võib tekkida keerukas ja monoliitne süsteem, mida on raske hooldada ja skaleerida. Mitme agendiga süsteemis võiksid seevastu olla eri agendid, kes on spetsialiseerunud lendude leidmisele, hotellide broneerimisele ja rendiautode broneerimisele. Nii oleks süsteem modulaarsem, hõlpsamini hooldatav ja skaleeritav.

Võrdleme seda reisibürooga, mida juhib pereettevõte, ja reisibürooga, mis tegutseb frantsiisina. Pereettevõttes tegeleks üks agent reisi broneerimise kõigi aspektidega, frantsiisis aga tegeleksid reisi broneerimise eri aspektidega eri agendid.

## Mitme agendi disainimustri rakendamise põhikomponendid

Enne mitme agendi disainimustri rakendamist peate mõistma selle põhikomponente.

Teeme selle konkreetsemaks ja vaatame taas näiteks kasutajale reisi broneerimist. Sel juhul kuuluksid põhikomponentide hulka:

- **Agentidevaheline suhtlus**: Lendude leidmise, hotellide broneerimise ja rendiautode broneerimisega tegelevad agendid peavad kasutaja eelistuste ja piirangute kohta suhtlema ning teavet jagama. Peate otsustama, milliseid protokolle ja meetodeid selleks kasutada. Konkreetsemalt tähendab see, et lendude leidmise agent peab suhtlema hotellide broneerimise agendiga, et tagada hotelli broneerimine lendudega samadeks kuupäevadeks. See tähendab, et agendid peavad jagama teavet kasutaja reisikuupäevade kohta; seega peate otsustama, *millised agendid teavet jagavad ja kuidas nad seda teevad*.
- **Koordineerimismehhanismid**: Agendid peavad oma tegevust koordineerima, et kasutaja eelistused ja piirangud oleksid täidetud. Kasutaja eelistus võib olla soov peatuda lennujaama lähedal asuvas hotellis, piiranguks aga asjaolu, et rendiautosid saab kätte ainult lennujaamast. See tähendab, et hotellide broneerimise agent peab tegema koostööd rendiautode broneerimise agendiga, et kasutaja eelistused ja piirangud oleksid täidetud. Seega peate otsustama, *kuidas agendid oma tegevust koordineerivad*.
- **Agendi arhitektuur**: Agentidel peab olema sisemine struktuur, mis võimaldab otsuseid langetada ja kasutajaga suhtlemisest õppida. See tähendab, et lendude leidmise agendil peab olema sisemine struktuur, mis võimaldab otsustada, milliseid lende kasutajale soovitada. Seega peate otsustama, *kuidas agendid otsuseid langetavad ja kasutajaga suhtlemisest õpivad*. Näiteks võib agent õppida ja areneda nii, et lendude leidmise agent kasutab masinõppemudelit, mis soovitab kasutajale lende varasemate eelistuste põhjal.
- **Ülevaade mitme agendi suhtlusest**: Peate saama jälgida, kuidas mitu agenti omavahel suhtlevad. Selleks on vaja tööriistu ja tehnikaid agentide tegevuse ning suhtluse jälgimiseks. Need võivad olla logimis- ja seiretööriistad, visualiseerimistööriistad ning jõudlusmõõdikud.
- **Mitme agendi mustrid**: Mitme agendiga süsteemide rakendamiseks on erinevaid mustreid, näiteks tsentraliseeritud, detsentraliseeritud ja hübriidarhitektuurid. Peate valima mustri, mis sobib teie kasutusjuhtumiga kõige paremini.
- **Inimese kaasamine**: Enamasti kaasatakse protsessi inimene ning peate andma agentidele juhised, millal inimese sekkumist küsida. Näiteks võib kasutaja küsida kindlat hotelli või lendu, mida agendid pole soovitanud, või paluda enne lennu või hotelli broneerimist kinnitust.

## Ülevaade mitme agendi suhtlusest

Oluline on, et saaksite jälgida, kuidas mitu agenti omavahel suhtlevad. See ülevaade on hädavajalik silumiseks, optimeerimiseks ja süsteemi üldise tõhususe tagamiseks. Selleks on vaja tööriistu ja tehnikaid agentide tegevuse ning suhtluse jälgimiseks. Need võivad olla logimis- ja seiretööriistad, visualiseerimistööriistad ning jõudlusmõõdikud.

Näiteks kasutajale reisi broneerimisel võiksite kasutada armatuurlauda, kus kuvatakse iga agendi olek, kasutaja eelistused ja piirangud ning agentidevaheline suhtlus. Armatuurlaual võiks näha kasutaja reisikuupäevi, lennuagendi soovitatud lende, hotelliagendi soovitatud hotelle ning rendiautoagendi soovitatud rendiautosid. See annaks selge ülevaate agentidevahelisest suhtlusest ning sellest, kas kasutaja eelistused ja piirangud on täidetud.

Vaatame kõiki neid aspekte lähemalt.

- **Logimis- ja seiretööriistad**: Iga agendi tehtud toimingu kohta tuleks logi pidada. Logikirje võib sisaldada teavet toimingu teinud agendi, tehtud toimingu, selle tegemise aja ja tulemuse kohta. Seda teavet saab seejärel kasutada silumiseks, optimeerimiseks ja muuks.

- **Visualiseerimistööriistad**: Visualiseerimistööriistad aitavad agentidevahelist suhtlust intuitiivsemalt mõista. Näiteks võiksite kasutada graafikut, mis näitab teabevoogu agentide vahel. See võib aidata tuvastada süsteemi kitsaskohti, ebatõhusust ja muid probleeme.

- **Jõudlusmõõdikud**: Jõudlusmõõdikud aitavad jälgida mitme agendiga süsteemi tõhusust. Näiteks võiksite jälgida ülesande täitmiseks kulunud aega, ajaühikus täidetud ülesannete arvu ja agentide soovituste täpsust. See teave aitab leida parendusvõimalusi ja süsteemi optimeerida.

## Mitme agendi mustrid

Vaatame lähemalt konkreetseid mustreid, mida saame kasutada mitme agendiga rakenduste loomiseks. Siin on mõned huvitavad mustrid, mida tasub kaaluda:

### Grupivestlus

See muster sobib grupivestlusrakenduse loomiseks, kus mitu agenti saavad omavahel suhelda. Selle mustri tüüpilised kasutusjuhud on meeskonnatöö, klienditugi ja suhtlusvõrgustikud.

Selle mustri korral esindab iga agent grupivestluses üht kasutajat ning agentide vahel vahetatakse sõnumeid sõnumsideprotokolli abil. Agendid saavad grupivestluses sõnumeid saata ja vastu võtta ning teiste agentide sõnumitele vastata.

Seda mustrit saab rakendada tsentraliseeritud arhitektuuriga, kus kõik sõnumid suunatakse keskserveri kaudu, või detsentraliseeritud arhitektuuriga, kus sõnumeid vahetatakse otse.

![Grupivestlus](../../../translated_images/et/multi-agent-group-chat.ec10f4cde556babd.webp)

### Üleandmine

See muster sobib rakenduse loomiseks, kus mitu agenti saavad ülesandeid üksteisele üle anda.

Selle mustri tüüpilised kasutusjuhud on klienditugi, ülesannete haldamine ja töövoo automatiseerimine.

Selle mustri korral esindab iga agent ülesannet või töövoo etappi ning agendid saavad eelmääratud reeglite alusel ülesandeid teistele agentidele üle anda.

![Üleandmine](../../../translated_images/et/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Koostööpõhine filtreerimine

See muster sobib rakenduse loomiseks, kus mitu agenti saavad kasutajatele soovituste tegemisel koostööd teha.

Mitme agendi koostöö on kasulik, sest igal agendil võib olla erinev asjatundlikkus ning nad saavad soovituste tegemisse eri viisidel panustada.

Võtame näiteks olukorra, kus kasutaja soovib soovitust, millist aktsiat börsilt osta.

- **Valdkonnaekspert**:. Üks agent võib olla konkreetse valdkonna ekspert.
- **Tehniline analüüs**: Teine agent võib olla tehnilise analüüsi ekspert.
- **Fundamentaalanalüüs**: ja veel üks agent võib olla fundamentaalanalüüsi ekspert. Koostööd tehes saavad need agendid anda kasutajale põhjalikuma soovituse.

![Soovitus](../../../translated_images/et/multi-agent-filtering.d959cb129dc9f608.webp)

## Stsenaarium: tagasimakseprotsess

Mõelge olukorrale, kus klient taotleb toote eest raha tagastamist. Selles protsessis võib osaleda üsna mitu agenti, kuid jagame need selle protsessi jaoks mõeldud eriagentideks ja üldagentideks, mida saab kasutada ka muudes protsessides.

**Tagasimakseprotsessi eriagendid**:

Järgnevalt on toodud mõned agendid, kes võivad tagasimakseprotsessis osaleda:

- **Kliendiagent**: See agent esindab klienti ja vastutab tagasimakseprotsessi algatamise eest.
- **Müüjaagent**: See agent esindab müüjat ja vastutab tagasimakse töötlemise eest.
- **Maksetöötluse agent**: See agent esindab makseprotsessi ja vastutab kliendi makse tagastamise eest.
- **Lahendusagent**: See agent esindab probleemide lahendamise protsessi ja vastutab tagasimakseprotsessi käigus tekkivate probleemide lahendamise eest.
- **Vastavusagent**: See agent esindab vastavusprotsessi ja vastutab selle eest, et tagasimakseprotsess vastaks eeskirjadele ja põhimõtetele.

**Üldagendid**:

Neid agente saavad kasutada teie ettevõtte muud osad.

- **Tarneagent**: See agent esindab tarneprotsessi ja vastutab toote müüjale tagasi saatmise eest. Seda agenti saab kasutada nii tagasimakseprotsessis kui ka näiteks toote tavapäraseks kohaletoimetamiseks pärast ostu.
- **Tagasisideagent**: See agent esindab tagasiside kogumise protsessi ja vastutab kliendilt tagasiside kogumise eest. Tagasisidet võib koguda igal ajal, mitte ainult tagasimakseprotsessi käigus.
- **Eskaleerimisagent**: See agent esindab eskaleerimisprotsessi ja vastutab probleemide kõrgema taseme toele edastamise eest. Seda tüüpi agenti saab kasutada igas protsessis, kus probleem tuleb eskaleerida.
- **Teavitusagent**: See agent esindab teavitusprotsessi ja vastutab kliendile tagasimakseprotsessi eri etappides teadete saatmise eest.
- **Analüütikaagent**: See agent esindab analüütikaprotsessi ja vastutab tagasimakseprotsessiga seotud andmete analüüsimise eest.
- **Auditiagent**: See agent esindab auditiprotsessi ja vastutab tagasimakseprotsessi auditeerimise eest, et tagada selle korrektne läbiviimine.
- **Aruandlusagent**: See agent esindab aruandlusprotsessi ja vastutab tagasimakseprotsessi kohta aruannete koostamise eest.
- **Teadmiste agent**: See agent esindab teadmiste haldamise protsessi ja vastutab tagasimakseprotsessiga seotud teabebaasi hooldamise eest. See agent võib olla kursis nii tagasimaksete kui ka teie ettevõtte muude osadega.
- **Turbeagent**: See agent esindab turbeprotsessi ja vastutab tagasimakseprotsessi turvalisuse tagamise eest.
- **Kvaliteediagent**: See agent esindab kvaliteediprotsessi ja vastutab tagasimakseprotsessi kvaliteedi tagamise eest.

Eelnevalt loetlesime üsna mitu agenti nii konkreetse tagasimakseprotsessi kui ka üldiste ülesannete jaoks, mida saab kasutada teie ettevõtte muudes osades. Loodetavasti annab see teile ettekujutuse, kuidas otsustada, milliseid agente mitme agendiga süsteemis kasutada.

## Ülesanne

Kavanda klienditoe protsessi jaoks mitmeagendiline süsteem. Määra kindlaks protsessis osalevad agendid, nende rollid ja vastutusalad ning see, kuidas nad omavahel suhtlevad. Arvesta nii klienditoe protsessile eriomaste agentidega kui ka üldiste agentidega, mida saab kasutada sinu ettevõtte muudes osades.

> Mõtle enne järgmise lahenduse lugemist järele; võib juhtuda, et vajad rohkem agente, kui arvad.

> NÕUANNE: Mõtle klienditoe protsessi eri etappidele ning arvesta ka agentidega, mida on vaja mis tahes süsteemi jaoks.

## Lahendus

[Lahendus](./solution/solution.md)

## Teadmiste kontroll

### Küsimus 1

Milline stsenaarium sobib kõige paremini mitmeagendilise süsteemiga?

- [ ] A1: Tugibot vastab levinud küsimustele, kasutades üht teadmistebaasi ja väikest hulka tööriistu.
- [ ] A2: Tagasimakse töövoog vajab eraldi pettuse, maksete ja nõuetelevastavuse rolle, millest igaühel on oma tööriistad, ning nende tulemused tuleb omavahel kooskõlastada.
- [ ] A3: Sama lihtne liigitamistaotlus saabub tuhandeid kordi tunnis.

### Küsimus 2

Millal on tavaliselt parem valida üks agent?

- [ ] A1: Ülesande saab täita ühe juhiste ja tööriistade komplektiga, ilma et spetsialistidele oleks vaja ülesandeid üle anda.
- [ ] A2: Agendil on juurdepääs rohkem kui ühele tööriistale.
- [ ] A3: Töövoog nõuab eraldi rolle, millel on erinevad õigused ja sõltumatud auditeerimisjäljed.

[Viktoriini lahendus](./solution/solution-quiz.md)

## Kokkuvõte

Selles õppetükis tutvusime mitmeagendilise disainimustriga, sealhulgas olukordadega, mille puhul mitme agendi kasutamine sobib, mitme agendi eelistega võrreldes ühe agendiga, mitmeagendilise disainimustri rakendamise ehitusplokkidega ning sellega, kuidas saada ülevaade agentide omavahelisest suhtlusest.

### Kas sul on mitmeagendilise disainimustri kohta veel küsimusi?

Liitu [Microsoft Foundry Discordi serveriga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentidega seotud küsimustele.

## Lisamaterjalid

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworki dokumentatsioon</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentipõhise disaini mustrid</a>


## Eelmine õppetund

[Planeerimise disain](../07-planning-design/README.md)

## Järgmine õppetund

[Metakognitsioon tehisintellekti agentides](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->