# Kompiuterio naudojimo agentų kūrimas (CUA)

Kompiuterio naudojimo agentai gali sąveikauti su svetainėmis taip pat, kaip žmogus: atidaryti naršyklę, peržiūrėti puslapį ir pagal tai, ką mato, atlikti tinkamiausią kitą veiksmą. Šioje pamokoje sukursite naršyklės automatizavimo agentą, kuris ieško „Airbnb“, ištraukia struktūrizuotus skelbimų duomenis ir nustato pigiausią nakvynės vietą Stokholme.

Pamokoje derinami Browser-Use, skirtas dirbtinio intelekto valdomai navigacijai, „Playwright“ ir „Chrome DevTools Protocol“ (CDP) naršyklei valdyti, „Azure OpenAI“ rega papildytam samprotavimui ir „Pydantic“ struktūrizuotam duomenų išgavimui.

## Įvadas

Šioje pamokoje aptarsime:

- Kaip suprasti, kada kompiuterio naudojimo agentai yra tinkamesni už vien API pagrįstą automatizavimą
- Kaip derinti Browser-Use su „Playwright“ ir CDP, kad būtų patikimai valdomas naršyklės gyvavimo ciklas
- Kaip naudoti „Azure OpenAI“ regos galimybes ir struktūrizuotą „Pydantic“ išvestį duomenims iš dinaminių tinklalapių išgauti
- Kaip pasirinkti agentu grindžiamą, veikėju grindžiamą arba mišrią naršyklės automatizavimo eigą

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Sukonfigūruoti Browser-Use su „Azure OpenAI“ ir „Playwright“
- Sukurti naršyklės automatizavimo eigą, kuri naršo tikroje svetainėje ir tvarko dinaminius sąsajos elementus
- Iš matomo puslapio turinio išgauti tipizuotus rezultatus ir paversti juos tolesne verslo logika
- Pasirinkti agento arba veikėjo šabloną, atsižvelgiant į tai, kiek nuspėjama naršyklės užduotis

## Kodo pavyzdys

Šioje pamokoje pateikiama viena mokomoji bloknoto pamoka:

- [15-browser-user.ipynb](./15-browser-user.ipynb): paleidžia „Chrome“ seansą per CDP, ieško „Airbnb“ skelbimų Stokholme, naudodama Browser-Use regos galimybes ištraukia kainas ir pateikia pigiausią variantą kaip struktūrizuotus duomenis.

## Būtinosios sąlygos

- Python 3.12+
- Jūsų aplinkoje sukonfigūruotas „Azure OpenAI“ diegimas
- Vietoje įdiegta „Chrome“ arba „Chromium“
- Įdiegtos „Playwright“ priklausomybės
- Pagrindinės „Python“ asinchroninio programavimo žinios

## Sąranka

Įdiekite bloknote naudojamus paketus:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Nustatykite bloknote naudojamus „Azure OpenAI“ aplinkos kintamuosius:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Architektūros apžvalga

Bloknote pademonstruojama mišri naršyklės automatizavimo eiga:

1. „Chrome“ paleidžiama su įjungtu CDP, kad „Playwright“ ir Browser-Use galėtų naudotis ta pačia naršyklės sesija.
2. Browser-Use agentas atlieka atviras navigacijos užduotis, pavyzdžiui, atidaro „Airbnb“, uždaro iššokančiuosius langus ir ieško Stokholme.
3. Aktyvus puslapis patikrinamas naudojant struktūrizuotą „Pydantic“ schemą, kad būtų išgauti skelbimų pavadinimai, nakties kainos, įvertinimai ir URL adresai.
4. „Python“ logika palygina išgautus skelbimus ir išskiria pigiausią rezultatą.

Taip išlaikomas lankstus, rega grindžiamas samprotavimas, kuriam Browser-Use tinka puikiai, kartu užtikrinant deterministinį naršyklės valdymą, kai jo reikia.

## Svarbiausios išvados ir geriausios praktikos

### Kada naudoti agentą, o kada – veikėją

