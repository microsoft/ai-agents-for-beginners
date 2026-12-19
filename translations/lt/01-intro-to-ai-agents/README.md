[![Įvadas į DI agentus](../../../translated_images/lt/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Įvadas į DI agentus ir jų taikymo atvejus

Sveiki atvykę į kursą **DI agentai pradedantiesiems** !! Šiame kurse įgysite pagrindinių žinių ir gausite veikiančio kodo, kuris padės pradėti kurti DI agentus nuo nulio.

Užsukite į <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord bendruomenę</a> — joje gausu besimokančiųjų ir DI kūrėjų, kurie mielai atsakys į klausimus.

Prieš pradėdami kurti, įsitikinkime, kad iš tiesų suprantame, kas yra DI agentas *ir* kada verta jį naudoti.

---

## Įvadas

Šioje pamokoje aptarsime:

- Kas yra DI agentai ir kokie jų tipai egzistuoja
- Kokioms užduotims DI agentai tinka geriausiai
- Pagrindinius elementus, kuriuos naudosite kurdami agentinį sprendimą

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti, kas yra DI agentas ir kuo jis skiriasi nuo įprasto DI sprendimo
- Žinoti, kada rinktis DI agentą (o kada jo nesirinkti)
- Nubraižyti pagrindinį agentinio sprendimo realiai problemai projektą

---

## DI agentų apibrėžimas ir jų tipai

### Kas yra DI agentai?

Štai paprastas būdas tai suprasti:

> **DI agentai yra sistemos, leidžiančios didiesiems kalbos modeliams (DKM) iš tikrųjų *veikti* — suteikiant jiems įrankių ir žinių, kad jie galėtų veikti pasaulyje, o ne tik atsakyti į užklausas.**

Panagrinėkime tai išsamiau:

- **Sistema** — DI agentas nėra vienas atskiras dalykas. Tai kartu veikiančių dalių visuma. Kiekvieną agentą iš esmės sudaro trys dalys:
  - **Aplinka** — Erdvė, kurioje veikia agentas. Kelionių užsakymo agentui tai būtų pati užsakymų platforma.
  - **Jutikliai** — Kaip agentas nuskaito dabartinę aplinkos būseną. Mūsų kelionių agentas galėtų tikrinti viešbučių užimtumą arba skrydžių kainas.
  - **Vykdikliai** — Kaip agentas atlieka veiksmus. Kelionių agentas galėtų užsakyti kambarį, išsiųsti patvirtinimą arba atšaukti rezervaciją.

![Kas yra DI agentai?](../../../translated_images/lt/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Didieji kalbos modeliai** — Agentai egzistavo dar iki DKM, tačiau būtent DKM suteikia šiuolaikiniams agentams tiek daug galios. Jie gali suprasti natūralią kalbą, samprotauti atsižvelgdami į kontekstą ir neaiškų naudotojo prašymą paversti konkrečiu veiksmų planu.

- **Veiksmų atlikimas** — Be agento sistemos DKM tik generuoja tekstą. Agentų sistemoje DKM gali iš tikrųjų *vykdyti* veiksmus, pvz., ieškoti duomenų bazėje, iškviesti API ar išsiųsti pranešimą.

- **Prieiga prie įrankių** — Kokius įrankius gali naudoti agentas, priklauso nuo (1) aplinkos, kurioje jis veikia, ir nuo (2) to, kokius įrankius jam suteikti nusprendė kūrėjas. Kelionių agentas galėtų ieškoti skrydžių, bet negalėtų redaguoti klientų įrašų — viskas priklauso nuo to, ką prijungsite.

- **Atmintis ir žinios** — Agentai gali turėti trumpalaikę atmintį (dabartinį pokalbį) ir ilgalaikę atmintį (klientų duomenų bazę, ankstesnes sąveikas). Kelionių agentas galėtų „atsiminti“, kad pageidaujate vietos prie lango.

---

### Skirtingi DI agentų tipai

Ne visi agentai kuriami vienodai. Toliau pateikiama pagrindinių tipų apžvalga, kaip pavyzdį naudojant kelionių užsakymo agentą:

| **Agento tipas** | **Ką jis daro** | **Kelionių agento pavyzdys** |
|---|---|---|
| **Paprasti refleksiniai agentai** | Vadovaujasi griežtai užkoduotomis taisyklėmis — neturi atminties ir neplanuoja. | Pastebi skundą el. paštu → persiunčia jį klientų aptarnavimo skyriui. Tiek ir tepadaro. |
| **Modeliu pagrįsti refleksiniai agentai** | Turi vidinį pasaulio modelį ir jį atnaujina kintant aplinkybėms. | Stebi istorines skrydžių kainas ir pažymi maršrutus, kurių kainos staiga išaugo. |
| **Tikslais pagrįsti agentai** | Turi tikslą ir nustato, kaip jį pasiekti žingsnis po žingsnio. | Užsako visą kelionę (skrydžius, automobilį, viešbutį) nuo dabartinės jūsų vietos iki kelionės tikslo. |
| **Naudingumu pagrįsti agentai** | Ne tik randa *vieną* sprendimą, bet ir atranda *geriausią* įvertinę kompromisus. | Derina kainą ir patogumą, kad rastų kelionę, geriausiai atitinkančią jūsų pageidavimus. |
| **Besimokantys agentai** | Laikui bėgant tobulėja mokydamiesi iš grįžtamojo ryšio. | Koreguoja būsimas užsakymo rekomendacijas pagal apklausų po kelionės rezultatus. |
| **Hierarchiniai agentai** | Aukštesnio lygio agentas suskaido darbą į mažesnes užduotis ir perduoda jas žemesnio lygio agentams. | Prašymas „atšaukti kelionę“ suskaidomas į užduotis: atšaukti skrydį, viešbutį ir automobilio nuomą — kiekviena jų pavedama atskiram agentui. |
| **Daugelio agentų sistemos (DAS)** | Keli nepriklausomi agentai, veikiantys kartu (arba konkuruojantys). | Bendradarbiavimas: atskiri agentai rūpinasi viešbučiais, skrydžiais ir pramogomis. Konkurencija: keli agentai varžosi, kas pasiūlys viešbučio kambarį geriausia kaina. |

„Microsoft“ platformose agentai taip pat klasifikuojami pagal tai, kas vykdo orkestravimą — logiką, nulemiančią, kuris žingsnis atliekamas toliau. Šie platformos pasirinkimai nepriklauso nuo pirmiau aptartų, elgsena pagrįstų tipų: jūsų kelionių asistentas gali naudoti „Microsoft“ orkestravimą arba jūsų pačių kodą. Palyginkite parinktis skiltyje [„Microsoft“ agentų tipai trumpai (02 pamoka)](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kada naudoti DI agentus

Tai, kad *galite* naudoti DI agentą, nereiškia, jog visada *turėtumėte*. Štai situacijos, kuriose agentai ypač praverčia:

![Kada naudoti DI agentus?](../../../translated_images/lt/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Atviro tipo problemos** — Kai problemos sprendimo žingsnių neįmanoma iš anksto užprogramuoti. Reikia, kad DKM dinamiškai nustatytų veiksmų seką.
- **Kelių žingsnių procesai** — Užduotys, kurioms reikia naudoti įrankius per kelis veiksmus, o ne tik atlikti vieną paiešką ar generavimą.
- **Tobulėjimas laikui bėgant** — Kai norite, kad sistema tobulėtų atsižvelgdama į naudotojų atsiliepimus ar aplinkos signalus.

Išsamiau panagrinėsime, kada (ir kada *ne*) naudoti DI agentus pamokoje **Patikimų DI agentų kūrimas** vėliau šiame kurse.

---

## Agentinių sprendimų pagrindai

### Agentų kūrimas

Pirmiausia, kuriant agentą, reikia apibrėžti, *ką jis gali daryti* — kokius įrankius, veiksmus ir elgseną jis turi.

Šiame kurse kaip pagrindinę platformą naudojame **Microsoft Foundry Agent Service** . Ji palaiko:

- Įvairių teikėjų, pvz., „OpenAI“, „Mistral“ ir „Meta“, modelius („Llama“)
- Licencijuotus teikėjų, pvz., „Tripadvisor“, duomenis
- Standartizuotus OpenAPI 3.0 įrankių aprašus

### Agentinės kūrimo schemos

Su DKM bendraujate naudodami užklausas. Dirbant su agentais ne visada įmanoma kiekvieną užklausą parengti rankiniu būdu — agentas turi atlikti veiksmus per daugelį žingsnių. Čia praverčia **agentinės kūrimo schemos** . Tai pakartotinai naudojamos strategijos, leidžiančios patikimiau ir efektyviau kurti DKM užklausas bei orkestruoti jų veikimą.

Šis kursas sudarytas remiantis dažniausiai naudojamomis ir naudingiausiomis agentinėmis kūrimo schemomis.

### Agentų kūrimo sistemos

Agentų kūrimo sistemos suteikia kūrėjams paruoštus šablonus, įrankius ir infrastruktūrą agentams kurti. Jos palengvina:

- Įrankių ir funkcijų prijungimą
- Agento veiksmų stebėjimą (ir klaidų paiešką, kai kas nors nepavyksta)
- Kelių agentų bendradarbiavimą

Šiame kurse daugiausia dėmesio skirsime **Microsoft Agent Framework (MAF)** ir naudosime ją gamybinėms sistemoms paruoštiems agentams kurti.

---

## Kodo pavyzdžiai

Prieš paleisdami „Python“ bloknotą, atlikite [kurso sąrankos ir prisijungimo patikras](../00-course-setup/README.md#verify-your-setup). Pakanka asmeninės „Microsoft“ paskyros, turinčios prieigą prie „Foundry“ projekto.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Turite klausimų?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir bendraukite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose bei gaukite bendruomenės atsakymus į klausimus apie DI agentus.


---

## Agento veikimo patikra (Pasirinktinai)

Išmokę diegti agentus [16 pamokoje](../16-deploying-scalable-agents/README.md), galite įtraukti greitą šios pamokos agento būklės patikrą po įdiegimo `TravelAgent` naudodami paruoštą katalogą [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Žr. [`tests/README.md`](../tests/README.md) , kaip ją paleisti.

---

## Ankstesnė pamoka

[Kurso sąranka](../00-course-setup/README.md)

## Kita pamoka

[Agentinių kūrimo sistemų apžvalga](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->