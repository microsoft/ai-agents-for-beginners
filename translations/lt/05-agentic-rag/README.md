[![Agentinis RAG](../../../translated_images/lt/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Agentinis RAG

Šioje pamokoje išsamiai apžvelgiamas agentinis paieška papildytas generavimas (agentinis RAG) – nauja dirbtinio intelekto paradigma, pagal kurią dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus ir ieško informacijos išoriniuose šaltiniuose. Skirtingai nuo statiškų paieškos ir skaitymo modelių, agentinis RAG apima pasikartojančius kreipinius į LLM, įterpiant į juos įrankių arba funkcijų iškvietimus ir struktūrizuotus rezultatus. Sistema įvertina rezultatus, patikslina užklausas, prireikus iškviečia papildomų įrankių ir tęsia šį ciklą, kol pasiekiamas patenkinamas sprendimas.

## Įvadas

Jei norite naudoti [Python užrašinę](./code_samples/05-python-agent-framework.ipynb), atlikite [Foundry užrašinės sąranką](../00-course-setup/README.md#verify-your-setup). Jos žinių bazė yra atmintyje: nereikia nei Azure AI Search tarnybos, nei indekso, nei rakto.

Šioje pamokoje:

- **Suprasite agentinį RAG:**  sužinosite apie naują dirbtinio intelekto paradigmą, pagal kurią dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus ir ieško informacijos išoriniuose duomenų šaltiniuose.
- **Perprasite iteracinį kūrėjo ir tikrintojo modelį:** suprasite pasikartojančių kreipinių į LLM ciklą, įterpiant į jį įrankių arba funkcijų iškvietimus ir struktūrizuotus rezultatus, kuris skirtas tikslumui didinti ir netaisyklingoms užklausoms tvarkyti.
- **Susipažinsite su praktiniais taikymais:** nustatysite scenarijus, kuriuose agentinis RAG ypač naudingas, pavyzdžiui, aplinkose, kuriose svarbiausia tikslumas, sudėtingai sąveikaujant su duomenų bazėmis ir vykdant ilgai trunkančias darbo eigas.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip / suprasite:

- **Agentinio RAG samprata:** sužinosite apie naują dirbtinio intelekto paradigmą, pagal kurią dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus ir ieško informacijos išoriniuose duomenų šaltiniuose.
- **Iteracinis kūrėjo ir tikrintojo modelis:** perprasite pasikartojančių kreipinių į LLM ciklo koncepciją, įterpiant į jį įrankių arba funkcijų iškvietimus ir struktūrizuotus rezultatus, kuris skirtas tikslumui didinti ir netaisyklingoms užklausoms tvarkyti.
- **Samprotavimo proceso valdymas:** suprasite sistemos gebėjimą savarankiškai valdyti samprotavimo procesą ir spręsti, kaip spręsti problemas, nesiremiant iš anksto nustatytais keliais.
- **Darbo eiga:** suprasite, kaip agentinis modelis savarankiškai nusprendžia gauti rinkos tendencijų ataskaitas, nustatyti konkurentų duomenis, susieti vidinius pardavimo rodiklius, apibendrinti išvadas ir įvertinti strategiją.
- **Iteraciniai ciklai, įrankių integravimas ir atmintis:** sužinosite apie sistemos naudojamą ciklinės sąveikos modelį ir būsenos bei atminties išsaugojimą tarp žingsnių, kad būtų išvengta pasikartojančių ciklų ir priimami pagrįsti sprendimai.
- **Klaidų scenarijų tvarkymas ir savikorekcija:** susipažinsite su patikimais sistemos savikorekcijos mechanizmais, įskaitant iteravimą ir pakartotinį užklausų teikimą, diagnostikos įrankių naudojimą ir galimybę pasitelkti žmogaus priežiūrą.
- **Agentinio veikimo ribos:** suprasite agentinio RAG apribojimus, daugiausia dėmesio skirdami konkrečios srities autonomijai, priklausomybei nuo infrastruktūros ir apsauginių apribojimų laikymuisi.
- **Praktiniai naudojimo atvejai ir vertė:** nustatysite scenarijus, kuriuose agentinis RAG ypač naudingas, pavyzdžiui, aplinkose, kuriose svarbiausia tikslumas, sudėtingai sąveikaujant su duomenų bazėmis ir vykdant ilgai trunkančias darbo eigas.
- **Valdymas, skaidrumas ir pasitikėjimas:** sužinosite apie valdymo ir skaidrumo svarbą, įskaitant paaiškinamą samprotavimą, šališkumo kontrolę ir žmogaus priežiūrą.

## Kas yra agentinis RAG?

Agentinis paieška papildytas generavimas (agentinis RAG) – tai nauja dirbtinio intelekto paradigma, pagal kurią dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus ir ieško informacijos išoriniuose šaltiniuose. Skirtingai nuo statiškų paieškos ir skaitymo modelių, agentinis RAG apima pasikartojančius kreipinius į LLM, įterpiant į juos įrankių arba funkcijų iškvietimus ir struktūrizuotus rezultatus. Sistema įvertina rezultatus, patikslina užklausas, prireikus iškviečia papildomų įrankių ir tęsia šį ciklą, kol pasiekiamas patenkinamas sprendimas. Šis iteracinis „kūrėjo ir tikrintojo“ modelis didina tikslumą, padeda tvarkyti netaisyklingas užklausas ir užtikrina aukštos kokybės rezultatus.

Sistema aktyviai valdo savo samprotavimo procesą: perrašo nepavykusias užklausas, pasirenka kitus paieškos metodus ir integruoja kelis įrankius, pavyzdžiui, vektorinę paiešką Azure AI Search, SQL duomenų bazes arba pasirinktines API, prieš pateikdama galutinį atsakymą. Agentinę sistemą išskiria jos gebėjimas savarankiškai valdyti samprotavimo procesą. Tradiciniai RAG diegimai remiasi iš anksto nustatytais keliais, o agentinė sistema savarankiškai nustato veiksmų seką pagal rastos informacijos kokybę.

## Agentinio paieška papildyto generavimo (agentinio RAG) apibrėžimas

Agentinis paieška papildytas generavimas (agentinis RAG) – tai nauja dirbtinio intelekto kūrimo paradigma, pagal kurią LLM ne tik ieško informacijos išoriniuose duomenų šaltiniuose, bet ir savarankiškai planuoja tolesnius veiksmus. Skirtingai nuo statiškų paieškos ir skaitymo modelių ar kruopščiai suprogramuotų raginimų sekų, agentinis RAG apima pasikartojančių kreipinių į LLM ciklą, įterpiant į jį įrankių arba funkcijų iškvietimus ir struktūrizuotus rezultatus. Kiekviename žingsnyje sistema įvertina gautus rezultatus, nusprendžia, ar reikia patikslinti užklausas, prireikus iškviečia papildomų įrankių ir tęsia šį ciklą, kol pasiekia patenkinamą sprendimą.

Šis iteracinis „kūrėjo ir tikrintojo“ veikimo modelis skirtas tikslumui didinti, netaisyklingoms užklausoms į struktūrines duomenų bazes (pvz., NL2SQL) tvarkyti ir subalansuotiems, aukštos kokybės rezultatams užtikrinti. Užuot pasikliovusi vien kruopščiai sukurtais raginimų grandiniais, sistema aktyviai valdo savo samprotavimo procesą. Ji gali perrašyti nepavykusias užklausas, pasirinkti kitus paieškos metodus ir integruoti kelis įrankius, pavyzdžiui, vektorinę paiešką Azure AI Search, SQL duomenų bazes arba pasirinktines API, prieš pateikdama galutinį atsakymą. Taip nebereikia pernelyg sudėtingų orkestravimo sistemų. Vietoj jų palyginti paprastas ciklas „LLM kreipinys → įrankio naudojimas → LLM kreipinys → …“ gali pateikti sudėtingus ir patikimais pagrindais paremtus rezultatus.

![Pagrindinis agentinio RAG ciklas](../../../translated_images/lt/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Samprotavimo proceso valdymas

Agentinę sistemą išskiria gebėjimas savarankiškai valdyti savo samprotavimo procesą. Tradiciniai RAG diegimai dažnai priklauso nuo žmonių, iš anksto nustatančių modelio veiksmų kelią: samprotavimo grandinę, kurioje nurodoma, ko ir kada ieškoti.
Tačiau tikrai agentinė sistema pati nusprendžia, kaip spręsti problemą. Ji ne tik vykdo scenarijų, bet ir savarankiškai nustato veiksmų seką pagal rastos informacijos kokybę.
Pavyzdžiui, paprašyta sukurti produkto pristatymo strategiją, ji nepasikliauja vien raginimu, kuriame išdėstyta visa tyrimo ir sprendimų priėmimo darbo eiga. Vietoj to agentinis modelis savarankiškai nusprendžia:

1. Gauti dabartinių rinkos tendencijų ataskaitas naudojant Bing Web Grounding
2. Nustatyti svarbius konkurentų duomenis naudojant Azure AI Search.
3.	Susieti istorinius vidinius pardavimo rodiklius naudojant Azure SQL Database.
4. Apibendrinti išvadas į vientisą strategiją, orkestruojamą per Azure OpenAI Service.
5.	Įvertinti strategiją, ar joje nėra spragų ar prieštaravimų, ir prireikus pradėti kitą paieškos etapą.
Visus šiuos veiksmus – užklausų tikslinimą, šaltinių pasirinkimą ir kartojimą, kol atsakymas bus „tinkamas“ – nustato modelis, o ne iš anksto scenarijų sukūręs žmogus.

## Iteraciniai ciklai, įrankių integravimas ir atmintis

![Įrankių integravimo architektūra](../../../translated_images/lt/tool-integration.0f569710b5c17c10.webp)

Agentinė sistema remiasi cikline sąveika:

- **Pradinis kreipinys:** naudotojo tikslas (t. y. naudotojo raginimas) pateikiamas LLM.
- **Įrankio iškvietimas:** jei modelis nustato, kad trūksta informacijos arba instrukcijos dviprasmiškos, jis pasirenka įrankį arba paieškos metodą, pavyzdžiui, užklausą vektorių duomenų bazėje (pvz., Azure AI Search hibridinę privačių duomenų paiešką) arba struktūrizuotą SQL užklausą, kad surinktų daugiau konteksto.
- **Vertinimas ir tikslinimas:** peržiūrėjęs grąžintus duomenis, modelis nusprendžia, ar informacijos pakanka. Jei ne, jis patikslina užklausą, išbando kitą įrankį arba pakoreguoja savo metodą.
- **Kartojimas, kol bus patenkintas:** ciklas tęsiamas tol, kol modelis nusprendžia, kad turi pakankamai aiškumo ir įrodymų galutiniam, gerai pagrįstam atsakymui pateikti.
- **Atmintis ir būsena:** kadangi sistema išsaugo būseną ir atmintį tarp žingsnių, ji gali prisiminti ankstesnius bandymus ir jų rezultatus, išvengti pasikartojančių ciklų ir priimti labiau pagrįstus sprendimus tęsdama darbą.

Ilgainiui tai sukuria besivystančio supratimo įspūdį ir leidžia modeliui atlikti sudėtingas, kelių žingsnių užduotis, nereikalaujant, kad žmogus nuolat įsikištų ar keistų raginimą.

## Klaidų scenarijų tvarkymas ir savikorekcija

Agentinio RAG autonomija taip pat apima patikimus savikorekcijos mechanizmus. Patekęs į aklavietę, pavyzdžiui, gavęs nesusijusių dokumentų arba susidūręs su netaisyklingomis užklausomis, modelis gali:

- **Kartoti ir pateikti užklausą iš naujo:** užuot pateikęs menkavertį atsakymą, modelis išbando naujas paieškos strategijas, perrašo duomenų bazės užklausas arba ieško alternatyviuose duomenų rinkiniuose.
- **Naudoti diagnostikos įrankius:** sistema gali iškviesti papildomų funkcijų, skirtų padėti derinti samprotavimo žingsnius arba patvirtinti gautų duomenų tikslumą. Tokie įrankiai kaip Azure AI Tracing bus svarbūs, norint užtikrinti patikimą stebimumą ir stebėseną.
- **Pasitelkti žmogaus priežiūrą:** didelės rizikos arba pakartotinai nesėkmingais atvejais modelis gali pažymėti neapibrėžtumą ir paprašyti žmogaus pagalbos. Žmogui pateikus korekcinių pastabų, modelis gali į jas atsižvelgti ateityje.

Šis iteracinis ir dinamiškas metodas leidžia modeliui nuolat tobulėti, todėl jis nėra vienkartinio atsakymo sistema – ji gali mokytis iš savo klaidų per konkrečią sesiją.

![Savikorekcijos mechanizmas](../../../translated_images/lt/self-correction.da87f3783b7f174b.webp)

## Agentinio veikimo ribos

Nors agentinis RAG gali veikti savarankiškai vykdydamas užduotį, jis neprilygsta dirbtiniam bendram intelektui. Jo „agentinės“ galimybės apsiriboja žmogaus kūrėjų pateiktais įrankiais, duomenų šaltiniais ir strategijomis. Jis negali sukurti savo įrankių ar peržengti nustatytų srities ribų. Tačiau jis puikiai geba dinamiškai koordinuoti turimus išteklius.
Pagrindiniai skirtumai nuo pažangesnių dirbtinio intelekto formų:

1. **Konkrečios srities autonomija:** agentinės RAG sistemos siekia naudotojo nustatytų tikslų žinomoje srityje ir taiko tokias strategijas kaip užklausų perrašymas arba įrankių pasirinkimas, kad pagerintų rezultatus.
2. **Priklausomybė nuo infrastruktūros:** sistemos galimybės priklauso nuo kūrėjų integruotų įrankių ir duomenų. Be žmogaus įsikišimo ji negali peržengti šių ribų.
3. **Apsauginių apribojimų laikymasis:** etikos gairės, atitikties taisyklės ir verslo strategijos išlieka labai svarbios. Agento laisvę visuomet riboja saugos priemonės ir priežiūros mechanizmai (tikiuosi?)

## Praktiniai naudojimo atvejai ir vertė

Agentinis RAG ypač naudingas scenarijuose, kuriems reikia iteracinio tikslinimo ir tikslumo:

1. **Aplinkos, kuriose svarbiausia tikslumas:** atliekant atitikties patikras, reguliavimo analizę ar teisinius tyrimus, agentinis modelis gali pakartotinai tikrinti faktus, konsultuotis su keliais šaltiniais ir perrašyti užklausas, kol pateiks išsamiai patikrintą atsakymą.
2. **Sudėtinga sąveika su duomenų bazėmis:** dirbdama su struktūriniais duomenimis, kurių užklausos dažnai gali nepavykti arba jas reikia koreguoti, sistema gali savarankiškai tikslinti užklausas naudodama Azure SQL arba Microsoft Fabric OneLake ir užtikrinti, kad galutiniai paieškos rezultatai atitiktų naudotojo ketinimus.
3. **Ilgai trunkančios darbo eigos:** ilgų sesijų eiga gali keistis atsirandant naujai informacijai. Agentinis RAG gali nuolat įtraukti naujus duomenis ir keisti strategijas, kai sužino daugiau apie nagrinėjamą problemą.

## Valdymas, skaidrumas ir pasitikėjimas

Šioms sistemoms tampant vis savarankiškesnėms samprotaujant, valdymas ir skaidrumas yra itin svarbūs:

- **Paaiškinamas samprotavimas:** modelis gali pateikti audito seką, kurioje nurodytos jo pateiktos užklausos, šaltiniai, kuriais jis rėmėsi, ir samprotavimo žingsniai, kuriais remdamasis padarė išvadą. Tokie įrankiai kaip Azure AI Content Safety ir Azure AI Tracing / GenAIOps gali padėti užtikrinti skaidrumą ir sumažinti riziką.
- **Šališkumo kontrolė ir subalansuota paieška:** kūrėjai gali koreguoti paieškos strategijas, kad būtų atsižvelgiama į subalansuotus, reprezentatyvius duomenų šaltinius, ir reguliariai tikrinti rezultatus, kad aptiktų šališkumą ar iškreiptus dėsningumus, naudodami pasirinktinius modelius, skirtus pažangias duomenų mokslo funkcijas naudojančioms organizacijoms su Azure Machine Learning.
- **Žmogaus priežiūra ir atitiktis:** atliekant jautrias užduotis, žmogaus peržiūra išlieka būtina. Agentinis RAG nepakeičia žmogaus sprendimo priimant didelės rizikos sprendimus – jis jį papildo pateikdamas kruopščiau patikrintas galimybes.

Būtina turėti įrankius, kurie aiškiai registruoja veiksmus. Be jų kelių žingsnių procesą derinti gali būti labai sunku. Toliau pateikiamas įmonės Literal AI (kuri sukūrė Chainlit) agento vykdymo pavyzdys:

![AgentRunExample](../../../translated_images/lt/AgentRunExample.471a94bc40cbdc0c.webp)

## Išvada

Agentinis RAG yra natūrali dirbtinio intelekto sistemų, skirtų sudėtingoms, daug duomenų reikalaujančioms užduotims atlikti, raida. Taikydama ciklinės sąveikos modelį, savarankiškai pasirinkdama įrankius ir tikslindama užklausas, kol pasiekiamas aukštos kokybės rezultatas, sistema peržengia statiško raginimų vykdymo ribas ir tampa adaptyvesne, kontekstą suprantančia sprendimų priėmimo sistema. Nors jos galimybes vis dar riboja žmogaus nustatyta infrastruktūra ir etikos gairės, agentinės funkcijos suteikia įmonėms ir galutiniams naudotojams galimybę naudotis įvairesne, dinamiškesne ir galiausiai naudingesne dirbtinio intelekto sąveika.

### Turite daugiau klausimų apie agentinį RAG?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandomis ir gaukite atsakymus į klausimus apie dirbtinio intelekto agentus.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Paieška papildyto generavimo (RAG) įgyvendinimas naudojant Azure OpenAI Service: sužinokite, kaip naudoti savo duomenis su Azure OpenAI Service. Šiame Microsoft Learn modulyje pateikiamas išsamus RAG įgyvendinimo vadovas</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vertinimas ir stebimumas Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Kas yra agentinis RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentinis RAG: išsamus vadovas apie agentais pagrįstą paieška papildytą generavimą – RAG kartos naujienos</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentinis RAG: paspartinkite savo RAG naudodami užklausų performulavimą ir savarankiškas užklausas! „Hugging Face“ atvirojo kodo DI receptų knyga</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentinių sluoksnių įtraukimas į RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Žinių asistentų ateitis: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kaip kurti agentines RAG sistemas</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Kaip naudojant „Microsoft Foundry Agent Service“ plėsti savo DI agentų mastą</a>

### Akademiniai straipsniai

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Savęs tobulinimas: iteratyvus tobulinimas naudojant grįžtamąjį ryšį iš savęs</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Refleksija: kalbos agentai, taikantys žodinį mokymąsi pastiprinimu</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: didieji kalbos modeliai gali patys taisyti klaidas, pasitelkdami interaktyvų kritikavimą su įrankiais</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentinis generavimas, papildytas paieška: agentinio RAG apžvalga</a>

## Šio agento pirminis patikrinimas (nebūtina)

Išmokę diegti agentus [16 pamokoje](../16-deploying-scalable-agents/README.md), galite atlikti šios pamokos `TravelRAGAgent` pirminį patikrinimą — patikrinti, ar jo atsakymai tebėra pagrįsti žinių baze, — naudodami [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Kaip tai paleisti, žr. [`tests/README.md`](../tests/README.md).

## Ankstesnė pamoka

[Įrankių naudojimo projektavimo šablonas](../04-tool-use/README.md)

## Kita pamoka

[Patikimų DI agentų kūrimas](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->