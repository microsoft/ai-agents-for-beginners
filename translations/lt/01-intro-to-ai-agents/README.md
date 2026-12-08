[![Įvadas į DI agentus](../../../translated_images/lt/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Įvadas į DI agentus ir jų naudojimo atvejus

Sveiki atvykę į kursą **DI agentai pradedantiesiems**! Šiame kurse įgysite pagrindinių žinių ir gausite veikiantį kodą, padėsiantį pradėti kurti DI agentus nuo nulio.

Užsukite pasisveikinti <a href="https://discord.gg/kzRShWzttr" target="_blank">„Azure AI“ „Discord“ bendruomenėje</a> — joje gausu besimokančiųjų ir DI kūrėjų, kurie mielai atsakys į jūsų klausimus.

Prieš pradėdami kurti, įsitikinkime, kad iš tiesų suprantame, *kas yra* DI agentas ir kada verta jį naudoti.

---

## Įvadas

Šioje pamokoje aptariama:

- Kas yra DI agentai ir kokie jų tipai
- Kokioms užduotims DI agentai tinka geriausiai
- Pagrindiniai komponentai, kuriuos naudosite kurdami agentinį sprendimą

## Mokymosi tikslai

Baigę šią pamoką turėtumėte gebėti:

- Paaiškinti, kas yra DI agentas ir kuo jis skiriasi nuo įprasto DI sprendimo
- Žinoti, kada rinktis DI agentą (o kada jo nesirinkti)
- Nubraižyti paprasto agentinio sprendimo, skirto realaus pasaulio problemai, projektą

---

## DI agentų apibrėžimas ir tipai

### Kas yra DI agentai?

Štai paprastas būdas tai suprasti:

> **DI agentai yra sistemos, leidžiančios didiesiems kalbos modeliams (LLM) iš tikrųjų *ką nors daryti* — suteikiant jiems įrankius ir žinių veikti pasaulyje, o ne tik atsakyti į užklausas.**

Šiek tiek išsamiau:

- **Sistema** — DI agentas nėra vienas atskiras dalykas. Tai kartu veikiančių dalių rinkinys. Kiekvieno agento pagrindą sudaro trys komponentai:
  - **Aplinka** — erdvė, kurioje veikia agentas. Kelionių užsakymo agentui tai būtų pati užsakymo platforma.
  - **Jutikliai** — tai, kaip agentas nuskaito dabartinę aplinkos būseną. Mūsų kelionių agentas galėtų tikrinti viešbučių užimtumą ar skrydžių kainas.
  - **Vykdikliai** — tai, kaip agentas atlieka veiksmus. Kelionių agentas galėtų užsakyti kambarį, išsiųsti patvirtinimą arba atšaukti rezervaciją.

![Kas yra DI agentai?](../../../translated_images/lt/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Didieji kalbos modeliai** — agentai egzistavo dar iki LLM, tačiau būtent LLM suteikia šiuolaikiniams agentams tokią galią. Jie geba suprasti natūraliąją kalbą, įvertinti kontekstą ir neapibrėžtą naudotojo užklausą paversti konkrečiu veiksmų planu.

- **Veiksmų atlikimas** — be agento sistemos LLM tik generuoja tekstą. Agentinėje sistemoje LLM iš tikrųjų gali *vykdyti* veiksmus — ieškoti duomenų bazėje, iškviesti API, išsiųsti pranešimą.

- **Prieiga prie įrankių** — kokius įrankius agentas gali naudoti, priklauso nuo (1) aplinkos, kurioje jis veikia, ir (2) įrankių, kuriuos jam suteikti pasirinko kūrėjas. Kelionių agentas galėtų ieškoti skrydžių, bet negalėtų redaguoti klientų įrašų — viskas priklauso nuo to, ką prijungiate.

- **Atmintis ir žinios** — agentai gali turėti trumpalaikę atmintį (dabartinį pokalbį) ir ilgalaikę atmintį (klientų duomenų bazę, ankstesnes sąveikas). Kelionių agentas galėtų „atsiminti“, kad pageidaujate vietų prie lango.

---

### Skirtingi DI agentų tipai

Ne visi agentai kuriami vienodai. Štai pagrindinių tipų apžvalga, kaip pavyzdį naudojant kelionių užsakymo agentą:

| **Agento tipas** | **Ką jis daro** | **Kelionių agento pavyzdys** |
|---|---|---|
| **Paprasti refleksiniai agentai** | Vadovaujasi užkoduotomis taisyklėmis — neturi atminties ir neplanuoja. | Pamato skundą el. paštu → persiunčia jį klientų aptarnavimo skyriui. Ir viskas. |
| **Modeliu pagrįsti refleksiniai agentai** | Turi vidinį pasaulio modelį ir atnaujina jį kintant aplinkybėms. | Stebi ankstesnes skrydžių kainas ir pažymi maršrutus, kurių kainos staiga išaugo. |
| **Tikslais pagrįsti agentai** | Turi tikslą ir nustato, kaip jį pasiekti žingsnis po žingsnio. | Užsako visą kelionę (skrydžius, automobilį, viešbutį), pradedant nuo dabartinės jūsų vietos, kad nuvyktumėte į kelionės tikslą. |
| **Naudingumu pagrįsti agentai** | Ne tik randa *sprendimą*, bet ir pasveria kompromisus, kad rastų *geriausią* variantą. | Subalansuoja kainą ir patogumą, kad rastų kelionę, kuri geriausiai atitinka jūsų pageidavimus. |
| **Besimokantys agentai** | Laikui bėgant tobulėja mokydamiesi iš grįžtamojo ryšio. | Koreguoja būsimas užsakymų rekomendacijas pagal apklausų po kelionės rezultatus. |
| **Hierarchiniai agentai** | Aukštesnio lygmens agentas suskaido darbą į užduotis ir deleguoja jas žemesnio lygmens agentams. | Užklausa „atšaukti kelionę“ suskaidoma į užduotis: atšaukti skrydį, viešbutį ir automobilio nuomą — kiekvieną jų tvarko atskiras antrinis agentas. |
| **Daugelio agentų sistemos (MAS)** | Keli nepriklausomi agentai dirba kartu (arba konkuruoja). | Bendradarbiavimas: atskiri agentai tvarko viešbučius, skrydžius ir pramogas. Konkurencija: keli agentai varžosi, kuris užpildys viešbučio kambarius geriausia kaina. |

„Microsoft“ platformos taip pat klasifikuoja agentus pagal tai, kas valdo orkestravimą — logiką, kuri nusprendžia, koks veiksmas atliekamas toliau. Šie platformų pasirinkimai skiriasi nuo pirmiau aprašytų elgsena pagrįstų tipų: jūsų kelionių asistentas gali naudoti „Microsoft“ orkestravimą arba jūsų pačių kodą. Palyginkite parinktis [„Microsoft“ agentų tipų apžvalgoje 02 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kada naudoti DI agentus

Tai, kad *galite* naudoti DI agentą, dar nereiškia, kad visada *turėtumėte* tai daryti. Štai situacijos, kuriose agentai ypač naudingi:

![Kada naudoti DI agentus?](../../../translated_images/lt/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Atviro tipo problemos** — kai problemos sprendimo žingsnių neįmanoma iš anksto užprogramuoti. Reikia, kad LLM dinamiškai nustatytų veiksmų eigą.
- **Kelių žingsnių procesai** — užduotys, kurioms reikia naudoti įrankius per kelis etapus, o ne atlikti vieną paiešką ar generavimą.
- **Tobulėjimas laikui bėgant** — kai norite, kad sistema taptų išmanesnė, atsižvelgdama į naudotojų atsiliepimus ar aplinkos signalus.

Vėliau kurso pamokoje **Patikimų DI agentų kūrimas** išsamiau aptarsime, kada naudoti DI agentus (o kada *ne*).

---

## Agentinių sprendimų pagrindai

### Agentų kūrimas

Kuriant agentą pirmiausia reikia apibrėžti, *ką jis gali daryti* — jo įrankius, veiksmus ir elgseną.

Šiame kurse kaip pagrindinę platformą naudojame **Microsoft Foundry Agent Service**. Ji palaiko:

- Tiekėjų, tokių kaip „OpenAI“, „Mistral“ ir „Meta“ („Llama“), modelius
- Licencijuotus tiekėjų, tokių kaip „Tripadvisor“, duomenis
- Standartizuotus „OpenAPI 3.0“ įrankių apibrėžimus

### Agentiniai šablonai

Su LLM bendraujate naudodami raginimus. Dirbant su agentais ne visada įmanoma kiekvieną raginimą parengti rankiniu būdu — agentas turi atlikti veiksmus per daugelį žingsnių. Čia praverčia **agentiniai šablonai**. Tai pakartotinai naudojamos strategijos, padedančios patikimiau ir lengviau keičiamu būdu kurti raginimus LLM ir juos orkestruoti.

Šis kursas sudarytas pagal dažniausiai naudojamus ir naudingiausius agentinius šablonus.

### Agentinės sistemos

Agentinės sistemos suteikia kūrėjams paruoštus šablonus, įrankius ir infrastruktūrą agentams kurti. Jos palengvina:

- Įrankių ir galimybių prijungimą
- Agentų veiklos stebėjimą (ir klaidų šalinimą, kai kas nors nepavyksta)
- Kelių agentų bendradarbiavimą

Šiame kurse daugiausia dėmesio skiriame **Microsoft Agent Framework (MAF)**, skirtai gamybinei aplinkai parengtiems agentams kurti.

---

## Kodo pavyzdžiai

Prieš paleisdami „Python“ bloknotą, atlikite [kurso parengimo ir prisijungimo patikras](../00-course-setup/README.md#verify-your-setup). Pakanka asmeninės „Microsoft“ paskyros, turinčios prieigą prie „Foundry“ projekto.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Turite klausimų?

Prisijunkite prie [„Microsoft Foundry Discord“](https://discord.com/invite/ATgtXmAS5D), kad susipažintumėte su kitais besimokančiaisiais, dalyvautumėte konsultacijose ir bendruomenėje gautumėte atsakymus į klausimus apie DI agentus.


---

## Šio agento veikimo patikra (pasirinktinai)

Išmokę diegti agentus [16 pamokoje](../16-deploying-scalable-agents/README.md), galite atlikti greitą šios pamokos `TravelAgent` patikrą po diegimo, naudodami paruoštą katalogą [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Kaip jį paleisti, žr. [`tests/README.md`](../tests/README.md).

---

## Ankstesnė pamoka

[Kurso parengimas](../00-course-setup/README.md)

## Kita pamoka

[Agentinių sistemų tyrinėjimas](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->