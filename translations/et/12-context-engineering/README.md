# Konteksti kujundamine tehisintellekti agentidele

[![Konteksti kujundamine](../../../translated_images/et/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

Usaldusväärse tehisintellekti agendi loomisel on oluline mõista selle rakenduse keerukust, mille jaoks agenti ehitate. Peame looma tehisintellekti agente, mis haldavad teavet tõhusalt, et vastata keerukatele vajadustele, mis ulatuvad pelgast promptide koostamisest kaugemale.

Selles õppetunnis vaatleme, mis on konteksti kujundamine ja milline on selle roll tehisintellekti agentide loomisel.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

• **Mis on konteksti kujundamine** ja mille poolest see erineb promptide koostamisest.

• **Tõhusa konteksti kujundamise strateegiad**, sealhulgas teabe kirjutamine, valimine, tihendamine ja eraldamine.

• **Levinud kontekstivead** mis võivad tehisintellekti agendi rivist välja lüüa, ning nende parandamine.

## Õpieesmärgid

Pärast selle õppetunni läbimist saate aru, kuidas:

• **määratleda konteksti kujundamist** ja eristada seda promptide koostamisest.

• **tuvastada konteksti põhikomponente** suurtes keelemudelites (LLM) põhinevates rakendustes.

• **rakendada konteksti kirjutamise, valimise, tihendamise ja eraldamise strateegiaid** agendi jõudluse parandamiseks.

• **tunda ära levinud kontekstivead** näiteks mürgitamine, tähelepanu hajumine, segadus ja konflikt, ning rakendada nende leevendamise võtteid.

## Mis on konteksti kujundamine?

Tehisintellekti agentide puhul suunab kontekst agendi planeerimist ja teatud toimingute tegemist. Konteksti kujundamine tähendab selle tagamist, et agendil oleks ülesande järgmise sammu täitmiseks vajalik teave. Kontekstiakna suurus on piiratud, seega peame agentide ehitajatena looma süsteeme ja protsesse, mis haldavad kontekstiaknasse teabe lisamist, sealt eemaldamist ja selle kokkuvõtmist.

### Promptide koostamine vs. konteksti kujundamine

Promptide koostamine keskendub ühele staatiliste juhiste kogumile, mis suunab tehisintellekti agente tõhusalt reeglistiku abil. Konteksti kujundamine tähendab dünaamilise teabekogumi, sealhulgas algse prompti haldamist, et tehisintellekti agendil oleks aja jooksul vajalik teave. Konteksti kujundamise põhiidee on muuta see protsess korratavaks ja usaldusväärseks.

### Konteksti tüübid

[![Konteksti tüübid](../../../translated_images/et/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Oluline on meeles pidada, et kontekst ei ole üksainus asi. Teave, mida tehisintellekti agent vajab, võib pärineda mitmesugustest allikatest ning meie ülesanne on tagada, et agendil oleks neile allikatele juurdepääs:

Tehisintellekti agendil võib olla vaja hallata järgmist tüüpi konteksti:

• **Juhised:** Need on nagu agendi „reeglid“ – promptid, süsteemisõnumid, väheste näidetega juhised, (mis näitavad tehisintellektile, kuidas midagi teha), ning kasutatavate tööriistade kirjeldused. Siin kohtuvad promptide koostamise ja konteksti kujundamise fookused.

• **Teadmised:** See hõlmab fakte, andmebaasidest hangitud teavet ja agendi aja jooksul kogutud pikaajalisi mälestusi. Siia kuulub ka otsinguga täiendatud genereerimise (RAG) süsteemi integreerimine, kui agent vajab juurdepääsu eri teadmistehoidlatele ja andmebaasidele.

• **Tööriistad:** Need on väliste funktsioonide, API-de ja MCP-serverite määratlused, mida agent saab kasutada, ning tagasiside (tulemused,) mida ta nende kasutamisel saab.

• **Vestluse ajalugu:** Kasutajaga peetav käimasolev dialoog. Aja jooksul muutuvad vestlused pikemaks ja keerukamaks ning võtavad seetõttu kontekstiaknas ruumi.

• **Kasutaja eelistused:** Teave, mida on aja jooksul kasutaja meeldivuste ja mittemeeldivuste kohta kogutud. Seda saab salvestada ja oluliste otsuste tegemisel kasutaja abistamiseks kasutada.

## Tõhusa konteksti kujundamise strateegiad

### Planeerimisstrateegiad

[![Konteksti kujundamise head tavad](../../../translated_images/et/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Hea konteksti kujundamine algab heast planeerimisest. Järgnev lähenemisviis aitab teil hakata mõtlema, kuidas konteksti kujundamise põhimõtet rakendada:

1. **Määratlege selged tulemused** - Tehisintellekti agentidele määratavate ülesannete tulemused peaksid olema selgelt sõnastatud. Vastake küsimusele: „Milline on maailm pärast seda, kui tehisintellekti agent on oma ülesande täitnud?“ Teisisõnu, milline muutus, teave või vastus peaks kasutajal pärast agendiga suhtlemist olema?
2. **Kaardistage kontekst** - Kui olete tehisintellekti agendi tulemused määratlenud, peate vastama küsimusele: „Millist teavet vajab agent selle ülesande täitmiseks?“ Nii saate hakata kaardistama, kust seda teavet leida võib.
3. **Looge konteksti töötlemise ahelad** - Nüüd, kui teate, kus teave asub, peate vastama küsimusele: „Kuidas agent selle teabe kätte saab?“ Seda saab teha mitmel viisil, sealhulgas RAG-i, MCP-serverite ja muude tööriistade abil.

### Praktilised strateegiad

Planeerimine on oluline, kuid kui teave hakkab agendi kontekstiaknasse voolama, vajame selle haldamiseks praktilisi strateegiaid:

#### Konteksti haldamine

Osa teabest lisatakse kontekstiaknasse automaatselt, kuid konteksti kujundamisel tuleb seda teavet aktiivsemalt hallata. Selleks saab kasutada mõnd järgmistest strateegiatest:

 1. **Agendi mustandiplokk**
 See võimaldab tehisintellekti agendil teha ühe seansi jooksul märkmeid jooksva ülesande ja kasutajaga suhtlemise seisukohalt olulise teabe kohta. See peaks asuma väljaspool kontekstiakent, failis või käitusajaobjektis, kust agent saab selle vajaduse korral sama seansi jooksul hiljem kätte.

 2. **Mälestused**
 Mustandiplokid sobivad ühe seansi ajal teabe haldamiseks väljaspool kontekstiakent. Mälestused võimaldavad agentidel asjakohast teavet mitme seansi vältel salvestada ja kätte saada. See võib hõlmata kokkuvõtteid, kasutaja eelistusi ja tagasisidet edaspidiseks täiustamiseks.

 3. **Konteksti tihendamine**
  Kui kontekstiaken kasvab ja läheneb oma piirile, saab kasutada selliseid võtteid nagu kokkuvõtete tegemine ja kärpimine. See tähendab, et alles jäetakse ainult kõige asjakohasem teave või eemaldatakse vanemad sõnumid.
  
 4. **Mitme agendiga süsteemid**
  Mitme agendiga süsteemi loomine on üks konteksti kujundamise vorm, sest igal agendil on oma kontekstiaken. Nende süsteemide loomisel tuleb samuti läbi mõelda, kuidas konteksti jagatakse ja eri agentidele edastatakse.
  
 5. **Liivakastikeskkonnad**
  Kui agent peab käivitama koodi või töötlema dokumendis suurt hulka teavet, võib tulemuste töötlemine nõuda palju tokeneid. Selle asemel et hoida kõike kontekstiaknas, saab agent kasutada liivakastikeskkonda, kus kood käivitatakse ning loetakse ainult tulemusi ja muud asjakohast teavet.
  
 6. **Käitusaegsed olekuobjektid**
   Selleks luuakse teabemahutid, mis aitavad hallata olukordi, kus agent vajab juurdepääsu teatud teabele. Keeruka ülesande puhul võimaldab see agendil salvestada iga alamülesande tulemused sammhaaval, nii et kontekst jääb seotuks ainult selle konkreetse alamülesandega.

#### Konteksti kontrollimine

Pärast ühe sellise strateegia rakendamist tasub kontrollida, millise teabe mudel järgmise päringu ajal tegelikult sai. Kasulik silumiseks mõeldud küsimus on järgmine:

> Kas agent laadis liiga palju konteksti, vale konteksti või jättis vajaliku konteksti laadimata?

Sellele küsimusele vastamiseks pole vaja logida algseid prompte, tööriistade väljundeid ega mälestuste sisu. Tootmiskeskkonnas eelistage väikeseid konteksti kontrollkirjeid, kuhu salvestatakse arvud, ID-d, räsid ja poliitikasildid:

- **Valimine:** Jälgige, kui palju võimalikke tekstilõike, tööriistu või mälestusi kaaluti ja kui palju neist valiti, ning milline reegel või skoor põhjustas ülejäänute väljajätmise.
- **Tihendamine:** Salvestage lähteteksti vahemik või jälje ID, kokkuvõtte ID, hinnanguline tokenite arv enne ja pärast tihendamist ning see, kas algne sisu jäeti järgmisest päringust välja.
- **Eraldamine:** Märkige, milline alamülesanne käivitati eraldi agendis, seansis või liivakastis, milline piiratud kokkuvõte tagastati ning kas suur tööriistaväljund jäi emaagendi kontekstist välja.
- **Mälu ja RAG:** Salvestage allalaaditud dokumentide ID-d, mälestuste ID-d, skoorid, valitud ID-d ja tundliku teabe eemaldamise olek, mitte kogu hangitud teksti.
- **Ohutus ja privaatsus:** Eelistage tundlike promptide tekstide, tööriistaargumentide, tööriistade tulemuste või kasutaja mälestuste sisu asemel räside, ID-de, tokenivahemike ja poliitikasiltide kasutamist.

Eesmärk ei ole hoida rohkem konteksti. Eesmärk on jätta piisavalt tõendeid, et arendaja saaks aru, millist kontekstistrateegiat rakendati ja kas see muutis järgmist mudelipäringut soovitud viisil.

### Konteksti kujundamise näide

Oletame, et tahame, et tehisintellekti agent **"Broneeriks mulle reisi Pariisi."**

• Ainult promptide koostamisele tuginev lihtne agent võib vastata näiteks nii: **"Olgu, millal soovite Pariisi sõita??**". See töötles ainult teie otsest küsimust sel hetkel, kui kasutaja selle esitas.

• Konteksti kujundamise strateegiaid kasutav agent teeks palju rohkem. Enne vastamist võiks süsteem näiteks:

  ◦ **kontrollida teie kalendrit** sobivate kuupäevade leidmiseks (ja hankida reaalajas andmeid.).

 ◦ **meenutada varasemaid reisieelistusi** (pikaajalisest mälust,) näiteks teie eelistatud lennufirmat ja eelarvet või seda, kas eelistate otselende.

 ◦ **tuvastada saadaolevad tööriistad** lennu- ja hotellibroneeringute tegemiseks.

- Seejärel võiks vastus näiteks kõlada nii: „Tere, [Your Name]! näen, et olete oktoobri esimesel nädalal vaba. Kas otsin teile Pariisi otselende [Preferred Airline] teie tavapärase eelarve piires, [Budget]?“ See rikkalikum, konteksti arvestav vastus näitab konteksti kujundamise jõudu.

## Levinud kontekstivead

### Konteksti mürgitamine

**Mis see on:** Kui hallutsinatsioon (ehk LLM-i loodud vale teave) või viga satub konteksti ja sellele viidatakse korduvalt, võib agent hakata püüdlema võimatute eesmärkide poole või töötada välja mõttetuid strateegiaid.

**Mida teha:** Rakendage **konteksti valideerimine** ja **karantiini panemine.**. Valideerige teave enne selle lisamist pikaajalisse mällu. Võimaliku mürgitamise tuvastamisel alustage uut kontekstilõime, et vältida vale teabe levikut.

**Näide reisibroneeringust:** Teie agent hallutsineerib **otselennu väikesest kohalikust lennujaamast kaugesse rahvusvahelisse linna,** kuigi sealt ei välju tegelikult rahvusvahelisi lende. See olematu lennu teave salvestatakse konteksti. Hiljem, kui palute agendil broneering teha, üritab see ikka ja jälle leida pileteid sellele võimatule marsruudile ning teeb korduvalt vigu.

**Lahendus:** Rakendage etappi, mis **kontrollib lennu olemasolu ja marsruuti reaalajas API abil** _enne_ lennuandmete lisamist agendi aktiivsesse konteksti. Kui valideerimine ebaõnnestub, pannakse ekslik teave „karantiini“ ja seda enam ei kasutata.

### Konteksti hajutav mõju

**Mis see on:** Kui kontekst muutub nii mahukaks, et mudel keskendub treeningu käigus õpitu kasutamise asemel liiga palju kogunenud ajaloole, võib see kaasa tuua korduvaid või kasutuid tegevusi. Mudelid võivad hakata vigu tegema juba enne kontekstiakna täitumist.

**Mida teha:** Kasutage **konteksti kokkuvõtete tegemist.**. Tihendage kogunenud teave regulaarselt lühemateks kokkuvõteteks, säilitades olulised üksikasjad ja eemaldades korduva ajaloo. See aitab fookust „lähtestada“.

**Näide reisibroneeringust:** Olete pikka aega arutanud mitmesuguseid unistuste reisisihtkohti, sealhulgas kirjeldanud üksikasjalikult oma kahe aasta tagust seljakotireisi. Kui lõpuks palute agendil **"leida mulle odav lend** **järgmiseks kuuks,****,"** takerdub agent vanadesse ebaolulistesse üksikasjadesse ning küsib teie seljakotivarustuse või varasemate reisikavade kohta, jättes praeguse soovi tähelepanuta.

**Lahendus:** Pärast teatud arvu vestlusvoore või konteksti liigset suurenemist peaks agent **tegema vestluse kõige hiljutisemast ja asjakohasemast osast kokkuvõtte,** keskendudes teie praegustele reisikuupäevadele ja sihtkohale, ning kasutama järgmiseks LLM-i päringuks seda tihendatud kokkuvõtet, jättes vähem asjakohase varasema vestluse kõrvale.

### Konteksti segadus

**Mis see on:** Kui tarbetu kontekst, sageli liiga paljude saadaolevate tööriistade kujul, paneb mudeli andma halbu vastuseid või kasutama ebaolulisi tööriistu. Väiksemad mudelid on sellele eriti altid.

**Mida teha:** Rakendage **tööriistakomplekti haldamist** RAG-tehnikaid kasutades. Salvestage tööriistade kirjeldused vektorandmebaasi ja valige _ainult_ iga konkreetse ülesande jaoks kõige asjakohasemad tööriistad. Uuringud näitavad, et valitud tööriistade arvu tasub piirata vähem kui 30-ga.

**Näide reisibroneeringust:** Teie agendil on juurdepääs kümnetele tööriistadele: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, jne. Te küsite: **"Kuidas oleks kõige parem Pariisis ringi liikuda?"** Tööriistade suure hulga tõttu satub agent segadusse ja üritab kasutada `book_flight` _Pariisis_ või `rent_car` kuigi eelistate ühistransporti, sest tööriistade kirjeldused võivad kattuda või ei suuda agent lihtsalt parimat valikut eristada.

**Lahendus:** Kasutage **tööriistade kirjelduste puhul RAG-i.**. Kui küsite, kuidas Pariisis ringi liikuda, hangib süsteem dünaamiliselt _ainult_ kõige asjakohasemad tööriistad, näiteks `rent_car` või `public_transport_info` teie päringu põhjal, ning esitab LLM-ile keskendunud tööriistakomplekti.

### Kontekstikonflikt

**Mis see on:** Kui kontekstis leidub vastuolulist teavet, mis viib ebaühtlase arutluskäigu või halbade lõppvastusteni. See juhtub sageli siis, kui teave saabub järk-järgult ning varased, valed eeldused jäävad konteksti alles.

**Mida teha:** Kasutage **konteksti kärpimist** ja **kontekstist välja tõstmist.**. Kärpimine tähendab vananenud või vastuolulise teabe eemaldamist uute üksikasjade lisandumisel. Kontekstist välja tõstmine annab mudelile eraldi „mustandiploki“, kus teavet töödelda ilma põhikonteksti risustamata.

**Reisi broneerimise näide:** Annate alguses oma agendile teada, **"Soovin lennata turistiklassis."** Hiljem vestluse käigus muudate meelt ja ütlete, **"Tegelikult valime selle reisi jaoks äriklassi."** Kui mõlemad juhised jäävad konteksti, võib agent saada vastuolulisi otsingutulemusi või sattuda segadusse, kumba eelistust esikohale seada.

**Lahendus:** Rakendage **konteksti kärpimine**. Kui uus juhis on vana juhisega vastuolus, eemaldatakse vanem juhis kontekstist või kirjutatakse see seal selgesõnaliselt üle. Teise võimalusena saab agent kasutada **mustandiplokki** vastuoluliste eelistuste kooskõlastamiseks enne otsuse tegemist, tagades, et tema tegevust juhib ainult lõplik ja järjepidev juhis.

## Kas teil on konteksti kujundamise kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsioonitundidel ja saada vastused oma tehisintellekti agentidega seotud küsimustele.
## Eelmine õppetund

[Agentlikud protokollid](../11-agentic-protocols/README.md)

## Järgmine õppetund

[Tehisintellekti agentide mälu](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->