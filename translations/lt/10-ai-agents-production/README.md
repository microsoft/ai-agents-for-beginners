# DI agentai gamyboje: stebimumas ir vertinimas

[![DI agentai gamyboje](../../../translated_images/lt/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

DI agentams pereinant nuo eksperimentinių prototipų prie realiųjų programų, tampa svarbu suprasti jų elgseną, stebėti veikimą ir sistemingai vertinti rezultatus.

## Mokymosi tikslai

Baigę šią pamoką, išmoksite/ir suprasite:
- Pagrindines agentų stebimumo ir vertinimo sąvokas
- Agentų veikimo, sąnaudų ir efektyvumo gerinimo metodus
- Ką ir kaip sistemingai vertinti savo DI agentuose
- Kaip kontroliuoti DI agentų diegimo į gamybą sąnaudas
- Kaip instrumentuoti naudojant Microsoft Agent Framework sukurtus agentus

Tikslas – suteikti jums žinių, reikalingų paversti „juodosios dėžės“ agentus skaidriomis, valdomomis ir patikimomis sistemomis.

_**Pastaba:** Svarbu diegti saugius ir patikimus DI agentus. Taip pat peržiūrėkite pamoką [Patikimų DI agentų kūrimas](../06-building-trustworthy-agents/README.md) apie._

## Pėdsakai ir intervalai

Stebimumo įrankiai, tokie kaip [Langfuse](https://langfuse.com/) arba [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) agentų vykdymą paprastai vaizduoja kaip pėdsakus ir intervalus.

- **Pėdsakas** vaizduoja visą agento užduotį nuo pradžios iki pabaigos (pavyzdžiui, naudotojo užklausos tvarkymą).
- **Intervalai** yra atskiri pėdsako veiksmai (pavyzdžiui, kalbos modelio iškvietimas arba duomenų gavimas).

![Pėdsakų medis Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Be stebimumo DI agentas gali atrodyti kaip „juodoji dėžė“ – jo vidinė būsena ir samprotavimas nepermatomi, todėl sunku diagnozuoti problemas ar optimizuoti veikimą. Stebimi agentai tampa „stiklinėmis dėžėmis“ – jie skaidrūs, o tai itin svarbu norint kurti pasitikėjimą ir užtikrinti, kad jie veiktų taip, kaip numatyta. 

## Kodėl stebimumas svarbus gamybinėse aplinkose

Perkeliant DI agentus į gamybines aplinkas kyla naujų iššūkių ir atsiranda naujų reikalavimų. Stebimumas jau nebėra vien pageidautina savybė – tai itin svarbi galimybė:

*   **Derinimas ir pagrindinės priežasties analizė**: Kai agentas sugenda arba pateikia netikėtą rezultatą, stebimumo įrankiai pateikia pėdsakus, kurie padeda nustatyti klaidos šaltinį. Tai ypač svarbu sudėtingiems agentams, kuriuose gali būti naudojami keli LLM iškvietimai, sąveikos su įrankiais ir sąlyginė logika.
*   **Delsos ir sąnaudų valdymas**: DI agentai dažnai naudoja LLM ir kitas išorines API, už kurias mokama pagal žetonų skaičių arba iškvietimų skaičių. Stebimumas leidžia tiksliai sekti šiuos iškvietimus ir nustatyti operacijas, kurios yra pernelyg lėtos arba brangios. Tai suteikia komandoms galimybę optimizuoti raginimus, pasirinkti efektyvesnius modelius arba pertvarkyti darbo eigas, kad būtų valdomos veiklos sąnaudos ir užtikrinama gera naudotojų patirtis.
*   **Pasitikėjimas, sauga ir atitiktis**: Daugelyje programų svarbu užtikrinti, kad agentai veiktų saugiai ir etiškai. Stebimumas suteikia agento veiksmų ir sprendimų audito seką. Ji gali būti naudojama tokioms problemoms, kaip raginimų injekcija, žalingo turinio generavimas ar netinkamas asmens tapatybę identifikuojančios informacijos tvarkymas, aptikti ir sušvelninti (PII). Pavyzdžiui, galite peržiūrėti pėdsakus ir suprasti, kodėl agentas pateikė tam tikrą atsakymą arba panaudojo konkretų įrankį.
*   **Nuolatinio tobulinimo ciklai**: Stebimumo duomenys yra iteracinio kūrimo proceso pagrindas. Stebėdamos, kaip agentai veikia realiomis sąlygomis, komandos gali nustatyti tobulintinas sritis, rinkti duomenis modeliams tikslinti ir patikrinti pakeitimų poveikį. Taip sukuriamas grįžtamojo ryšio ciklas, kuriame internetinio vertinimo metu gautos įžvalgos iš gamybinės aplinkos padeda planuoti neprisijungus atliekamus eksperimentus ir tobulinimą, todėl agentų veikimas nuolat gerėja.

## Pagrindiniai stebimi rodikliai

Norint stebėti ir suprasti agento elgseną, reikia sekti įvairius rodiklius ir signalus. Konkretūs rodikliai gali skirtis atsižvelgiant į agento paskirtį, tačiau kai kurie iš jų yra svarbūs visais atvejais.

Toliau pateikiami keli dažniausiai stebimumo įrankiais stebimi rodikliai:

**Delsa:** Kaip greitai agentas atsako? Ilgas laukimas neigiamai veikia naudotojo patirtį. Sekdami agento vykdymą išmatuokite užduočių ir atskirų veiksmų delsą. Pavyzdžiui, agentą, kuris visiems modelio iškvietimams sugaišta 20 sekundžių, galima paspartinti naudojant greitesnį modelį arba vykdant modelio iškvietimus lygiagrečiai.

**Sąnaudos:** Kiek kainuoja vienas agento vykdymas? DI agentai naudoja LLM iškvietimus, už kuriuos mokama pagal žetonų skaičių, arba išorines API. Dažnas įrankių naudojimas arba keli raginimai gali greitai padidinti sąnaudas. Pavyzdžiui, jei agentas penkis kartus iškviečia LLM, kad šiek tiek pagerintų kokybę, turite įvertinti, ar sąnaudos pagrįstos, ar galima sumažinti iškvietimų skaičių arba naudoti pigesnį modelį. Stebėjimas realiuoju laiku taip pat gali padėti nustatyti netikėtus sąnaudų šuolius (pvz., klaidas, dėl kurių pernelyg dažnai kartojamos API užklausos).

**Užklausų klaidos:** Kiek užklausų agentas apdorojo nesėkmingai? Tai gali būti API klaidos arba nepavykę įrankių iškvietimai. Kad gamybinėje aplinkoje agentas būtų atsparesnis tokioms klaidoms, galite nustatyti atsarginius variantus arba pakartotinius bandymus. Pavyzdžiui, jei LLM teikėjas A neveikia, kaip atsarginį galite naudoti LLM teikėją B.

**Naudotojų atsiliepimai:** Tiesioginis naudotojų vertinimas suteikia vertingų įžvalgų. Tai gali būti aiškiai pateikti įvertinimai (👍 teigiamas įvertinimas/👎 neigiamas įvertinimas, ⭐ 1–5 žvaigždutės) arba tekstiniai komentarai. Nuolatiniai neigiami atsiliepimai turėtų atkreipti jūsų dėmesį, nes jie rodo, kad agentas veikia ne taip, kaip tikėtasi. 

**Netiesioginiai naudotojų atsiliepimai:** Naudotojų elgsena suteikia netiesioginių atsiliepimų net ir be aiškių įvertinimų. Tai gali būti iškart performuluojami klausimai, pakartotinės užklausos arba spustelėtas pakartotinio bandymo mygtukas. Pavyzdžiui, jei matote, kad naudotojai nuolat užduoda tą patį klausimą, tai rodo, kad agentas veikia ne taip, kaip tikėtasi.

**Tikslumas:** Kaip dažnai agentas pateikia teisingus arba pageidaujamus rezultatus? Tikslumo apibrėžtys skiriasi (pvz., gebėjimas teisingai spręsti problemas, informacijos paieškos tikslumas, naudotojų pasitenkinimas). Pirmiausia apibrėžkite, kaip atrodo sėkmingas jūsų agento veikimas. Tikslumą galite stebėti naudodami automatinius patikrinimus, vertinimo balus arba užduoties atlikimo žymas. Pavyzdžiui, pažymėkite pėdsakus kaip „pavyko“ arba „nepavyko“. 

**Automatinio vertinimo rodikliai:** Taip pat galite nustatyti automatinius vertinimus. Pavyzdžiui, galite pasitelkti LLM agento rezultatui įvertinti, tarkime, ar jis naudingas ir tikslus. Taip pat yra kelios atvirojo kodo bibliotekos, padedančios įvertinti įvairius agento aspektus. Pavyzdžiui, [RAGAS](https://docs.ragas.io/) RAG agentams arba [LLM Guard](https://github.com/protectai/llm-guard) žalingai kalbai ar raginimų injekcijai aptikti. 

Praktiškai geriausiai DI agento būklę aprėpia šių rodiklių derinys. Šiame skyriuje [pavyzdiniame užrašų knygelės faile](./code_samples/10-expense_claim-demo.ipynb)parodysime, kaip šie rodikliai atrodo konkrečiuose pavyzdžiuose, o pirmiausia sužinosime, kaip atrodo tipinė vertinimo eiga.

## Instrumentuokite savo agentą

Norint rinkti sekimo duomenis, reikės instrumentuoti savo kodą. Tikslas – instrumentuoti agento kodą taip, kad jis pateiktų pėdsakus ir rodiklius, kuriuos stebimumo platforma galėtų užfiksuoti, apdoroti ir vizualizuoti.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tapo LLM stebimumo pramonės standartu. Jame pateikiami API, SDK ir įrankiai telemetrijos duomenims generuoti, rinkti ir eksportuoti. 

Yra daug instrumentavimo bibliotekų, kurios apgaubia esamas agentų sistemas ir leidžia lengvai eksportuoti OpenTelemetry intervalus į stebimumo įrankį. Microsoft Agent Framework iš prigimties integruotas su OpenTelemetry. Toliau pateikiamas MAF agento instrumentavimo pavyzdys:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Šiame skyriuje pateikta [pavyzdinė užrašų knygelė](./code_samples/10-expense_claim-demo.ipynb) parodys, kaip instrumentuoti MAF agentą.

**Rankinis intervalų kūrimas:** Nors instrumentavimo bibliotekos suteikia gerą pagrindą, dažnai reikia išsamesnės arba pasirinktinės informacijos. Galite rankiniu būdu kurti intervalus ir įtraukti pasirinktinę programos logiką. Dar svarbiau tai, kad jais galima papildyti automatiškai arba rankiniu būdu sukurtus intervalus pasirinktiniais atributais (dar vadinamais žymomis arba metaduomenimis). Šie atributai gali apimti konkrečiai verslo sričiai būdingus duomenis, tarpinius skaičiavimus arba bet kokį kontekstą, kuris gali būti naudingas derinant ar analizuojant, pvz. `user_id`, `session_id`, arba `model_version`.

Pavyzdys, kaip rankiniu būdu kurti pėdsakus ir intervalus naudojant [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentų vertinimas

Stebimumas suteikia mums rodiklius, o vertinimas yra šių duomenų analizės procesas (ir bandymų atlikimas) siekiant nustatyti, kaip gerai veikia DI agentas ir kaip jį galima patobulinti. Kitaip tariant, turėdami pėdsakus ir rodiklius, kaip juos panaudosite agentui įvertinti ir sprendimams priimti? 

Reguliarus vertinimas svarbus, nes DI agentai dažnai yra nedeterministiniai ir gali keistis (dėl naujinimų arba kintančios modelio elgsenos) – nevertindami nežinotumėte, ar jūsų „išmanusis agentas“ iš tikrųjų gerai atlieka savo darbą, ar jo veikimas pablogėjo.

DI agentų vertinimai skirstomi į dvi kategorijas: **vertinimą realiuoju laiku** ir **vertinimą neprisijungus**. Abu vertinimo būdai naudingi ir papildo vienas kitą. Paprastai pradedame nuo vertinimo neprisijungus, nes tai yra minimalus būtinas žingsnis prieš diegiant bet kurį agentą.

### Vertinimas neprisijungus

![Duomenų rinkinio elementai Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Tai agento vertinimas kontroliuojamoje aplinkoje, paprastai naudojant bandymų duomenų rinkinius, o ne realias naudotojų užklausas. Naudojami atrinkti duomenų rinkiniai, kuriuose žinomas laukiamas rezultatas arba teisinga elgsena, o tada su jais išbandomas agentas. 

Pavyzdžiui, jei sukūrėte matematikos tekstinių uždavinių agentą, galite turėti [bandymų duomenų rinkinį](https://huggingface.co/datasets/openai/gsm8k) iš 100 uždavinių su žinomais atsakymais. Vertinimas neprisijungus dažnai atliekamas kūrimo metu (ir gali būti įtrauktas į CI/CD konvejerius) siekiant patikrinti patobulinimus arba apsisaugoti nuo veikimo suprastėjimo. Šio metodo privalumas – jis yra **pakartojamas, o kadangi turite etaloninius teisingus atsakymus, galite gauti aiškius tikslumo rodiklius**. Taip pat galite imituoti naudotojų užklausas, palyginti agento atsakymus su idealiais atsakymais arba naudoti anksčiau aprašytus automatinius rodiklius. 

Pagrindinis vertinimo neprisijungus iššūkis – užtikrinti, kad bandymų duomenų rinkinys būtų išsamus ir išliktų aktualus: agentas gali gerai veikti su fiksuotu bandymų rinkiniu, tačiau gamybinėje aplinkoje susidurti su visiškai kitokiomis užklausomis. Todėl bandymų rinkinius reikėtų nuolat atnaujinti naujais kraštiniais atvejais ir realias situacijas atspindinčiais pavyzdžiais. Naudinga derinti nedidelius „dūmų bandymų“ rinkinius su didesniais vertinimo rinkiniais: mažuosius naudoti greitiems patikrinimams, o didesniuosius – platesniems veikimo rodikliams gauti.

### Vertinimas realiuoju laiku 

![Stebimumo rodiklių apžvalga](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tai agento vertinimas realioje, kasdienėje aplinkoje, t. y. jam iš tikrųjų naudojant gamybinėje aplinkoje. Vertinant realiuoju laiku stebimas agento veikimas sąveikaujant su tikrais naudotojais ir nuolat analizuojami rezultatai. 

Pavyzdžiui, galite stebėti sėkmės rodiklius, naudotojų pasitenkinimo balus ar kitus realaus srauto rodiklius. Vertinimo realiuoju laiku privalumas – jis **atskleidžia dalykus, kurių galbūt nenumatėte laboratorinėmis sąlygomis** – galite stebėti modelio dreifą laikui bėgant (jei agento efektyvumas sumažėja pasikeitus įvesties šablonams) ir aptikti netikėtas užklausas ar situacijas, kurių nebuvo bandymų duomenyse. Tai parodo, kaip agentas iš tikrųjų elgiasi realiomis sąlygomis. 

Vertinant realiuoju laiku dažnai renkami anksčiau aptarti netiesioginiai ir tiesioginiai naudotojų atsiliepimai, o kartais atliekami ir šešėliniai bandymai arba A/B bandymai (kai nauja agento versija veikia lygiagrečiai, kad ją būtų galima palyginti su senąja). Iššūkis tas, kad gali būti sudėtinga gauti patikimas realių sąveikų žymas arba balus – gali tekti remtis naudotojų atsiliepimais arba vėlesniais rodikliais (pavyzdžiui, ar naudotojas spustelėjo rezultatą). 

### Abiejų vertinimo būdų derinimas

Vertinimas realiuoju laiku ir vertinimas neprisijungus vienas kitam neprieštarauja – jie puikiai papildo vienas kitą. Įžvalgos iš stebėjimo realiuoju laiku (pvz., naujo tipo naudotojų užklausos, kurias agentas prastai apdoroja) gali būti panaudotos neprisijungus naudojamiems bandymų duomenų rinkiniams papildyti ir tobulinti. Ir atvirkščiai, agentus, kurie gerai išlaiko bandymus neprisijungus, galima drąsiau diegti ir stebėti realiuoju laiku. 

Tiesą sakant, daugelis komandų taiko tokį ciklą: 

_vertinti neprisijungus –> diegti –> stebėti realiuoju laiku –> rinkti naujus nesėkmių atvejus –> įtraukti juos į neprisijungus naudojamą duomenų rinkinį –> tobulinti agentą –> kartoti_.

## Dažniausios problemos

Diegdami DI agentus į gamybinę aplinką galite susidurti su įvairiais iššūkiais. Toliau pateikiamos kelios dažnos problemos ir galimi jų sprendimai:

| **Problema**    | **Galimas sprendimas**   |
| ------------- | ------------------ |
| DI agentas užduotis atlieka nenuosekliai | – Patikslinkite DI agentui pateiktą raginimą; aiškiai apibrėžkite tikslus.<br>– Nustatykite, ar užduotis verta suskaidyti į smulkesnes užduotis ir pavesti jas atlikti keliems agentams. |
| DI agentas nuolat įstringa cikle  | – Nustatykite aiškias užbaigimo sąlygas, kad agentas žinotų, kada sustabdyti procesą.<br>– Sudėtingoms užduotims, kurioms reikia samprotauti ir planuoti, naudokite didesnį modelį, pritaikytą samprotavimo užduotims. |
| DI agento įrankių iškvietimai veikia prastai   | – Išbandykite ir patikrinkite įrankio rezultatus ne agento sistemoje.<br>– Patikslinkite apibrėžtus parametrus, raginimus ir įrankių pavadinimus.  |
| Kelių agentų sistema veikia nenuosekliai | – Patikslinkite kiekvienam agentui pateikiamus raginimus ir užtikrinkite, kad jie būtų konkretūs bei skirtųsi vieni nuo kitų.<br>– Sukurkite hierarchinę sistemą, kurioje „maršrutizavimo“ arba valdiklio agentas nustatytų, kuris agentas tinkamiausias. |

Daugelį šių problemų lengviau nustatyti įdiegus stebimumą. Anksčiau aptarti pėdsakai ir rodikliai padeda tiksliai nustatyti, kurioje agento darbo eigos vietoje kyla problemų, todėl derinimas ir optimizavimas tampa daug efektyvesni.

## Sąnaudų valdymas

Štai kelios strategijos, padedančios valdyti DI agentų diegimo gamybinėje aplinkoje sąnaudas:

**Mažesnių modelių naudojimas:** Mažieji kalbos modeliai (SLM) gali puikiai tikti tam tikriems agentiniams naudojimo atvejams ir gerokai sumažinti išlaidas. Kaip minėta anksčiau, geriausias būdas suprasti, kaip SLM veiks jūsų naudojimo atveju, yra sukurti vertinimo sistemą, kuri nustatytų ir palygintų jo našumą su didesnių modelių našumu. SLM naudokite paprastesnėms užduotims, pavyzdžiui, ketinimų klasifikavimui ar parametrų ištraukimui, o didesnius modelius pasitelkite sudėtingam samprotavimui.

**Maršrutizatoriaus modelio naudojimas:** Panaši strategija – naudoti įvairių tipų ir dydžių modelius. Užklausoms nukreipti pagal jų sudėtingumą į tinkamiausius modelius galite naudoti LLM/SLM arba bepserverę funkciją. Taip taip pat sumažinsite išlaidas ir užtikrinsite tinkamą našumą atliekant konkrečias užduotis. Pavyzdžiui, paprastas užklausas nukreipkite į mažesnius, greitesnius modelius, o brangius didelius modelius naudokite tik sudėtingoms samprotavimo užduotims.

**Atsakymų kaupimas talpykloje:** Nustačius dažnai pasikartojančias užklausas ir užduotis bei pateikus atsakymus dar prieš joms pasiekiant agentinę sistemą, galima sumažinti panašių užklausų skaičių. Taip pat galite įdiegti procesą, kuris paprastesniais DI modeliais nustatytų, kiek užklausa panaši į talpykloje saugomas užklausas. Ši strategija gali gerokai sumažinti išlaidas, kai dažnai užduodami klausimai arba vykdomos įprastos darbo eigos.

## Pažiūrėkime, kaip tai veikia praktiškai

Norėdami paleisti [Foundry vertinimo užrašinę](./code_samples/10-python-agent-framework.ipynb), užbaikite [kurso sąranką](../00-course-setup/README.md#verify-your-setup). Jos vertinimo priemonė naudoja tą patį modelio diegimą ir nereikalauja išorinės telemetrijos paslaugos.

Šio skyriaus [pavyzdinėje užrašinėje](./code_samples/10-expense_claim-demo.ipynb)pamatysime, kaip galime naudoti stebimumo įrankius agentui stebėti ir vertinti.


### Turite daugiau klausimų apie DI agentus gamybinėje aplinkoje?

Prisijunkite prie [„Microsoft Foundry“ Discord serverio](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijose bei gaukite atsakymus į klausimus apie DI agentus.

## Pasiruošę diegti?

Dabar žinote, kaip stebėti agentą naudojant pėdsakus, atkarpas ir metrikas bei kaip jį vertinti neprisijungus ir prisijungus. Šios idėjos plėtojamos vėlesnėse pamokose, įskaitant 16 pamoką apie diegimą dideliu mastu. Jei norite atskiro išsamaus kurso, kuriame gamybinės praktikos pritaikomos vienam agentui, peržiūrėkite:

**[DI agentų kūrimas nuo nulio iki gamybinės aplinkos](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** skirtas nuosekliai pereiti, naudojant vieną pavyzdį: **kūrėjų įvedimo į darbą agentą**. Jame šis agentas pereina visą gyvavimo ciklą:

- **Suprojektuokite**, tada **kurkite** naudodami Microsoft Agent Framework.
- **Įvertinkite** Microsoft Foundry platformoje, taikydami šioje pamokoje aptartus vertinimo neprisijungus ir prisijungus principus.
- **Diekite** kaip priglobtą agentą ir paruoškite jį gamybinei aplinkai: užtikrinkite valdymą, atmintį, MCP įrankių rinkinį ir A2A.

Šiame kurse gamybinės aplinkos sąvokos pristatomos keliose pamokose, o „Zero To Production“ jas visas sujungia į išsamų vieno agento kūrimo procesą.

## Ankstesnė pamoka

[Metakognicijos projektavimo šablonas](../09-metacognition/README.md)

## Kita pamoka

[Agentiniai protokolai](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->