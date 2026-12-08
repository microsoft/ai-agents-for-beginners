# Agentinių protokolų naudojimas (MCP, A2A ir NLWeb)

[![Agentiniai protokolai](../../../translated_images/lt/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Augant DI agentų naudojimui, didėja ir protokolų, užtikrinančių standartizavimą, saugumą bei atvirų inovacijų palaikymą, poreikis. Šioje pamokoje aptarsime 3 protokolus, kuriais siekiama patenkinti šį poreikį – Model Context Protocol (MCP), Agent to Agent (A2A) ir Natural Language Web (NLWeb).

## Įvadas

Šioje pamokoje aptarsime:

• Kaip **MCP** leidžia DI agentams pasiekti išorinius įrankius ir duomenis, kad jie galėtų atlikti naudotojų užduotis.

• Kaip **A2A** suteikia galimybę komunikuoti ir bendradarbiauti skirtingiems DI agentams.

• Kaip **NLWeb** suteikia natūralios kalbos sąsajas bet kuriai svetainei, todėl DI agentai gali aptikti turinį ir su juo sąveikauti.

## Mokymosi tikslai

• **Nustatyti** pagrindinę MCP, A2A ir NLWeb paskirtį bei naudą DI agentų kontekste.

• **Paaiškinti**, kaip kiekvienas protokolas palengvina LLM, įrankių ir kitų agentų komunikaciją bei sąveiką.

• **Atpažinti**, kokį skirtingą vaidmenį kiekvienas protokolas atlieka kuriant sudėtingas agentines sistemas.

## Model Context Protocol

**Model Context Protocol (MCP)** yra atviras standartas, suteikiantis standartizuotą būdą programoms pateikti LLM kontekstą ir įrankius. Taip sukuriamas „universalus adapteris“ prie įvairių duomenų šaltinių ir įrankių, prie kurių DI agentai gali prisijungti nuosekliu būdu.

Apžvelkime MCP komponentus, jo pranašumus, palyginti su tiesioginiu API naudojimu, ir pavyzdį, kaip DI agentai galėtų naudoti MCP serverį.

### Pagrindiniai MCP komponentai

MCP veikia pagal **kliento ir serverio architektūrą**, o pagrindiniai komponentai yra šie:

• **Šeimininkai** yra LLM programos (pavyzdžiui, kodo rengyklė, tokia kaip VSCode), kurios inicijuoja prisijungimą prie MCP serverio.

• **Klientai** yra pagrindinėje programoje esantys komponentai, palaikantys tiesioginius ryšius su serveriais.

• **Serveriai** yra lengvosios programos, teikiančios konkrečias funkcijas.

Protokole apibrėžti trys pagrindiniai primityvai, t. y. MCP serverio funkcijos:

• **Įrankiai**: tai atskiri veiksmai arba funkcijos, kurias DI agentas gali iškviesti veiksmui atlikti. Pavyzdžiui, orų paslauga gali pateikti įrankį „gauti orų informaciją“, o el. prekybos serveris – įrankį „įsigyti produktą“. MCP serveriai savo galimybių sąraše nurodo kiekvieno įrankio pavadinimą, aprašą ir įvesties bei išvesties schemas.

• **Ištekliai**: tai tik skaityti skirti duomenų elementai arba dokumentai, kuriuos gali pateikti MCP serveris ir kuriuos klientai gali gauti pagal poreikį. Pavyzdžiui, failų turinys, duomenų bazės įrašai arba žurnalo failai. Ištekliai gali būti tekstiniai (pvz., kodas arba JSON) arba dvejetainiai (pvz., vaizdai arba PDF failai).

• **Raginimai**: tai iš anksto nustatyti šablonai, kuriuose pateikiami siūlomi raginimai ir kurie leidžia vykdyti sudėtingesnes darbo eigas.

### MCP pranašumai

MCP suteikia reikšmingų pranašumų DI agentams:

• **Dinaminis įrankių aptikimas**: agentai gali dinamiškai gauti iš serverio galimų įrankių sąrašą kartu su jų paskirčių aprašais. Tai skiriasi nuo tradicinių API, kurioms integruoti dažnai reikia statinio programavimo, todėl dėl kiekvieno API pakeitimo reikia atnaujinti kodą. MCP taiko principą „integruoti vieną kartą“, tad sistema tampa lengviau pritaikoma.

• **Sąveikumas naudojant skirtingus LLM**: MCP veikia su skirtingais LLM, todėl galima lanksčiai keisti pagrindinius modelius ir įvertinti, kuris veikia geriau.

• **Standartizuotas saugumas**: MCP turi standartinį autentifikavimo metodą, todėl lengviau plėsti sistemą suteikiant prieigą prie papildomų MCP serverių. Tai paprasčiau nei valdyti skirtingus raktus ir autentifikavimo tipus įvairioms tradicinėms API.

### MCP pavyzdys

![MCP diagrama](../../../translated_images/lt/mcp-diagram.e4ca1cbd551444a1.webp)

Įsivaizduokite, kad naudotojas nori užsisakyti skrydį naudodamas DI asistentą, paremtą MCP.

1. **Prisijungimas**: DI asistentas (MCP klientas) prisijungia prie oro linijų bendrovės pateikto MCP serverio.

2. **Įrankių aptikimas**: klientas paklausia oro linijų bendrovės MCP serverio: „Kokius įrankius turite?“ Serveris atsako pateikdamas tokius įrankius kaip „ieškoti skrydžių“ ir „užsakyti skrydžius“.

3. **Įrankio iškvietimas**: tada paprašote DI asistento: „Prašau surasti skrydį iš Portlando į Honolulu.“ DI asistentas, naudodamas savo LLM, nustato, kad reikia iškviesti įrankį „ieškoti skrydžių“, ir perduoda MCP serveriui reikiamus parametrus (išvykimo vietą, kelionės tikslą).

4. **Vykdymas ir atsakymas**: MCP serveris, veikdamas kaip tarpininkas, atlieka tikrąjį iškvietimą į oro linijų bendrovės vidinę užsakymų API. Tada jis gauna skrydžio informaciją (pvz., JSON duomenis) ir grąžina ją DI asistentui.

5. **Tolesnė sąveika**: DI asistentas pateikia skrydžių variantus. Pasirinkus skrydį, asistentas gali tame pačiame MCP serveryje iškviesti įrankį „užsakyti skrydį“ ir užbaigti užsakymą.

## Agent-to-Agent Protocol (A2A)

MCP daugiausia dėmesio skiria LLM prijungimui prie įrankių, o **Agent-to-Agent (A2A) protokolas** žengia toliau – suteikia galimybę komunikuoti ir bendradarbiauti skirtingiems DI agentams. A2A sujungia DI agentus iš skirtingų organizacijų, aplinkų ir technologijų rinkinių, kad jie galėtų atlikti bendrą užduotį.

Aptarsime A2A komponentus ir pranašumus, taip pat pavyzdį, kaip šį protokolą būtų galima taikyti mūsų kelionių programoje.

[Kelionių agento užrašinė](./code_samples/11-a2a-agent-framework.ipynb) perduoda pranešimus tarp agentų viename Python procese. Joje naudojama [standartinė kurso aplinka](../00-course-setup/README.md), o ne A2A klientas ar serveris.

Norėdami prisijungti prie nuotolinio A2A agento, toje pačioje aplinkoje įdiekite [pasirenkamas A2A priklausomybes](../../../11-agentic-protocols/code_samples/requirements-a2a.txt). Iš saugyklos šakninio katalogo paleiskite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Taip įdiegiamas „Microsoft“ peržiūros versijos `agent-framework-a2a` adapteris ir suderinama `a2a-sdk` protokolo biblioteka. Kliento pavyzdį rasite puslapyje [Prisijungimas prie A2A agento](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python).

### Pagrindiniai A2A komponentai

A2A suteikia galimybę agentams komunikuoti ir bendradarbiauti atliekant naudotojo užduoties dalį. Prie to prisideda kiekvienas protokolo komponentas:

#### Agento kortelė

Panašiai kaip MCP serveris pateikia įrankių sąrašą, agento kortelėje nurodyta:
- Agento pavadinimas.
- **Bendrųjų užduočių, kurias jis atlieka, aprašas.**
- **Konkrečių įgūdžių sąrašas** su aprašais, padedančiais kitiems agentams (ar net žmonėms) suprasti, kada ir kodėl jie turėtų iškviesti tą agentą.
- **Dabartinis agento galinio punkto URL**
- Agento **versija** ir **galimybės**, pavyzdžiui, atsakymų srautinis perdavimas ir tiesioginiai pranešimai.

#### Agento vykdytojas

Agento vykdytojas atsakingas už **naudotojo pokalbio konteksto perdavimą nuotoliniam agentui**; nuotoliniam agentui šio konteksto reikia, kad jis suprastų, kokią užduotį reikia atlikti. A2A serveryje agentas naudoja savo didelį kalbos modelį (LLM), kad išanalizuotų gaunamas užklausas ir atliktų užduotis naudodamas savo vidinius įrankius.

#### Artefaktas

Nuotoliniam agentui atlikus prašomą užduotį, jo darbo rezultatas pateikiamas kaip artefaktas. Artefakte **yra agento darbo rezultatas**, **atlikto darbo aprašas** ir **teksto kontekstas**, perduodamas per protokolą. Išsiuntus artefaktą, ryšys su nuotoliniu agentu uždaromas, kol jo vėl prireikia.

#### Įvykių eilė

Šis komponentas naudojamas **naujinimams tvarkyti ir pranešimams perduoti**. Jis ypač svarbus agentinėms sistemoms produkcinėje aplinkoje, kad ryšys tarp agentų nebūtų uždarytas prieš užbaigiant užduotį, ypač kai užduotims atlikti reikia daugiau laiko.

### A2A pranašumai

• **Geresnis bendradarbiavimas**: skirtingų tiekėjų ir platformų agentai gali sąveikauti, dalytis kontekstu ir dirbti kartu, taip užtikrindami sklandų automatizavimą sistemose, kurios įprastai yra atskirtos.

• **Lankstus modelių pasirinkimas**: kiekvienas A2A agentas gali pasirinkti, kurį LLM naudos užklausoms apdoroti, todėl kiekvienam agentui galima parinkti optimizuotą arba tiksliai pritaikytą modelį, kitaip nei kai kuriuose MCP scenarijuose, kuriuose naudojamas vienas LLM ryšys.

• **Integruotas autentifikavimas**: autentifikavimas tiesiogiai integruotas į A2A protokolą, todėl užtikrinama patikima agentų sąveikos saugumo sistema.

### A2A pavyzdys

![A2A diagrama](../../../translated_images/lt/A2A-Diagram.8666928d648acc26.webp)

Išplėskime kelionės užsakymo scenarijų, tačiau šįkart naudokime A2A.

1. **Naudotojo užklausa kelių agentų sistemai**: naudotojas sąveikauja su A2A klientu arba agentu „Kelionių agentas“ ir, pavyzdžiui, pasako: „Prašau kitą savaitę užsakyti visą kelionę į Honolulu, įskaitant skrydžius, viešbutį ir išsinuomotą automobilį“.

2. **Kelionių agento užduočių koordinavimas**: Kelionių agentas gauna šią sudėtingą užklausą. Jis pasitelkia savo LLM, kad išanalizuotų užduotį ir nuspręstų, jog reikia susisiekti su kitais specializuotais agentais.

3. **Agentų tarpusavio komunikacija**: Kelionių agentas naudoja A2A protokolą, kad prisijungtų prie tolesnių agentų, pavyzdžiui, „Oro linijų agento“, „Viešbučio agento“ ir „Automobilių nuomos agento“, sukurtų skirtingų įmonių.

4. **Deleguotų užduočių vykdymas**: Kelionių agentas perduoda konkrečias užduotis šiems specializuotiems agentams (pvz., „Rasti skrydžius į Honolulu“, „Užsakyti viešbutį“, „Išsinuomoti automobilį“). Kiekvienas specializuotas agentas, veikiantis su savo LLM ir naudojantis savo įrankius (kurie patys gali būti MCP serveriai), atlieka jam skirtą užsakymo dalį.

5. **Apibendrintas atsakymas**: kai visi tolesni agentai atlieka savo užduotis, Kelionių agentas apibendrina rezultatus (skrydžio informaciją, viešbučio patvirtinimą, automobilio nuomos užsakymą) ir pateikia naudotojui išsamų, pokalbio forma parengtą atsakymą.

## Natural Language Web (NLWeb)

Svetainės jau seniai yra pagrindinis būdas naudotojams pasiekti informaciją ir duomenis internete.

Apžvelkime skirtingus NLWeb komponentus, jo pranašumus ir pavyzdį, kaip veikia NLWeb, remdamiesi mūsų kelionių programa.

### NLWeb komponentai

- **NLWeb programa (pagrindinis paslaugos kodas)**: sistema, apdorojanti natūralios kalbos klausimus. Ji sujungia skirtingas platformos dalis ir parengia atsakymus. Ją galima laikyti **svetainės natūralios kalbos funkcijų veikimą užtikrinančiu varikliu**.

- **NLWeb protokolas**: tai **pagrindinės natūralios kalbos sąveikos su svetaine taisyklės**. Jis grąžina atsakymus JSON formatu (dažnai naudodamas Schema.org). Jo paskirtis – sukurti paprastą „DI žiniatinklio“ pagrindą, panašiai kaip HTML suteikė galimybę dalytis dokumentais internete.

- **MCP serveris (Model Context Protocol galinis punktas)**: kiekviena NLWeb sąranka taip pat veikia kaip **MCP serveris**. Tai reiškia, kad ji gali **dalytis įrankiais (pvz., „ask“ metodu) ir duomenimis** su kitomis DI sistemomis. Praktiškai dėl to svetainės turiniu ir funkcijomis gali naudotis DI agentai, todėl svetainė gali tapti platesnės „agentų ekosistemos“ dalimi.

- **Įterpinių modeliai**: šie modeliai naudojami **svetainės turiniui paversti skaitinėmis reprezentacijomis, vadinamomis vektoriais** (įterpiniais). Šie vektoriai perteikia prasmę taip, kad kompiuteriai galėtų ją palyginti ir atlikti paiešką. Jie saugomi specialioje duomenų bazėje, o naudotojai gali pasirinkti, kurį įterpinių modelį nori naudoti.

- **Vektorių duomenų bazė (paieškos mechanizmas)**: šioje duomenų bazėje **saugomi svetainės turinio įterpiniai**. Kai kas nors užduoda klausimą, NLWeb patikrina vektorių duomenų bazę ir greitai randa aktualiausią informaciją. Ji pateikia galimų atsakymų sąrašą, surikiuotą pagal panašumą. NLWeb veikia su įvairiomis vektorių saugojimo sistemomis, tokiomis kaip Qdrant, Snowflake, Milvus, Azure AI Search ir Elasticsearch.

### NLWeb pavyzdys

![NLWeb](../../../translated_images/lt/nlweb-diagram.c1e2390b310e5fe4.webp)

Vėl apsvarstykime mūsų kelionių užsakymo svetainę, tačiau šįkart ji veikia naudodama NLWeb.

1. **Duomenų įkėlimas**: esami kelionių svetainės produktų katalogai (pvz., skrydžių sąrašai, viešbučių aprašai, kelionių paketai) suformatuojami naudojant Schema.org arba įkeliami per RSS informacijos santraukas. NLWeb įrankiai įkelia šiuos struktūrizuotus duomenis, sukuria įterpinius ir išsaugo juos vietinėje arba nuotolinėje vektorių duomenų bazėje.

2. **Natūralios kalbos užklausa (žmogaus)**: naudotojas apsilanko svetainėje ir, užuot naršęs meniu, pokalbio sąsajoje įveda: „Suraskite man šeimai tinkamą viešbutį Honolulu su baseinu kitai savaitei“.

3. **NLWeb apdorojimas**: NLWeb programa gauna šią užklausą. Ji siunčia užklausą LLM, kad šis ją suprastų, ir tuo pačiu metu savo vektorių duomenų bazėje ieško tinkamų viešbučių pasiūlymų.

4. **Tikslūs rezultatai**: LLM padeda iš duomenų bazės paieškos rezultatų nustatyti tinkamiausius variantus pagal kriterijus „tinkamas šeimai“, „baseinas“ ir „Honolulu“, o tada suformuluoja atsakymą natūralia kalba. Svarbu tai, kad atsakyme nurodomi tikri viešbučiai iš svetainės katalogo, todėl išvengiama išgalvotos informacijos.

5. **Sąveika su DI agentu**: kadangi NLWeb veikia kaip MCP serveris, išorinis DI kelionių agentas taip pat galėtų prisijungti prie šios svetainės NLWeb egzemplioriaus. Tuomet DI agentas galėtų naudoti MCP metodą `ask` ir tiesiogiai pateikti užklausą svetainei: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb egzempliorius ją apdorotų, naudotų savo restoranų informacijos duomenų bazę (jei ši būtų įkelta) ir grąžintų struktūrizuotą JSON atsakymą.

### Turite daugiau klausimų apie MCP/A2A/NLWeb?

Prisijunkite prie [„Microsoft Foundry“ Discord serverio](https://discord.com/invite/ATgtXmAS5D), susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandomis ir gaukite atsakymus į klausimus apie DI agentus.

## Ištekliai

- [MCP pradedantiesiems](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP įrankiai](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Perėjimas prie MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb saugykla](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Ankstesnė pamoka

[DI agentai gamybinėje aplinkoje](../10-ai-agents-production/README.md)

## Kita pamoka

[DI agentų konteksto inžinerija](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->