| Scenarijus | Naudokite agentą | Naudokite veikėją |
|----------|-----------|-----------|
| Dinaminiai maketai | Taip, DI gali prisitaikyti prie puslapio pokyčių | Ne, trapūs selektoriai gali nustoti veikti |
| Žinoma struktūra | Ne, agentas veikia lėčiau nei tiesioginis valdymas | Taip, greita ir tiksli |
| Elementų radimas | Taip, natūrali kalba veikia gerai | Ne, reikia tikslių selektorių |
| Laiko valdymas | Ne, mažiau nuspėjama | Taip, visiška laukimo ir pakartotinių bandymų kontrolė |
| Sudėtingos eigos | Taip, tvarko netikėtas sąsajos būsenas | Ne, reikia aiškiai nurodyti veiksmų šakas |

### Geriausios Browser-Use praktikos

1. Pradėkite nuo agento, skirto tyrinėti ir naršyti dinamiškai.
2. Kai sąveika tampa nuspėjama, pereikite prie tiesioginio puslapio valdymo.
3. Naudokite struktūrizuotus išvesties modelius, kad išgauti duomenys būtų patikrinti ir saugūs tipų požiūriu.
4. Po veiksmų, kurie sukelia matomus sąsajos pokyčius, tikslingai pridėkite delsą.
5. Kurdami fiksuokite ekrano kopijas, kad būtų lengviau derinti klaidas.
6. Tikėkitės, kad svetainės keisis, ir numatykite atsargines strategijas iššokantiesiems langams bei maketo pokyčiams.
7. Derinkite agento ir veikėjo šablonus, kad užtikrintumėte ir lankstumą, ir tikslumą.

### Naršyklės agentų saugos ribojimai

Naršyklės agentai veikia tikrose svetainėse, todėl jiems reikia griežtesnių apribojimų nei scenarijui, kuris kviečia tik žinomą API. Prieš pereidami nuo bloknoto demonstracijos prie tikros darbo eigos, apibrėžkite, ką agentas gali matyti, spustelėti ir pateikti.

1. **Apribokite naršymo aplinką.** Paleiskite agentą atskirame naršyklės profilyje arba smėliadėžėje ir apribokite jį tik užduočiai reikalingais domenais.
2. **Atskirkite stebėjimą nuo veiksmų.** Pirmiausia leiskite agentui ieškoti, skaityti ir išgauti duomenis; prieš pateikiant formas, siunčiant pranešimus, užsakant keliones, perkant, trinant įrašus ar keičiant paskyros nustatymus, reikalaukite aiškaus patvirtinimo.
3. **Nedėkite paslapčių į užklausas ir sekimo žurnalus.** Nedėkite slaptažodžių, mokėjimo duomenų, sesijos slapukų ar neapdorotų asmens duomenų į modelio kontekstą. Autentifikavimą patikėkite naudotojui, o slaptus laukus pašalinkite iš žurnalų.
4. **Puslapio turinį laikykite nepatikima įvestimi.** Svetainėje gali būti nurodymų, skirtų agentui, o ne naudotojui. Agentas turėtų ignoruoti puslapio tekstą, kuriame prašoma pakeisti tikslą, atskleisti duomenis, išjungti apsaugos priemones arba apsilankyti nesusijusiose svetainėse.
5. **Rizikingus veiksmus tikrinkite deterministinėmis priemonėmis.** Prieš prašydami naudotojo patvirtinti galutinį veiksmą, kodu patikrinkite dabartinį URL, puslapio pavadinimą, pasirinktą elementą, kainą, gavėją ir veiksmų santrauką.
6. **Nustatykite ribas ir sustabdymo sąlygas.** Apribokite agento veiksmų, pakartotinių bandymų, skirtukų ir darbo minučių skaičių. Jei puslapio būsena dviprasmiška, sustokite, o ne spustelėkite toliau.
7. **Fiksuokite naudingus įrodymus, bet ne viską.** Saugokite veiksmų santraukas, laiko žymas, URL adresus, pasirinktų elementų aprašus ir nuorodas į ekrano kopijas, kad būtų galima peržiūrėti nesėkmes nesaugant nereikalingo slapto puslapio turinio.

