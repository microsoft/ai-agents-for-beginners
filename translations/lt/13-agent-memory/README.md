# Atmintis DI agentams 
[![Agento atmintis](../../../translated_images/lt/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Kalbant apie išskirtinius DI agentų kūrimo privalumus, dažniausiai aptariami du dalykai: gebėjimas iškviesti įrankius užduotims atlikti ir gebėjimas laikui bėgant tobulėti. Atmintis yra pagrindas kuriant savarankiškai tobulėjantį agentą, galintį užtikrinti geresnę naudotojų patirtį.

Šioje pamokoje aptarsime, kas yra DI agentų atmintis, kaip ją valdyti ir naudoti programoms tobulinti.

## Įvadas

Šioje pamokoje aptarsime:

• **DI agentų atminties supratimą**: Kas yra atmintis ir kodėl ji būtina agentams.

• **Atminties įdiegimą ir saugojimą**: Praktinius būdus, kaip suteikti DI agentams atminties galimybių, daugiausia dėmesio skiriant trumpalaikei ir ilgalaikei atminčiai.

• **Savarankišką DI agentų tobulėjimą**: Kaip atmintis leidžia agentams mokytis iš ankstesnių sąveikų ir laikui bėgant tobulėti.

## Galimi įgyvendinimo būdai

Šioje pamokoje pateikiamos dvi išsamios praktinės užrašinės:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Įgyvendinama atmintis naudojant Mem0 ir Azure AI Search su Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Įgyvendinama struktūruota atmintis naudojant Cognee: automatiškai kuriamas įterpiniais pagrįstas žinių grafas, jis vizualizuojamas ir atliekama išmanioji paieška

## Mokymosi tikslai

Baigę šią pamoką, mokėsite:

• **Atskirti įvairius DI agentų atminties tipus**, įskaitant darbinę, trumpalaikę ir ilgalaikę atmintį, taip pat specializuotas atmainas, pavyzdžiui, asmens ir epizodinę atmintį.

• **Įdiegti ir valdyti trumpalaikę bei ilgalaikę DI agentų atmintį** naudojant Microsoft Agent Framework ir tokius įrankius kaip Mem0, Cognee bei Whiteboard atmintis, taip pat integruojant Azure AI Search.

• **Suprasti savarankiškai tobulėjančių DI agentų principus** ir tai, kaip patikimos atminties valdymo sistemos prisideda prie nuolatinio mokymosi ir prisitaikymo.

## DI agentų atminties supratimas

Iš esmės, **DI agentų atmintis – tai mechanizmai, leidžiantys jiems išsaugoti ir prisiminti informaciją**. Tai gali būti konkreti pokalbio informacija, naudotojo nuostatos, ankstesni veiksmai ar net išmokti dėsningumai.

Neturėdamos atminties, DI programos dažnai yra be būsenos, todėl kiekviena sąveika prasideda nuo nulio. Dėl to naudotojo patirtis tampa pasikartojanti ir varginanti: agentas „pamiršta“ ankstesnį kontekstą ar nuostatas.

### Kodėl atmintis svarbi?

agento intelektas labai priklauso nuo gebėjimo prisiminti ir panaudoti ankstesnę informaciją. Atmintis leidžia agentams būti:

• **Reflektyviems**: Mokytis iš ankstesnių veiksmų ir jų rezultatų.

• **Interaktyviems**: Išlaikyti vykstančio pokalbio kontekstą.

• **Proaktyviems ir reaktyviems**: Numatyti poreikius arba tinkamai reaguoti remiantis ankstesniais duomenimis.

• **Autonomiškiems**: Veikti savarankiškiau, remiantis išsaugotomis žiniomis.

Atminties diegimo tikslas – padaryti agentus **patikimesnius ir pajėgesnius**.

### Atminties tipai

#### Darbinė atmintis

Įsivaizduokite ją kaip juodraštį, kurį agentas naudoja atlikdamas vieną užduotį ar vykdydamas vieną minčių eigą. Joje laikoma tiesiogiai kitam žingsniui atlikti reikalinga informacija.

DI agentų darbinėje atmintyje dažnai išsaugoma aktualiausia pokalbio informacija, net jei visa pokalbio istorija yra ilga arba sutrumpinta. Daugiausia dėmesio skiriama esminiams elementams, pavyzdžiui, reikalavimams, pasiūlymams, sprendimams ir veiksmams.

**Darbinės atminties pavyzdys**

Kelionių užsakymo agente darbinėje atmintyje gali būti išsaugotas dabartinis naudotojo prašymas, pavyzdžiui: „Noriu užsisakyti kelionę į Paryžių.“ Šis konkretus reikalavimas laikomas agento tiesioginiame kontekste ir padeda jam tęsti dabartinę sąveiką.

#### Trumpalaikė atmintis

Šio tipo atmintyje informacija išsaugoma vieno pokalbio ar seanso metu. Tai dabartinio pokalbio kontekstas, leidžiantis agentui remtis ankstesniais dialogo pasisakymais.

Ši [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK pavyzdžiuose atitinka `AgentSession`, sukurtą naudojant `agent.create_session()`. Seansas yra sistemoje integruota trumpalaikė atmintis: pakartotinai naudojant tą patį seansą, pokalbio kontekstas išlieka pasiekiamas, tačiau pasibaigus seansui arba iš naujo paleidus programą šis kontekstas neišsaugomas. Faktams ir nuostatoms, kurios turi išlikti tarp seansų, naudokite ilgalaikę atmintį, paprastai pagrįstą duomenų baze, vektorine rodykle ar kita nuolatine saugykla.

**Trumpalaikės atminties pavyzdys**

Jei naudotojas paklausia: „Kiek kainuotų skrydis į Paryžių?“, o tada pratęsia: „O kaip dėl nakvynės ten?“, trumpalaikė atmintis leidžia agentui suprasti, kad „ten“ reiškia „Paryžiuje“, nes tai tas pats pokalbis.

#### Ilgalaikė atmintis

Tai informacija, kuri išlieka per kelis pokalbius ar seansus. Ji leidžia agentams ilgą laiką prisiminti naudotojų nuostatas, ankstesnes sąveikas ar bendrąsias žinias. Tai svarbu personalizavimui.

**Ilgalaikės atminties pavyzdys**

Ilgalaikėje atmintyje gali būti išsaugota, kad „Benui patinka slidinėti ir užsiimti veikla lauke, jis mėgsta kavą su vaizdu į kalnus ir dėl ankstesnės traumos nori vengti sudėtingų slidinėjimo trasų“. Ši iš ankstesnių sąveikų gauta informacija turi įtakos rekomendacijoms per vėlesnius kelionių planavimo seansus, todėl jos būna itin suasmenintos.

#### Asmens atmintis

Šis specializuotas atminties tipas padeda agentui susikurti nuoseklią „asmenybę“ arba „vaidmenį“. Jis leidžia agentui prisiminti informaciją apie save ar jam skirtą vaidmenį, todėl sąveika tampa sklandesnė ir tikslingesnė.

**Asmens atminties pavyzdys**
Jei kelionių agentas sukurtas kaip „slidinėjimo ekspertas planuotojas“, asmens atmintis gali sustiprinti šį vaidmenį ir padėti jam atsakyti eksperto tonu bei remiantis eksperto žiniomis.

#### Darbo eiga/Epizodinė atmintis

Šioje atmintyje saugoma veiksmų, kuriuos agentas atlieka vykdydamas sudėtingą užduotį, seka, įskaitant sėkmes ir nesėkmes. Tai tarsi konkrečių „epizodų“ ar ankstesnės patirties prisiminimas, kad iš jų būtų galima pasimokyti.

**Epizodinės atminties pavyzdys**

Jei agentui nepavyko užsakyti konkretaus skrydžio, nes jame nebebuvo vietų, epizodinėje atmintyje galima užfiksuoti šią nesėkmę. Kitą kartą agentas galėtų pasiūlyti alternatyvius skrydžius arba geriau informuoti naudotoją apie problemą.

#### Esinių atmintis

Tai apima konkrečių esinių išskyrimą ir įsiminimą (pavyzdžiui, žmonių, vietų ar daiktų,) taip pat pokalbiuose aptartų įvykių. Taip agentas susidaro struktūruotą supratimą apie svarbiausius aptartus elementus.

**Esinių atminties pavyzdys**

Iš pokalbio apie ankstesnę kelionę agentas gali išskirti esinius „Paryžius“, „Eifelio bokštas“ ir „vakarienė restorane „Le Chat Noir““. Vėliau agentas gali prisiminti „Le Chat Noir“ ir pasiūlyti iš naujo užsakyti ten staliuką.

#### Struktūruota RAG (Papildytoji generacija, paremta paieška)

Nors RAG yra platesnio pobūdžio metodas, „Struktūruota RAG“ išskiriama kaip galinga atminties technologija. Ji iš įvairių šaltinių ištraukia išsamią struktūruotą informaciją (pokalbius, el. laiškus, vaizdus) ir naudoja ją atsakymų tikslumui, išsamumui bei greičiui pagerinti. Skirtingai nuo klasikinės RAG, kuri remiasi vien semantiniu panašumu, struktūruota RAG išnaudoja vidinę informacijos struktūrą.

**Struktūruotos RAG pavyzdys**

Užuot tik ieškojusi raktinių žodžių atitikmenų, struktūruota RAG galėtų iš el. laiško išanalizuoti skrydžio duomenis (kelionės tikslą, datą, laiką, oro linijų bendrovę) ir išsaugoti juos struktūruotu būdu. Taip galima tiksliai paklausti: „Kokį skrydį į Paryžių užsisakiau antradienį?“

## Atminties įdiegimas ir saugojimas

DI agentų atminties įdiegimas apima nuoseklų procesą, kurį sudaro **atminties valdymas**, įskaitant informacijos generavimą, saugojimą, gavimą, integravimą, atnaujinimą ir net „pamiršimą“ (arba ištrynimą) Informacijos gavimas yra ypač svarbus šio proceso aspektas.

### Specializuoti atminties įrankiai

#### Mem0

Vienas iš būdų saugoti ir valdyti agento atmintį – naudoti specializuotus įrankius, pavyzdžiui, Mem0. Mem0 veikia kaip nuolatinės atminties sluoksnis: jis leidžia agentams prisiminti aktualias sąveikas, išsaugoti naudotojų nuostatas ir faktinį kontekstą, taip pat ilgainiui mokytis iš sėkmių ir nesėkmių. Taip agentai be būsenos paverčiami agentais su būsena.

Tai veikia naudojant **dviejų etapų atminties procesą: ištraukimą ir atnaujinimą**. Pirmiausia agento gijoje esantys pranešimai siunčiami Mem0 tarnybai, kuri naudoja didelį kalbos modelį (DKM) pokalbio istorijai apibendrinti ir naujiems prisiminimams išgauti. Tada DKM valdomame atnaujinimo etape nusprendžiama, ar šiuos prisiminimus pridėti, keisti, ar ištrinti. Jie saugomi mišrioje duomenų saugykloje, kurioje gali būti vektorinės, grafinės ir raktų bei reikšmių duomenų bazės. Sistema taip pat palaiko įvairius atminties tipus ir gali naudoti grafo atmintį esinių ryšiams valdyti.

#### Cognee

Kitas galingas būdas – naudoti **Cognee**, atvirojo kodo semantinę DI agentų atmintį, kuri struktūruotus ir nestruktūruotus duomenis paverčia įterpiniais pagrįstais, pagal užklausas pasiekiamais žinių grafais. Cognee naudoja **dviejų saugyklų architektūrą** kurioje vektorių panašumo paieška derinama su grafo ryšiais. Taip agentai gali suprasti ne tik tai, kokia informacija panaši, bet ir kaip sąvokos susijusios tarpusavyje.

Ji ypač gerai tinka **mišriajai paieškai** kurioje derinamas vektorių panašumas, grafo struktūra ir DKM samprotavimas – nuo neapdorotų teksto dalių paieškos iki klausimų ir atsakymų, atsižvelgiant į grafą. Sistema palaiko **nuolat kintančią atmintį** kuri vystosi ir plečiasi, tačiau išlieka pasiekiama kaip vienas susietas grafas, palaikantis tiek trumpalaikį seanso kontekstą, tiek ilgalaikę nuolatinę atmintį.

Cognee praktinės užrašinės vadovėlyje ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) parodoma, kaip sukurti šį vientisą atminties sluoksnį. Pateikiami praktiniai pavyzdžiai, kaip įtraukti įvairius duomenų šaltinius, vizualizuoti žinių grafą ir vykdyti paiešką naudojant skirtingas strategijas, pritaikytas konkretiems agentų poreikiams.

### Atminties saugojimas naudojant RAG

Be specializuotų atminties įrankių, tokių kaip Mem0, galite naudoti patikimas paieškos paslaugas, pavyzdžiui, **Azure AI Search kaip atminties saugojimo ir gavimo posistemę**, ypač struktūruotai RAG.

Taip agento atsakymus galite pagrįsti savo duomenimis ir užtikrinti, kad jie būtų aktualesni bei tikslesni. Azure AI Search galima naudoti konkrečiam naudotojui skirtoms kelionių atmintims, produktų katalogams ar bet kokioms kitoms konkrečios srities žinioms saugoti.

Azure AI Search palaiko tokias galimybes kaip **struktūruota RAG**, kuri puikiai tinka išsamiai struktūruotai informacijai iš didelių duomenų rinkinių, pavyzdžiui, pokalbių istorijų, el. laiškų ar net vaizdų, išgauti ir rasti. Palyginti su tradiciniais teksto skaidymo į dalis ir įterpinių metodais, tai užtikrina „antžmogišką tikslumą ir išsamumą“.

## Savarankiškas DI agentų tobulėjimas

Dažnas savarankiškai tobulėjančių agentų kūrimo būdas – įtraukti **"žinių agentą"**. Šis atskiras agentas stebi pagrindinį naudotojo ir pagrindinio agento pokalbį. Jo paskirtis:

1. **Nustatyti vertingą informaciją**: Nuspręsti, ar kurią nors pokalbio dalį verta išsaugoti kaip bendrąsias žinias arba konkrečią naudotojo nuostatą.

2. **Ištraukti ir apibendrinti**: Iš pokalbio išskirti esminę pamoką arba nuostatą.

3. **Išsaugoti žinių bazėje**: Išsaugoti išgautą informaciją, dažnai vektorių duomenų bazėje, kad vėliau ją būtų galima rasti.

4. **Papildyti būsimas užklausas**: Kai naudotojas pateikia naują užklausą, žinių agentas suranda aktualią išsaugotą informaciją ir prideda ją prie naudotojo raginimo, taip pateikdamas pagrindiniam agentui svarbų kontekstą (panašiai kaip RAG atveju).

### Atminties optimizavimas

• **Delsos valdymas**: Kad naudotojo sąveika nesulėtėtų, iš pradžių galima naudoti pigesnį ir greitesnį modelį, kuris greitai patikrintų, ar informaciją verta saugoti arba rasti; sudėtingesnį ištraukimo/ir gavimo procesą vykdyti tik tada, kai jo reikia.

• **Žinių bazės priežiūra**: Augant žinių bazei, rečiau naudojamą informaciją galima perkelti į „šaltąją saugyklą“ ir taip valdyti išlaidas.

## Turite daugiau klausimų apie agentų atmintį?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijose bei gaukite atsakymus į klausimus apie DI agentus.
## Ankstesnė pamoka

[DI agentų konteksto inžinerija](../12-context-engineering/README.md)

## Kita pamoka

[Microsoft Agent Framework apžvalga](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->