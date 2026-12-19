[![Agentic RAG](../../../translated_images/lt/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Agentic RAG

Šioje pamokoje išsamiai apžvelgiama agentinė paieška papildyta generacija (Agentic RAG), nauja dirbtinio intelekto paradigma, kurioje dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus, kartu ieškodami informacijos išoriniuose šaltiniuose. Skirtingai nuo statiškų paieškos ir skaitymo modelių, Agentic RAG apima pasikartojančius kreipinius į LLM, kaitaliojamus su įrankių ar funkcijų iškvietimais bei struktūruotais rezultatais. Sistema įvertina rezultatus, patikslina užklausas, prireikus iškviečia papildomus įrankius ir tęsia šį ciklą, kol pasiekiamas patenkinamas sprendimas.

## Įvadas

Jei norite naudoti [Python užrašinę](./code_samples/05-python-agent-framework.ipynb), atlikite [Foundry užrašinės sąranką](../00-course-setup/README.md#verify-your-setup). Jos žinių bazė yra atmintyje: nereikia Azure AI Search tarnybos, indekso ar rakto.

Šioje pamokoje aptarsime

- **Suprasti Agentic RAG:**  Sužinoti apie naują DI paradigmą, kurioje dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus, kartu ieškodami informacijos išoriniuose duomenų šaltiniuose.
- **Perprasti iteracinį kūrėjo ir tikrintojo modelį:** Suprasti pasikartojančių kreipinių į LLM ciklą, kaitaliojamą su įrankių ar funkcijų iškvietimais bei struktūruotais rezultatais, skirtą tikslumui pagerinti ir netaisyklingoms užklausoms apdoroti.
- **Išnagrinėti praktinius taikymo atvejus:** Nustatyti, kur Agentic RAG ypač naudinga, pavyzdžiui, kai svarbiausia tikslumas, sąveikaujama su sudėtingomis duomenų bazėmis ir vykdomos ilgos darbo eigos.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip/suprasti:

- **Agentic RAG supratimas:** Sužinoti apie naują DI paradigmą, kurioje dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus, kartu ieškodami informacijos išoriniuose duomenų šaltiniuose.
- **Iteracinis kūrėjo ir tikrintojo modelis:** Perprasti pasikartojančių kreipinių į LLM ciklą, kaitaliojamą su įrankių ar funkcijų iškvietimais bei struktūruotais rezultatais, skirtą tikslumui pagerinti ir netaisyklingoms užklausoms apdoroti.
- **Savarankiškas samprotavimo proceso valdymas:** Suprasti sistemos gebėjimą pačiai valdyti savo samprotavimo procesą ir nuspręsti, kaip spręsti problemas, nesiremiant iš anksto apibrėžtais veiksmų keliais.
- **Darbo eiga:** Suprasti, kaip agentinis modelis savarankiškai nusprendžia gauti rinkos tendencijų ataskaitas, rasti konkurentų duomenis, susieti vidinės pardavimo metrikos duomenis, apibendrinti išvadas ir įvertinti strategiją.
- **Iteraciniai ciklai, įrankių integravimas ir atmintis:** Sužinoti, kaip sistema remiasi cikline sąveika, išsaugo būsena ir atmintį tarp žingsnių, kad išvengtų pasikartojančių ciklų ir galėtų priimti pagrįstus sprendimus.
- **Klaidų valdymas ir savikorekcija:** Išnagrinėti patikimus sistemos savikorekcijos mechanizmus, įskaitant kartojimą ir pakartotinę užklausą, diagnostikos įrankių naudojimą ir galimybę kreiptis į žmogų.
- **Agentinio savarankiškumo ribos:** Suprasti Agentic RAG apribojimus, daugiausia dėmesio skiriant konkrečiai sričiai būdingam savarankiškumui, priklausomybei nuo infrastruktūros ir apsauginių apribojimų laikymuisi.
- **Praktiniai taikymo atvejai ir nauda:** Nustatyti, kur Agentic RAG ypač naudinga, pavyzdžiui, kai svarbiausia tikslumas, sąveikaujama su sudėtingomis duomenų bazėmis ir vykdomos ilgos darbo eigos.
- **Valdymas, skaidrumas ir pasitikėjimas:** Sužinoti apie valdymo ir skaidrumo svarbą, įskaitant paaiškinamą samprotavimą, šališkumo kontrolę ir žmogaus priežiūrą.

## Kas yra Agentic RAG?

Agentinė paieška papildyta generacija (Agentic RAG) yra nauja DI paradigma, kurioje dideli kalbos modeliai (LLM) savarankiškai planuoja tolesnius veiksmus, kartu ieškodami informacijos išoriniuose šaltiniuose. Skirtingai nuo statiškų paieškos ir skaitymo modelių, Agentic RAG apima pasikartojančius kreipinius į LLM, kaitaliojamus su įrankių ar funkcijų iškvietimais bei struktūruotais rezultatais. Sistema įvertina rezultatus, patikslina užklausas, prireikus iškviečia papildomus įrankius ir tęsia šį ciklą, kol pasiekiamas patenkinamas sprendimas. Šis iteracinis „kūrėjo ir tikrintojo“ modelis padeda padidinti tikslumą, apdoroti netaisyklingas užklausas ir užtikrinti kokybiškus rezultatus.

Sistema aktyviai valdo savo samprotavimo procesą: perrašo nepavykusias užklausas, pasirenka kitus paieškos metodus ir integruoja kelis įrankius, pavyzdžiui, vektorinę paiešką Azure AI Search, SQL duomenų bazes ar pasirinktines API, prieš pateikdama galutinį atsakymą. Agentinę sistemą išskiria gebėjimas pačiai valdyti savo samprotavimo procesą. Tradiciniai RAG įgyvendinimai remiasi iš anksto apibrėžtais veiksmų keliais, o agentinė sistema savarankiškai nustato veiksmų seką, atsižvelgdama į rastos informacijos kokybę.

## Agentinės paieškos papildytos generacijos apibrėžimas (Agentic RAG)

Agentinė paieška papildyta generacija (Agentic RAG) yra nauja DI kūrimo paradigma, kurioje LLM ne tik ieško informacijos išoriniuose duomenų šaltiniuose, bet ir savarankiškai planuoja tolesnius veiksmus. Skirtingai nuo statiškų paieškos ir skaitymo modelių ar kruopščiai parengtų raginimų sekų, Agentic RAG apima pasikartojančių kreipinių į LLM ciklą, kaitaliojamą su įrankių ar funkcijų iškvietimais bei struktūruotais rezultatais. Kiekviename žingsnyje sistema įvertina gautus rezultatus, nusprendžia, ar reikia patikslinti užklausas, prireikus iškviečia papildomus įrankius ir tęsia šį ciklą, kol pasiekia patenkinamą sprendimą.

Šis iteracinis veikimo „kūrėjo ir tikrintojo“ modelis skirtas tikslumui didinti ir netaisyklingoms struktūrinių duomenų bazių užklausoms apdoroti (pvz., NL2SQL), taip pat užtikrinti subalansuotus ir kokybiškus rezultatus. Užuot pasikliovusi vien kruopščiai sukurta raginimų grandine, sistema aktyviai valdo savo samprotavimo procesą. Ji gali perrašyti nepavykusias užklausas, pasirinkti kitus paieškos metodus ir integruoti kelis įrankius, pavyzdžiui, vektorinę paiešką Azure AI Search, SQL duomenų bazes ar pasirinktines API, prieš pateikdama galutinį atsakymą. Taip nebereikia pernelyg sudėtingų orkestravimo sistemų. Vietoj jų gana paprastu ciklu „LLM kreipinys → įrankio naudojimas → LLM kreipinys → …“ galima gauti pažangius ir patikimais šaltiniais pagrįstus rezultatus.

![Pagrindinis Agentic RAG ciklas](../../../translated_images/lt/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Savarankiškas samprotavimo proceso valdymas

Agentinę sistemą išskiria gebėjimas pačiai valdyti savo samprotavimo procesą. Įprasti RAG įgyvendinimai dažnai priklauso nuo žmonių, kurie iš anksto nustato modelio veiksmų kelią: samprotavimo grandinę, nusakančią, ko ir kada ieškoti.
Tačiau tikrai agentinė sistema pati nusprendžia, kaip spręsti problemą. Ji ne tik vykdo scenarijų, bet ir savarankiškai nustato veiksmų seką, atsižvelgdama į rastos informacijos kokybę.
Pavyzdžiui, jei jos prašoma parengti produkto pristatymo strategiją, ji nepasikliauja vien raginimu, kuriame nurodyta visa tyrimo ir sprendimų priėmimo eiga. Agentinis modelis savarankiškai nusprendžia:

1. Naudojant Bing Web Grounding gauti naujausias rinkos tendencijų ataskaitas
2. Naudojant Azure AI Search rasti aktualius konkurentų duomenis.
3.	Naudojant Azure SQL Database susieti istorinius vidinius pardavimo rodiklius.
4. Apibendrinti išvadas į vientisą strategiją, orkestruojamą per Azure OpenAI Service.
5.	Įvertinti strategiją, ar joje nėra spragų ar neatitikimų, ir prireikus inicijuoti dar vieną paieškos etapą.
Visus šiuos veiksmus – užklausų tikslinimą, šaltinių pasirinkimą ir kartojimą, kol atsakymas bus „tinkamas“ – pasirenka modelis, o ne iš anksto nustato žmogus.

## Iteraciniai ciklai, įrankių integravimas ir atmintis

![Įrankių integravimo architektūra](../../../translated_images/lt/tool-integration.0f569710b5c17c10.webp)

Agentinė sistema remiasi cikline sąveika:

- **Pradinis kreipinys:** Naudotojo tikslas (t. y. naudotojo raginimas) pateikiamas LLM.
- **Įrankio iškvietimas:** Jei modelis nustato, kad trūksta informacijos arba instrukcijos neaiškios, jis pasirenka įrankį ar paieškos metodą, pavyzdžiui, užklausą į vektorinę duomenų bazę (pvz., „Azure AI Search Hybrid“ paieška privačiuose duomenyse) arba struktūruotą SQL užklausą, kad surinktų daugiau konteksto.
- **Įvertinimas ir tikslinimas:** Peržiūrėjęs grąžintus duomenis, modelis nusprendžia, ar informacijos pakanka. Jei ne, jis patikslina užklausą, išbando kitą įrankį arba pakeičia savo veikimo būdą.
- **Kartoti, kol pakaks:** Šis ciklas tęsiamas, kol modelis nusprendžia turintis pakankamai aiškios informacijos ir įrodymų, kad galėtų pateikti galutinį, gerai pagrįstą atsakymą.
- **Atmintis ir būsena:** Kadangi sistema tarp žingsnių išsaugo būseną ir atmintį, ji gali prisiminti ankstesnius bandymus ir jų rezultatus, išvengti pasikartojančių ciklų ir priimti labiau pagrįstus sprendimus.

Ilgainiui tai sukuria besivystančio supratimo įspūdį ir leidžia modeliui atlikti sudėtingas, kelių žingsnių užduotis, nereikalaujant nuolatinio žmogaus įsikišimo ar raginimo keitimo.

## Klaidų valdymas ir savikorekcija

Agentic RAG savarankiškumas taip pat apima patikimus savikorekcijos mechanizmus. Atsidūrusi aklavietėje, pavyzdžiui, gavusi nereikšmingų dokumentų arba susidūrusi su netaisyklingomis užklausomis, sistema gali:

- **Kartoti ir teikti užklausą iš naujo:** Užuot pateikęs menkavertį atsakymą, modelis išbando naujas paieškos strategijas, perrašo duomenų bazės užklausas arba ieško kituose duomenų rinkiniuose.
- **Naudoti diagnostikos įrankius:** Sistema gali iškviesti papildomas funkcijas, skirtas padėti derinti jos samprotavimo veiksmus arba patikrinti gautų duomenų tikslumą. Tokie įrankiai kaip Azure AI Tracing bus svarbūs siekiant užtikrinti patikimą stebimumą ir stebėseną.
- **Pasitelkti žmogaus priežiūrą:** Didelės rizikos arba pasikartojančių nesėkmių atvejais modelis gali pažymėti neapibrėžtumą ir paprašyti žmogaus pagalbos. Žmogui pateikus taisomąjį grįžtamąjį ryšį, modelis gali į jį atsižvelgti ateityje.

Šis iteracinis ir dinamiškas metodas leidžia modeliui nuolat tobulėti: jis nėra vienkartinio atsakymo sistema, o mokosi iš savo klaidų konkrečios sesijos metu.

![Savikorekcijos mechanizmas](../../../translated_images/lt/self-correction.da87f3783b7f174b.webp)

## Agentinio savarankiškumo ribos

Nors Agentic RAG gali savarankiškai veikti vykdydama užduotį, ji neprilygsta dirbtiniam bendrajam intelektui. Jos „agentinės“ galimybės apsiriboja žmogaus kūrėjų suteiktais įrankiais, duomenų šaltiniais ir strategijomis. Ji negali sukurti savo įrankių ar peržengti nustatytų srities ribų. Jos stiprybė – dinamiškas turimų išteklių orkestravimas.
Pagrindiniai skirtumai nuo pažangesnių DI formų:

1. **Konkrečiai sričiai būdingas savarankiškumas:** Agentic RAG sistemos skirtos naudotojų apibrėžtiems tikslams žinomoje srityje pasiekti; rezultatams gerinti jos taiko tokias strategijas kaip užklausų perrašymas ar įrankių pasirinkimas.
2. **Priklausomybė nuo infrastruktūros:** Sistemos galimybės priklauso nuo kūrėjų integruotų įrankių ir duomenų. Be žmogaus įsikišimo ji negali peržengti šių ribų.
3. **Apsauginių apribojimų laikymasis:** Etikos gairės, atitikties taisyklės ir verslo strategijos tebėra labai svarbios. Agento laisvę visada riboja saugos priemonės ir priežiūros mechanizmai (bent jau tikėkimės?)

## Praktiniai taikymo atvejai ir nauda

Agentic RAG ypač naudinga ten, kur reikia iteracinio tikslinimo ir tikslumo:

1. **Aplinka, kur svarbiausia tikslumas:** Atitikties patikrose, reguliavimo analizėje ar teisinių klausimų tyrimuose agentinis modelis gali pakartotinai tikrinti faktus, konsultuotis su keliais šaltiniais ir perrašyti užklausas, kol pateiks išsamiai patikrintą atsakymą.
2. **Sudėtinga sąveika su duomenų bazėmis:** Dirbdama su struktūruotais duomenimis, kurių užklausos dažnai gali nepavykti arba jas gali reikėti koreguoti, sistema gali savarankiškai tikslinti užklausas naudodama Azure SQL arba Microsoft Fabric OneLake ir užtikrinti, kad galutiniai paieškos rezultatai atitiktų naudotojo ketinimą.
3. **Ilgos darbo eigos:** Ilgesnės sesijos gali kisti atsirandant naujai informacijai. Agentic RAG gali nuolat įtraukti naujus duomenis ir keisti strategijas, kai vis geriau supranta nagrinėjamą sritį.

## Valdymas, skaidrumas ir pasitikėjimas

Šioms sistemoms vis savarankiškiau samprotaujant, valdymas ir skaidrumas tampa itin svarbūs:

- **Paaiškinamas samprotavimas:** Modelis gali pateikti audito seką, kurioje nurodomos jo pateiktos užklausos, naudoti šaltiniai ir išvadai pasiekti atlikti samprotavimo veiksmai. Tokie įrankiai kaip Azure AI Content Safety ir Azure AI Tracing / GenAIOps gali padėti užtikrinti skaidrumą ir sumažinti riziką.
- **Šališkumo kontrolė ir subalansuota paieška:** Kūrėjai gali koreguoti paieškos strategijas, kad būtų atsižvelgiama į subalansuotus ir reprezentatyvius duomenų šaltinius, taip pat reguliariai audituoti rezultatus ir aptikti šališkumą ar iškreiptus dėsningumus. Pažangias duomenų mokslo komandas turinčios organizacijos tam gali naudoti pasirinktinius modelius ir Azure Machine Learning.
- **Žmogaus priežiūra ir atitiktis:** Atliekant jautrias užduotis, žmogaus atliekama peržiūra tebėra būtina. Agentic RAG nepakeičia žmogaus sprendimų priimant didelės svarbos sprendimus – ji juos papildo, pateikdama nuodugniau patikrintas galimybes.

Labai svarbu turėti įrankius, kurie aiškiai registruoja veiksmus. Be jų derinti kelių žingsnių procesą gali būti labai sudėtinga. Žr. toliau pateiktą Literal AI pavyzdį (įmonės, kuriai priklauso Chainlit) agentų vykdymo atvejui:

![AgentRunExample](../../../translated_images/lt/AgentRunExample.471a94bc40cbdc0c.webp)

## Išvada

Agentic RAG yra natūrali DI sistemų gebėjimo atlikti sudėtingas, daug duomenų reikalaujančias užduotis raidos kryptis. Taikydama ciklinę sąveiką, savarankiškai pasirinkdama įrankius ir tikslindama užklausas, kol pasiekiamas kokybiškas rezultatas, sistema peržengia statiško raginimų vykdymo ribas ir tampa adaptyvesne, kontekstą įvertinančia sprendimų priėmėja. Nors šias agentines galimybes vis dar riboja žmogaus apibrėžta infrastruktūra ir etikos gairės, jos leidžia kurti turtingesnę, dinamiškesnę ir galiausiai naudingesnę DI sąveiką tiek įmonėms, tiek galutiniams naudotojams.

### Turite daugiau klausimų apie Agentic RAG?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kad susipažintumėte su kitais besimokančiaisiais, dalyvautumėte konsultacijų valandose ir gautumėte atsakymus į klausimus apie DI agentus.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Įgyvendinkite paiešką papildytą generacija (RAG) naudodami Azure OpenAI Service: sužinokite, kaip naudoti savo duomenis su Azure OpenAI Service. Šiame Microsoft Learn modulyje pateikiamas išsamus RAG įgyvendinimo vadovas</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vertinimas ir stebimumas Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Kas yra Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: išsamus agentais pagrįstos paieškos papildytos generacijos vadovas – RAG generavimo naujienos</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentinis RAG: paspartinkite savo RAG performuluodami užklausas ir naudodami savęs užklausimą! „Hugging Face“ atvirojo kodo DI receptų knyga</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentinių sluoksnių pridėjimas prie RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Žinių asistentų ateitis: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Kaip kurti agentines RAG sistemas</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">DI agentų mastelio didinimas naudojant „Microsoft Foundry Agent Service“</a>

### Moksliniai straipsniai

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 „Self-Refine: Iterative Refinement with Self-Feedback“</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 „Reflexion: Language Agents with Verbal Reinforcement Learning“</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 „CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing“</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 „Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG“</a>

## Šio agento pirminis testavimas (Neprivaloma)

Išmokę diegti agentus [16 pamokoje](../16-deploying-scalable-agents/README.md), galite atlikti šios pamokos `TravelRAGAgent` — patikrinti, ar jo atsakymai pagrįsti žinių baze — naudodami [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json)ir [`tests/README.md`](../tests/README.md) . Sužinokite, kaip jį paleisti.

## Ankstesnė pamoka

[Įrankių naudojimo projektavimo šablonas](../04-tool-use/README.md)

## Kita pamoka

[Patikimų DI agentų kūrimas](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->