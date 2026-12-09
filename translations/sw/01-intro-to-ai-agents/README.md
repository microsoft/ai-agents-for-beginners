[![Utangulizi wa Mawakala wa AI](../../../translated_images/sw/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Bofya picha iliyo hapo juu ili kutazama video ya somo hili)_

# Utangulizi wa Mawakala wa AI na Matumizi ya Mawakala

Karibu kwenye kozi ya **Mawakala wa AI kwa Wanaoanza**! Kozi hii inakupa maarifa ya msingi — pamoja na msimbo halisi unaofanya kazi — ili uanze kujenga Mawakala wa AI kuanzia mwanzo.

Njoo utusalimie katika <a href="https://discord.gg/kzRShWzttr" target="_blank">Jumuiya ya Discord ya Azure AI</a> — imejaa wanafunzi na wajenzi wa AI walio tayari kujibu maswali.

Kabla hatujaanza kujenga, tuhakikishe tunaelewa kwa kweli AI Agent *ni nini* na ni wakati gani inafaa kuitumia.

---

## Utangulizi

Somo hili linahusu:

- Mawakala wa AI ni nini, na aina mbalimbali zilizopo
- Ni aina gani za kazi zinazofaa zaidi kwa Mawakala wa AI
- Vipengele vya msingi utakavyotumia unapobuni suluhisho la kiwakala

## Malengo ya Kujifunza

Mwishoni mwa somo hili, unapaswa kuwa na uwezo wa:

- Kueleza AI Agent ni nini na inatofautianaje na suluhisho la kawaida la AI
- Kujua wakati wa kutumia AI Agent (na wakati wa kutotumia)
- Kuchora muundo wa msingi wa suluhisho la kiwakala kwa tatizo halisi

---

## Kufafanua Mawakala wa AI na Aina za Mawakala wa AI

### Mawakala wa AI ni Nini?

Hii hapa njia rahisi ya kufikiria kuhusu jambo hili:

> **Mawakala wa AI ni mifumo inayowezesha Miundo Mikubwa ya Lugha (LLMs) kufanya *mambo* kwa vitendo — kwa kuzipa zana na maarifa ya kutenda katika ulimwengu, badala ya kujibu maelekezo tu.**

Hebu tufafanue hilo zaidi:

- **Mfumo** — AI Agent si kitu kimoja tu. Ni mkusanyiko wa sehemu zinazofanya kazi pamoja. Kimsingi, kila wakala una vipengele vitatu:
  - **Mazingira** — Nafasi ambamo wakala hufanya kazi. Kwa wakala wa kuweka nafasi za safari, hili litakuwa jukwaa lenyewe la kuweka nafasi.
  - **Vihisi** — Jinsi wakala unavyosoma hali ya sasa ya mazingira yake. Wakala wetu wa safari unaweza kukagua upatikanaji wa hoteli au bei za ndege.
  - **Vitendaji** — Jinsi wakala unavyotekeleza vitendo. Wakala wa safari unaweza kuweka nafasi ya chumba, kutuma uthibitisho, au kughairi nafasi iliyowekwa.

![Mawakala wa AI ni Nini?](../../../translated_images/sw/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Miundo Mikubwa ya Lugha** — Mawakala walikuwepo kabla ya LLMs, lakini LLMs ndizo zinazowezesha mawakala wa kisasa kuwa na nguvu kubwa. Zinaweza kuelewa lugha ya kawaida, kufikiri kuhusu muktadha, na kubadilisha ombi lisilo wazi la mtumiaji kuwa mpango madhubuti wa utekelezaji.

- **Tekeleza Vitendo** — Bila mfumo wa wakala, LLM huzalisha maandishi tu. Ndani ya mfumo wa wakala, LLM inaweza *kutekeleza* hatua — kutafuta kwenye hifadhidata, kupiga API, kutuma ujumbe.

- **Ufikiaji wa Zana** — Zana ambazo wakala unaweza kutumia hutegemea (1) mazingira ambamo unaendeshwa na (2) kile ambacho msanidi alichagua kukipa. Wakala wa safari unaweza kutafuta ndege lakini usiweze kuhariri rekodi za wateja — yote hutegemea kile ulichounganisha.

- **Kumbukumbu + Maarifa** — Mawakala wanaweza kuwa na kumbukumbu ya muda mfupi (mazungumzo ya sasa) na kumbukumbu ya muda mrefu (hifadhidata ya wateja, mwingiliano wa awali). Wakala wa safari unaweza "kukumbuka" kwamba unapendelea viti vya dirishani.

---

### Aina Mbalimbali za Mawakala wa AI

Si mawakala wote wanaojengwa kwa namna moja. Huu hapa muhtasari wa aina kuu, tukitumia wakala wa kuweka nafasi za safari kama mfano unaoendelea:

| **Aina ya Wakala** | **Kazi Yake** | **Mfano wa Wakala wa Safari** |
|---|---|---|
| **Mawakala Rahisi wa Reflex** | Hufuata kanuni zilizowekwa kwenye msimbo — hawana kumbukumbu wala mipango. | Unaona barua pepe ya malalamiko → huituma kwa huduma kwa wateja. Huo ndio mwisho. |
| **Mawakala wa Reflex Wanaotegemea Modeli** | Huhifadhi modeli ya ndani ya ulimwengu na kuisasisha mambo yanapobadilika. | Hufuatilia bei za awali za ndege na kuashiria njia ambazo ghafla zimekuwa ghali. |
| **Mawakala Wenye Malengo** | Huwa na lengo akilini na kubaini jinsi ya kulifikia hatua kwa hatua. | Huweka nafasi ya safari nzima (ndege, gari, hoteli) kuanzia ulipo sasa ili kukufikisha unakoenda. |
| **Mawakala Wenye Kigezo cha Manufaa** | Hatafuti tu suluhisho *moja* — hutafuta lililo *bora zaidi* kwa kupima mambo yanayokinzana. | Hupima gharama dhidi ya urahisi ili kupata safari inayokidhi mapendeleo yako kwa kiwango cha juu zaidi. |
| **Mawakala Wanaojifunza** | Huboreka kadiri muda unavyopita kwa kujifunza kutokana na maoni. | Hurekebisha mapendekezo ya baadaye ya kuweka nafasi kwa kutegemea matokeo ya dodoso baada ya safari. |
| **Mawakala wa Kihierarkia** | Wakala wa ngazi ya juu hugawa kazi katika kazi ndogo na kuzikabidhi kwa mawakala wa ngazi ya chini. | Ombi la "ghairi safari" hugawanywa kuwa: ghairi ndege, ghairi hoteli, ghairi ukodishaji wa gari — kila moja hushughulikiwa na wakala mdogo. |
| **Mifumo ya Mawakala Wengi (MAS)** | Mawakala wengi huru hufanya kazi pamoja (au hushindana). | Ushirikiano: mawakala tofauti hushughulikia hoteli, ndege na burudani. Ushindani: mawakala wengi hushindana kujaza vyumba vya hoteli kwa bei bora zaidi. |

Majukwaa ya Microsoft pia huainisha mawakala kulingana na nani anayeendesha uratibu — mantiki inayoamua hatua inayofuata. Chaguo hizi za jukwaa ni tofauti na aina zilizo hapo juu zinazotegemea tabia: msaidizi wako wa safari anaweza kutumia uratibu wa Microsoft au msimbo wako mwenyewe. Linganisha chaguo katika [Muhtasari wa haraka wa aina za mawakala wa Microsoft katika Somo la 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Wakati wa Kutumia Mawakala wa AI

Kwa sababu tu *unaweza* kutumia AI Agent haimaanishi kwamba unapaswa *kuitumia* kila wakati. Hizi hapa hali ambazo mawakala hufaulu zaidi:

![Wakati wa kutumia Mawakala wa AI?](../../../translated_images/sw/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Matatizo Yasiyo na Jibu Lililowekwa** — Wakati hatua za kutatua tatizo haziwezi kupangwa mapema kwenye msimbo. Unahitaji LLM itambue njia kwa nguvu kulingana na hali.
- **Michakato ya Hatua Nyingi** — Kazi zinazohitaji kutumia zana katika mizunguko kadhaa, si utafutaji au uzalishaji wa mara moja tu.
- **Uboreshaji Kadiri Muda Unavyopita** — Unapotaka mfumo uwe mahiri zaidi kulingana na maoni ya watumiaji au ishara kutoka kwenye mazingira.

Tutachunguza kwa kina zaidi wakati wa kutumia (na wakati wa *kutotumia*) Mawakala wa AI katika somo la **Kujenga Mawakala wa AI Wanaoaminika** baadaye kwenye kozi.

---

## Misingi ya Suluhisho za Kiwakala

### Utengenezaji wa Mawakala

Jambo la kwanza unalofanya unapojenga wakala ni kufafanua *unachoweza kufanya* — zana, vitendo na mienendo yake.

Katika kozi hii, tunatumia **Microsoft Foundry Agent Service** kama jukwaa letu kuu. Inasaidia:

- Modeli kutoka kwa watoa huduma kama OpenAI, Mistral na Meta (Llama)
- Data yenye leseni kutoka kwa watoa huduma kama Tripadvisor
- Ufafanuzi sanifu wa zana za OpenAPI 3.0

### Miundo ya Kiwakala

Unawasiliana na LLMs kupitia maelekezo. Kwa mawakala, huwezi kila mara kuandika kila agizo mwenyewe — wakala unahitaji kuchukua hatua katika hatua nyingi. Hapo ndipo **Miundo ya Kiwakala** inapohitajika. Ni mikakati inayoweza kutumika tena kwa kutoa maelekezo na kuratibu LLMs kwa njia inayopanuka na kutegemewa zaidi.

Kozi hii imeundwa kuzunguka miundo ya kiwakala inayotumika zaidi na yenye manufaa zaidi.

### Mifumo ya Kiwakala

Mifumo ya Kiwakala huwapa wasanidi violezo, zana na miundombinu iliyo tayari kutumika kwa ajili ya kujenga mawakala. Hufanya iwe rahisi zaidi:

- Kuunganisha zana na uwezo
- Kuchunguza kile ambacho wakala unafanya (na kutatua hitilafu mambo yanapoenda vibaya)
- Kushirikiana kati ya mawakala wengi

Katika kozi hii, tunalenga **Microsoft Agent Framework (MAF)** kwa ajili ya kujenga mawakala walio tayari kutumika katika uzalishaji.

---

## Sampuli za Msimbo

Kabla ya kuendesha daftari la Python, kamilisha [usanidi wa kozi na ukaguzi wa kuingia](../00-course-setup/README.md#verify-your-setup). Akaunti ya kibinafsi ya Microsoft yenye ufikiaji wa mradi wa Foundry inatosha.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Una Maswali?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kuwasiliana na wanafunzi wengine, kuhudhuria vipindi vya ushauri, na kupata majibu ya maswali yako kuhusu AI Agent kutoka kwa jumuiya.


---

## Kupima Wakala Huyu Haraka (Si Lazima)

Ukishajifunza kupeleka mawakala katika [Somo la 16](../16-deploying-scalable-agents/README.md), unaweza kuongeza ukaguzi wa haraka wa afya baada ya kupeleka kwa `TravelAgent` ya somo hili ukitumia katalogi iliyo tayari kutumika [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Tazama [`tests/README.md`](../tests/README.md) ili kujua jinsi ya kuiendesha.

---

## Somo Lililotangulia

[Usanidi wa Kozi](../00-course-setup/README.md)

## Somo Linalofuata

[Kuchunguza Mifumo ya Kiwakala](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->