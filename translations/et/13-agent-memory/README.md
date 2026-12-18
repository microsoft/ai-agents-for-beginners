# Mälu tehisintellekti agentidele 
[![Agendi mälu](../../../translated_images/et/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Tehisintellekti agentide loomise ainulaadsetest eelistest rääkides mainitakse peamiselt kahte asja: võimalust kutsuda ülesannete täitmiseks tööriistu ja võimet aja jooksul täiustuda. Mälu on aluseks ennast täiustavate agentide loomisele, et pakkuda kasutajatele paremaid kogemusi.

Selles õppetunnis vaatleme, mida mälu tehisintellekti agentide jaoks tähendab ning kuidas seda hallata ja rakenduste hüvanguks kasutada.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

• **Tehisintellekti agendi mälu mõistmine**: Mis on mälu ja miks see on agentide jaoks hädavajalik.

• **Mälu rakendamine ja salvestamine**: Praktilised viisid tehisintellekti agentidele mälufunktsioonide lisamiseks, keskendudes lühi- ja pikaajalisele mälule.

• **Tehisintellekti agentide ennast täiustama panemine**: Kuidas mälu võimaldab agentidel varasematest suhtlustest õppida ja aja jooksul täiustuda.

## Saadaolevad teostused

See õppetund sisaldab kahte põhjalikku märkmikuõpetust:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Rakendab mälu, kasutades Mem0 ja Azure AI Searchi koos Microsoft Agent Frameworkiga

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Rakendab struktureeritud mälu Cognee abil, luues automaatselt manustel põhineva teadmistegraafi, visualiseerides graafi ja võimaldades nutikat teabeotsingut

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

• **eristada tehisintellekti agendi mälu eri tüüpe**, sealhulgas töömälu, lühi- ja pikaajalist mälu ning erivorme, näiteks persooni- ja episoodilist mälu.

• **rakendada ja hallata tehisintellekti agentide lühi- ja pikaajalist mälu** Microsoft Agent Frameworki abil, kasutades selliseid tööriistu nagu Mem0, Cognee ja Whiteboardi mälu ning integreerides need Azure AI Searchiga.

• **mõista ennast täiustavate tehisintellekti agentide aluseks olevaid põhimõtteid** ning seda, kuidas töökindlad mäluhaldussüsteemid toetavad pidevat õppimist ja kohanemist.

## Tehisintellekti agendi mälu mõistmine

Põhimõtteliselt **tähendab tehisintellekti agentide mälu mehhanisme, mis võimaldavad neil teavet säilitada ja meelde tuletada**. See teave võib hõlmata vestluse üksikasju, kasutaja eelistusi, varasemaid toiminguid või isegi õpitud mustreid.

Ilma mäluta on tehisintellekti rakendused sageli olekuta, mis tähendab, et iga suhtlus algab nullist. Tulemuseks on korduv ja frustreeriv kasutajakogemus, kus agent „unustab” varasema konteksti või eelistused.

### Miks on mälu oluline?

agendi nutikus sõltub suuresti tema võimest varasemat teavet meelde tuletada ja kasutada. Mälu muudab agendid järgmiseks:

• **Analüütilised**: Õpivad varasematest toimingutest ja tulemustest.

• **Interaktiivsed**: Säilitavad käimasoleva vestluse konteksti.

• **Ennetavad ja reageerivad**: Ennetavad vajadusi või reageerivad ajalooliste andmete põhjal asjakohaselt.

• **Autonoomsed**: Tegutsevad iseseisvamalt, kasutades talletatud teadmisi.

Mälu rakendamise eesmärk on muuta agendid **usaldusväärsemaks ja võimekamaks**.

### Mälu tüübid

#### Töömälu

Mõelge sellest kui märkmepaberist, mida agent kasutab ühe käimasoleva ülesande või mõtteprotsessi käigus. See sisaldab vahetut teavet, mida on vaja järgmise sammu arvutamiseks.

Tehisintellekti agentide töömälu talletab sageli vestlusest kõige asjakohasema teabe, isegi kui kogu vestlusajalugu on pikk või kärbitud. See keskendub oluliste elementide, näiteks nõuete, ettepanekute, otsuste ja toimingute eraldamisele.

**Töömälu näide**

Reisi broneeriv agent võib töömälu abil talletada kasutaja praeguse soovi, näiteks „Soovin broneerida reisi Pariisi”. See konkreetne nõue hoitakse agendi vahetus kontekstis, et suunata käimasolevat suhtlust.

#### Lühiajaline mälu

Seda tüüpi mälu säilitab teavet ühe vestluse või seansi vältel. See on praeguse vestluse kontekst, mis võimaldab agendil dialoogi varasematele voorudele viidata.

Näidetes, mis on mõeldud [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Pythoni SDK jaoks, vastab see `AgentSession`-le, mis luuakse `agent.create_session()`-ga. Seanss on raamistiku sisseehitatud lühiajaline mälu: sama seansi taaskasutamisel hoiab see vestluse konteksti kättesaadavana, kuid seansi lõppedes või rakenduse taaskäivitamisel seda konteksti ei säilitata. Kasutage pikaajalist mälu faktide ja eelistuste jaoks, mis peavad seansside vahel alles jääma; tavaliselt talletatakse need andmebaasis, vektorindeksis või muus püsivas andmehoidlas.

**Lühiajalise mälu näide**

Kui kasutaja küsib „Kui palju maksaks lend Pariisi?” ja jätkab seejärel küsimusega „Aga majutus seal?”, tagab lühiajaline mälu, et agent mõistab, et „seal” viitab samas vestluses Pariisile.

#### Pikaajaline mälu

See on teave, mis säilib mitme vestluse või seansi jooksul. See võimaldab agentidel pikema aja jooksul kasutajate eelistusi, varasemat suhtlust või üldteadmisi meeles pidada. See on isikupärastamise jaoks oluline.

**Pikaajalise mälu näide**

Pikaajaline mälu võib talletada, et „Benile meeldib suusatamine ja vabas õhus tegutsemine, ta eelistab mäevaatega kohvi juua ning soovib varasema vigastuse tõttu vältida edasijõudnutele mõeldud suusaradu”. Varasemast suhtlusest õpitud teave mõjutab tulevaste reiside planeerimisel antavaid soovitusi ja muudab need väga isikupäraseks.

#### Persoonimälu

See eriline mälutüüp aitab agendil kujundada järjepidevat „isiksust” või „persoonat”. See võimaldab agendil iseenda või talle määratud rolli kohta üksikasju meeles pidada ning muudab suhtluse sujuvamaks ja sihipärasemaks.

**Persoonimälu näide**
Kui reisiagent on loodud „suusatamise eksperdist planeerijaks”, võib persoonimälu seda rolli tugevdada ning suunata vastuseid nii, et need vastaksid eksperdi toonile ja teadmistele.

#### Töövoo/episoodiline mälu

See mälu talletab keeruka ülesande täitmisel agendi läbitud sammude jada, sealhulgas õnnestumised ja ebaõnnestumised. See sarnaneb konkreetsete „episoodide” või varasemate kogemuste meelespidamisega, et neist õppida.

**Episoodilise mälu näide**

Kui agent üritas broneerida kindlat lendu, kuid see ei õnnestunud kohtade puudumise tõttu, võib episoodiline mälu selle ebaõnnestumise talletada. Järgmisel katsel saab agent proovida teisi lende või teavitada kasutajat probleemist teadlikumalt.

#### Olemimälu

See hõlmab konkreetsete olemite eraldamist ja meelespidamist (näiteks inimeste, kohtade või asjade) ning vestlustes mainitud sündmuste puhul. See võimaldab agendil kujundada käsitletud põhielementidest struktureeritud arusaama.

**Olemimälu näide**

Varasemat reisi käsitlevast vestlusest võib agent eraldada olemid „Pariis”, „Eiffeli torn” ja „õhtusöök restoranis Le Chat Noir”. Tulevases vestluses võib agent „Le Chat Noiri” meelde tuletada ja pakkuda sinna uut broneeringut.

#### Struktureeritud RAG (otsinguga täiendatud genereerimine)

Kuigi RAG on laiem tehnika, tuuakse „struktureeritud RAG” esile võimsa mälutehnoloogiana. See eraldab eri allikatest tihedat struktureeritud teavet (vestlustest, e-kirjadest ja piltidelt) ning kasutab seda vastuste täpsuse, teabe leidmise ja kiiruse parandamiseks. Erinevalt klassikalisest RAG-ist, mis toetub ainult semantilisele sarnasusele, kasutab struktureeritud RAG teabe sisemist struktuuri.

**Struktureeritud RAG-i näide**

Selle asemel et sobitada ainult märksõnu, võib struktureeritud RAG eraldada lennu üksikasjad (sihtkoha, kuupäeva, kellaaja ja lennufirma) e-kirjast ning salvestada need struktureeritud kujul. Nii saab esitada täpseid päringuid, näiteks „Millise lennu ma teisipäeval Pariisi broneerisin?”

## Mälu rakendamine ja salvestamine

Mälu rakendamine tehisintellekti agentide jaoks hõlmab süstemaatilist protsessi, mille käigus toimub **mälu haldamine**, sealhulgas teabe loomine, salvestamine, hankimine, integreerimine, uuendamine ja isegi „unustamine” (või kustutamine) Teave. Eriti oluline osa sellest on teabe hankimine.

### Spetsiaalsed mälutööriistad

#### Mem0

Üks viis agendi mälu salvestamiseks ja haldamiseks on kasutada spetsiaalseid tööriistu, näiteks Mem0. Mem0 toimib püsiva mälukihina, võimaldades agentidel asjakohaseid suhtlusi meelde tuletada, kasutajate eelistusi ja faktipõhist konteksti salvestada ning aja jooksul õnnestumistest ja ebaõnnestumistest õppida. Eesmärk on muuta olekuta agendid olekuga agentideks.

See toimib **kaheetapilise mälutöövoo abil: eraldamine ja uuendamine**. Kõigepealt saadetakse agendi vestluslõime lisatud sõnumid Mem0 teenusele, mis kasutab suurt keelemudelit (LLM) vestlusajaloo kokkuvõtte tegemiseks ja uute mälestuste eraldamiseks. Seejärel otsustab LLM-il põhinev uuendusetapp, kas need mälestused lisada, muuta või kustutada, ning salvestab need hübriidsesse andmehoidlasse, mis võib sisaldada vektor-, graafi- ja võtme-väärtuse andmebaase. Süsteem toetab ka eri tüüpi mälu ning saab olemitevaheliste seoste haldamiseks kasutada graafimälu.

#### Cognee

Teine võimas lähenemisviis on kasutada **Cogneed**, avatud lähtekoodiga semantilist mälu tehisintellekti agentidele, mis teisendab struktureeritud ja struktureerimata andmed manustel põhinevateks päringutega kasutatavateks teadmistegraafideks. Cognee kasutab **kahe andmehoidlaga arhitektuuri** mis ühendab vektorite sarnasuse otsingu graafiseostega. Nii saavad agendid mõista mitte ainult seda, milline teave on sarnane, vaid ka seda, kuidas mõisted omavahel seotud on.

See paistab silma **hübriidse teabeotsingu** poolest, mis ühendab vektorite sarnasuse, graafi struktuuri ja LLM-i arutlusvõime, alates toorete andmelõikude otsimisest kuni graafiteadliku küsimustele vastamiseni. Süsteem säilitab **arenevat mälu** mis kasvab ja areneb, jäädes samal ajal ühe ühendatud graafina päringutega kasutatavaks ning toetades nii seansi lühiajalist konteksti kui ka püsivat pikaajalist mälu.

Cognee märkmikuõpetus ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) näitab selle ühtse mälukihi loomist ning sisaldab praktilisi näiteid eri andmeallikate sissetoomise, teadmistegraafi visualiseerimise ja konkreetsetele agendivajadustele kohandatud eri otsingustrateegiatega päringute tegemise kohta.

### Mälu salvestamine RAG-i abil

Lisaks spetsiaalsetele mälutööriistadele, nagu Mem0, saate kasutada töökindlaid otsinguteenuseid, näiteks **Azure AI Searchi mälestuste salvestamise ja hankimise taustsüsteemina**, eriti struktureeritud RAG-i jaoks.

See võimaldab siduda agendi vastused teie enda andmetega ning tagada asjakohasemad ja täpsemad vastused. Azure AI Searchi abil saab salvestada kasutajapõhiseid reisimälestusi, tootekatalooge või muid valdkonnapõhiseid teadmisi.

Azure AI Search toetab selliseid võimalusi nagu **struktureeritud RAG**, mis paistab silma tiheda struktureeritud teabe eraldamise ja hankimisega suurtest andmekogumitest, näiteks vestlusajaloost, e-kirjadest või isegi piltidelt. Võrreldes tavapäraste teksti tükeldamise ja manustamise meetoditega tagab see „üliinimliku täpsuse ja teabe leidmise võime”.

## Tehisintellekti agentide ennast täiustama panemine

Ennast täiustavate agentide levinud lahenduses lisatakse süsteemi **"teadmisteagent"**. See eraldi agent jälgib peamist vestlust kasutaja ja põhiagendi vahel. Selle ülesanded on järgmised:

1. **Väärtusliku teabe tuvastamine**: Otsustada, kas mõni vestluse osa tasub salvestada üldteadmisena või konkreetse kasutaja eelistusena.

2. **Eraldamine ja kokkuvõtte tegemine**: Vestlusest olulise õpitu või eelistuse kokkuvõtlik sõnastamine.

3. **Teadmistebaasi salvestamine**: Eraldatud teabe püsiv salvestamine, sageli vektorandmebaasi, et seda saaks hiljem hankida.

4. **Tulevaste päringute täiendamine**: Kui kasutaja esitab uue päringu, hangib teadmisteagent asjakohase talletatud teabe ja lisab selle kasutaja viibale, pakkudes põhiagendile olulist konteksti (sarnaselt RAG-iga).

### Mälu optimeerimine

• **Viivituse haldamine**: Kasutajasuhtluse aeglustamise vältimiseks saab esmalt kasutada odavamat ja kiiremat mudelit, et kiiresti kontrollida, kas teave tasub salvestada või hankida, ning keerukama eraldamise/ja hankimise käivitada ainult vajaduse korral.

• **Teadmistebaasi hooldus**: Kasvava teadmistebaasi puhul saab kulude haldamiseks harvemini kasutatava teabe viia „külmsalvestusse”.

## Kas teil on agendi mälu kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentide küsimustele.
## Eelmine õppetund

[Konteksti kujundamine tehisintellekti agentidele](../12-context-engineering/README.md)

## Järgmine õppetund

[Microsoft Agent Frameworki uurimine](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->