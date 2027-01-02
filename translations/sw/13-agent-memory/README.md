# Kumbukumbu kwa Mawakala wa AI 
[![Kumbukumbu ya Wakala](../../../translated_images/sw/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Tunapozungumzia faida za kipekee za kuunda Mawakala wa AI, mambo mawili ndiyo hujadiliwa hasa: uwezo wa kutumia zana kukamilisha kazi na uwezo wa kuboresha utendaji kadiri muda unavyopita. Kumbukumbu ndiyo msingi wa kuunda wakala anayeweza kujiboresha na kuwatengenezea watumiaji wetu matumizi bora zaidi.

Katika somo hili, tutaangalia kumbukumbu ni nini kwa Mawakala wa AI, na jinsi tunavyoweza kuisimamia na kuitumia kwa manufaa ya programu zetu.

## Utangulizi

Somo hili litashughulikia:

• **Kuelewa Kumbukumbu ya Wakala wa AI**: Kumbukumbu ni nini na kwa nini ni muhimu kwa mawakala.

• **Utekelezaji na Uhifadhi wa Kumbukumbu**: Mbinu za vitendo za kuongeza uwezo wa kumbukumbu kwa mawakala wako wa AI, kwa kuzingatia kumbukumbu ya muda mfupi na ya muda mrefu.

• **Kuwafanya Mawakala wa AI Wajiboreshe**: Jinsi kumbukumbu inavyowawezesha mawakala kujifunza kutokana na mawasiliano ya awali na kuboresha utendaji kadiri muda unavyopita.

## Utekelezaji Unaopatikana

Somo hili linajumuisha mafunzo mawili ya kina ya daftari:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Hutekeleza kumbukumbu kwa kutumia Mem0 na Azure AI Search pamoja na Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Hutekeleza kumbukumbu iliyopangwa kwa kutumia Cognee, huunda kiotomatiki grafu ya maarifa inayotegemezwa na embeddings, huonyesha grafu na kuwezesha urejeshaji mahiri

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

• **Kutofautisha aina mbalimbali za kumbukumbu za wakala wa AI**, ikiwemo kumbukumbu ya kufanya kazi, ya muda mfupi na ya muda mrefu, pamoja na aina maalum kama kumbukumbu ya persona na ya matukio.

• **Kutekeleza na kusimamia kumbukumbu ya muda mfupi na ya muda mrefu kwa mawakala wa AI** kwa kutumia Microsoft Agent Framework, kwa kutumia zana kama Mem0, Cognee na Whiteboard memory, na kuiunganisha na Azure AI Search.

• **Kuelewa kanuni za msingi za mawakala wa AI wanaojiboresha** na jinsi mifumo imara ya usimamizi wa kumbukumbu inavyochangia kujifunza na kuzoea hali mpya kila wakati.

## Kuelewa Kumbukumbu ya Wakala wa AI

Kimsingi, **kumbukumbu ya mawakala wa AI inarejelea mbinu zinazowawezesha kuhifadhi na kukumbuka taarifa**. Taarifa hizi zinaweza kuwa maelezo mahususi ya mazungumzo, mapendeleo ya mtumiaji, hatua za awali au hata mifumo iliyojifunzwa.

Bila kumbukumbu, programu za AI mara nyingi hazihifadhi hali, kumaanisha kwamba kila mawasiliano huanza upya. Hali hii husababisha matumizi yanayojirudia na kukatisha tamaa, ambapo wakala “husahau” muktadha au mapendeleo ya awali.

### Kwa Nini Kumbukumbu ni Muhimu?

Akili ya wakala inahusiana kwa karibu na uwezo wake wa kukumbuka na kutumia taarifa za awali. Kumbukumbu huwawezesha mawakala kuwa:

• **Wanaotafakari**: Hujifunza kutokana na hatua na matokeo ya awali.

• **Wenye mwingiliano**: Huhifadhi muktadha katika mazungumzo yanayoendelea.

• **Wanaochukua hatua mapema na kuitikia**: Hutabiri mahitaji au kujibu ipasavyo kwa kutegemea data ya awali.

• **Huru**: Hufanya kazi kwa kujitegemea zaidi kwa kutumia maarifa yaliyohifadhiwa.

Lengo la kutekeleza kumbukumbu ni kuwafanya mawakala wawe **wa kutegemewa na wenye uwezo**.

### Aina za Kumbukumbu

#### Kumbukumbu ya Kufanya Kazi

Fikiria hii kama karatasi ya rasimu ambayo wakala hutumia wakati wa kazi moja inayoendelea au mchakato mmoja wa kufikiri. Huhifadhi taarifa za papo hapo zinazohitajika ili kukokotoa hatua inayofuata.

Kwa mawakala wa AI, kumbukumbu ya kufanya kazi mara nyingi huhifadhi taarifa muhimu zaidi kutoka kwenye mazungumzo, hata kama historia yote ya gumzo ni ndefu au imekatwa. Huzingatia kutoa vipengele muhimu kama vile mahitaji, mapendekezo, maamuzi na hatua.

**Mfano wa Kumbukumbu ya Kufanya Kazi**

Katika wakala wa kuweka nafasi za safari, kumbukumbu ya kufanya kazi inaweza kuhifadhi ombi la sasa la mtumiaji, kama vile “Ninataka kuweka nafasi ya safari kwenda Paris”. Sharti hili mahususi huhifadhiwa katika muktadha wa papo hapo wa wakala ili kuongoza mawasiliano ya sasa.

#### Kumbukumbu ya Muda Mfupi

Aina hii ya kumbukumbu huhifadhi taarifa kwa muda wa mazungumzo au kipindi kimoja. Ni muktadha wa gumzo la sasa, unaomwezesha wakala kurejelea zamu zilizotangulia katika mazungumzo.

Katika [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) mifano ya Python SDK, hii inalingana na `AgentSession`, iliyoundwa kwa kutumia `agent.create_session()`. Kipindi ndicho kumbukumbu ya muda mfupi iliyojengewa ndani ya framework: huhifadhi muktadha wa mazungumzo ili upatikane kipindi hicho hicho kinapotumiwa tena, lakini muktadha huo hauhifadhiwi kipindi kinapoisha au programu inapoanzishwa upya. Tumia kumbukumbu ya muda mrefu kwa taarifa na mapendeleo yanayopaswa kubaki hata kati ya vipindi, kwa kawaida kupitia hifadhidata, faharasa ya vekta au hifadhi nyingine ya kudumu.

**Mfano wa Kumbukumbu ya Muda Mfupi**

Mtumiaji akiuliza, “Tiketi ya ndege kwenda Paris itagharimu kiasi gani?” kisha akauliza, “Na malazi huko je?”, kumbukumbu ya muda mfupi huhakikisha kwamba wakala anajua “huko” inamaanisha “Paris” ndani ya mazungumzo hayo hayo.

#### Kumbukumbu ya Muda Mrefu

Hizi ni taarifa zinazohifadhiwa katika mazungumzo au vipindi vingi. Huwezesha mawakala kukumbuka mapendeleo ya mtumiaji, mawasiliano ya awali au maarifa ya jumla kwa muda mrefu. Hili ni muhimu kwa ubinafsishaji.

**Mfano wa Kumbukumbu ya Muda Mrefu**

Kumbukumbu ya muda mrefu inaweza kuhifadhi kwamba “Ben anapenda kuteleza kwenye theluji na shughuli za nje, anapenda kahawa yenye mandhari ya milima, na anataka kuepuka miteremko migumu ya kuteleza kwenye theluji kutokana na jeraha la awali”. Taarifa hii, iliyojifunza kutokana na mawasiliano ya awali, huathiri mapendekezo katika vipindi vijavyo vya kupanga safari na kuyafanya yawe mahususi sana kwa mtumiaji.

#### Kumbukumbu ya Persona

Aina hii maalum ya kumbukumbu humsaidia wakala kukuza “utu” au “persona” thabiti. Humwezesha wakala kukumbuka maelezo kujihusu au kuhusu jukumu lake lililokusudiwa, na kufanya mawasiliano yawe rahisi na yenye mwelekeo zaidi.

**Mfano wa Kumbukumbu ya Persona**
Ikiwa wakala wa safari ameundwa kuwa “mtaalamu wa kupanga safari za kuteleza kwenye theluji”, kumbukumbu ya persona inaweza kuimarisha jukumu hili, na kuathiri majibu yake ili yalingane na sauti na maarifa ya mtaalamu.

#### Mtiririko wa Kazi/Kumbukumbu ya Matukio

Kumbukumbu hii huhifadhi mfuatano wa hatua ambazo wakala huchukua wakati wa kazi changamano, pamoja na mafanikio na kushindwa. Ni kama kukumbuka “matukio” au uzoefu mahususi wa awali ili kujifunza kutokana nayo.

**Mfano wa Kumbukumbu ya Matukio**

Ikiwa wakala alijaribu kuweka nafasi ya safari fulani ya ndege lakini akashindwa kwa sababu nafasi hazikupatikana, kumbukumbu ya matukio inaweza kurekodi kushindwa huku. Hivyo, wakala anaweza kujaribu safari mbadala za ndege au kumweleza mtumiaji kuhusu tatizo hilo kwa ufahamu zaidi anapojaribu tena baadaye.

#### Kumbukumbu ya Vitu Mahususi

Hii inahusisha kutoa na kukumbuka vitu mahususi (kama watu, maeneo au vitu) na matukio kutoka kwenye mazungumzo. Humwezesha wakala kujenga uelewa uliopangwa wa vipengele muhimu vilivyojadiliwa.

**Mfano wa Kumbukumbu ya Vitu Mahususi**

Kutokana na mazungumzo kuhusu safari ya awali, wakala anaweza kutoa “Paris”, “Mnara wa Eiffel” na “chakula cha jioni katika mkahawa wa Le Chat Noir” kama vitu mahususi. Katika mawasiliano yajayo, wakala anaweza kukumbuka “Le Chat Noir” na kujitolea kuweka nafasi mpya huko.

#### RAG Iliyopangwa (Uzalishaji Ulioongezewa kwa Urejeshaji)

Ingawa RAG ni mbinu pana zaidi, “RAG Iliyopangwa” inasisitizwa kama teknolojia yenye nguvu ya kumbukumbu. Hutoa taarifa nyingi zilizopangwa kutoka vyanzo mbalimbali (mazungumzo, barua pepe, picha) na kuzitumia kuboresha usahihi, ukumbukaji na kasi ya majibu. Tofauti na RAG ya kawaida inayotegemea tu kufanana kwa maana, RAG Iliyopangwa hufanya kazi na muundo wa asili wa taarifa.

**Mfano wa RAG Iliyopangwa**

Badala ya kulinganisha tu maneno muhimu, RAG Iliyopangwa inaweza kuchanganua maelezo ya safari ya ndege (unakoenda, tarehe, saa, shirika la ndege) kutoka kwenye barua pepe na kuyahifadhi kwa njia iliyopangwa. Hii huwezesha kuuliza maswali sahihi kama “Niliweka nafasi ya safari gani ya ndege kwenda Paris siku ya Jumanne?”

## Utekelezaji na Uhifadhi wa Kumbukumbu

Utekelezaji wa kumbukumbu kwa mawakala wa AI unahusisha mchakato wa kimfumo wa **usimamizi wa kumbukumbu**, unaohusisha kuzalisha, kuhifadhi, kurejesha, kuunganisha, kusasisha na hata “kusahau” (au kufuta) taarifa. Urejeshaji ni kipengele muhimu sana.

### Zana Maalum za Kumbukumbu

#### Mem0

Njia moja ya kuhifadhi na kusimamia kumbukumbu ya wakala ni kutumia zana maalum kama Mem0. Mem0 hufanya kazi kama tabaka la kumbukumbu la kudumu, na kuwawezesha mawakala kukumbuka mawasiliano yanayohusika, kuhifadhi mapendeleo ya mtumiaji na muktadha wa ukweli, na kujifunza kutokana na mafanikio na kushindwa kadiri muda unavyopita. Wazo hapa ni kubadilisha mawakala wasiohifadhi hali kuwa mawakala wanaohifadhi hali.

Hufanya kazi kupitia **mchakato wa kumbukumbu wa awamu mbili: uchimbaji na usasishaji**. Kwanza, ujumbe unaoongezwa kwenye mazungumzo ya wakala hutumwa kwa huduma ya Mem0, inayotumia Modeli Kubwa ya Lugha (LLM) kufupisha historia ya mazungumzo na kutoa kumbukumbu mpya. Kisha, awamu ya usasishaji inayoendeshwa na LLM huamua kama kumbukumbu hizi ziongezwe, zibadilishwe au zifutwe, na kuzihifadhi katika hifadhi mseto ya data inayoweza kujumuisha hifadhidata za vekta, grafu na jozi za ufunguo-thamani. Mfumo huu pia unaunga mkono aina mbalimbali za kumbukumbu na unaweza kujumuisha kumbukumbu ya grafu kwa ajili ya kusimamia uhusiano kati ya vitu mahususi.

#### Cognee

Mbinu nyingine yenye nguvu ni kutumia **Cognee**, kumbukumbu ya kisemantiki ya chanzo huria kwa mawakala wa AI, inayobadilisha data iliyopangwa na isiyopangwa kuwa grafu za maarifa zinazoweza kuulizwa maswali na zinazotegemezwa na embeddings. Cognee hutoa **usanifu wa hifadhi mbili** unaounganisha utafutaji wa kufanana kwa vekta na uhusiano wa grafu, na kuwawezesha mawakala kuelewa si tu ni taarifa zipi zinazofanana, bali pia jinsi dhana zinavyohusiana.

Inafanya vizuri katika **urejeshaji mseto** unaounganisha kufanana kwa vekta, muundo wa grafu na hoja za LLM — kuanzia kutafuta vipande ghafi hadi kujibu maswali kwa kuzingatia grafu. Mfumo huhifadhi **kumbukumbu hai** inayobadilika na kukua huku ikiendelea kuulizika kama grafu moja iliyounganishwa, na kuunga mkono muktadha wa kipindi wa muda mfupi pamoja na kumbukumbu endelevu ya muda mrefu.

Mafunzo ya daftari ya Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) yanaonyesha jinsi ya kujenga tabaka hili la kumbukumbu lililounganishwa, yakitoa mifano ya vitendo ya kuingiza vyanzo mbalimbali vya data, kuonyesha grafu ya maarifa na kuuliza maswali kwa kutumia mikakati tofauti ya utafutaji iliyolengwa kulingana na mahitaji mahususi ya wakala.

### Kuhifadhi Kumbukumbu kwa RAG

Mbali na zana maalum za kumbukumbu kama Mem0, unaweza kutumia huduma imara za utafutaji kama **Azure AI Search kama mfumo wa nyuma wa kuhifadhi na kurejesha kumbukumbu**, hasa kwa RAG Iliyopangwa.

Hii hukuwezesha kutegemeza majibu ya wakala wako kwa data yako mwenyewe, na kuhakikisha kwamba majibu yanafaa zaidi na ni sahihi zaidi. Azure AI Search inaweza kutumika kuhifadhi kumbukumbu za safari mahususi za mtumiaji, katalogi za bidhaa au maarifa mengine yoyote mahususi ya eneo fulani.

Azure AI Search inaunga mkono uwezo kama vile **RAG Iliyopangwa**, ambayo hufaulu katika kutoa na kurejesha taarifa nyingi zilizopangwa kutoka kwenye seti kubwa za data kama historia za mazungumzo, barua pepe au hata picha. Hii hutoa “usahihi na uwezo wa kukumbuka unaozidi wa binadamu” ikilinganishwa na mbinu za kawaida za kugawa maandishi katika vipande na kutumia embeddings.

## Kuwafanya Mawakala wa AI Wajiboreshe

Mbinu ya kawaida ya kuwafanya mawakala wajiboreshe inahusisha kuanzisha **"wakala wa maarifa"**. Wakala huyu tofauti huchunguza mazungumzo makuu kati ya mtumiaji na wakala mkuu. Jukumu lake ni:

1. **Kutambua taarifa zenye thamani**: Kuamua kama sehemu yoyote ya mazungumzo inafaa kuhifadhiwa kama maarifa ya jumla au mapendeleo mahususi ya mtumiaji.

2. **Kutoa na kufupisha**: Kufupisha funzo au upendeleo muhimu kutoka kwenye mazungumzo.

3. **Kuhifadhi katika hifadhidata ya maarifa**: Kuhifadhi taarifa hii iliyotolewa, mara nyingi katika hifadhidata ya vekta, ili iweze kurejeshwa baadaye.

4. **Kuboresha hoja za baadaye**: Mtumiaji anapoanzisha hoja mpya, wakala wa maarifa hurejesha taarifa zilizohifadhiwa zinazohusika na kuziongeza kwenye kidokezo cha mtumiaji, hivyo kumpa wakala mkuu muktadha muhimu (sawa na RAG).

### Maboresho ya Kumbukumbu

• **Usimamizi wa Muda wa Majibu**: Ili kuepuka kupunguza kasi ya mawasiliano ya mtumiaji, modeli ya gharama nafuu na ya haraka zaidi inaweza kutumika mwanzoni ili kuangalia haraka kama taarifa inafaa kuhifadhiwa au kurejeshwa, na kisha tu kutumia uchimbaji changamano zaidi/au mchakato wa urejeshaji inapohitajika.

• **Matengenezo ya Hifadhidata ya Maarifa**: Hifadhidata ya maarifa inapokua, taarifa zinazotumiwa mara chache zinaweza kuhamishwa hadi kwenye “hifadhi baridi” ili kudhibiti gharama.

## Una Maswali Zaidi Kuhusu Kumbukumbu ya Wakala?

Jiunge na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya msaada na kupata majibu ya maswali yako kuhusu Mawakala wa AI.
## Somo Lililotangulia

[Uhandisi wa Muktadha kwa Mawakala wa AI](../12-context-engineering/README.md)

## Somo Linalofuata

[Kuchunguza Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->