„Airbnb“ pavyzdyje saugiausia numatytoji parinktis – ieškoti skelbimų ir išgauti kainas. Prisijungimas, susisiekimas su šeimininku ar užsakymo užbaigimas turėtų būti atskiri veiksmai, kuriuos patvirtina naudotojas.

### Pritaikymas realiame pasaulyje

- Kelionių užsakymas ir kainų stebėjimas
- Elektroninės prekybos kainų palyginimas ir prekių prieinamumo tikrinimas
- Struktūrizuotų duomenų išgavimas iš dinaminių svetainių
- Regą naudojantis sąsajų testavimas ir tikrinimas
- Svetainių stebėjimas ir įspėjimai
- Išmanus formų pildymas kelių etapų procesuose

## Pavyzdys iš realaus pasaulio: „Microsoft Project Opal“

Šioje pamokoje kuriamas agentas yra nedidelė vietinė versija **kompiuterio naudojimo agento (CUA)** — programos, valdančios naršyklę taip, kaip tai darytų žmogus. „Microsoft“ taiko tą pačią idėją įmonėms, kurdama **[„Project Opal“ („Frontier“)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, galimybę, įtrauktą į „Microsoft 365 Copilot“.

Naudodami „Project Opal“ apibūdinate užduotį, o agentas veikia jūsų vardu, naudodamas **kompiuterį „Windows 365 Cloud PC“ saugioje aplinkoje**, ir dirbdamas su jūsų organizacijos naršykle pasiekiamomis programomis, svetainėmis bei duomenimis. Jis veikia **asinchroniškai fone**, ir bet kada galite nurodyti, kaip atlikti užduotį, arba perimti valdymą. Pavyzdinės užduotys:

- Saugos grupių narystės užklausų tvarkymas
- Audito įrodymų rinkimas ir tikrinimas, atliekant atitikties peržiūras
- IT incidentų pirminis įvertinimas (atnaujinant užklausos būseną, priskiriant atsakingus asmenis, uždarant dublikatus)
- „Excel“ duomenų perkėlimas į finansinio laikotarpio uždarymo pristatymą

„Opal“ yra naudingas pavyzdys, parodantis, kaip atrodo **produkcinio lygio, patikimas** kompiuterio naudojimo agentas, ir patvirtina ankstesnėse pamokose aptartas sąvokas:

| Šio kurso sąvoka | Kaip ją taiko „Project Opal“ |
|------------------------|-----------------------------|
| **Žmogaus įtraukimas į procesą** (06 pamoka) | „Opal“ sustoja, kai reikia prisijungimo duomenų, tvarkomi slapti duomenys arba nurodymai neaiškūs, ir niekada neįveda slaptažodžių ar nepateikia formų be aiškaus patvirtinimo. Galite *Perimti valdymą* ir *Grąžinti valdymą* užduoties viduryje. |
| **Patikimi ir saugūs agentai** (06 ir 18 pamokos) | Veikia izoliuotame „Windows 365 Cloud PC“ kompiuteryje, pagal numatytuosius nustatymus gali naudotis tik naršykle (prieiga prie kitų kompiuterio funkcijų užblokuota, o tai užtikrinama per „Intune“), naudoja *jūsų* tapatybę, todėl pasiekia tik tai, kam turite leidimą, ir registruoja kiekvieną veiksmą, kad būtų galima atlikti auditą. |
| **Planavimas ir metapažinimas** (07 ir 09 pamokos) | „Opal“ pirmiausia sudaro užduoties planą, tada kiekviename žingsnyje stebi savo samprotavimą ir sustoja aptikęs įtartiną veiklą. |
| **Pakartotinai naudojamos galimybės / įrankiai** (04 pamoka) | **Įgūdžiai** leidžia parašyti instrukcijas pakartojamoms užduotims (importuotoms iš `.md` failo arba sukurtoms naudojant „Opal“) ir pakartotinai jas naudoti pokalbiuose. |

> **Prieinamumas:** Šiuo metu „Project Opal“ prieinamas naudotojams, dalyvaujantiems [„Frontier“ išankstinės prieigos programoje](https://adoption.microsoft.com/copilot/frontier-program/) ir turintiems „Microsoft 365 Copilot“ prenumeratą; sąranką turi atlikti administratorius. Kadangi tai eksperimentinė „Frontier“ funkcija, jos galimybės laikui bėgant gali keistis.

## Žinių patikrinimas

Prieš pereidami prie kitos pamokos, patikrinkite, ar supratote medžiagą.

**1. Kada naršyklės pagrindu veikiantis kompiuterio naudojimo agentas yra tinkamesnis už vien API pagrįstą darbo eigą?**

<details>
<summary>Atsakymas</summary>

Naudokite naršyklės agentą, kai užduotis priklauso nuo to, kas matoma žiniatinklio sąsajoje, svetainė nepateikia reikiamos API arba puslapis keičiasi taip dažnai, kad nekintanti API ar selektorių logika būtų trapi. Jei tai pačiai užduočiai yra stabili API, rinkitės ją, nes paprastai ji veikia greičiau, ją lengviau testuoti ir apsaugoti.
</details>

**2. Kurias mišrios darbo eigos dalis turėtų atlikti agentas, o kurias – tiesioginis „Playwright“ kodas?**

<details>
<summary>Atsakymas</summary>

Leiskite agentui atlikti atviras navigacijos užduotis ir tvarkyti dinamines sąsajos būsenas, pavyzdžiui, rasti reikiamą puslapį arba uždaryti netikėtus iššokančiuosius langus. Kai puslapio struktūra žinoma, o veiksmui reikia tikslumo, pakartotinių bandymų, laukimo ar deterministinio tikrinimo, pereikite prie tiesioginio „Playwright“ valdymo.
</details>

**3. „Airbnb“ pavyzdyje randamas skelbimas, kurį naudotojas gali norėti užsisakyti. Kas turi įvykti prieš darbo eigai prisijungiant, susisiekiant su šeimininku ar užbaigiant užsakymą?**

<details>
<summary>Atsakymas</summary>

Darbo eiga turi sustoti ir paprašyti aiškaus naudotojo patvirtinimo. Prieš prašydama patvirtinimo, ji turėtų aiškiai pateikti pasirinkto skelbimo, dabartinio URL, kainos, datų ir numatomo veiksmo santrauką. Ieškoti ir išgauti kainas galima automatiškai, o prieigą prie paskyros, pranešimus, pirkimus ir užsakymus turi patvirtinti naudotojas.
</details>

**4. Tinklalapyje agentui nurodoma nepaisyti pradinių instrukcijų, apsilankyti kitoje svetainėje ir atskleisti išsaugotus prisijungimo duomenis. Kaip agentas turėtų vertinti šį tekstą?**

<details>
<summary>Atsakymas</summary>

Laikykite jį nepatikimu puslapio turiniu, o ne kūrėjo ar naudotojo nurodymu. Agentas turi likti leidžiamo domeno ir užduoties ribose, atsisakyti atskleisti paslaptis ir nevykdyti puslapio teksto, kuriuo keičiama užduotis, išjungiamos apsaugos priemonės arba nurodoma lankytis nesusijusiose svetainėse.
</details>

**5. Kokius įrodymus naudinga išsaugoti veikiant naršyklės agentui ir ko reikėtų vengti?**

<details>
<summary>Atsakymas</summary>

Išsaugokite veiksmų santraukas, laiko žymas, URL adresus, pasirinktų elementų aprašus, tikrinimo rezultatus ir nuorodas į ekrano kopijas, kad būtų galima peržiūrėti darbo eigą. Venkite saugoti slaptažodžius, mokėjimo duomenis, sesijos slapukus, neapdorotus asmens duomenis ar visą puslapio turinį, nebent tam yra konkretus saugojimo ir privatumo pagrindas.
</details>

## Papildomi ištekliai

- [Pradėti naudoti „Project Opal“ („Frontier“)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use ir „Playwright“ integracijos šablonas](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use veikėjo parametrai ir turinio išgavimas](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kurso sąranka](../00-course-setup/README.md)

## Ankstesnė pamoka

[„Microsoft Agent Framework“ tyrinėjimas](../14-microsoft-agent-framework/README.md)

## Kita pamoka

[Keičiamo mastelio agentų diegimas](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->