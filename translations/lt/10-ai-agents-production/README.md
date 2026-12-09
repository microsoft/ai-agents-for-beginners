# DI agentai gamybinėje aplinkoje: stebimumas ir vertinimas

[![DI agentai gamybinėje aplinkoje](../../../translated_images/lt/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

DI agentams iš eksperimentinių prototipų virstant realaus pasaulio taikomosiomis programomis, tampa svarbu suprasti jų elgseną, stebėti našumą ir sistemingai vertinti jų rezultatus.

## Mokymosi tikslai

Baigę šią pamoką, žinosite ir suprasite:
- pagrindines agentų stebimumo ir vertinimo sąvokas
- būdus, kaip pagerinti agentų našumą, sumažinti išlaidas ir padidinti veiksmingumą
- ką ir kaip sistemingai vertinti savo DI agentuose
- kaip kontroliuoti išlaidas diegiant DI agentus gamybinėje aplinkoje
- kaip instrumentuoti naudojant Microsoft Agent Framework sukurtus agentus

Tikslas – suteikti jums žinių, padėsiančių „juodosios dėžės“ tipo agentus paversti skaidriomis, valdomomis ir patikimomis sistemomis.

_**Pastaba:** Svarbu diegti saugius ir patikimus DI agentus. Taip pat peržiūrėkite pamoką [Patikimų DI agentų kūrimas](../06-building-trustworthy-agents/README.md)._

## Pėdsakai ir intervalai

Stebimumo įrankiai, tokie kaip [Langfuse](https://langfuse.com/) arba [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), agentų vykdymus paprastai vaizduoja kaip pėdsakus ir intervalus.

- **Pėdsakas** vaizduoja visą agento užduotį nuo pradžios iki pabaigos (pavyzdžiui, naudotojo užklausos apdorojimą).
- **Intervalai** – tai atskiri pėdsako veiksmai (pavyzdžiui, kalbos modelio iškvietimas arba duomenų gavimas).

![Pėdsako medis Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Be stebimumo DI agentas gali atrodyti kaip „juodoji dėžė“ – jo vidinė būsena ir samprotavimas yra nepermatomi, todėl sunku diagnozuoti problemas ar optimizuoti našumą. Stebimumas agentus paverčia „stiklinėmis dėžėmis“ ir užtikrina skaidrumą, kuris būtinas norint kurti pasitikėjimą ir užtikrinti, kad jie veiktų taip, kaip numatyta. 

## Kodėl stebimumas svarbus gamybinėje aplinkoje

DI agentų perkėlimas į gamybinę aplinką kelia naujų iššūkių ir reikalavimų. Stebimumas nebėra vien „pageidautina galimybė“ – tai itin svarbi funkcija:

*   **Derinimas ir pagrindinės priežasties analizė**: kai agentas sugenda arba pateikia netikėtą rezultatą, stebimumo įrankiai suteikia pėdsakus, kurių reikia klaidos šaltiniui nustatyti. Tai ypač svarbu sudėtingiems agentams, kuriuose gali būti naudojami keli LLM iškvietimai, įrankių sąveikos ir sąlyginė logika.
*   **Delsos ir išlaidų valdymas**: DI agentai dažnai priklauso nuo LLM ir kitų išorinių API, už kurių naudojimą mokama pagal žetonų skaičių arba iškvietimų skaičių. Stebimumas leidžia tiksliai sekti šiuos iškvietimus ir padeda nustatyti pernelyg lėtas arba brangias operacijas. Taip komandos gali optimizuoti raginimus, pasirinkti efektyvesnius modelius arba pertvarkyti darbo eigas, kad galėtų valdyti veiklos išlaidas ir užtikrinti gerą naudotojo patirtį.
*   **Pasitikėjimas, sauga ir atitiktis**: daugelyje taikomųjų programų svarbu užtikrinti, kad agentai elgtųsi saugiai ir etiškai. Stebimumas pateikia agento veiksmų ir sprendimų audito seką. Ją galima naudoti problemoms, tokioms kaip raginimų injekcija, žalingo turinio generavimas ar netinkamas asmens identifikavimo duomenų (PII) tvarkymas, aptikti ir sušvelninti. Pavyzdžiui, galite peržiūrėti pėdsakus ir suprasti, kodėl agentas pateikė tam tikrą atsakymą arba panaudojo konkretų įrankį.
*   **Nuolatinio tobulinimo ciklai**: stebimumo duomenys yra iteracinio kūrimo proceso pagrindas. Stebėdamos, kaip agentai veikia realiame pasaulyje, komandos gali nustatyti tobulintinas sritis, rinkti duomenis modeliams tikslinti ir patikrinti pakeitimų poveikį. Taip sukuriamas grįžtamojo ryšio ciklas, kuriame internetinio vertinimo metu gautos gamybinės įžvalgos padeda atlikti eksperimentus ir patobulinimus neprisijungus, todėl agentų našumas nuolat gerėja.

## Pagrindiniai stebimi rodikliai

Norint stebėti ir suprasti agento elgseną, reikėtų sekti įvairius rodiklius ir signalus. Konkretūs rodikliai gali priklausyti nuo agento paskirties, tačiau kai kurie jų yra visuotinai svarbūs.

Štai keletas dažniausiai stebimumo įrankių stebimų rodiklių:

**Delsa:** Kaip greitai atsako agentas? Ilgas laukimo laikas neigiamai veikia naudotojo patirtį. Turėtumėte matuoti užduočių ir atskirų veiksmų delsą, sekdami agento vykdymus. Pavyzdžiui, agentą, kuriam reikia 20 sekundžių visiems modelio iškvietimams atlikti, galima paspartinti naudojant greitesnį modelį arba vykdant modelio iškvietimus lygiagrečiai.

**Išlaidos:** Kiek kainuoja vienas agento vykdymas? DI agentai priklauso nuo LLM iškvietimų, už kuriuos mokama pagal žetonų skaičių, arba išorinių API. Dažnas įrankių naudojimas ar daugybė raginimų gali greitai padidinti išlaidas. Pavyzdžiui, jei agentas LLM iškviečia penkis kartus, kad kokybė pagerėtų nežymiai, turite įvertinti, ar tokios išlaidos pagrįstos, ar galėtumėte sumažinti iškvietimų skaičių arba naudoti pigesnį modelį. Stebėjimas realiuoju laiku taip pat gali padėti aptikti netikėtus šuolius (pvz., klaidas, dėl kurių pernelyg dažnai iškviečiama API).

**Užklausų klaidos:** Kiek užklausų agentas apdorojo nesėkmingai? Tai gali būti API klaidos arba nesėkmingi įrankių iškvietimai. Kad agentas būtų atsparesnis tokioms problemoms gamybinėje aplinkoje, galite nustatyti atsarginius variantus arba pakartotinius bandymus. Pavyzdžiui, jei LLM teikėjas A neveikia, kaip atsarginį variantą pasirenkate LLM teikėją B.

**Naudotojų atsiliepimai:** Tiesioginio naudotojų vertinimo įgyvendinimas suteikia vertingų įžvalgų. Tai gali būti aiškūs įvertinimai (👍patinka/👎nepatinka, ⭐1–5 žvaigždutės) arba tekstiniai komentarai. Nuolat gaunami neigiami atsiliepimai turėtų jus įspėti, nes tai rodo, kad agentas veikia ne taip, kaip tikimasi. 

**Netiesioginiai naudotojų atsiliepimai:** Naudotojų elgsena suteikia netiesioginių atsiliepimų net ir nepateikus aiškaus įvertinimo. Tai gali būti iškart performuluotas klausimas, pakartotinės užklausos arba mygtuko „Bandyti dar kartą“ paspaudimas. Pavyzdžiui, jei pastebite, kad naudotojai nuolat užduoda tą patį klausimą, tai rodo, jog agentas veikia ne taip, kaip tikimasi.

**Tikslumas:** Kaip dažnai agentas pateikia teisingus arba pageidaujamus rezultatus? Tikslumo apibrėžimai skiriasi (pvz., problemų sprendimo teisingumas, informacijos gavimo tikslumas, naudotojų pasitenkinimas). Pirmiausia reikia apibrėžti, ką jūsų agentui reiškia sėkmė. Tikslumą galite sekti naudodami automatines patikras, vertinimo balus arba užduočių atlikimo žymas. Pavyzdžiui, pažymėdami pėdsakus kaip „sėkmingi“ arba „nesėkmingi“. 

**Automatinio vertinimo rodikliai:** Taip pat galite nustatyti automatinius vertinimus. Pavyzdžiui, galite naudoti LLM agento rezultatui įvertinti, nustatydami, ar jis naudingas, tikslus ir pan. Taip pat yra keletas atvirojo kodo bibliotekų, padedančių įvertinti įvairius agento aspektus. Pavyzdžiui, [RAGAS](https://docs.ragas.io/) RAG agentams arba [LLM Guard](https://github.com/protectai/llm-guard) žalingai kalbai ar raginimų injekcijai aptikti. 

Praktikoje šių rodiklių derinys geriausiai parodo DI agento būklę. Šio skyriaus [pavyzdiniame užrašų sąsiuvinyje](./code_samples/10-expense_claim-demo.ipynb) parodysime, kaip šie rodikliai atrodo realiuose pavyzdžiuose, tačiau pirmiausia išsiaiškinsime, kaip atrodo įprasta vertinimo eiga.

## Instrumentuokite savo agentą

Norėdami rinkti sekimo duomenis, turėsite instrumentuoti savo kodą. Tikslas – instrumentuoti agento kodą taip, kad jis generuotų pėdsakus ir rodiklius, kuriuos stebimumo platforma gali užfiksuoti, apdoroti ir vizualizuoti.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tapo LLM stebimumo pramonės standartu. Jame pateikiama API, SDK ir įrankių rinkinio, skirto telemetrijos duomenims generuoti, rinkti ir eksportuoti. 

Yra daug instrumentavimo bibliotekų, kurios apgaubia esamas agentų sistemas ir palengvina OpenTelemetry intervalų eksportavimą į stebimumo įrankį. Microsoft Agent Framework turi integruotą OpenTelemetry palaikymą. Toliau pateikiamas MAF agento instrumentavimo pavyzdys:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Šio skyriaus [pavyzdiniame užrašų sąsiuvinyje](./code_samples/10-expense_claim-demo.ipynb) bus parodyta, kaip instrumentuoti MAF agentą.

**Rankinis intervalų kūrimas:** Instrumentavimo bibliotekos suteikia gerą pagrindą, tačiau dažnai prireikia išsamesnės ar tinkintos informacijos. Galite rankiniu būdu kurti intervalus ir įtraukti tinkintą programos logiką. Dar svarbiau, kad jos gali papildyti automatiškai arba rankiniu būdu sukurtus intervalus tinkintais atributais (dar vadinamais žymomis arba metaduomenimis). Šie atributai gali apimti konkrečios verslo srities duomenis, tarpinius skaičiavimus arba bet kokį derinant ar analizuojant naudingą kontekstą, pavyzdžiui, `user_id`, `session_id` arba `model_version`.

Rankinio pėdsakų ir intervalų kūrimo pavyzdys naudojant [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentų vertinimas

Stebimumas suteikia rodiklius, o vertinimas – tai duomenų analizavimo (ir bandymų atlikimo) procesas, padedantis nustatyti, kaip gerai veikia DI agentas ir kaip jį galima patobulinti. Kitaip tariant, kai jau turite pėdsakus ir rodiklius, kaip juos panaudosite agentui įvertinti ir sprendimams priimti? 

Reguliarus vertinimas svarbus, nes DI agentų elgsena dažnai yra nedeterministinė ir laikui bėgant gali keistis (dėl naujinimų arba kintančios modelio elgsenos) – nevertindami nežinotumėte, ar jūsų „išmanusis agentas“ iš tikrųjų gerai atlieka savo darbą, ar jo veikimas pablogėjo.

DI agentai vertinami dviem būdais: **vertinimu internetu** ir **vertinimu neprisijungus**. Abu būdai vertingi ir papildo vienas kitą. Paprastai pradedame nuo vertinimo neprisijungus, nes tai yra būtiniausias žingsnis prieš diegiant bet kurį agentą.

### Vertinimas neprisijungus

![Duomenų rinkinio elementai Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Tai reiškia agento vertinimą kontroliuojamoje aplinkoje, paprastai naudojant testavimo duomenų rinkinius, o ne realias naudotojų užklausas. Naudojami parengti duomenų rinkiniai, kuriuose žinomi tikėtini rezultatai arba teisinga elgsena, ir agentas išbandomas su šiais duomenimis. 

Pavyzdžiui, jei sukūrėte tekstinių matematinių uždavinių sprendimo agentą, galite turėti [testavimo duomenų rinkinį](https://huggingface.co/datasets/openai/gsm8k) su 100 uždavinių ir žinomais atsakymais. Vertinimas neprisijungus dažnai atliekamas kūrimo metu (ir gali būti CI/CD procesų dalis), siekiant patikrinti patobulinimus arba apsisaugoti nuo veikimo pablogėjimo. Privalumas tas, kad šį vertinimą **galima pakartoti ir gauti aiškius tikslumo rodiklius, nes turite etaloninius atsakymus**. Taip pat galite imituoti naudotojų užklausas ir palyginti agento atsakymus su idealiais atsakymais arba naudoti anksčiau aprašytus automatinius rodiklius. 

Pagrindinis vertinimo neprisijungus iššūkis – užtikrinti, kad testavimo duomenų rinkinys būtų išsamus ir aktualus: agentas gali gerai veikti su nekintančiu testavimo rinkiniu, bet gamybinėje aplinkoje susidurti su visai kitokiomis užklausomis. Todėl turėtumėte atnaujinti testavimo rinkinius naujais kraštiniais atvejais ir pavyzdžiais, atspindinčiais realaus pasaulio scenarijus​. Naudinga derinti nedidelius „dūmų bandymų“ atvejų rinkinius su didesniais vertinimo rinkiniais: mažuosius naudoti greitoms patikroms, o didesniuosius – platesniems našumo rodikliams įvertinti​.

### Vertinimas internetu 

![Stebimumo rodiklių apžvalga](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tai reiškia agento vertinimą tiesioginėje, realaus pasaulio aplinkoje, t. y. jam faktiškai naudojant gamybinėje aplinkoje. Vertinant internetu stebimas agento našumas per realias naudotojų sąveikas ir nuolat analizuojami rezultatai. 

Pavyzdžiui, galite stebėti sėkmės rodiklius, naudotojų pasitenkinimo balus ar kitus tiesioginio srauto rodiklius. Vertinimo internetu privalumas tas, kad jis **padeda pastebėti tai, ko galbūt nenumatėte laboratorinėmis sąlygomis** – galite stebėti modelio dreifą laikui bėgant (jei agento veiksmingumas mažėja keičiantis įvesčių šablonams) ir aptikti netikėtas užklausas ar situacijas, kurių nebuvo testavimo duomenyse​. Taip gaunamas tikras agento elgsenos realiame pasaulyje vaizdas. 

Vertinant internetu dažnai renkamas netiesioginis ir aiškus naudotojų grįžtamasis ryšys, kaip aptarta anksčiau, taip pat gali būti atliekami šešėliniai bandymai arba A/B bandymai (kai nauja agento versija veikia lygiagrečiai su senąja, kad būtų galima jas palyginti). Iššūkis tas, kad gali būti sudėtinga gauti patikimų žymų ar balų už tiesiogines sąveikas – gali tekti pasikliauti naudotojų atsiliepimais arba tolesniais rodikliais (pavyzdžiui, ar naudotojas spustelėjo rezultatą). 

### Abiejų būdų derinimas

Vertinimas internetu ir neprisijungus nėra vienas kitą paneigiantys būdai – jie puikiai papildo vienas kitą. Internetinio stebėjimo įžvalgas (pvz., naujų tipų naudotojų užklausas, kurių agentas neapdoroja gerai) galima panaudoti neprisijungus atliekamo vertinimo duomenų rinkiniams papildyti ir patobulinti. Ir atvirkščiai, neprisijungus atliekamus bandymus gerai išlaikiusius agentus galima drąsiau diegti ir stebėti internetu. 

Iš tiesų daugelis komandų taiko tokį ciklą: 

_vertinti neprisijungus -> diegti -> stebėti internetu -> rinkti naujus nesėkmės atvejus -> įtraukti juos į neprisijungus naudojamą duomenų rinkinį -> tobulinti agentą -> kartoti_.

## Dažniausios problemos

Diegdami DI agentus gamybinėje aplinkoje galite susidurti su įvairiais iššūkiais. Štai kelios dažnos problemos ir galimi jų sprendimo būdai:

| **Problema**    | **Galimas sprendimas**   |
| ------------- | ------------------ |
| DI agentas nevienodai atlieka užduotis | - Patikslinkite DI agentui pateiktą raginimą; aiškiai apibrėžkite tikslus.<br>- Nustatykite, ar užduočių skaidymas į smulkesnes užduotis ir jų paskirstymas keliems agentams galėtų padėti. |
| DI agentas nuolat sukasi ciklu | - Nustatykite aiškias užbaigimo sąlygas, kad agentas žinotų, kada sustabdyti procesą.<br>- Sudėtingoms užduotims, kurioms reikia samprotauti ir planuoti, naudokite didesnį modelį, specializuotą samprotavimo užduotims atlikti. |
| DI agento įrankių iškvietimai veikia prastai   | - Išbandykite ir patikrinkite įrankio rezultatus už agentų sistemos ribų.<br>- Patikslinkite apibrėžtus parametrus, raginimus ir įrankių pavadinimus.  |
| Kelių agentų sistema veikia nevienodai | - Patikslinkite kiekvienam agentui pateikiamus raginimus, kad jie būtų konkretūs ir skirtųsi vieni nuo kitų.<br>- Sukurkite hierarchinę sistemą su „maršrutizavimo“ arba valdiklio agentu, kuris nustatytų, kuris agentas yra tinkamas. |

Daugelį šių problemų lengviau nustatyti įdiegus stebimumą. Anksčiau aptarti pėdsakai ir rodikliai padeda tiksliai nustatyti, kurioje agento darbo eigos vietoje kyla problemų, todėl derinimas ir optimizavimas tampa daug efektyvesni.

## Išlaidų valdymas

Štai kelios strategijos, padėsiančios valdyti DI agentų diegimo gamybinėje aplinkoje išlaidas:

**Mažesnių modelių naudojimas:** Mažieji kalbos modeliai (SLM) gali gerai veikti atliekant tam tikras agentines užduotis ir gerokai sumažinti išlaidas. Kaip minėta anksčiau, geriausias būdas suprasti, kaip gerai SLM veiks jūsų naudojimo atveju, yra sukurti vertinimo sistemą, leidžiančią nustatyti ir palyginti jo našumą su didesnių modelių našumu. Paprastesnėms užduotims, pavyzdžiui, intencijų klasifikavimui ar parametrų išgavimui, naudokite SLM, o sudėtingam samprotavimui palikite didesnius modelius.

**Maršrutizatoriaus modelio naudojimas:** Panaši strategija – naudoti įvairių tipų ir dydžių modelius. Galite naudoti LLM/SLM arba serverless funkciją, kad pagal sudėtingumą nukreiptumėte užklausas tinkamiausiems modeliams. Tai taip pat padės sumažinti išlaidas ir užtikrinti našumą atliekant tinkamas užduotis. Pavyzdžiui, paprastas užklausas nukreipkite mažesniems, greitesniems modeliams, o brangius didelius modelius naudokite tik sudėtingo samprotavimo užduotims.

**Atsakymų kaupimas talpykloje:** Dažnų užklausų ir užduočių nustatymas bei atsakymų pateikimas dar prieš jiems pasiekiant jūsų agentinę sistemą – geras būdas sumažinti panašių užklausų kiekį. Galite net įdiegti procesą, kuris, naudodamas paprastesnius DI modelius, nustatytų, kiek užklausa panaši į užklausas, saugomas talpykloje. Ši strategija gali gerokai sumažinti išlaidas, kai dažnai užduodami klausimai arba vykdomos įprastos darbo sekos.

## Pažiūrėkime, kaip tai veikia praktikoje

Norėdami paleisti [Foundry vertinimo užrašinę](./code_samples/10-python-agent-framework.ipynb), atlikite [kurso sąranką](../00-course-setup/README.md#verify-your-setup). Jos vertinimo priemonė naudoja tą patį modelio diegimą ir jai nereikia išorinės telemetrijos paslaugos.

Šio skyriaus [pavyzdinėje užrašinėje](./code_samples/10-expense_claim-demo.ipynb) pamatysime, kaip naudoti stebimumo įrankius mūsų agentui stebėti ir vertinti.


### Turite daugiau klausimų apie DI agentus gamybinėje aplinkoje?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kad susitiktumėte su kitais besimokančiaisiais, dalyvautumėte konsultacijų valandomis ir gautumėte atsakymus į klausimus apie DI agentus.

## Ankstesnė pamoka

[Metakognicijos projektavimo šablonas](../09-metacognition/README.md)

## Kita pamoka

[Agentiniai protokolai](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->