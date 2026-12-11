# DI agentai gamybinėje aplinkoje: stebimumas ir vertinimas

[![DI agentai gamybinėje aplinkoje](../../../translated_images/lt/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

DI agentams pereinant nuo eksperimentinių prototipų prie realių programų, tampa svarbu suprasti jų veikimą, stebėti našumą ir sistemingai vertinti rezultatus.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip/suprasti:
- Pagrindines agentų stebimumo ir vertinimo sąvokas
- Agentų našumo, sąnaudų ir veiksmingumo didinimo metodus
- Ką ir kaip sistemingai vertinti savo DI agentuose
- Kaip kontroliuoti DI agentų diegimo gamybinėje aplinkoje sąnaudas
- Kaip rinkti telemetrijos duomenis naudojant Microsoft Agent Framework sukurtuose agentuose

Tikslas – suteikti jums žinių, reikalingų paversti savo „juodosios dėžės“ agentus skaidriomis, valdomomis ir patikimomis sistemomis.

_**Pastaba:** Svarbu diegti saugius ir patikimus DI agentus. Taip pat peržiūrėkite pamoką [Patikimų DI agentų kūrimas](../06-building-trustworthy-agents/README.md) .._

## Pėdsakai ir jų atkarpos

Stebimumo įrankiai, tokie kaip [Langfuse](https://langfuse.com/) arba [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) paprastai vaizduoja agentų vykdymą kaip pėdsakus ir jų atkarpas.

- **Pėdsakas** vaizduoja visą agento užduotį nuo pradžios iki pabaigos (pavyzdžiui, naudotojo užklausos apdorojimą).
- **Atkarpos** yra atskiri pėdsako veiksmai (pavyzdžiui, kalbos modelio iškvietimas arba duomenų gavimas).

![Pėdsakų medis Langfuse sistemoje](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Neturint stebimumo, DI agentas gali atrodyti kaip „juodoji dėžė“ – jo vidinė būsena ir samprotavimas yra nepermatomi, todėl sunku diagnozuoti problemas ar optimizuoti našumą. Stebimumas paverčia agentus „stiklinėmis dėžėmis“ ir užtikrina skaidrumą, kuris būtinas pasitikėjimui kurti ir siekiant užtikrinti, kad jie veiktų taip, kaip numatyta. 

## Kodėl stebimumas svarbus gamybinėje aplinkoje

Perkėlus DI agentus į gamybinę aplinką, kyla naujų iššūkių ir atsiranda naujų reikalavimų. Stebimumas nebėra vien „pageidautina galimybė“ – tai būtina funkcija:

*   **Derinimas ir pagrindinės priežasties analizė**: Kai agentas sugenda arba pateikia netikėtą rezultatą, stebimumo įrankiai pateikia pėdsakus, padedančius tiksliai nustatyti klaidos šaltinį. Tai ypač svarbu sudėtingiems agentams, kurie gali apimti kelis LLM iškvietimus, sąveiką su įrankiais ir sąlyginę logiką.
*   **Delsos ir sąnaudų valdymas**: DI agentai dažnai remiasi LLM ir kitomis išorinėmis API, už kurias mokama pagal žetonų skaičių arba iškvietimų skaičių. Stebimumas leidžia tiksliai stebėti šiuos iškvietimus ir padeda nustatyti pernelyg lėtas arba brangias operacijas. Taip komandos gali optimizuoti užklausas, pasirinkti efektyvesnius modelius arba pertvarkyti darbo eigas, kad valdytų veiklos sąnaudas ir užtikrintų gerą naudotojo patirtį.
*   **Pasitikėjimas, sauga ir atitiktis**: Daugelyje programų svarbu užtikrinti, kad agentai veiktų saugiai ir etiškai. Stebimumas pateikia agento veiksmų ir sprendimų audito seką. Ją galima naudoti tokioms problemoms, kaip užklausų injekcija, žalingo turinio generavimas arba asmens tapatybę nustatančios informacijos netinkamas tvarkymas, aptikti ir sušvelninti (PII). Pavyzdžiui, galite peržiūrėti pėdsakus ir suprasti, kodėl agentas pateikė tam tikrą atsakymą arba panaudojo konkretų įrankį.
*   **Nuolatinio tobulinimo ciklai**: Stebimumo duomenys yra iteracinio kūrimo proceso pagrindas. Stebėdamos agentų veikimą realiomis sąlygomis, komandos gali nustatyti tobulintinas sritis, rinkti duomenis modeliams papildomai derinti ir įvertinti pakeitimų poveikį. Taip sukuriamas grįžtamojo ryšio ciklas: gamybinės aplinkos įžvalgos, gautos atliekant vertinimą realiuoju laiku, padeda planuoti eksperimentus ir tobulinimą neprisijungus, todėl agentų našumas palaipsniui gerėja.

## Pagrindinės stebimos metrikos

Norint stebėti ir suprasti agento veikimą, reikėtų sekti įvairias metrikas ir signalus. Konkrečios metrikos gali skirtis atsižvelgiant į agento paskirtį, tačiau kai kurios iš jų yra svarbios visais atvejais.

Štai kelios dažniausios metrikos, kurias stebi stebimumo įrankiai:

**Delsa:** Kaip greitai agentas atsako? Ilgas laukimas neigiamai veikia naudotojo patirtį. Stebėdami agento vykdymo pėdsakus, turėtumėte matuoti užduočių ir atskirų veiksmų delsą. Pavyzdžiui, agentą, kuriam visiems modelio iškvietimams atlikti prireikia 20 sekundžių, galima paspartinti naudojant greitesnį modelį arba lygiagrečiai vykdant modelio iškvietimus.

**Sąnaudos:** Kiek kainuoja vienas agento vykdymas? Už LLM iškvietimus mokama pagal žetonų skaičių, o už išorines API – pagal jų iškvietimus. Dažnas įrankių naudojimas arba kelios užklausos gali greitai padidinti sąnaudas. Pavyzdžiui, jei agentas iškviečia LLM penkis kartus, nors kokybė pagerėja tik nežymiai, turite įvertinti, ar sąnaudos pagrįstos, ar galėtumėte sumažinti iškvietimų skaičių arba naudoti pigesnį modelį. Stebėjimas realiuoju laiku taip pat gali padėti nustatyti netikėtus sąnaudų šuolius (pvz., dėl klaidų susidarančias pernelyg dažnų API iškvietimų kilpas).

**Užklausų klaidos:** Kiek užklausų agentas apdorojo nesėkmingai? Tai gali būti API klaidos arba nesėkmingi įrankių iškvietimai. Kad agentas būtų atsparesnis tokioms situacijoms gamybinėje aplinkoje, galite nustatyti atsargines parinktis arba pakartotinius bandymus. Pavyzdžiui, jei A LLM teikėjas neveikia, kaip atsarginį galite naudoti B LLM teikėją.

**Naudotojų atsiliepimai:** Tiesioginis naudotojų vertinimas suteikia vertingų įžvalgų. Tai gali būti aiškiai pateikiami įvertinimai (👍teigiamas įvertinimas/👎neigiamas įvertinimas, ⭐1–5 žvaigždutės) arba tekstiniai komentarai. Nuosekliai neigiami atsiliepimai turėtų atkreipti jūsų dėmesį, nes jie rodo, kad agentas veikia ne taip, kaip tikėtasi. 

**Netiesioginiai naudotojų atsiliepimai:** Naudotojų elgsena suteikia netiesioginių atsiliepimų net ir be aiškių įvertinimų. Tai gali būti iškart performuluojami klausimai, pakartotinės užklausos arba mygtuko „Bandyti dar kartą“ paspaudimai. Pavyzdžiui, jei pastebite, kad naudotojai nuolat užduoda tą patį klausimą, tai rodo, kad agentas veikia ne taip, kaip tikėtasi.

**Tikslumas:** Kaip dažnai agentas pateikia teisingus arba pageidaujamus rezultatus? Tikslumo apibrėžimai skiriasi (pvz., teisingai išspręstos problemos, informacijos gavimo tikslumas, naudotojų pasitenkinimas). Pirmiausia reikia apibrėžti, ką reiškia sėkmingas jūsų agento veikimas. Tikslumą galite stebėti atlikdami automatines patikras, skaičiuodami vertinimo balus arba žymėdami, ar užduotis įvykdyta. Pavyzdžiui, pėdsakus galite žymėti kaip „sėkmingus“ arba „nesėkmingus“. 

**Automatinio vertinimo metrikos:** Taip pat galite nustatyti automatinius vertinimus. Pavyzdžiui, galite pasitelkti LLM agento rezultatui įvertinti, t. y. nustatyti, ar jis naudingas, tikslus ir pan. Taip pat yra kelios atvirojo kodo bibliotekos, padedančios įvertinti įvairius agento aspektus. Pavyzdžiui, [RAGAS](https://docs.ragas.io/) RAG agentams arba [LLM Guard](https://github.com/protectai/llm-guard) žalingai kalbai arba užklausų injekcijoms aptikti. 

Praktikoje šių metrikų derinys geriausiai atskleidžia DI agento būklę. Šiame skyriuje [pavyzdiniame bloknote](./code_samples/10-expense_claim-demo.ipynb)parodysime, kaip šios metrikos atrodo realiais atvejais, tačiau pirmiausia aptarsime, kaip atrodo įprasta vertinimo darbo eiga.

## Paruoškite agentą stebėjimui

Norint rinkti sekimo duomenis, reikės paruošti savo kodą stebėjimui. Tikslas – paruošti agento kodą taip, kad jis generuotų pėdsakus ir metrikas, kurias galėtų surinkti, apdoroti ir vizualizuoti stebimumo platforma.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tapo LLM stebimumo pramonės standartu. Jame pateikiami API, SDK ir įrankiai telemetrijos duomenims generuoti, rinkti ir eksportuoti. 

Yra daug telemetrijos rinkimo bibliotekų, kurios apgaubia esamas agentų sistemas ir palengvina OpenTelemetry atkarpų eksportavimą į stebimumo įrankį. Microsoft Agent Framework turi įtaisytąją OpenTelemetry integraciją. Toliau pateikiamas MAF agento paruošimo stebėjimui pavyzdys:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Šiame skyriuje esantis [pavyzdinis bloknotas](./code_samples/10-expense_claim-demo.ipynb) parodys, kaip paruošti MAF agentą stebėjimui.

**Rankinis atkarpų kūrimas:** Nors telemetrijos rinkimo bibliotekos yra geras pagrindas, dažnai prireikia išsamesnės arba pasirinktinės informacijos. Galite rankiniu būdu kurti atkarpas ir įtraukti pasirinktinę programos logiką. Dar svarbiau, kad jomis galima papildyti automatiškai arba rankiniu būdu sukurtas atkarpas pasirinktiniais atributais (dar vadinamais žymomis arba metaduomenimis). Šie atributai gali apimti konkrečiai verslo sričiai būdingus duomenis, tarpinius skaičiavimus arba bet kokį derinimui ar analizei naudingą kontekstą, pavyzdžiui, `user_id`, `session_id`, arba `model_version`.

Pavyzdys, kaip rankiniu būdu kurti pėdsakus ir atkarpas naudojant [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentų vertinimas

Stebimumas suteikia metrikų, tačiau vertinimas – tai šių duomenų analizės procesas (ir bandymų atlikimas) siekiant nustatyti, kaip gerai veikia DI agentas ir kaip jį galima patobulinti. Kitaip tariant, turėdami pėdsakus ir metrikas, kaip jomis remdamiesi įvertinsite agentą ir priimsite sprendimus? 

Reguliarus vertinimas svarbus, nes DI agentai dažnai veikia nedeterministiškai ir laikui bėgant gali keistis (dėl atnaujinimų arba kintančios modelio elgsenos) – nevertindami nežinotumėte, ar jūsų „išmanusis agentas“ iš tiesų gerai atlieka savo darbą, ar jo veikimas suprastėjo.

DI agentai vertinami dviem būdais: **vertinimas realiuoju laiku** ir **vertinimas neprisijungus**. Abu būdai yra naudingi ir papildo vienas kitą. Paprastai pradedame nuo vertinimo neprisijungus, nes tai būtinas minimumas prieš diegiant bet kurį agentą.

### Vertinimas neprisijungus

![Duomenų rinkinio elementai Langfuse sistemoje](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Tai reiškia, kad agentas vertinamas kontroliuojamoje aplinkoje, paprastai naudojant testų duomenų rinkinius, o ne realias naudotojų užklausas. Naudojami kruopščiai atrinkti duomenų rinkiniai, kuriuose žinomas tikėtinas rezultatas arba teisinga elgsena, o tada pagal juos išbandomas agentas. 

Pavyzdžiui, jei sukūrėte matematikos tekstinių uždavinių sprendimo agentą, galėtumėte turėti [testų duomenų rinkinį](https://huggingface.co/datasets/openai/gsm8k) iš 100 uždavinių su žinomais atsakymais. Vertinimas neprisijungus dažnai atliekamas kūrimo metu (ir gali būti CI/CD konvejerių dalis) siekiant patikrinti patobulinimus arba apsisaugoti nuo veikimo pablogėjimo. Šio būdo privalumas – jis yra **pakartojamas, o turint teisingus atsakymus galima gauti aiškius tikslumo rodiklius**. Taip pat galite imituoti naudotojų užklausas ir palyginti agento atsakymus su idealiais atsakymais arba naudoti anksčiau aprašytas automatines metrikas. 

Pagrindinis vertinimo neprisijungus iššūkis – užtikrinti, kad testų duomenų rinkinys būtų išsamus ir aktualus. Agentas gali gerai veikti pagal fiksuotą testų rinkinį, bet gamybinėje aplinkoje susidurti su visai kitokiomis užklausomis. Todėl reikėtų atnaujinti testų rinkinius, įtraukiant naujus ribinius atvejus ir realias situacijas atspindinčius pavyzdžius. Naudinga derinti nedidelius „paviršinius testus“ su didesniais vertinimo rinkiniais: maži rinkiniai tinka greitoms patikroms, o didesni – platesniam našumui įvertinti.

### Vertinimas realiuoju laiku 

![Stebimumo metrikų apžvalga](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tai reiškia, kad agentas vertinamas realioje aplinkoje, t. y. faktiškai naudojant jį gamybinėje aplinkoje. Vertinant realiuoju laiku stebimas agento veikimas bendraujant su realiais naudotojais, o rezultatai nuolat analizuojami. 

Pavyzdžiui, galite stebėti sėkmės rodiklius, naudotojų pasitenkinimo balus ar kitas metrikas, pagrįstas realiu srautu. Vertinimo realiuoju laiku privalumas – jis **atskleidžia dalykus, kurių galbūt nenumatėte laboratorinėmis sąlygomis** – galite stebėti modelio dreifą laikui bėgant (jei agento veiksmingumas mažėja keičiantis įvesties duomenų šablonams) ir aptikti netikėtas užklausas arba situacijas, kurių nebuvo jūsų testų duomenyse. Taip gaunamas tikras vaizdas, kaip agentas veikia realiame pasaulyje. 

Vertinant realiuoju laiku dažnai renkamas netiesioginis ir tiesioginis naudotojų atsiliepimas, kaip jau aptarta, taip pat gali būti atliekami lygiagretūs bandymai arba/B bandymai (kai nauja agento versija veikia lygiagrečiai su sena, kad būtų galima jas palyginti). Iššūkis – gali būti sunku gauti patikimas realių sąveikų žymas arba įvertinimus: gali tekti remtis naudotojų atsiliepimais arba tolesnio proceso metrikomis (pavyzdžiui, ar naudotojas paspaudė rezultatą). 

### Abiejų būdų derinimas

Vertinimas realiuoju laiku ir vertinimas neprisijungus vienas kitam neprieštarauja – jie puikiai papildo vienas kitą. Stebint realiuoju laiku gautos įžvalgos (pvz., naujo tipo naudotojų užklausos, kurias agentas apdoroja prastai) gali būti panaudotos neprisijungus atliekamų testų duomenų rinkiniams papildyti ir tobulinti. O agentus, kurie gerai išlaiko testus neprisijungus, galima drąsiau diegti ir stebėti realiuoju laiku. 

Iš tiesų, daugelis komandų taiko tokį ciklą: 

_įvertinti neprisijungus –> diegti –> stebėti realiuoju laiku –> rinkti naujus nesėkmių atvejus –> įtraukti juos į neprisijungus naudojamą duomenų rinkinį –> tobulinti agentą –> kartoti_.

## Dažnos problemos

Diegdami DI agentus gamybinėje aplinkoje galite susidurti su įvairiais iššūkiais. Štai kelios dažnos problemos ir galimi jų sprendimai:

| **Problema**    | **Galimas sprendimas**   |
| ------------- | ------------------ |
| DI agentas užduotis atlieka nenuosekliai | - Patikslinkite DI agentui pateikiamą užklausą; aiškiai apibrėžkite tikslus.<br>- Nustatykite, ar užduotis būtų naudinga suskaidyti į smulkesnes užduotis ir pavesti jas keliems agentams. |
| DI agentas patenka į nesibaigiančias kilpas  | - Nustatykite aiškias pabaigos sąlygas, kad agentas žinotų, kada sustabdyti procesą.<br>- Sudėtingoms samprotavimo ir planavimo užduotims naudokite didesnį modelį, specialiai pritaikytą samprotavimui. |
| DI agento įrankių iškvietimai veikia prastai   | - Išbandykite ir patikrinkite įrankio rezultatus už agento sistemos ribų.<br>- Patikslinkite apibrėžtus parametrus, užklausas ir įrankių pavadinimus.  |
| Kelių agentų sistema veikia nenuosekliai | - Patikslinkite kiekvienam agentui skirtas užklausas, kad jos būtų konkrečios ir skirtųsi viena nuo kitos.<br>- Sukurkite hierarchinę sistemą su „maršrutizavimo“ arba valdymo agentu, kuris nustatytų, kuris agentas tinkamiausias. |

Daugelį šių problemų lengviau nustatyti, jei įdiegta stebimumo sistema. Anksčiau aptarti pėdsakai ir metrikos padeda tiksliai nustatyti, kurioje agento darbo eigos vietoje kyla problemų, todėl derinimas ir optimizavimas tampa daug veiksmingesni.

## Sąnaudų valdymas

Štai kelios strategijos, padedančios valdyti DI agentų diegimo gamybinėje aplinkoje sąnaudas:

**Mažesnių modelių naudojimas:** Mažieji kalbos modeliai (SLM) gali gerai veikti tam tikrais agentų naudojimo atvejais ir gerokai sumažinti išlaidas. Kaip minėta anksčiau, geriausias būdas suprasti, kaip SLM veiks jūsų naudojimo atveju, yra sukurti vertinimo sistemą, kuri nustatytų ir palygintų jo našumą su didesnių modelių našumu. Apsvarstykite galimybę naudoti SLM paprastesnėms užduotims, pvz., ketinimų klasifikavimui ar parametrų išgavimui, o didesnius modelius pasilikti sudėtingiems samprotavimams.

**Maršrutizatoriaus modelio naudojimas:** Panaši strategija – naudoti įvairių modelių ir dydžių derinį. Užklausoms nukreipti pagal jų sudėtingumą į tinkamiausius modelius galite naudoti LLM,/SLM arba serverless funkciją. Tai taip pat padės sumažinti išlaidas ir užtikrinti našumą atliekant tinkamas užduotis. Pavyzdžiui, paprastas užklausas nukreipkite į mažesnius, greitesnius modelius, o brangius didelius modelius naudokite tik sudėtingoms samprotavimo užduotims.

**Atsakymų podėliavimas:** Dažnų užklausų ir užduočių atpažinimas bei atsakymų pateikimas dar prieš joms pasiekiant agentinę sistemą yra geras būdas sumažinti panašių užklausų kiekį. Galite net įdiegti procesą, kuris, pasitelkęs paprastesnius DI modelius, nustatytų, kiek užklausa panaši į podėlyje esančias užklausas. Ši strategija gali gerokai sumažinti išlaidas, kai dažnai užduodami klausimai ar naudojamos įprastos darbo eigos.

## Pažiūrėkime, kaip tai veikia praktiškai

Kad paleistumėte [Foundry vertinimo bloknotą](./code_samples/10-python-agent-framework.ipynb), užbaikite [kurso sąranką](../00-course-setup/README.md#verify-your-setup). Jo vertinimo priemonė naudoja tą patį modelio diegimą ir jai nereikia išorinės telemetrijos paslaugos.

Šios dalies [pavyzdiniame bloknote](./code_samples/10-expense_claim-demo.ipynb)pamatysime, kaip stebimumo įrankiais galime stebėti ir vertinti savo agentą.


### Turite daugiau klausimų apie DI agentus gamybinėje aplinkoje?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir susitikite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose bei gaukite atsakymus į klausimus apie DI agentus.

## Pasiruošę diegti?

Dabar žinote, kaip stebėti agentą naudojant pėdsakus, intervalus ir metrikas, taip pat kaip jį vertinti neprisijungus ir prisijungus. Šios idėjos plėtojamos vėlesnėse pamokose, įskaitant 16 pamoką apie diegimą dideliu mastu. Jei norite atskiro išsamaus kurso, kuriame gamybinės aplinkos praktika pritaikoma vienam agentui, peržiūrėkite:

**[DI agentų kūrimas nuo nulio iki gamybinės aplinkos](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** skirtas nuosekliai pereiti, naudojant vieną pavyzdį: **kūrėjų įvedimo į darbą agentą**. Šis agentas pereina visą gyvavimo ciklą:

- **Projektavimas**, tada **kūrimas** naudojant Microsoft Agent Framework.
- **Vertinimas** Microsoft Foundry aplinkoje, taikant šioje pamokoje aptartas vertinimo neprisijungus ir prisijungus idėjas.
- **Diegimas** kaip prieglobos agento ir paruošimas gamybinei aplinkai: valdymas, atmintis, MCP pagrįstas įrankių rinkinys ir A2A.

Šiame kurse gamybinės aplinkos sąvokos pristatomos keliose pamokose, o „Nuo nulio iki gamybinės aplinkos“ sujungia jas į nuoseklų viso ciklo kelią su vienu agentu.

## Ankstesnė pamoka

[Metakognicijos projektavimo šablonas](../09-metacognition/README.md)

## Kita pamoka

[Agentiniai protokolai](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->