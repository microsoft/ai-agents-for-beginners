[![Agentic RAG](../../../translated_images/sw/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Bofya picha iliyo hapo juu ili kutazama video ya somo hili)_

# Agentic RAG

Somo hili linatoa muhtasari wa kina wa Retrieval-Augmented Generation ya Kiajenti (Agentic RAG), dhana mpya ya AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zao zinazofuata kwa kujitegemea huku zikipata taarifa kutoka vyanzo vya nje. Tofauti na mifumo tuli ya kupata taarifa kisha kuzisoma, Agentic RAG huhusisha miito ya kurudiwa ya LLM, ikikatizwa na miito ya zana au vitendaji na matokeo yenye muundo. Mfumo hutathmini matokeo, huboresha maswali, hutumia zana za ziada inapohitajika, na huendeleza mzunguko huu hadi suluhisho linaloridhisha lipatikane.

## Utangulizi

Kwa [daftari la Python](./code_samples/05-python-agent-framework.ipynb), kamilisha [usanidi wa daftari la Foundry](../00-course-setup/README.md#verify-your-setup). Msingi wake wa maarifa uko kwenye kumbukumbu: hakuna huduma, faharasa au ufunguo wa Azure AI Search unaohitajika.

Somo hili litashughulikia

- **Kuelewa Agentic RAG:**  Jifunze kuhusu dhana mpya katika AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zao zinazofuata kwa kujitegemea huku zikipata taarifa kutoka vyanzo vya data vya nje.
- **Kuelewa Mtindo wa Mtengenezaji-Mhakiki wa Kurudiarudia:** Fahamu mzunguko wa miito ya kurudiwa ya LLM, ikikatizwa na miito ya zana au vitendaji na matokeo yenye muundo, ulioundwa kuboresha usahihi na kushughulikia maswali yenye hitilafu.
- **Kuchunguza Matumizi ya Vitendo:** Tambua hali ambazo Agentic RAG hufanya vizuri, kama vile mazingira yanayotanguliza usahihi, mwingiliano changamano na hifadhidata na mtiririko mrefu wa kazi.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza/kuelewa:

- **Kuelewa Agentic RAG:** Jifunze kuhusu dhana mpya katika AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zao zinazofuata kwa kujitegemea huku zikipata taarifa kutoka vyanzo vya data vya nje.
- **Mtindo wa Mtengenezaji-Mhakiki wa Kurudiarudia:** Fahamu dhana ya mzunguko wa miito ya kurudiwa ya LLM, ikikatizwa na miito ya zana au vitendaji na matokeo yenye muundo, ulioundwa kuboresha usahihi na kushughulikia maswali yenye hitilafu.
- **Kumiliki Mchakato wa Kufikiri:** Fahamu uwezo wa mfumo wa kumiliki mchakato wake wa kufikiri na kufanya maamuzi kuhusu jinsi ya kushughulikia matatizo bila kutegemea njia zilizobainishwa mapema.
- **Mtiririko wa Kazi:** Elewa jinsi modeli ya kiajenti inavyoamua kwa kujitegemea kupata ripoti za mitindo ya soko, kubaini data za washindani, kuhusisha vipimo vya ndani vya mauzo, kuunganisha matokeo na kutathmini mkakati.
- **Mizunguko ya Kurudiarudia, Ujumuishaji wa Zana na Kumbukumbu:** Jifunze kuhusu utegemezi wa mfumo kwa muundo wa mwingiliano wa mzunguko, unaohifadhi hali na kumbukumbu katika hatua zote ili kuepuka mizunguko inayojirudia na kufanya maamuzi yenye taarifa zaidi.
- **Kushughulikia Hali za Kufeli na Kujisahihisha:** Chunguza mbinu thabiti za mfumo za kujisahihisha, zikiwemo kurudia na kuuliza tena, kutumia zana za uchunguzi na kutegemea usimamizi wa binadamu inaposhindikana.
- **Mipaka ya Uwakala:** Elewa mipaka ya Agentic RAG, ukizingatia uhuru unaotegemea kikoa, utegemezi wa miundombinu na kuheshimu vizuizi vya usalama.
- **Matumizi ya Vitendo na Thamani:** Tambua hali ambazo Agentic RAG hufanya vizuri, kama vile mazingira yanayotanguliza usahihi, mwingiliano changamano na hifadhidata na mtiririko mrefu wa kazi.
- **Utawala, Uwazi na Uaminifu:** Jifunze umuhimu wa utawala na uwazi, ikiwemo fikra zinazoelezeka, udhibiti wa upendeleo na usimamizi wa binadamu.

## Agentic RAG ni Nini?

Uzalishaji Ulioboreshwa kwa Urejeshaji wa Kiajenti (Agentic RAG) ni dhana mpya ya AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zao zinazofuata kwa kujitegemea huku zikipata taarifa kutoka vyanzo vya nje. Tofauti na mifumo tuli ya kupata taarifa kisha kuzisoma, Agentic RAG huhusisha miito ya kurudiwa ya LLM, ikikatizwa na miito ya zana au vitendaji na matokeo yenye muundo. Mfumo hutathmini matokeo, huboresha maswali, hutumia zana za ziada inapohitajika, na huendeleza mzunguko huu hadi suluhisho linaloridhisha lipatikane. Mtindo huu wa kurudiarudia wa “mtengenezaji-mhakiki” huboresha usahihi, hushughulikia maswali yenye hitilafu na kuhakikisha matokeo ya ubora wa juu.

Mfumo humiliki kikamilifu mchakato wake wa kufikiri, kwa kuandika upya maswali yaliyoshindikana, kuchagua mbinu tofauti za urejeshaji na kuunganisha zana nyingi—kama vile utafutaji wa vekta katika Azure AI Search, hifadhidata za SQL au API maalum—kabla ya kukamilisha jibu lake. Sifa inayotofautisha mfumo wa kiajenti ni uwezo wake wa kumiliki mchakato wake wa kufikiri. Utekelezaji wa kawaida wa RAG hutegemea njia zilizobainishwa mapema, lakini mfumo wa kiajenti huamua kwa kujitegemea mfuatano wa hatua kulingana na ubora wa taarifa unazopata.

## Kufafanua Uzalishaji Ulioboreshwa kwa Urejeshaji wa Kiajenti (Agentic RAG)

Uzalishaji Ulioboreshwa kwa Urejeshaji wa Kiajenti (Agentic RAG) ni dhana mpya katika maendeleo ya AI ambapo LLM hazipati tu taarifa kutoka vyanzo vya data vya nje bali pia hupanga hatua zao zinazofuata kwa kujitegemea. Tofauti na mifumo tuli ya kupata taarifa kisha kuzisoma au mfuatano wa maelekezo ulioandikwa kwa uangalifu, Agentic RAG huhusisha mzunguko wa miito ya kurudiwa ya LLM, ikikatizwa na miito ya zana au vitendaji na matokeo yenye muundo. Katika kila hatua, mfumo hutathmini matokeo uliyopata, huamua kama uboreshe maswali yake, hutumia zana za ziada inapohitajika na huendeleza mzunguko huu hadi upate suluhisho linaloridhisha.

Mtindo huu wa kurudiarudia wa “mtengenezaji-mhakiki” umeundwa kuboresha usahihi, kushughulikia maswali yenye hitilafu kwa hifadhidata zenye muundo (kwa mfano, NL2SQL), na kuhakikisha matokeo yenye uwiano na ubora wa juu. Badala ya kutegemea pekee minyororo ya maelekezo iliyoundwa kwa uangalifu, mfumo humiliki kikamilifu mchakato wake wa kufikiri. Unaweza kuandika upya maswali yanayoshindwa, kuchagua mbinu tofauti za urejeshaji na kuunganisha zana nyingi—kama vile utafutaji wa vekta katika Azure AI Search, hifadhidata za SQL au API maalum—kabla ya kukamilisha jibu lake. Hii huondoa hitaji la mifumo changamano kupita kiasi ya kupanga kazi. Badala yake, mzunguko rahisi kiasi wa “mwito wa LLM → matumizi ya zana → mwito wa LLM → …” unaweza kutoa matokeo ya kisasa na yenye msingi mzuri.

![Mzunguko Mkuu wa Agentic RAG](../../../translated_images/sw/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Kumiliki Mchakato wa Kufikiri

Sifa bainifu inayoufanya mfumo uwe “wa kiajenti” ni uwezo wake wa kumiliki mchakato wake wa kufikiri. Utekelezaji wa kawaida wa RAG mara nyingi hutegemea binadamu kufafanua mapema njia ya modeli: mfuatano wa mawazo unaoeleza cha kupata na wakati wa kukipata.
Lakini mfumo unapokuwa wa kiajenti kweli, huamua wenyewe jinsi ya kushughulikia tatizo. Haufuati tu hati ya maelekezo; huamua kwa kujitegemea mfuatano wa hatua kulingana na ubora wa taarifa unazopata.
Kwa mfano, ikiombwa kuunda mkakati wa uzinduzi wa bidhaa, haitategemea tu agizo linaloeleza mtiririko mzima wa utafiti na kufanya maamuzi. Badala yake, modeli ya kiajenti huamua yenyewe kufanya yafuatayo:

1. Pata ripoti za sasa za mitindo ya soko kwa kutumia Bing Web Grounding
2. Tambua data husika za washindani kwa kutumia Azure AI Search.
3.	Husisha vipimo vya kihistoria vya ndani vya mauzo kwa kutumia Azure SQL Database.
4. Unganisha matokeo kuwa mkakati wenye mshikamano ulioratibiwa kupitia Azure OpenAI Service.
5.	Tathmini mkakati ili kubaini mapengo au kutolingana, na uanzishe awamu nyingine ya urejeshaji ikihitajika.
Hatua hizi zote—kuboresha maswali, kuchagua vyanzo, kurudia hadi modeli “iridhike” na jibu—huamuliwa na modeli, si kuandikiwa mapema na binadamu.

## Mizunguko ya Kurudiarudia, Ujumuishaji wa Zana na Kumbukumbu

![Muundo wa Usanifu wa Ujumuishaji wa Zana](../../../translated_images/sw/tool-integration.0f569710b5c17c10.webp)

Mfumo wa kiajenti hutegemea muundo wa mwingiliano wa mzunguko:

- **Mwito wa Awali:** Lengo la mtumiaji (yaani, agizo la mtumiaji) huwasilishwa kwa LLM.
- **Uanzishaji wa Zana:** Ikiwa modeli itabaini kuwa kuna taarifa zinazokosekana au maagizo yasiyoeleweka, huchagua zana au mbinu ya urejeshaji—kama vile swali kwa hifadhidata ya vekta (kwa mfano, utafutaji mseto wa Azure AI Search kwenye data ya faragha) au mwito wa SQL yenye muundo—ili kukusanya muktadha zaidi.
- **Tathmini na Uboreshaji:** Baada ya kukagua data iliyorudishwa, modeli huamua kama taarifa zinatosha. Zisipotosha, huboresha swali, hujaribu zana tofauti au hurekebisha mbinu yake.
- **Rudia Hadi Kuridhika:** Mzunguko huu huendelea hadi modeli iamue kuwa ina uwazi na ushahidi wa kutosha kutoa jibu la mwisho lenye hoja zilizofikiriwa vizuri.
- **Kumbukumbu na Hali:** Kwa kuwa mfumo huhifadhi hali na kumbukumbu katika hatua zote, unaweza kukumbuka majaribio ya awali na matokeo yake, hivyo kuepuka mizunguko inayojirudia na kufanya maamuzi yenye taarifa zaidi unapoendelea.

Baada ya muda, hili huleta hisia ya uelewa unaokua, na kuiwezesha modeli kushughulikia kazi changamano za hatua nyingi bila kuhitaji binadamu kuingilia kati kila mara au kurekebisha agizo.

## Kushughulikia Hali za Kufeli na Kujisahihisha

Uhuru wa Agentic RAG pia unahusisha mbinu thabiti za kujisahihisha. Mfumo unapokwama—kwa mfano, unapopata nyaraka zisizohusika au kukumbana na maswali yenye hitilafu—unaweza:

- **Kurudia na Kuuliza Tena:** Badala ya kutoa majibu yasiyo na thamani kubwa, modeli hujaribu mikakati mipya ya utafutaji, huandika upya maswali ya hifadhidata au hukagua seti mbadala za data.
- **Kutumia Zana za Uchunguzi:** Mfumo unaweza kutumia vitendaji vya ziada vilivyoundwa kusaidia kutatua hitilafu katika hatua zake za kufikiri au kuthibitisha usahihi wa data iliyopatikana. Zana kama Azure AI Tracing zitakuwa muhimu kuwezesha uangalizi na ufuatiliaji thabiti.
- **Kutegemea Usimamizi wa Binadamu:** Katika hali zenye hatari kubwa au zinazofeli mara kwa mara, modeli inaweza kuashiria kutokuwa na uhakika na kuomba mwongozo wa binadamu. Binadamu akitoa mrejesho wa kurekebisha, modeli inaweza kuujumuisha na kuutumia baadaye.

Mbinu hii ya kurudiarudia na inayobadilika huiwezesha modeli kuboresha utendaji wake daima, na kuhakikisha kwamba si mfumo wa jaribio moja tu bali hujifunza kutokana na makosa yake katika kipindi husika.

![Mbinu ya Kujisahihisha](../../../translated_images/sw/self-correction.da87f3783b7f174b.webp)

## Mipaka ya Uwakala

Licha ya kuwa na uhuru ndani ya kazi, Agentic RAG si sawa na Akili Bandia ya Jumla. Uwezo wake wa “kiajenti” umewekewa mipaka na zana, vyanzo vya data na sera zinazotolewa na wasanidi binadamu. Haiwezi kubuni zana zake yenyewe wala kuvuka mipaka ya kikoa iliyowekwa. Badala yake, hufaulu katika kuratibu kwa njia inayobadilika rasilimali zilizopo.
Tofauti kuu na aina za AI zilizoendelea zaidi ni pamoja na:

1. **Uhuru Unaotegemea Kikoa:** Mifumo ya Agentic RAG hulenga kufikia malengo yaliyobainishwa na mtumiaji ndani ya kikoa kinachojulikana, kwa kutumia mikakati kama vile kuandika upya maswali au kuchagua zana ili kuboresha matokeo.
2. **Kutegemea Miundombinu:** Uwezo wa mfumo hutegemea zana na data zilizounganishwa na wasanidi. Hauwezi kuvuka mipaka hii bila kuingiliwa na binadamu.
3. **Kuheshimu Vizuizi vya Usalama:** Miongozo ya maadili, kanuni za uzingatiaji na sera za biashara bado ni muhimu sana. Uhuru wa ajenti daima huwekewa mipaka na hatua za usalama na mifumo ya usimamizi (kwa matumaini?)

## Matumizi ya Vitendo na Thamani

Agentic RAG hufaulu katika hali zinazohitaji uboreshaji wa kurudiarudia na usahihi:

1. **Mazingira Yanayotanguliza Usahihi:** Katika ukaguzi wa uzingatiaji, uchanganuzi wa kanuni au utafiti wa kisheria, modeli ya kiajenti inaweza kuthibitisha ukweli mara kwa mara, kushauriana na vyanzo vingi na kuandika upya maswali hadi itoe jibu lililohakikiwa kikamilifu.
2. **Mwingiliano Changamano na Hifadhidata:** Inaposhughulikia data yenye muundo ambapo maswali yanaweza kushindwa mara kwa mara au kuhitaji kurekebishwa, mfumo unaweza kuboresha maswali yake wenyewe kwa kutumia Azure SQL au Microsoft Fabric OneLake, na kuhakikisha urejeshaji wa mwisho unalingana na nia ya mtumiaji.
3. **Mtiririko Mrefu wa Kazi:** Vipindi virefu vya kazi vinaweza kubadilika taarifa mpya zinapojitokeza. Agentic RAG inaweza kuendelea kujumuisha data mpya na kubadili mikakati inapojifunza zaidi kuhusu eneo la tatizo.

## Utawala, Uwazi na Uaminifu

Mifumo hii inapozidi kuwa na uhuru katika kufikiri kwake, utawala na uwazi huwa muhimu sana:

- **Fikra Zinazoelezeka:** Modeli inaweza kutoa rekodi ya ukaguzi ya maswali iliyouliza, vyanzo ilivyoshauriana navyo na hatua za kufikiri ilizofuata kufikia hitimisho lake. Zana kama Azure AI Content Safety na Azure AI Tracing / GenAIOps zinaweza kusaidia kudumisha uwazi na kupunguza hatari.
- **Udhibiti wa Upendeleo na Urejeshaji Wenye Uwiano:** Wasanidi wanaweza kurekebisha mikakati ya urejeshaji ili kuhakikisha kuwa vyanzo vya data vyenye uwiano na vinavyowakilisha vizuri vinazingatiwa, na kukagua matokeo mara kwa mara ili kubaini upendeleo au mifumo iliyopindishwa kwa kutumia modeli maalum za mashirika ya sayansi ya data ya hali ya juu yanayotumia Azure Machine Learning.
- **Usimamizi wa Binadamu na Uzingatiaji:** Kwa kazi nyeti, ukaguzi wa binadamu bado ni muhimu. Agentic RAG haichukui nafasi ya uamuzi wa binadamu katika maamuzi yenye hatari kubwa—huuimarisha kwa kutoa chaguo zilizokaguliwa kwa kina zaidi.

Ni muhimu kuwa na zana zinazotoa rekodi iliyo wazi ya hatua zilizochukuliwa. Bila hizo, kutatua hitilafu katika mchakato wa hatua nyingi kunaweza kuwa vigumu sana. Tazama mfano ufuatao wa Literal AI (kampuni iliyoanzisha Chainlit) wa uendeshaji wa Agent:

![Mfano wa Uendeshaji wa Agent](../../../translated_images/sw/AgentRunExample.471a94bc40cbdc0c.webp)

## Hitimisho

Agentic RAG inawakilisha mageuzi ya kawaida katika jinsi mifumo ya AI inavyoshughulikia kazi changamano zinazotumia data nyingi. Kwa kutumia muundo wa mwingiliano wa mzunguko, kuchagua zana kwa kujitegemea na kuboresha maswali hadi ipate matokeo ya ubora wa juu, mfumo huvuka mipaka ya kufuata maagizo tuli na kuwa mfumo wa kufanya maamuzi unaobadilika zaidi na unaozingatia muktadha. Ingawa bado umewekewa mipaka na miundombinu na miongozo ya maadili iliyobainishwa na binadamu, uwezo huu wa kiajenti huwezesha mwingiliano wa AI ulio bora zaidi, unaobadilika zaidi na wenye manufaa zaidi kwa biashara na watumiaji wa mwisho.

### Una Maswali Zaidi Kuhusu Agentic RAG?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kushiriki katika vipindi vya ushauri na kupata majibu ya maswali yako kuhusu AI Agents.

## Nyenzo za Ziada

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Tekeleza Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG) kwa kutumia Azure OpenAI Service: Jifunze jinsi ya kutumia data yako mwenyewe na Azure OpenAI Service. Moduli hii ya Microsoft Learn inatoa mwongozo wa kina wa kutekeleza RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Tathmini na uangalizi katika Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Agentic RAG ni nini | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Mwongozo Kamili wa Uzalishaji Ulioboreshwa kwa Urejeshaji Unaotegemea Ajenti – Habari kutoka generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG ya Kiwakala: boresha sana RAG yako kwa kuunda upya maswali na kujitengenezea maswali! Kitabu cha Mapishi cha AI ya Chanzo Huria cha Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Kuongeza Tabaka za Kiwakala kwenye RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Mustakabali wa Wasaidizi wa Maarifa: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Jinsi ya Kujenga Mifumo ya RAG ya Kiwakala</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Kutumia Microsoft Foundry Agent Service kupanua mawakala wako wa AI</a>

### Makala za Kitaaluma

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Uboreshaji wa Kurudia kwa Kujitathmini</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Mawakala wa Lugha Wanaojifunza kwa Uimarishaji wa Maneno</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Miundo Mikubwa ya Lugha Inaweza Kujirekebisha kwa Kukosoa kwa Mwingiliano na Zana</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Uzalishaji Ulioboreshwa kwa Urejeshaji wa Kiwakala: Utafiti wa RAG ya Kiwakala</a>

## Kujaribu Wakala Huyu kwa Haraka (Hiari)

Baada ya kujifunza kupeleka mawakala katika [Somo la 16](../16-deploying-scalable-agents/README.md), unaweza kujaribu kwa haraka wakala wa somo hili `TravelRAGAgent` — huku ukihakikisha kwamba majibu yake yanategemea msingi wa maarifa — kwa kutumia [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Tazama [`tests/README.md`](../tests/README.md) kwa maelekezo ya jinsi ya kuiendesha.

## Somo Lililotangulia

[Muundo wa Muundo wa Matumizi ya Zana](../04-tool-use/README.md)

## Somo Linalofuata

[Kujenga Mawakala wa AI Wanaoweza Kuaminika](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->