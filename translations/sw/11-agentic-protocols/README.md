# Kutumia Itifaki za Kiajenti (MCP, A2A na NLWeb)

[![Itifaki za Kiajenti](../../../translated_images/sw/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Bofya picha iliyo hapo juu kutazama video ya somo hili)_

Kadiri matumizi ya mawakala wa AI yanavyoongezeka, ndivyo hitaji la itifaki zinazohakikisha usanifishaji, usalama na kuunga mkono ubunifu huria linavyoongezeka. Katika somo hili, tutazungumzia itifaki 3 zinazolenga kutimiza hitaji hili - Model Context Protocol (MCP), Agent to Agent (A2A) na Natural Language Web (NLWeb).

## Utangulizi

Katika somo hili, tutazungumzia:

• Jinsi **MCP** inavyowezesha Mawakala wa AI kufikia zana na data za nje ili kukamilisha kazi za watumiaji.

•  Jinsi **A2A** inavyowezesha mawasiliano na ushirikiano kati ya mawakala tofauti wa AI.

• Jinsi **NLWeb** inavyoleta violesura vya lugha asilia kwenye tovuti yoyote, na kuwawezesha Mawakala wa AI kugundua na kuingiliana na maudhui.

## Malengo ya Kujifunza

• **Tambua** madhumuni makuu na manufaa ya MCP, A2A na NLWeb katika muktadha wa mawakala wa AI.

• **Eleza** jinsi kila itifaki inavyorahisisha mawasiliano na mwingiliano kati ya LLM, zana na mawakala wengine.

• **Tambua** majukumu tofauti ya kila itifaki katika kujenga mifumo changamano ya kiajenti.

## Model Context Protocol

**Model Context Protocol (MCP)** ni kiwango huria kinachotoa njia sanifu kwa programu za kuzipa LLM muktadha na zana. Hii huwezesha adapta ya jumla ya vyanzo tofauti vya data na zana ambazo Mawakala wa AI wanaweza kuunganishwa nazo kwa njia thabiti.

Hebu tuangalie vipengele vya MCP, manufaa yake ikilinganishwa na matumizi ya API za moja kwa moja, na mfano wa jinsi mawakala wa AI wanavyoweza kutumia seva ya MCP.

### Vipengele Vikuu vya MCP

MCP hutumia **usanifu wa mteja-seva**, na vipengele vikuu ni:

• **Wapangishi** ni programu za LLM (kwa mfano, kihariri cha msimbo kama VSCode) zinazoanzisha miunganisho kwenye Seva ya MCP.

• **Wateja** ni vipengele ndani ya programu pangishi vinavyodumisha miunganisho ya moja kwa moja kati yao na seva.

• **Seva** ni programu nyepesi zinazotoa uwezo mahususi.

Itifaki hii inajumuisha vipengele vitatu vya msingi ambavyo ni uwezo wa Seva ya MCP:

• **Zana**: Hizi ni vitendo au vitendaji mahususi ambavyo wakala wa AI anaweza kuita ili kutekeleza kitendo. Kwa mfano, huduma ya hali ya hewa inaweza kutoa zana ya "pata hali ya hewa", au seva ya biashara ya mtandaoni inaweza kutoa zana ya "nunua bidhaa". Seva za MCP hutangaza jina la kila zana, maelezo yake na muundo wa data ya ingizo/matokeo katika orodha ya uwezo wake.

• **Rasilimali**: Hivi ni vipengee vya data au hati za kusoma tu ambazo seva ya MCP inaweza kutoa, na wateja wanaweza kuzipata wanapozihitaji. Mifano ni pamoja na maudhui ya faili, rekodi za hifadhidata au faili za kumbukumbu. Rasilimali zinaweza kuwa maandishi (kama msimbo au JSON) au data za mfumo wa jozi (kama picha au PDF).

• **Vidokezo**: Hivi ni violezo vilivyobainishwa awali vinavyotoa vidokezo vilivyopendekezwa, na kuruhusu mtiririko wa kazi changamano zaidi.

### Manufaa ya MCP

MCP hutoa manufaa makubwa kwa Mawakala wa AI:

• **Ugunduzi Mahiri wa Zana**: Mawakala wanaweza kupokea kwa njia mahiri orodha ya zana zinazopatikana kutoka kwa seva pamoja na maelezo ya kazi zake. Hii ni tofauti na API za kawaida, ambazo mara nyingi huhitaji uandikaji wa msimbo tuli kwa ajili ya miunganisho, kumaanisha kuwa mabadiliko yoyote ya API huhitaji masasisho ya msimbo. MCP hutoa mbinu ya "unganisha mara moja", na hivyo kuongeza uwezo wa kuzoea mabadiliko.

• **Ushirikiano kati ya LLM**: MCP hufanya kazi na LLM tofauti, ikitoa unyumbufu wa kubadilisha modeli kuu ili kutathmini na kupata utendaji bora.

• **Usalama Sanifu**: MCP inajumuisha mbinu sanifu ya uthibitishaji, inayoboresha uwezo wa kupanuka unapoongeza ufikiaji wa seva nyingine za MCP. Hii ni rahisi zaidi kuliko kusimamia funguo na aina tofauti za uthibitishaji kwa API mbalimbali za kawaida.

### Mfano wa MCP

![Mchoro wa MCP](../../../translated_images/sw/mcp-diagram.e4ca1cbd551444a1.webp)

Hebu fikiria mtumiaji anataka kukata tiketi ya ndege kwa kutumia msaidizi wa AI unaotumia MCP.

1. **Muunganisho**: Msaidizi wa AI (mteja wa MCP) huunganishwa na seva ya MCP inayotolewa na shirika la ndege.

2. **Ugunduzi wa Zana**: Mteja huiuliza seva ya MCP ya shirika la ndege, "Una zana zipi zinazopatikana?" Seva hujibu kwa zana kama "tafuta safari za ndege" na "kata tiketi za ndege".

3. **Kuita Zana**: Kisha unamwomba msaidizi wa AI, "Tafadhali tafuta safari ya ndege kutoka Portland hadi Honolulu." Msaidizi wa AI, akitumia LLM yake, hutambua kwamba anahitaji kuita zana ya "tafuta safari za ndege" na hupitisha vigezo husika (mwanzo, unakoenda) kwa seva ya MCP.

4. **Utekelezaji na Jibu**: Seva ya MCP, ikifanya kazi kama kifungashio, hupiga simu halisi kwa API ya ndani ya shirika la ndege ya kukata tiketi. Kisha hupokea taarifa za safari ya ndege (kwa mfano, data ya JSON) na kuzituma kwa msaidizi wa AI.

5. **Mwingiliano Zaidi**: Msaidizi wa AI huwasilisha chaguo za safari za ndege. Ukishachagua safari ya ndege, msaidizi anaweza kuita zana ya "kata tiketi ya ndege" kwenye seva ileile ya MCP, na hivyo kukamilisha ukataji wa tiketi.

## Itifaki ya Wakala-kwa-Wakala (A2A)

Ingawa MCP inalenga kuunganisha LLM na zana, **itifaki ya Wakala-kwa-Wakala (A2A)** inakwenda hatua moja zaidi kwa kuwezesha mawasiliano na ushirikiano kati ya mawakala tofauti wa AI. A2A huunganisha mawakala wa AI katika mashirika, mazingira na mifumo ya kiteknolojia tofauti ili kukamilisha kazi ya pamoja.

Tutachunguza vipengele na manufaa ya A2A, pamoja na mfano wa jinsi inavyoweza kutumika katika programu yetu ya usafiri.

[Daftari la wakala wa usafiri](./code_samples/11-a2a-agent-framework.ipynb) hupitisha ujumbe kati ya mawakala katika mchakato mmoja wa Python. Linatumia [usanidi wa kawaida wa kozi](../00-course-setup/README.md), si mteja au seva ya A2A.

Ili kuunganisha na wakala wa mbali wa A2A badala yake, sakinisha [mahitaji ya hiari ya A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) katika mazingira yaleyale. Kutoka kwenye mzizi wa hifadhi ya msimbo, endesha `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Hii husakinisha adapta ya Microsoft ya `agent-framework-a2a` ya toleo la onyesho la awali na maktaba ya itifaki ya `a2a-sdk` inayooana nayo. Tazama [Unganisha na wakala wa A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) kwa mfano wa mteja.

### Vipengele Vikuu vya A2A

A2A inalenga kuwezesha mawasiliano kati ya mawakala na kuwafanya washirikiane kukamilisha sehemu ya kazi ya mtumiaji. Kila kipengele cha itifaki huchangia katika hili:

#### Kadi ya Wakala

Kama vile seva ya MCP inavyoshiriki orodha ya zana, Kadi ya Wakala ina:
- Jina la Wakala .
- **Maelezo ya kazi za jumla** unazokamilisha.
- **Orodha ya ujuzi mahususi** pamoja na maelezo ya kusaidia mawakala wengine (au hata watumiaji binadamu) kuelewa ni lini na kwa nini wangependa kumwita wakala huyo.
- **URL ya sasa ya Mwisho-unganisho** ya wakala
- **Toleo** na **uwezo** wa wakala, kama vile majibu yanayotiririka na arifa za kusukuma.

#### Mtekelezaji wa Wakala

Mtekelezaji wa Wakala anawajibika kwa **kupitisha muktadha wa mazungumzo ya mtumiaji kwa wakala wa mbali**; wakala wa mbali anahitaji muktadha huu ili kuelewa kazi inayopaswa kukamilishwa. Katika seva ya A2A, wakala hutumia Modeli yake kubwa ya lugha (LLM) kuchanganua maombi yanayoingia na kutekeleza kazi kwa kutumia zana zake za ndani.

#### Kifaa

Mara tu wakala wa mbali anapokamilisha kazi iliyoombwa, matokeo ya kazi yake huundwa kama kifaa. Kifaa **kina matokeo ya kazi ya wakala**, **maelezo ya yaliyokamilishwa**, na **muktadha wa maandishi** unaotumwa kupitia itifaki. Baada ya kifaa kutumwa, muunganisho na wakala wa mbali hufungwa hadi kitakapohitajika tena.

#### Foleni ya Matukio

Kipengele hiki hutumika **kushughulikia masasisho na kupitisha ujumbe**. Ni muhimu hasa katika mifumo ya kiajenti ya uzalishaji ili kuzuia muunganisho kati ya mawakala kufungwa kabla kazi haijakamilika, hasa pale ambapo kukamilisha kazi kunaweza kuchukua muda mrefu.

### Manufaa ya A2A

• **Ushirikiano Ulioimarishwa**: Huwawezesha mawakala kutoka kwa wauzaji na mifumo mbalimbali kuingiliana, kushiriki muktadha na kufanya kazi pamoja, na kurahisisha uendeshaji otomatiki usio na mshono katika mifumo ambayo kwa kawaida haijaunganishwa.

• **Unyumbufu wa Kuchagua Modeli**: Kila wakala wa A2A anaweza kuamua ni LLM ipi atakayotumia kushughulikia maombi yake, na hivyo kuruhusu matumizi ya modeli zilizoboreshwa au zilizotayarishwa mahususi kwa kila wakala, tofauti na muunganisho mmoja wa LLM katika baadhi ya hali za MCP.

• **Uthibitishaji Uliojengewa Ndani**: Uthibitishaji umejumuishwa moja kwa moja katika itifaki ya A2A, na kutoa mfumo thabiti wa usalama kwa mwingiliano wa mawakala.

### Mfano wa A2A

![Mchoro wa A2A](../../../translated_images/sw/A2A-Diagram.8666928d648acc26.webp)

Hebu tupanue mfano wetu wa kukata tiketi za safari, lakini safari hii tutumie A2A.

1. **Ombi la Mtumiaji kwa Mawakala Wengi**: Mtumiaji huwasiliana na mteja/wakala wa A2A wa "Wakala wa Usafiri", labda kwa kusema, "Tafadhali nipangie safari nzima ya kwenda Honolulu wiki ijayo, ikijumuisha safari za ndege, hoteli na gari la kukodi".

2. **Uratibu na Wakala wa Usafiri**: Wakala wa Usafiri hupokea ombi hili changamano. Hutumia LLM yake kufikiri kuhusu kazi hiyo na kubaini kwamba anahitaji kuwasiliana na mawakala wengine waliobobea.

3. **Mawasiliano kati ya Mawakala**: Kisha Wakala wa Usafiri hutumia itifaki ya A2A kuungana na mawakala wa chini yake, kama vile "Wakala wa Shirika la Ndege," "Wakala wa Hoteli," na "Wakala wa Kukodisha Magari," ambao wameundwa na kampuni tofauti.

4. **Utekelezaji wa Kazi Zilizokabidhiwa**: Wakala wa Usafiri hutuma kazi mahususi kwa mawakala hawa waliobobea (kwa mfano, "Tafuta safari za ndege kwenda Honolulu," "Weka nafasi ya hoteli," "Kodisha gari"). Kila mmoja wa mawakala hawa waliobobea, anayeendesha LLM zake na kutumia zana zake (ambazo zenyewe zinaweza kuwa seva za MCP), hutekeleza sehemu yake mahususi ya ukataji nafasi.

5. **Jibu Lililounganishwa**: Mara tu mawakala wote wa chini wanapokamilisha kazi zao, Wakala wa Usafiri hukusanya matokeo (maelezo ya safari za ndege, uthibitisho wa hoteli, nafasi ya gari la kukodi) na kumtumia mtumiaji jibu la kina katika mtindo wa mazungumzo.

## Wavuti ya Lugha Asilia (NLWeb)

Kwa muda mrefu tovuti zimekuwa njia kuu ambayo watumiaji hutumia kufikia taarifa na data kwenye intaneti.

Hebu tuangalie vipengele mbalimbali vya NLWeb, manufaa ya NLWeb na mfano wa jinsi NLWeb yetu inavyofanya kazi kwa kuangalia programu yetu ya usafiri.

### Vipengele vya NLWeb

- **Programu ya NLWeb (Msimbo wa Huduma Kuu)**: Mfumo unaochakata maswali ya lugha asilia. Huunganisha sehemu mbalimbali za mfumo ili kuunda majibu. Unaweza kuifikiria kama **injini inayoendesha vipengele vya lugha asilia** vya tovuti.

- **Itifaki ya NLWeb**: Hii ni **seti ya msingi ya kanuni za mwingiliano wa lugha asilia** na tovuti. Hutuma majibu katika umbizo la JSON (mara nyingi ikitumia Schema.org). Madhumuni yake ni kuunda msingi rahisi wa “Wavuti ya AI,” kama vile HTML ilivyowezesha kushiriki hati mtandaoni.

- **Seva ya MCP (Mwisho-unganisho wa Model Context Protocol)**: Kila usanidi wa NLWeb pia hufanya kazi kama **seva ya MCP**. Hii inamaanisha inaweza **kushiriki zana (kama mbinu ya “uliza”) na data** na mifumo mingine ya AI. Kwa vitendo, hii hufanya maudhui na uwezo wa tovuti uweze kutumiwa na mawakala wa AI, na kuiwezesha tovuti kuwa sehemu ya “mfumo mpana wa mawakala.”

- **Modeli za Upachikaji**: Modeli hizi hutumika **kubadilisha maudhui ya tovuti kuwa uwakilishaji wa nambari unaoitwa vekta** (upachikaji). Vekta hizi hunasa maana kwa njia ambayo kompyuta zinaweza kulinganisha na kutafuta. Huhifadhiwa katika hifadhidata maalumu, na watumiaji wanaweza kuchagua modeli ya upachikaji wanayotaka kutumia.

- **Hifadhidata ya Vekta (Mbinu ya Urejeshaji)**: Hifadhidata hii **huhifadhi upachikaji wa maudhui ya tovuti**. Mtu anapouliza swali, NLWeb hukagua hifadhidata ya vekta ili kupata haraka taarifa muhimu zaidi. Hutoa orodha ya haraka ya majibu yanayowezekana, yaliyopangwa kulingana na ufanano. NLWeb hufanya kazi na mifumo mbalimbali ya kuhifadhi vekta kama vile Qdrant, Snowflake, Milvus, Azure AI Search na Elasticsearch.

### NLWeb kwa Mfano

![NLWeb](../../../translated_images/sw/nlweb-diagram.c1e2390b310e5fe4.webp)

Hebu fikiria tena tovuti yetu ya kukata nafasi za safari, lakini safari hii inaendeshwa na NLWeb.

1. **Uingizaji wa Data**: Katalogi zilizopo za bidhaa za tovuti ya usafiri (kwa mfano, orodha za safari za ndege, maelezo ya hoteli, vifurushi vya matembezi) huumbizwa kwa kutumia Schema.org au hupakiwa kupitia milisho ya RSS. Zana za NLWeb huingiza data hii iliyopangwa, huunda upachikaji na kuihifadhi katika hifadhidata ya vekta ya ndani au ya mbali.

2. **Hoja ya Lugha Asilia (Binadamu)**: Mtumiaji hutembelea tovuti na, badala ya kupitia menyu, huandika kwenye kiolesura cha mazungumzo: "Nitafutie hoteli inayofaa familia huko Honolulu yenye bwawa la kuogelea kwa wiki ijayo".

3. **Uchakataji wa NLWeb**: Programu ya NLWeb hupokea hoja hii. Hutuma hoja hiyo kwa LLM ili ielewe, na wakati huohuo hutafuta orodha za hoteli husika katika hifadhidata yake ya vekta.

4. **Matokeo Sahihi**: LLM husaidia kutafsiri matokeo ya utafutaji kutoka kwenye hifadhidata, kutambua yanayolingana vyema zaidi kwa kuzingatia vigezo vya "inafaa familia," "bwawa la kuogelea," na "Honolulu," kisha kupanga jibu katika lugha asilia. Muhimu zaidi, jibu hurejelea hoteli halisi kutoka kwenye katalogi ya tovuti, na hivyo kuepuka taarifa zilizobuniwa.

5. **Mwingiliano na Wakala wa AI**: Kwa kuwa NLWeb hufanya kazi kama seva ya MCP, wakala wa nje wa AI wa usafiri anaweza pia kuunganishwa na mfano huu wa NLWeb wa tovuti. Kisha wakala wa AI anaweza kutumia mbinu ya MCP ya `ask` kuuliza moja kwa moja kwenye tovuti: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Mfano wa NLWeb utachakata ombi hili, ukitumia hifadhidata yake ya taarifa za mikahawa (ikiwa imepakiwa), na kurejesha jibu la JSON lililopangwa.

### Una Maswali Zaidi kuhusu MCP/A2A/NLWeb?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria saa za ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Rasilimali

- [MCP kwa Wanaoanza](https://aka.ms/mcp-for-beginners)  
- [Zana za MCP za Mfumo wa Wakala](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Hamia kwa MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repo ya NLWeb](https://github.com/nlweb-ai/NLWeb)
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