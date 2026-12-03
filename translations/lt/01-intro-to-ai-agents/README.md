[![Įvadas į DI agentus](../../../translated_images/lt/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šio pamokos vaizdo įrašą)_

# Įvadas į DI agentus ir agentų naudojimo atvejus

Sveiki atvykę į **DI agentų pradedantiesiems** kursą! Šis kursas suteiks jums pagrindines žinias — ir realiojo veikiantį kodą — kad galėtumėte pradėti kurti DI agentus nuo nulio.

Prisijunkite pasisveikinti <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure DI Discord bendruomenėje</a> — joje gausu besimokančiųjų ir DI kūrėjų, kurie mielai atsakys į jūsų klausimus.

Prieš pradėdami kurti, įsitikinkime, kad iš tikrųjų suprantame, kas yra DI agentas *ir* kada verta jį naudoti.

---

## Įvadas

Šioje pamokoje aptarsime:

- Kas yra DI agentai ir kokie skirtingi jų tipai egzistuoja
- Kokiems uždaviniams DI agentai tinka geriausiai
- Pagrindines sudedamąsias dalis, kurias naudosite projektuodami agentinį sprendimą

## Mokymosi tikslai

Šios pamokos pabaigoje turėtumėte gebėti:

- Paaiškinti, kas yra DI agentas ir kuo jis skiriasi nuo įprasto DI sprendimo
- Žinoti, kada verta naudoti DI agentą (ir kada ne)
- Nubrėžti bazinį agentinio sprendimo dizainą realaus pasaulio problemai

---

## DI agentų apibrėžimas ir DI agentų tipai

### Kas yra DI agentai?

Štai paprastas būdas tai suprasti:

> **DI agentai yra sistemos, leidžiančios Didiesiems Kalbos Modeliams (DKM) iš tikrųjų *ką nors daryti* — suteikiant jiems įrankius ir žinias veikti pasaulyje, o ne tik atsakyti į užklausas.**

Paaiškinkime šiek tiek plačiau:

- **Sistema** — DI agentas nėra vienas dalykas. Tai yra dalių visuma, veikiančių kartu. Kiekvienas agentas turi tris pagrindines dalis:
  - **Aplinka** — Erdvė, kurioje veikia agentas. Kelionių užsakymo agentui tai būtų pats užsakymo platformos veiksmas.
  - **Jutikliai** — Kaip agentas stebi savo aplinkos būseną. Mūsų kelionių agentas gali tikrinti viešbučių prieinamumą ar skrydžių kainas.
  - **Veikėjai** — Kaip agentas atlieka veiksmus. Kelionių agentas gali užsakyti kambarį, siųsti patvirtinimą arba atšaukti rezervaciją.

![Kas yra DI agentai?](../../../translated_images/lt/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Didieji Kalbos Modeliai** — Agentai egzistavo dar prieš DKM, bet šie modeliai suteikia šiuolaikiniams agentams didžiulę galią. Jie supranta natūralią kalbą, įvertina kontekstą ir paverčia neaiškią vartotojo užklausą konkrečiu veiksmų planu.

- **Atlieka veiksmus** — Be agentų sistemos, DKM tik generuoja tekstą. Agentų sistemoje DKM gali iš tikrųjų *įgyvendinti* žingsnius — ieškoti duomenų bazėje, kviesti API, siųsti žinutę.

- **Prieiga prie įrankių** — Kokius įrankius agentas gali naudoti, priklauso nuo (1) aplinkos, kurioje jis veikia, ir (2) ką kūrėjas jam suteikė. Kelionių agentas gali ieškoti skrydžių, bet negalėti redaguoti klientų įrašų — visa tai priklauso nuo to, ką jį sujungiate.

- **Atmintis + Žinios** — Agentai gali turėti trumpalaikę atmintį (dabartinį pokalbį) ir ilgalaikę atmintį (klientų duomenų bazę, praeities sąveikas). Kelionių agentas gali "prisiminti", kad jūs mėgstate sėdėti prie lango.

---

### Skirtingi DI agentų tipai

Ne visi agentai sukurti vienodai. Štai pagrindinių tipų apžvalga, naudojant kelionių užsakymo agentą kaip pavyzdį:

| **Agentų tipas** | **Ką jis daro** | **Kelionių agento pavyzdys** |
|---|---|---|
| **Paprastieji refleksiniai agentai** | Laikosi griežtai užprogramuotų taisyklių — be atminties, be planavimo. | Pamato skundą el. paštu → perduoda klientų aptarnavimui. Viskas. |
| **Modeliu pagrįsti refleksiniai agentai** | Turi vidinį pasaulio modelį ir atnaujina jį, kai kas nors keičiasi. | Sekioja istorines skrydžių kainas ir įspėja apie staigų maršrutų brangimą. |
| **Tikslo pagrindu veikiantys agentai** | Turi tikslą ir žingsnis po žingsnio aiškinasi, kaip jo pasiekti. | Rezervuoja visą kelionę (skrydžius, automobilį, viešbutį) nuo dabartinės vietos, kad nuvestų jus į paskirties vietą. |
| **Naudingumo pagrindu veikiantys agentai** | Nepaieško tiesiog *sprendimo*, o randa *geriausią* sprendimą, įvertindami kompromisus. | Subalansuoja kainą ir patogumą, kad rastų kelionę, geriausiai atitinkančią jūsų pageidavimus. |
| **Mokymosi agentai** | Tobulėja laikui bėgant, mokydamiesi iš atsiliepimų. | Koreguoja būsimus užsakymų pasiūlymus pagal po kelionės apklausų rezultatus. |
| **Hierarchiniai agentai** | Aukšto lygio agentas darbus skirsto į potikslus ir perduoda žemesnio lygio agentams. | Užklausa "atšaukti kelionę" padalijama į: atšaukti skrydį, atšaukti viešbutį, atšaukti automobilių nuomą — kiekvieną aptarnauja subagentas. |
| **Daugiagentinės sistemos (MAS)** | Keli nepriklausomi agentai dirba kartu (arba konkuruoja). | Bendradarbiaujantys: atskiri agentai rūpinasi viešbučiais, skrydžiais ir pramogomis. Konkurencingi: keli agentai varžosi, kas geriausią kainą pasiūlys už viešbučio kambarius. |

„Microsoft“ platformos taip pat skirsto agentus pagal tai, kas valdo orkestraciją — logiką, nusprendžiančią, koks žingsnis bus vykdomas toliau. Šie platformos pasirinkimai yra atskiri nuo aukščiau aprašytų elgesio tipų: jūsų kelionių asistentas gali naudotis „Microsoft“ orkestracija arba jūsų pačių kodu. Palyginkite galimybes [Microsoft agentų tipų apžvalgoje 02 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kada naudoti DI agentus

Tai, kad galite naudoti DI agentą, nereiškia, kad visada turėtumėte. Štai situacijos, kuriose agentai tikrai puikiai pasitarnauja:

![Kada naudoti DI agentus?](../../../translated_images/lt/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Atviri uždaviniai** — Kai sprendimo žingsnių negalima iš anksto užprogramuoti. Reikia, kad DKM dinamiškai rastų kelią.
- **Daugiapakopiai procesai** — Užduotys, kurios reikalauja naudoti įrankius per kelis žingsnius, ne tik vieną paiešką ar generavimą.
- **Tobulėjimas laikui bėgant** — Kai norite, kad sistema taptų išmanesnė, remdamasi naudotojų atsiliepimais ar aplinkos signalais.

Daugiau gilinsimės į tai, kada (ir kada *ne*) naudoti DI agentus vėlesnėje kurso pamokoje **Patikimų DI agentų kūrimas**.

---

## Agentinių sprendimų pagrindai

### Agentų kūrimas

Pirmas žingsnis kuriant agentą yra apibrėžti, *ką jis gali daryti* — kokie yra jo įrankiai, veiksmai ir elgesys.

Šiame kurse mes naudojame **Microsoft Foundry Agent Service** kaip pagrindinę platformą. Ji palaiko:

- Modelius iš tiekėjų kaip OpenAI, Mistral ir Meta (Llama)
- Licencijuotus duomenis iš tiekėjų kaip Tripadvisor
- Standartizuotus OpenAPI 3.0 įrankių aprašymus

### Agentiniai modeliai

Komunikuojate su DKM per užklausas. Su agentais ne visada galima rankiniu būdu kuri kiekvieną užklausą — agentas turi veikti daug žingsnių iš eilės. Čia prisideda **Agentiniai modeliai**. Tai pakartotinai naudojamos strategijos, skirtos LKM užklausoms ir orkestracijai valdyti patikimesniu bei mastomu būdu.

Šis kursas struktūrizuotas pagal dažniausiai naudojamus ir naudingiausius agentinius modelius.

### Agentinės sistemos karkasai

Agentinės sistemos karkasai suteikia kūrėjams paruoštus šablonus, įrankius ir infrastruktūrą agentams kurti. Tai palengvina:

- Įrankių ir gebėjimų prijungimą
- Stebėti, ką agentas veikia (ir taisyti klaidas, kai jos atsiranda)
- Bendradarbiauti tarp kelių agentų

Šiame kurse dėmesys skiriamas **Microsoft Agent Framework (MAF)**, skirtam gamybai paruoštų agentų kūrimui.

---

## Kodo pavyzdžiai

Norite pamatyti veikimo pavyzdį? Štai šios pamokos kodo pavyzdžiai:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Turite klausimų?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kad susisiektumėte su kitais besimokančiais, dalyvautumėte konsultacijose ir gautumėte atsakymus į savo DI agentų klausimus iš bendruomenės.


---

## Paprastas šio agento testavimas (pasirinktinai)

Kai išmoksite diegti agentus [16 pamokoje](../16-deploying-scalable-agents/README.md), galėsite pridėti greitą po diegimo sveikatos patikrinimą šios pamokos `TravelAgent` naudodami paruoštą katalogą [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Pažiūrėkite [`tests/README.md`](../tests/README.md), kaip jį paleisti.

---

## Ankstesnė pamoka

[Kurso nustatymai](../00-course-setup/README.md)

## Kita pamoka

[Agentinių karkasų tyrinėjimas](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->