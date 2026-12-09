[![Agentic RAG](../../../translated_images/sw/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Bofya picha iliyo hapo juu kutazama video ya somo hili)_

# Agentic RAG

Somo hili linatoa muhtasari wa kina wa Uzalishaji Ulioimarishwa kwa Urejeshaji wa Kiagentiki (Agentic RAG), dhana ibuka ya AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zake zinazofuata zenyewe huku zikikusanya taarifa kutoka vyanzo vya nje. Tofauti na mifumo tuli ya kurejesha kisha kusoma, Agentic RAG huhusisha miito ya mara kwa mara kwa LLM, iliyoingiliwa na miito ya zana au vitendaji pamoja na matokeo yaliyopangwa. Mfumo hutathmini matokeo, huboresha maswali, huita zana za ziada ikihitajika, na kuendelea na mzunguko huu hadi suluhisho la kuridhisha lipatikane.

## Utangulizi

Kwa [daftari la Python](./code_samples/05-python-agent-framework.ipynb), kamilisha [usanidi wa daftari la Foundry](../00-course-setup/README.md#verify-your-setup). Msingi wake wa maarifa uko kwenye kumbukumbu: hakuna huduma, faharasa wala ufunguo wa Azure AI Search unaohitajika.

Somo hili litashughulikia

- **Elewa Agentic RAG:** Jifunze kuhusu dhana ibuka ya AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zake zinazofuata zenyewe huku zikikusanya taarifa kutoka vyanzo vya data vya nje.
- **Fahamu Mtindo wa Marudio wa Mtengenezaji-Mkaguzi:** Elewa mzunguko wa miito ya mara kwa mara kwa LLM, iliyoingiliwa na miito ya zana au vitendaji pamoja na matokeo yaliyopangwa, ulioundwa kuboresha usahihi na kushughulikia maswali yasiyo sahihi.
- **Chunguza Matumizi ya Vitendo:** Tambua hali ambazo Agentic RAG hufaulu, kama vile mazingira yanayotanguliza usahihi, mwingiliano changamano na hifadhidata, na michakato mirefu ya kazi.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya/kuelewa:

- **Kuelewa Agentic RAG:** Jifunze kuhusu dhana ibuka ya AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zake zinazofuata zenyewe huku zikikusanya taarifa kutoka vyanzo vya data vya nje.
- **Mtindo wa Marudio wa Mtengenezaji-Mkaguzi:** Fahamu dhana ya mzunguko wa miito ya mara kwa mara kwa LLM, iliyoingiliwa na miito ya zana au vitendaji pamoja na matokeo yaliyopangwa, ulioundwa kuboresha usahihi na kushughulikia maswali yasiyo sahihi.
- **Kumiliki Mchakato wa Kutoa Hoja:** Elewa uwezo wa mfumo wa kumiliki mchakato wake wa kutoa hoja, na kufanya maamuzi kuhusu jinsi ya kushughulikia matatizo bila kutegemea njia zilizobainishwa awali.
- **Mtiririko wa Kazi:** Elewa jinsi modeli ya kiagentiki inavyoamua kwa kujitegemea kurejesha ripoti za mitindo ya soko, kutambua data ya washindani, kulinganisha vipimo vya mauzo ya ndani, kuunganisha matokeo, na kutathmini mkakati.
- **Mizunguko ya Marudio, Ujumuishaji wa Zana, na Kumbukumbu:** Jifunze kuhusu utegemezi wa mfumo kwa muundo wa mwingiliano unaorudiwa, unaodumisha hali na kumbukumbu katika hatua zote ili kuepuka mizunguko inayojirudia na kufanya maamuzi yenye taarifa zaidi.
- **Kushughulikia Hali za Kushindwa na Kujisahihisha:** Chunguza mbinu thabiti za mfumo za kujisahihisha, ikiwemo kurudia na kuuliza tena, kutumia zana za uchunguzi, na kutegemea usimamizi wa binadamu kama njia mbadala.
- **Mipaka ya Uwakala:** Elewa vikwazo vya Agentic RAG, kwa kuzingatia uhuru unaotegemea kikoa, utegemezi wa miundombinu, na kuheshimu vizuizi vya usalama.
- **Matumizi ya Vitendo na Thamani:** Tambua hali ambazo Agentic RAG hufaulu, kama vile mazingira yanayotanguliza usahihi, mwingiliano changamano na hifadhidata, na michakato mirefu ya kazi.
- **Utawala, Uwazi, na Uaminifu:** Jifunze kuhusu umuhimu wa utawala na uwazi, ikiwemo utoaji wa hoja unaoweza kuelezeka, udhibiti wa upendeleo, na usimamizi wa binadamu.

## Agentic RAG ni Nini?

Uzalishaji Ulioimarishwa kwa Urejeshaji wa Kiagentiki (Agentic RAG) ni dhana ibuka ya AI ambapo modeli kubwa za lugha (LLM) hupanga hatua zake zinazofuata zenyewe huku zikikusanya taarifa kutoka vyanzo vya nje. Tofauti na mifumo tuli ya kurejesha kisha kusoma, Agentic RAG huhusisha miito ya mara kwa mara kwa LLM, iliyoingiliwa na miito ya zana au vitendaji pamoja na matokeo yaliyopangwa. Mfumo hutathmini matokeo, huboresha maswali, huita zana za ziada ikihitajika, na kuendelea na mzunguko huu hadi suluhisho la kuridhisha lipatikane. Mtindo huu wa marudio wa “mtengenezaji-mkaguzi” huboresha usahihi, hushughulikia maswali yasiyo sahihi, na huhakikisha matokeo ya ubora wa juu.

Mfumo humiliki kikamilifu mchakato wake wa kutoa hoja, huandika upya maswali yaliyoshindwa, huchagua mbinu tofauti za urejeshaji, na huunganisha zana nyingi—kama vile utafutaji wa vekta katika Azure AI Search, hifadhidata za SQL, au API maalum—kabla ya kukamilisha jibu lake. Sifa bainifu ya mfumo wa kiagentiki ni uwezo wake wa kumiliki mchakato wake wa kutoa hoja. Utekelezaji wa kawaida wa RAG hutegemea njia zilizobainishwa awali, lakini mfumo wa kiagentiki huamua mfuatano wa hatua wenyewe kulingana na ubora wa taarifa unazopata.

## Kufafanua Uzalishaji Ulioimarishwa kwa Urejeshaji wa Kiagentiki (Agentic RAG)

Uzalishaji Ulioimarishwa kwa Urejeshaji wa Kiagentiki (Agentic RAG) ni dhana ibuka katika maendeleo ya AI ambapo LLM hazikusanyi tu taarifa kutoka vyanzo vya data vya nje bali pia hupanga hatua zake zinazofuata zenyewe. Tofauti na mifumo tuli ya kurejesha kisha kusoma au mifululizo ya vidokezo iliyoandikwa kwa umakini, Agentic RAG huhusisha mzunguko wa miito ya mara kwa mara kwa LLM, iliyoingiliwa na miito ya zana au vitendaji pamoja na matokeo yaliyopangwa. Katika kila hatua, mfumo hutathmini matokeo uliyopata, huamua kama uboreshe maswali yake, huita zana za ziada ikihitajika, na kuendelea na mzunguko huu hadi upate suluhisho la kuridhisha.

Mtindo huu wa uendeshaji wa marudio wa “mtengenezaji-mkaguzi” umeundwa kuboresha usahihi, kushughulikia maswali yasiyo sahihi kwa hifadhidata zilizopangwa (k.m. NL2SQL), na kuhakikisha matokeo yenye uwiano na ubora wa juu. Badala ya kutegemea tu misururu ya vidokezo iliyoundwa kwa umakini, mfumo humiliki kikamilifu mchakato wake wa kutoa hoja. Unaweza kuandika upya maswali yasiyofaulu, kuchagua mbinu tofauti za urejeshaji, na kuunganisha zana nyingi—kama vile utafutaji wa vekta katika Azure AI Search, hifadhidata za SQL, au API maalum—kabla ya kukamilisha jibu lake. Hii huondoa hitaji la mifumo changamano kupita kiasi ya uratibu. Badala yake, mzunguko rahisi kiasi wa “mwito wa LLM → matumizi ya zana → mwito wa LLM → …” unaweza kutoa matokeo ya kisasa na yenye msingi mzuri.

![Mzunguko Mkuu wa Agentic RAG](../../../translated_images/sw/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Kumiliki Mchakato wa Kutoa Hoja

Sifa bainifu inayoufanya mfumo uwe “wa kiagentiki” ni uwezo wake wa kumiliki mchakato wake wa kutoa hoja. Utekelezaji wa kawaida wa RAG mara nyingi hutegemea binadamu kubainisha mapema njia ya kufuatwa na modeli: mfululizo wa hatua za kufikiri unaoeleza nini cha kurejesha na lini.
Lakini mfumo unapokuwa wa kiagentiki kweli, huamua wenyewe jinsi ya kushughulikia tatizo. Haufuati tu hati ya maagizo; huamua kwa kujitegemea mfuatano wa hatua kulingana na ubora wa taarifa unazopata.
Kwa mfano, ukiombwa kuunda mkakati wa uzinduzi wa bidhaa, hautegemei tu kidokezo kinachoeleza mchakato mzima wa utafiti na kufanya maamuzi. Badala yake, modeli ya kiagentiki huamua kwa kujitegemea:

1. Kurejesha ripoti za sasa za mitindo ya soko kwa kutumia Bing Web Grounding
2. Kutambua data husika ya washindani kwa kutumia Azure AI Search.
3.	Kulinganisha vipimo vya kihistoria vya mauzo ya ndani kwa kutumia Azure SQL Database.
4. Kuunganisha matokeo kuwa mkakati thabiti unaoratibiwa kupitia Azure OpenAI Service.
5.	Kutathmini mkakati ili kubaini mapengo au kutolingana, na kuanzisha awamu nyingine ya urejeshaji ikihitajika.
Hatua hizi zote—kuboresha maswali, kuchagua vyanzo, na kurudia hadi modeli “iridhike” na jibu—huamuliwa na modeli, wala hazijaandikwa mapema na binadamu.

## Mizunguko ya Marudio, Ujumuishaji wa Zana, na Kumbukumbu

![Muundo wa Ujumuishaji wa Zana](../../../translated_images/sw/tool-integration.0f569710b5c17c10.webp)

Mfumo wa kiagentiki hutegemea muundo wa mwingiliano unaorudiwa:

- **Mwito wa Awali:** Lengo la mtumiaji (yaani, kidokezo cha mtumiaji) huwasilishwa kwa LLM.
- **Kuita Zana:** Modeli ikitambua taarifa zinazokosekana au maagizo yenye utata, huchagua zana au mbinu ya urejeshaji—kama vile swali kwa hifadhidata ya vekta (k.m. utafutaji wa Mseto wa Azure AI Search kwenye data ya faragha) au mwito wa SQL uliopangwa—ili kukusanya muktadha zaidi.
- **Tathmini na Uboreshaji:** Baada ya kupitia data iliyorejeshwa, modeli huamua kama taarifa zinatosha. Ikiwa hazitoshi, huboresha swali, hujaribu zana tofauti, au hurekebisha mbinu yake.
- **Rudia Hadi Kuridhika:** Mzunguko huu huendelea hadi modeli iamue kuwa ina ufafanuzi na ushahidi wa kutosha kutoa jibu la mwisho lenye hoja zilizofikiriwa vizuri.
- **Kumbukumbu na Hali:** Kwa kuwa mfumo hudumisha hali na kumbukumbu katika hatua zote, unaweza kukumbuka majaribio ya awali na matokeo yake, kuepuka mizunguko inayojirudia na kufanya maamuzi yenye taarifa zaidi unapoendelea.

Baada ya muda, hili hujenga hisia ya uelewa unaoendelea kukua, na kuiwezesha modeli kushughulikia kazi changamano za hatua nyingi bila kuhitaji binadamu kuingilia kati au kurekebisha kidokezo kila wakati.

## Kushughulikia Hali za Kushindwa na Kujisahihisha

Uhuru wa Agentic RAG pia huhusisha mbinu thabiti za kujisahihisha. Mfumo unapofikia mwisho usio na suluhisho—kama vile kurejesha nyaraka zisizohusika au kukutana na maswali yasiyo sahihi—unaweza:

- **Kurudia na Kuuliza Tena:** Badala ya kutoa majibu yenye thamani ndogo, modeli hujaribu mbinu mpya za utafutaji, huandika upya maswali ya hifadhidata, au hutafuta seti mbadala za data.
- **Kutumia Zana za Uchunguzi:** Mfumo unaweza kuita vitendaji vya ziada vilivyoundwa kusaidia kuchunguza hatua zake za kutoa hoja au kuthibitisha usahihi wa data iliyorejeshwa. Zana kama Azure AI Tracing zitakuwa muhimu kuwezesha uangalizi na ufuatiliaji thabiti.
- **Kutegemea Usimamizi wa Binadamu Kama Njia Mbadala:** Katika hali zenye hatari kubwa au zinazoshindwa mara kwa mara, modeli inaweza kuashiria kutokuwa na uhakika na kuomba mwongozo wa binadamu. Binadamu akitoa maoni ya kusahihisha, modeli inaweza kujifunza kutokana na maoni hayo na kuyatumia baadaye.

Mbinu hii ya marudio na inayobadilika huwezesha modeli kuendelea kujiboresha, na kuhakikisha kwamba si mfumo wa jaribio moja tu bali mfumo unaojifunza kutokana na makosa yake wakati wa kipindi husika.

![Mbinu ya Kujisahihisha](../../../translated_images/sw/self-correction.da87f3783b7f174b.webp)

## Mipaka ya Uwakala

Licha ya uhuru wake ndani ya kazi fulani, Agentic RAG si sawa na Akili Bandia ya Jumla. Uwezo wake wa “kiagentiki” umewekewa mipaka na zana, vyanzo vya data, na sera zinazotolewa na wasanidi binadamu. Haiwezi kubuni zana zake yenyewe au kuvuka mipaka ya kikoa iliyowekwa. Badala yake, hufaulu katika kuratibu kwa njia inayobadilika rasilimali zilizopo.
Tofauti kuu na aina za AI zilizoendelea zaidi ni pamoja na:

1. **Uhuru Mahususi kwa Kikoa:** Mifumo ya Agentic RAG inalenga kutimiza malengo yaliyobainishwa na mtumiaji ndani ya kikoa kinachojulikana, kwa kutumia mikakati kama vile kuandika upya maswali au kuchagua zana ili kuboresha matokeo.
2. **Kutegemea Miundombinu:** Uwezo wa mfumo hutegemea zana na data zilizojumuishwa na wasanidi. Hauwezi kuvuka mipaka hii bila kuingiliwa na binadamu.
3. **Kuheshimu Vizuizi vya Usalama:** Mwongozo wa kimaadili, sheria za uzingatiaji, na sera za biashara hubaki kuwa muhimu sana. Uhuru wa wakala daima huzuiliwa na hatua za usalama na mifumo ya usimamizi (tunatumaini?)

## Matumizi ya Vitendo na Thamani

Agentic RAG hufaulu katika hali zinazohitaji uboreshaji wa mara kwa mara na usahihi:

1. **Mazingira Yanayotanguliza Usahihi:** Katika ukaguzi wa uzingatiaji, uchanganuzi wa kanuni, au utafiti wa kisheria, modeli ya kiagentiki inaweza kuthibitisha ukweli mara kwa mara, kushauriana na vyanzo vingi, na kuandika upya maswali hadi itoe jibu lililokaguliwa kwa kina.
2. **Mwingiliano Changamano na Hifadhidata:** Inaposhughulika na data iliyopangwa ambapo maswali yanaweza kushindwa mara nyingi au kuhitaji kurekebishwa, mfumo unaweza kuboresha maswali yake wenyewe kwa kutumia Azure SQL au Microsoft Fabric OneLake, na kuhakikisha urejeshaji wa mwisho unaendana na nia ya mtumiaji.
3. **Michakato Mirefu ya Kazi:** Vipindi virefu vya kazi vinaweza kubadilika kadiri taarifa mpya zinavyojitokeza. Agentic RAG inaweza kuendelea kujumuisha data mpya na kubadili mikakati inapojifunza zaidi kuhusu eneo la tatizo.

## Utawala, Uwazi, na Uaminifu

Mifumo hii inapozidi kuwa huru katika kutoa hoja, utawala na uwazi ni muhimu sana:

- **Utoaji wa Hoja Unaoweza Kuelezeka:** Modeli inaweza kutoa rekodi ya ukaguzi ya maswali iliyouliza, vyanzo ilivyoshauriana navyo, na hatua za kutoa hoja ilizofuata kufikia hitimisho lake. Zana kama Azure AI Content Safety na Azure AI Tracing / GenAIOps zinaweza kusaidia kudumisha uwazi na kupunguza hatari.
- **Udhibiti wa Upendeleo na Urejeshaji Wenye Uwiano:** Wasanidi wanaweza kurekebisha mikakati ya urejeshaji ili kuhakikisha vyanzo vya data vyenye uwiano na vinavyowakilisha vizuri vinazingatiwa, na kukagua matokeo mara kwa mara ili kugundua upendeleo au mifumo iliyopendelea upande fulani kwa kutumia modeli maalum kwa mashirika ya sayansi ya data ya hali ya juu yanayotumia Azure Machine Learning.
- **Usimamizi wa Binadamu na Uzingatiaji:** Kwa kazi nyeti, ukaguzi wa binadamu hubaki kuwa muhimu. Agentic RAG haichukui nafasi ya uamuzi wa binadamu katika maamuzi yenye athari kubwa—huuimarisha kwa kutoa chaguo zilizokaguliwa kwa kina zaidi.

Ni muhimu kuwa na zana zinazotoa rekodi wazi ya vitendo. Bila hizo, kutatua hitilafu katika mchakato wa hatua nyingi kunaweza kuwa vigumu sana. Tazama mfano ufuatao wa Literal AI (kampuni iliyo nyuma ya Chainlit) wa uendeshaji wa Agent:

![AgentRunExample](../../../translated_images/sw/AgentRunExample.471a94bc40cbdc0c.webp)

## Hitimisho

Agentic RAG inawakilisha mageuzi ya asili katika jinsi mifumo ya AI inavyoshughulikia kazi changamano zinazohitaji data nyingi. Kwa kutumia muundo wa mwingiliano unaorudiwa, kuchagua zana yenyewe, na kuboresha maswali hadi kupata matokeo ya ubora wa juu, mfumo husonga mbele zaidi ya kufuata vidokezo tuli na kuwa mfumo unaobadilika zaidi na unaozingatia muktadha katika kufanya maamuzi. Ingawa bado umewekewa mipaka na miundombinu inayofafanuliwa na binadamu pamoja na miongozo ya kimaadili, uwezo huu wa kiagentiki huwezesha mwingiliano wa AI ulio tajiri zaidi, wenye nguvu zaidi, na wenye manufaa zaidi kwa makampuni na watumiaji wa mwisho.

### Una Maswali Zaidi Kuhusu Agentic RAG?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Nyenzo za Ziada

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Tekeleza Uzalishaji Ulioimarishwa kwa Urejeshaji (RAG) ukitumia Azure OpenAI Service: Jifunze jinsi ya kutumia data yako mwenyewe na Azure OpenAI Service. Moduli hii ya Microsoft Learn inatoa mwongozo wa kina kuhusu utekelezaji wa RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Tathmini na uangalizi katika Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Agentic RAG ni nini | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Mwongozo Kamili wa Uzalishaji Ulioimarishwa kwa Urejeshaji Unaotegemea Mawakala – Habari kutoka generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG ya Kiajenti: ongeza kasi ya RAG yako kwa urekebishaji wa hoja na hoja binafsi! Kitabu cha Mapishi cha AI Huria cha Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Kuongeza Tabaka za Kiajenti kwenye RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Mustakabali wa Wasaidizi wa Maarifa: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Jinsi ya Kuunda Mifumo ya RAG ya Kiajenti</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Kutumia Huduma ya Wakala ya Microsoft Foundry ili kupanua mawakala wako wa AI</a>

### Makala za Kitaaluma

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Kujiboresha: Uboreshaji wa Mara kwa Mara kwa Maoni ya Kujitathmini</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Mawakala wa Lugha Wenye Mafunzo ya Kuimarisha kwa Maneno</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Miundo Mikubwa ya Lugha Inaweza Kujisahihisha kwa Ukosoaji Unaotumia Zana</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Uzalishaji Ulioboreshwa kwa Urejeshaji wa Kiajenti: Utafiti Kuhusu RAG ya Kiajenti</a>

## Kujaribu Wakala Huyu kwa Haraka (Si Lazima)

Baada ya kujifunza kupeleka mawakala katika [Somo la 16](../16-deploying-scalable-agents/README.md), unaweza kujaribu kwa haraka `TravelRAGAgent` ya somo hili — ukihakikisha kuwa majibu yake yanategemea msingi wa maarifa — kwa kutumia [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Tazama [`tests/README.md`](../tests/README.md) ili kujua jinsi ya kuiendesha.

## Somo Lililotangulia

[Muundo wa Kutumia Zana](../04-tool-use/README.md)

## Somo Linalofuata

[Kuunda Mawakala wa AI Wanaotegemewa](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->