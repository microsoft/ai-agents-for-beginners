# Kutumia Itifaki za Mawakala Huru (MCP, A2A na NLWeb)

[![Itifaki za Mawakala Huru](../../../translated_images/sw/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Bofya picha iliyo juu ili kutazama video ya somo hili)_

Kadiri matumizi ya mawakala wa AI yanavyoongezeka, ndivyo hitaji la itifaki zinazohakikisha usanifishaji na usalama, na zinazounga mkono ubunifu huria, linavyoongezeka. Katika somo hili, tutajadili itifaki 3 zinazolenga kukidhi hitaji hili - Model Context Protocol (MCP), Agent to Agent (A2A) na Natural Language Web (NLWeb).

## Utangulizi

Katika somo hili, tutajadili:

• Jinsi **MCP** inavyowezesha Mawakala wa AI kufikia zana na data za nje ili kukamilisha kazi za watumiaji.

• Jinsi **A2A** inavyowezesha mawasiliano na ushirikiano kati ya mawakala tofauti wa AI.

• Jinsi **NLWeb** inavyoleta violesura vya lugha asilia kwenye tovuti yoyote, na kuwawezesha Mawakala wa AI kugundua maudhui na kuingiliana nayo.

## Malengo ya Kujifunza

• **Tambua** madhumuni ya msingi na manufaa ya MCP, A2A na NLWeb katika muktadha wa mawakala wa AI.

• **Eleza** jinsi kila itifaki inavyowezesha mawasiliano na mwingiliano kati ya LLM, zana na mawakala wengine.

• **Tambua** majukumu mahususi ya kila itifaki katika kujenga mifumo changamano ya mawakala huru.

## Model Context Protocol

Model Context Protocol **Model Context Protocol (MCP)** ni kiwango huria kinachoweka njia sanifu kwa programu kutoa muktadha na zana kwa LLM. Hili huwezesha kuwa na "adapta ya jumla" kwa vyanzo tofauti vya data na zana ambazo Mawakala wa AI wanaweza kuunganisha kwa njia thabiti.

Hebu tuangalie vipengele vya MCP, manufaa yake yakilinganishwa na matumizi ya API za moja kwa moja, na mfano wa jinsi mawakala wa AI wanavyoweza kutumia seva ya MCP.

### Vipengele Vikuu vya MCP

MCP hufanya kazi kwa kutumia **usanifu wa mteja na seva** na vipengele vikuu ni:

• **Wapangishaji** ni programu za LLM (kwa mfano, kihariri cha msimbo kama VSCode) zinazoanzisha miunganisho kwenye Seva ya MCP.

• **Wateja** ni vipengele vilivyo ndani ya programu pangishaji vinavyodumisha miunganisho ya moja kwa moja kati ya mteja mmoja na seva moja.

• **Seva** ni programu nyepesi zinazotoa uwezo mahususi.

Itifaki hii inajumuisha vijenzi vitatu vya msingi ambavyo ni uwezo wa Seva ya MCP:

• **Zana**: Hizi ni vitendo au utendaji mahususi ambao wakala wa AI anaweza kuita ili kutekeleza kitendo. Kwa mfano, huduma ya hali ya hewa inaweza kutoa zana ya "pata hali ya hewa", au seva ya biashara ya mtandaoni inaweza kutoa zana ya "nunua bidhaa". Seva za MCP hutangaza jina, maelezo na ingizo la kila zana/na skima ya matokeo katika orodha yake ya uwezo.

• **Rasilimali**: Hizi ni vipengee vya data au nyaraka za kusoma pekee ambazo seva ya MCP inaweza kutoa, na wateja wanaweza kuzipata wanapozihitaji. Mifano ni pamoja na maudhui ya faili, rekodi za hifadhidata au faili za kumbukumbu. Rasilimali zinaweza kuwa maandishi (kama msimbo au JSON) au data ya jozi (kama picha au PDF).

• **Vidokezo**: Hivi ni violezo vilivyofafanuliwa mapema vinavyotoa vidokezo vinavyopendekezwa, na kuwezesha mitiririko changamano zaidi ya kazi.

### Manufaa ya MCP

MCP ina manufaa makubwa kwa Mawakala wa AI:

• **Ugunduzi wa Zana Unaobadilika**: Mawakala wanaweza kupokea orodha ya zana zinazopatikana kutoka kwa seva kwa mabadiliko, pamoja na maelezo ya kazi zake. Hii ni tofauti na API za kawaida, ambazo mara nyingi huhitaji msimbo tuli wa miunganisho, kumaanisha kwamba mabadiliko yoyote ya API yanahitaji masasisho ya msimbo. MCP hutumia mbinu ya "unganisha mara moja", na hivyo kuongeza uwezo wa kubadilika.

• **Ushirikiano kati ya LLM**: MCP hufanya kazi na LLM tofauti, na kutoa unyumbufu wa kubadilisha modeli kuu ili kutathmini utendaji bora zaidi.

• **Usalama Sanifu**: MCP inajumuisha mbinu sanifu ya uthibitishaji, na kuboresha uwezo wa kupanuka wakati wa kuongeza ufikiaji wa seva nyingine za MCP. Hii ni rahisi zaidi kuliko kusimamia funguo na aina tofauti za uthibitishaji kwa API mbalimbali za kawaida.

### Mfano wa MCP

![Mchoro wa MCP](../../../translated_images/sw/mcp-diagram.e4ca1cbd551444a1.webp)

Fikiria mtumiaji anataka kuweka nafasi ya safari ya ndege kwa kutumia msaidizi wa AI anayetumia MCP.

1. **Muunganisho**: Msaidizi wa AI (mteja wa MCP) huunganisha na seva ya MCP inayotolewa na shirika la ndege.

2. **Ugunduzi wa Zana**: Mteja huuliza seva ya MCP ya shirika la ndege, "Una zana gani zinazopatikana?" Seva hujibu kwa zana kama vile "tafuta safari za ndege" na "weka nafasi ya safari za ndege".

3. **Kuita Zana**: Kisha unamwomba msaidizi wa AI, "Tafadhali tafuta safari ya ndege kutoka Portland hadi Honolulu." Msaidizi wa AI, akitumia LLM yake, hutambua kwamba anahitaji kuita zana ya "tafuta safari za ndege" na hutuma vigezo vinavyohusika (asili, unakoenda) kwenye seva ya MCP.

4. **Utekelezaji na Jibu**: Seva ya MCP, ikifanya kazi kama kifungashio, hupiga simu halisi kwenye API ya ndani ya shirika la ndege ya kuweka nafasi. Kisha hupokea maelezo ya safari ya ndege (k.m., data ya JSON) na kuyatuma tena kwa msaidizi wa AI.

5. **Mwingiliano Zaidi**: Msaidizi wa AI huwasilisha chaguo za safari za ndege. Ukishachagua safari ya ndege, msaidizi anaweza kuita zana ya "weka nafasi ya safari ya ndege" kwenye seva hiyo hiyo ya MCP, na kukamilisha nafasi hiyo.

## Itifaki ya Wakala-kwa-Wakala (A2A)

Ingawa MCP hulenga kuunganisha LLM na zana, itifaki ya **Wakala-kwa-Wakala (A2A) hupiga hatua zaidi kwa kuwezesha mawasiliano na ushirikiano kati ya mawakala tofauti wa AI. A2A huunganisha mawakala wa AI katika mashirika, mazingira na mifumo ya teknolojia tofauti ili kukamilisha kazi ya pamoja.** Tutachunguza vipengele na manufaa ya A2A, pamoja na mfano wa jinsi inavyoweza kutumika katika programu yetu ya usafiri.

Tutachunguza vipengele na manufaa ya A2A, pamoja na mfano wa jinsi inavyoweza kutumika katika programu yetu ya usafiri.

Daftari la [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) hupitisha ujumbe kati ya mawakala katika mchakato mmoja wa Python. Linatumia [usanidi sanifu wa kozi](../00-course-setup/README.md), wala si mteja au seva ya A2A.

Ili kuunganisha kwenye wakala wa mbali wa A2A badala yake, sakinisha [mahitaji ya hiari ya A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) katika mazingira hayo hayo. Ukiwa kwenye mzizi wa hazina, endesha `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Hii husakinisha `agent-framework-a2a` adapta ya majaribio ya Microsoft `a2a-sdk` na maktaba ya itifaki inayooana. Tazama [Unganisha kwenye wakala wa A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) kwa mfano wa mteja.

### Vipengele Vikuu vya A2A

A2A hulenga kuwezesha mawasiliano kati ya mawakala na kuwafanya washirikiane kukamilisha kazi ndogo ya mtumiaji. Kila kipengele cha itifaki hii huchangia katika hilo:

#### Kadi ya Wakala

Sawa na jinsi seva ya MCP inavyoshiriki orodha ya zana, Kadi ya Wakala huwa na:
- Jina la Wakala.
- Maelezo **ya kazi za jumla** anazokamilisha.
- Orodha **ya ujuzi mahususi** pamoja na maelezo ya kuwasaidia mawakala wengine (au hata watumiaji wa kibinadamu) kuelewa ni lini na kwa nini wangependa kumwita wakala huyo.
- URL ya sasa ya **Mwisho wa Muunganisho** wa wakala
- Toleo **na** uwezo **wa wakala, kama vile majibu ya mtiririko na arifa za kusukuma.** na uwezo wa wakala, kama vile majibu ya mtiririko na arifa za kusukuma.

#### Mtekelezaji wa Wakala

Mtekelezaji wa Wakala anawajibika kwa **kupitisha muktadha wa mazungumzo ya mtumiaji kwa wakala wa mbali**, wakala wa mbali anahitaji muktadha huu ili kuelewa kazi inayopaswa kukamilishwa. Katika seva ya A2A, wakala hutumia Modeli yake Kubwa ya Lugha (LLM) kuchanganua maombi yanayoingia na kutekeleza kazi kwa kutumia zana zake za ndani.

#### Kipengee cha Matokeo

Wakala wa mbali anapokamilisha kazi iliyoombwa, bidhaa ya kazi yake huundwa kama kipengee cha matokeo. Kipengee cha matokeo **huwa na matokeo ya kazi ya wakala**, maelezo **ya kile kilichokamilishwa**, na **muktadha wa maandishi** unaotumwa kupitia itifaki. Baada ya kipengee cha matokeo kutumwa, muunganisho na wakala wa mbali hufungwa hadi utakapohitajika tena.

#### Foleni ya Matukio

Kipengele hiki hutumika kwa ajili ya **kushughulikia masasisho na kupitisha ujumbe**. Ni muhimu hasa katika uzalishaji kwa mifumo ya mawakala huru, ili kuzuia muunganisho kati ya mawakala kufungwa kabla ya kazi kukamilika, hususan pale ambapo kukamilika kwa kazi kunaweza kuchukua muda mrefu.

### Manufaa ya A2A

• **Ushirikiano Bora**: Huwawezesha mawakala kutoka kwa watoa huduma na majukwaa tofauti kuingiliana, kushiriki muktadha na kufanya kazi pamoja, na hivyo kuwezesha otomatiki isiyo na vikwazo katika mifumo ambayo kwa kawaida haijaunganishwa.

• **Unyumbufu wa Kuchagua Modeli**: Kila wakala wa A2A anaweza kuamua ni LLM gani atakayotumia kushughulikia maombi yake, na kuruhusu kutumia modeli zilizoboreshwa au kurekebishwa kwa kila wakala, tofauti na muunganisho wa LLM moja katika baadhi ya hali za MCP.

• **Uthibitishaji Uliojengewa Ndani**: Uthibitishaji umejumuishwa moja kwa moja kwenye itifaki ya A2A, na kutoa mfumo thabiti wa usalama kwa mwingiliano wa mawakala.

### Mfano wa A2A

![Mchoro wa A2A](../../../translated_images/sw/A2A-Diagram.8666928d648acc26.webp)

Hebu tupanue mfano wetu wa kuweka nafasi ya safari, lakini safari hii tutumie A2A.

1. **Ombi la Mtumiaji kwa Mawakala Wengi**: Mtumiaji huwasiliana na mteja wa A2A wa "Wakala wa Usafiri"/wakala, labda kwa kusema, "Tafadhali weka nafasi ya safari nzima ya Honolulu kwa wiki ijayo, ikijumuisha safari za ndege, hoteli na gari la kukodisha".

2. **Uratibu na Wakala wa Usafiri**: Wakala wa Usafiri hupokea ombi hili changamano. Hutumia LLM yake kufikiria kuhusu kazi na kubaini kwamba anahitaji kuwasiliana na mawakala wengine waliobobea.

3. **Mawasiliano kati ya Mawakala**: Kisha Wakala wa Usafiri hutumia itifaki ya A2A kuunganisha na mawakala wa hatua zinazofuata, kama vile "Wakala wa Shirika la Ndege," "Wakala wa Hoteli" na "Wakala wa Kukodisha Magari" walioundwa na kampuni tofauti.

4. **Utekelezaji wa Kazi Zilizokasimiwa**: Wakala wa Usafiri hutuma kazi mahususi kwa mawakala hawa waliobobea (k.m., "Tafuta safari za ndege kwenda Honolulu," "Weka nafasi ya hoteli," "Kukodisha gari"). Kila mmoja wa mawakala hawa waliobobea, wanaotumia LLM zao na zana zao wenyewe (ambazo zinaweza kuwa seva za MCP zenyewe), hutekeleza sehemu yake mahususi ya uwekaji nafasi.

5. **Jibu Lililounganishwa**: Mawakala wote wa hatua zinazofuata wanapokamilisha kazi zao, Wakala wa Usafiri hukusanya matokeo (maelezo ya safari za ndege, uthibitisho wa hoteli, nafasi ya gari la kukodisha) na kumtumia mtumiaji jibu la kina, katika mtindo wa mazungumzo.

## Wavuti ya Lugha Asilia (NLWeb)

Tangu zamani, tovuti zimekuwa njia kuu ya watumiaji kupata taarifa na data kwenye intaneti.

Hebu tuangalie vipengele tofauti vya NLWeb, manufaa ya NLWeb na mfano wa jinsi NLWeb yetu inavyofanya kazi kwa kuangalia programu yetu ya usafiri.

### Vipengele vya NLWeb

- **Programu ya NLWeb (Msimbo Mkuu wa Huduma)**: Mfumo unaochakata maswali ya lugha asilia. Huunganisha sehemu mbalimbali za jukwaa ili kuunda majibu. Unaweza kuufikiria kama **injini inayoendesha vipengele vya lugha asilia** vya tovuti.

- **Itifaki ya NLWeb**: Hii ni **seti ya msingi ya kanuni za mwingiliano wa lugha asilia** na tovuti. Hutuma majibu katika umbizo la JSON (mara nyingi ikitumia Schema.org). Madhumuni yake ni kuweka msingi rahisi wa “Wavuti ya AI,” kama vile HTML ilivyowezesha kushiriki nyaraka mtandaoni.

- **Seva ya MCP (Mwisho wa Muunganisho wa Model Context Protocol)**: Kila usanidi wa NLWeb pia hufanya kazi kama **seva ya MCP**. Hii inamaanisha kwamba inaweza **kushiriki zana (kama mbinu ya “uliza”) na data** na mifumo mingine ya AI. Kwa vitendo, hili hufanya maudhui na uwezo wa tovuti kutumiwa na mawakala wa AI, na kuiwezesha tovuti kuwa sehemu ya “mfumo mpana wa mawakala.”

- **Modeli za Upachikaji**: Modeli hizi hutumika **kubadilisha maudhui ya tovuti kuwa viwakilishi vya nambari vinavyoitwa vekta** (upachikaji). Vekta hizi huhifadhi maana kwa namna ambayo kompyuta zinaweza kulinganisha na kutafuta. Huhifadhiwa katika hifadhidata maalumu, na watumiaji wanaweza kuchagua modeli ya upachikaji wanayotaka kutumia.

- **Hifadhidata ya Vekta (Mbinu ya Urejeshaji)**: Hifadhidata hii **huhifadhi upachikaji wa maudhui ya tovuti**. Mtu anapouliza swali, NLWeb hukagua hifadhidata ya vekta ili kupata kwa haraka taarifa zinazohusika zaidi. Hutoa orodha ya majibu yanayowezekana kwa haraka, yakiwa yamepangwa kulingana na ufanano. NLWeb hufanya kazi na mifumo mbalimbali ya kuhifadhi vekta kama vile Qdrant, Snowflake, Milvus, Azure AI Search na Elasticsearch.

### NLWeb kwa Mfano

![NLWeb](../../../translated_images/sw/nlweb-diagram.c1e2390b310e5fe4.webp)

Fikiria tena tovuti yetu ya kuweka nafasi ya safari, lakini safari hii inaendeshwa na NLWeb.

1. **Uingizaji wa Data**: Katalogi zilizopo za bidhaa za tovuti ya usafiri (k.m., orodha za safari za ndege, maelezo ya hoteli, vifurushi vya ziara) hupangiliwa kwa kutumia Schema.org au kupakiwa kupitia milisho ya RSS. Zana za NLWeb huingiza data hii iliyopangwa, huunda upachikaji na kuihifadhi katika hifadhidata ya vekta ya ndani au ya mbali.

2. **Hoja ya Lugha Asilia (Binadamu)**: Mtumiaji hutembelea tovuti na, badala ya kupitia menyu, huandika kwenye kiolesura cha mazungumzo: "Nitafutie hoteli inayofaa familia huko Honolulu yenye bwawa kwa wiki ijayo".

3. **Uchakataji wa NLWeb**: Programu ya NLWeb hupokea hoja hii. Hutuma hoja kwa LLM ili kuielewa, huku wakati huohuo ikitafuta orodha za hoteli zinazohusika katika hifadhidata yake ya vekta.

4. **Matokeo Sahihi**: LLM husaidia kufasiri matokeo ya utafutaji kutoka kwenye hifadhidata, kutambua yanayolingana vizuri zaidi kwa kuzingatia vigezo vya "inayofaa familia," "bwawa" na "Honolulu," kisha kuunda jibu la lugha asilia. Muhimu zaidi, jibu linarejelea hoteli halisi kutoka kwenye katalogi ya tovuti, na hivyo kuepuka taarifa za kubuni.

5. **Mwingiliano na Wakala wa AI**: Kwa kuwa NLWeb hufanya kazi kama seva ya MCP, wakala wa nje wa AI wa usafiri anaweza pia kuunganisha kwenye seva ya NLWeb ya tovuti hii. Kisha wakala wa AI anaweza kutumia `ask` mbinu ya MCP kuuliza tovuti moja kwa moja: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Seva ya NLWeb itachakata hili kwa kutumia hifadhidata yake ya taarifa za migahawa (ikiwa imepakiwa), na kurudisha jibu la JSON lililopangwa.

### Una Maswali Zaidi kuhusu MCP/A2A/au NLWeb?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Nyenzo

- [MCP kwa Wanaoanza](https://aka.ms/mcp-for-beginners)  
- [Zana za MCP za Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Hamia kwenye MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb Repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Somo Lililotangulia

[Mawakala wa AI katika Uzalishaji](../10-ai-agents-production/README.md)

## Somo Linalofuata

[Uhandisi wa Muktadha kwa Mawakala wa AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->