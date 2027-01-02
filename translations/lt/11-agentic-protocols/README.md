# Agentiniai protokolai (MCP, A2A ir NLWeb)

[![Agentiniai protokolai](../../../translated_images/lt/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Augant dirbtinio intelekto agentų naudojimui, didėja ir protokolų, užtikrinančių standartizavimą, saugumą bei atvirų inovacijų palaikymą, poreikis. Šioje pamokoje apžvelgsime 3 protokolus, kuriais siekiama patenkinti šį poreikį – Model Context Protocol (MCP), Agent to Agent (A2A) ir Natural Language Web (NLWeb).

## Įvadas

Šioje pamokoje aptarsime:

• Kaip **MCP** leidžia DI agentams pasiekti išorinius įrankius ir duomenis, kad jie galėtų atlikti naudotojų užduotis.

• Kaip **A2A** suteikia galimybę skirtingiems DI agentams bendrauti ir bendradarbiauti.

• Kaip **NLWeb** suteikia natūralios kalbos sąsajas bet kuriai svetainei ir leidžia DI agentams atrasti turinį bei su juo sąveikauti.

## Mokymosi tikslai

• **Nustatyti** pagrindinę MCP, A2A ir NLWeb paskirtį bei naudą DI agentų kontekste.

• **Paaiškinti** kaip kiekvienas protokolas palengvina LLM, įrankių ir kitų agentų komunikaciją bei sąveiką.

• **Atpažinti** skirtingus vaidmenis, kuriuos kiekvienas protokolas atlieka kuriant sudėtingas agentines sistemas.

## Model Context Protocol

„ **Model Context Protocol (MCP)** “ yra atviras standartas, suteikiantis standartizuotą būdą programoms teikti LLM kontekstą ir įrankius. Taip sukuriamas „universalus adapteris“ prie skirtingų duomenų šaltinių ir įrankių, prie kurių DI agentai gali prisijungti nuosekliu būdu.

Apžvelkime MCP komponentus, jo pranašumus, palyginti su tiesioginiu API naudojimu, ir pavyzdį, kaip DI agentai galėtų naudoti MCP serverį.

### Pagrindiniai MCP komponentai

MCP veikia pagal **kliento ir serverio architektūrą** , o pagrindiniai komponentai yra šie:

• **Prieglobos programos** yra LLM programos (pavyzdžiui, kodo rengyklė, tokia kaip VSCode,) kurios užmezga ryšius su MCP serveriu.

• **Klientai** yra prieglobos programos komponentai, palaikantys tiesioginius ryšius su serveriais.

• **Serveriai** yra lengvos programos, teikiančios konkrečias galimybes.

Protokole numatyti trys pagrindiniai primityvai – MCP serverio galimybės:

• **Įrankiai**: Tai atskiri veiksmai arba funkcijos, kuriuos DI agentas gali iškviesti užduočiai atlikti. Pavyzdžiui, orų paslaugos serveris gali teikti įrankį „gauti orus“, o el. prekybos serveris – įrankį „įsigyti produktą“. MCP serveriai savo galimybių sąraše pateikia kiekvieno įrankio pavadinimą, aprašą ir įvesties/bei išvesties schemą.

• **Ištekliai**: Tai tik skaityti skirti duomenų elementai arba dokumentai, kuriuos gali teikti MCP serveris, o klientai gali juos gauti prireikus. Pavyzdžiui, failų turinys, duomenų bazės įrašai arba žurnalo failai. Ištekliai gali būti tekstiniai, (pavyzdžiui, kodas arba JSON,) arba dvejetainiai, (pavyzdžiui, vaizdai arba PDF failai.).

• **Raginimai**: Tai iš anksto nustatyti šablonai su siūlomais raginimais, leidžiantys kurti sudėtingesnes darbo eigas.

### MCP pranašumai

MCP suteikia DI agentams reikšmingų pranašumų:

• **Dinaminis įrankių aptikimas**: Agentai gali dinamiškai gauti iš serverio galimų įrankių sąrašą ir jų aprašus. Tai skiriasi nuo tradicinių API, kurioms integruojant dažnai reikia statinio programavimo, todėl dėl bet kokio API pakeitimo tenka atnaujinti kodą. MCP siūlo principą „integruoti vieną kartą“, kuris suteikia daugiau pritaikomumo.

• **Sąveikumas su skirtingomis LLM**: MCP veikia su skirtingomis LLM, todėl galima lanksčiai keisti pagrindinius modelius ir įvertinti, kuris veikia geriausiai.

• **Standartizuotas saugumas**: MCP turi standartinį autentifikavimo metodą, kuris palengvina mastelio didinimą suteikiant prieigą prie papildomų MCP serverių. Tai paprasčiau nei valdyti skirtingus raktus ir autentifikavimo tipus įvairioms tradicinėms API.

### MCP pavyzdys

![MCP diagrama](../../../translated_images/lt/mcp-diagram.e4ca1cbd551444a1.webp)

Įsivaizduokite, kad naudotojas nori užsisakyti skrydį naudodamas MCP pagrįstą DI asistentą.

1. **Prisijungimas**: DI asistentas (MCP klientas) prisijungia prie oro linijų teikiamo MCP serverio.

2. **Įrankių aptikimas**: Klientas paklausia oro linijų MCP serverio: „Kokius įrankius turite?“ Serveris pateikia tokius įrankius kaip „ieškoti skrydžių“ ir „užsakyti skrydžius“.

3. **Įrankio iškvietimas**: Tada paprašote DI asistento: „Prašau rasti skrydį iš Portlando į Honolulu.“ DI asistentas, naudodamas savo LLM, nustato, kad reikia iškviesti įrankį „ieškoti skrydžių“, ir perduoda atitinkamus parametrus (išvykimo vietą, kelionės tikslą) MCP serveriui.

4. **Vykdymas ir atsakymas**: MCP serveris, veikiantis kaip tarpinė sąsaja, iš tikrųjų iškviečia oro linijų vidinę skrydžių užsakymo API. Tada jis gauna skrydžio informaciją, (pavyzdžiui, JSON duomenis,) ir grąžina ją DI asistentui.

5. **Tolesnė sąveika**: DI asistentas pateikia skrydžių variantus. Kai pasirenkate skrydį, asistentas gali tame pačiame MCP serveryje iškviesti įrankį „užsakyti skrydį“ ir užbaigti užsakymą.

## Agentų tarpusavio protokolas (A2A)

MCP daugiausia dėmesio skiria LLM prijungimui prie įrankių, o **Agent-to-Agent (A2A) protokolas** žengia dar vieną žingsnį ir suteikia galimybę skirtingiems DI agentams bendrauti bei bendradarbiauti. A2A sujungia skirtingose organizacijose, aplinkose ir technologijų rinkiniuose veikiančius DI agentus, kad jie galėtų atlikti bendrą užduotį.

Panagrinėsime A2A komponentus ir pranašumus bei pavyzdį, kaip šį protokolą būtų galima pritaikyti mūsų kelionių programoje.

„ [travel-agent“ bloknotas](./code_samples/11-a2a-agent-framework.ipynb) perduoda pranešimus tarp agentų viename Python procese. Jis naudoja [standartinę kurso sąranką](../00-course-setup/README.md), o ne A2A klientą ar serverį.

Jei norite prisijungti prie nuotolinio A2A agento, įdiekite [pasirinktines A2A priklausomybes](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) toje pačioje aplinkoje. Iš saugyklos šakninio katalogo paleiskite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Taip įdiegiama „Microsoft“ peržiūros versijos `agent-framework-a2a` adapteris ir suderinama `a2a-sdk` protokolo biblioteka. Žr. [Prisijungimas prie A2A agento](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) kliento pavyzdį.

### Pagrindiniai A2A komponentai

A2A padeda agentams bendrauti ir bendradarbiauti atliekant naudotojo užduoties dalį. Prie to prisideda kiekvienas protokolo komponentas:

#### Agento kortelė

Panašiai kaip MCP serveris pateikia įrankių sąrašą, agento kortelėje nurodoma:
- agento pavadinimas;
- bendrųjų užduočių, **kurias jis atlieka, aprašas** .
- konkrečių gebėjimų **sąrašas su aprašais, padedančiais kitiems agentams** ar net žmonėms (suprasti, kada ir kodėl verta iškviesti šį agentą;) .
- agento **dabartinis galinio punkto URL** ;
- agento **versija** ir **galimybės,** pavyzdžiui, srautinis atsakymų teikimas ir tiesioginiai pranešimai.

#### Agento vykdyklė

Agento vykdyklė yra atsakinga už **naudotojo pokalbio konteksto perdavimą nuotoliniam agentui;**, nuotoliniam agentui jo reikia, kad jis suprastų atliekamą užduotį. A2A serveryje agentas naudoja savo didelį kalbos modelį ((LLM),) kad išanalizuotų gaunamas užklausas ir atliktų užduotis naudodamas savo vidinius įrankius.

#### Artefaktas

Nuotoliniam agentui atlikus prašomą užduotį, jo darbo rezultatas pateikiamas kaip artefaktas. Artefakte **yra agento darbo rezultatas,**, atliktų darbų **aprašas**, ir **tekstinis kontekstas,** perduodamas protokolu. Išsiuntus artefaktą, ryšys su nuotoliniu agentu nutraukiamas, kol jo vėl prireikia.

#### Įvykių eilė

Šis komponentas naudojamas **naujinimams apdoroti ir pranešimams perduoti.**. Jis ypač svarbus agentinėms sistemoms gamybinėje aplinkoje, kad ryšys tarp agentų nebūtų nutrauktas dar neatlikus užduoties, ypač kai užduočiai atlikti gali prireikti daug laiko.

### A2A pranašumai

• **Glaudesnis bendradarbiavimas**: Tai leidžia skirtingų tiekėjų ir platformų agentams sąveikauti, dalytis kontekstu ir bendradarbiauti, taip palengvinant sklandžią automatizaciją sistemose, kurios anksčiau nebuvo tarpusavyje susietos.

• **Lankstus modelio pasirinkimas**: Kiekvienas A2A agentas gali pasirinkti, kurią LLM naudoti užklausoms apdoroti, todėl kiekvienam agentui galima parinkti optimizuotą arba tiksliai suderintą modelį. Kai kuriuose MCP scenarijuose naudojamas vienas LLM ryšys.

• **Integruotas autentifikavimas**: Autentifikavimas yra tiesiogiai integruotas į A2A protokolą, todėl agentų sąveikai užtikrinama patikima saugumo sistema.

### A2A pavyzdys

![A2A diagrama](../../../translated_images/lt/A2A-Diagram.8666928d648acc26.webp)

Išplėskime kelionės užsakymo scenarijų, tačiau šį kartą naudokime A2A.

1. **Naudotojo užklausa keliems agentams**: Naudotojas sąveikauja su A2A klientu „Kelionių agentas“/(agentu), pavyzdžiui, pasakydamas: „Prašau kitą savaitę užsakyti visą kelionę į Honolulu, įskaitant skrydžius, viešbutį ir nuomojamą automobilį.“

2. **Kelionės agento koordinavimas**: Kelionės agentas gauna šią sudėtingą užklausą. Jis pasitelkia savo LLM užduočiai įvertinti ir nustatyti, kad reikia kreiptis į kitus specializuotus agentus.

3. **Agentų tarpusavio komunikacija**: Tada Kelionės agentas naudoja A2A protokolą, kad prisijungtų prie tolesnių agentų, pavyzdžiui, „Oro linijų agento“, „Viešbučio agento“ ir „Automobilių nuomos agento“, sukurtų skirtingų įmonių.

4. **Deleguotų užduočių vykdymas**: Kelionės agentas siunčia šiems specializuotiems agentams konkrečias užduotis, (pavyzdžiui, „Rasti skrydžius į Honolulu“, „Užsakyti viešbutį“, „Išsinuomoti automobilį“.)Kiekvienas specializuotas agentas, veikiantis su savo LLM ir naudojantis savo įrankius, (kurie patys gali būti MCP serveriai,)atlieka jam skirtą užsakymo dalį.

5. **Apibendrintas atsakymas**: Atlikus užduotis visiems tolesniems agentams, Kelionės agentas surenka rezultatus: (skrydžio informaciją, viešbučio patvirtinimą ir automobilio nuomos užsakymą,) ir pateikia naudotojui išsamų, pokalbio pobūdžio atsakymą.

## Natūralios kalbos žiniatinklis (NLWeb)

Svetainės jau seniai yra pagrindinis būdas naudotojams pasiekti informaciją ir duomenis internete.

Apžvelkime skirtingus NLWeb komponentus, jo pranašumus ir pavyzdį, kaip veikia NLWeb, remdamiesi mūsų kelionių programa.

### NLWeb komponentai

- **NLWeb programa (Pagrindinės paslaugos kodas)**: Sistema, apdorojanti natūralios kalbos klausimus. Ji sujungia skirtingas platformos dalis, kad pateiktų atsakymus. Ją galima įsivaizduoti kaip **variklį, kuris suteikia svetainei natūralios kalbos funkcijas** .

- **NLWeb protokolas**: Tai **pagrindinis natūralios kalbos sąveikos taisyklių rinkinys** su svetaine. Atsakymai pateikiami JSON formatu, (dažnai naudojant Schema.org). Jo tikslas – sukurti paprastą „DI žiniatinklio“ pagrindą, panašiai kaip HTML leido dalytis dokumentais internete.

- **MCP serveris (Model Context Protocol galinis punktas)**: Kiekviena NLWeb sąranka taip pat veikia kaip **MCP serveris.**. Tai reiškia, kad ji gali **bendrinti įrankius, (pavyzdžiui, „ask“ metodą,) ir duomenis** su kitomis DI sistemomis. Praktiškai svetainės turinį ir funkcijas gali naudoti DI agentai, todėl svetainė tampa platesnės „agentų ekosistemos“ dalimi.

- **Įterpinių modeliai**: Šie modeliai naudojami **svetainės turiniui paversti skaitinėmis reprezentacijomis, vadinamomis vektoriais,** (įterpiniais). Šie vektoriai perteikia prasmę taip, kad kompiuteriai galėtų ją palyginti ir atlikti paiešką. Jie saugomi specialioje duomenų bazėje, o naudotojai gali pasirinkti norimą naudoti įterpinių modelį.

- **Vektorių duomenų bazė (Gavimo mechanizmas)**: Ši duomenų bazė **saugo svetainės turinio įterpinius.**. Kai kas nors užduoda klausimą, NLWeb patikrina vektorių duomenų bazę ir greitai suranda aktualiausią informaciją. Ji pateikia panašumo tvarka surikiuotą galimų atsakymų sąrašą. NLWeb veikia su įvairiomis vektorių saugojimo sistemomis, tokiomis kaip Qdrant, Snowflake, Milvus, Azure AI Search ir Elasticsearch.

### NLWeb pavyzdys

![NLWeb](../../../translated_images/lt/nlweb-diagram.c1e2390b310e5fe4.webp)

Vėl panagrinėkime mūsų kelionių užsakymo svetainę, tik šį kartą ją veikia NLWeb.

1. **Duomenų įkėlimas**: Esami kelionių svetainės produktų katalogai, (pavyzdžiui, skrydžių sąrašai, viešbučių aprašai ir kelionių paketai,) suformatuojami naudojant Schema.org arba įkeliami per RSS sklaidos kanalus. NLWeb įrankiai įkelia šiuos struktūrizuotus duomenis, sukuria įterpinius ir išsaugo juos vietinėje arba nuotolinėje vektorių duomenų bazėje.

2. **Natūralios kalbos užklausa (Žmogus)**: Naudotojas apsilanko svetainėje ir, užuot naršęs meniu, pokalbio sąsajoje įveda: „Raskite šeimai tinkamą viešbutį Honolulu su baseinu kitai savaitei.“

3. **NLWeb apdorojimas**: NLWeb programa gauna šią užklausą. Ji siunčia ją LLM, kad šis ją suprastų, ir tuo pat metu savo vektorių duomenų bazėje ieško aktualių viešbučių pasiūlymų.

4. **Tikslūs rezultatai**: LLM padeda interpretuoti duomenų bazės paieškos rezultatus, nustatyti geriausiai kriterijus „tinkamas šeimai“, „baseinas“ ir „Honolulu“ atitinkančius variantus ir suformuluoti atsakymą natūralia kalba. Svarbiausia, kad atsakyme minimi tikri svetainės kataloge esantys viešbučiai, todėl išvengiama išgalvotos informacijos.

5. **DI agentų sąveika**: Kadangi NLWeb veikia kaip MCP serveris, išorinis DI kelionių agentas taip pat gali prisijungti prie šios svetainės NLWeb egzemplioriaus. Tada DI agentas galėtų naudoti `ask` MCP metodą ir tiesiogiai pateikti užklausą svetainei: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb egzempliorius ją apdorotų, pasitelkdamas restoranų informacijos duomenų bazę, (jei ji būtų įkelta,)ir grąžintų struktūrizuotą JSON atsakymą.

### Turite daugiau klausimų apie MCP,/A2A/ar NLWeb?

Prisijunkite prie [„Microsoft Foundry“ Discord serverio](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijose bei gaukite atsakymus į klausimus apie DI agentus.

## Ištekliai

- [MCP pradedantiesiems](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP įrankiai](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migravimas į MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb saugykla](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Ankstesnė pamoka

[DI agentai produkcinėje aplinkoje](../10-ai-agents-production/README.md)

## Kita pamoka

[DI agentų konteksto inžinerija](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->