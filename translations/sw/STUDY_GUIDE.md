# AI Agents kwa Wanaoanza - Mwongozo wa Kujifunza

Tumia mwongozo huu kama nyenzo ya vitendo unapoendelea na kozi. Haukukusudiwi
kuchukua nafasi ya masomo. Unakusaidia kuamua pa kuanzia, cha kutafuta katika
kila somo, na jinsi ya kuunganisha mawazo ili kutengeneza onyesho dogo la wakala
.

Ikiwa hii ndiyo mara yako ya kwanza hapa, anza kwa urahisi:

1. Soma [Usanidi wa Kozi](./00-course-setup/README.md).
2. Kamilisha Masomo 01-06 kwa mpangilio.
3. Kumbuka wazo moja dogo la onyesho unapojifunza.
4. Baada ya kila somo, jiulize: "Wakala wangu anaweza kufanya nini sasa ambacho hangeweza kufanya
   hapo awali?"

## Onyesho Rahisi la Kukumbuka

Njia nzuri ya kujifunza kuhusu mawakala ni kufuatilia wazo moja la onyesho katika kozi nzima.

Mfano wa onyesho: **wakala msaidizi wa kozi**.

Mtumiaji anauliza:

> "Nataka kujifunza jinsi mawakala wanavyotumia zana. Tafuta masomo yanayofaa, fupisha kile
> ninachopaswa kusoma kwanza, na unipe kazi fupi ya mazoezi."

Chatbot ya kawaida inaweza kujibu kutokana na yale inayoyajua tayari. Wakala anaweza kufanya mengi zaidi:

1. **Kusoma au kutafuta faili za kozi** ili kupata masomo yanayofaa.
2. **Kutumia zana** ili kupata viungo vya masomo, mifano au nyenzo saidizi.
3. **Kupanga** njia fupi ya kujifunza badala ya kutoa jibu moja refu.
4. **Kutumia muktadha** kutoka kwenye mazungumzo ya sasa ili kuendelea kuzingatia
   lengo la mwanafunzi.
5. **Kukumbuka mapendeleo yenye manufaa** ikiwa programu inaunga mkono kumbukumbu.
6. **Kuonyesha ufuatiliaji, marejeo au kumbukumbu** ili mtumiaji aelewe kilichotokea.
7. **Kutumia vizuizi vya usalama** kabla ya kutekeleza vitendo hatarishi au kutumia data nyeti.

Unaposoma kila somo, rudi kwenye onyesho hili na ujiulize: somo hili litaongeza uwezo gani
mpya?

## Unachojenga Hatua kwa Hatua

Mwisho wa kozi, unapaswa kuweza kueleza na kujenga mifumo ya mawakala
inayounganisha sehemu hizi:

| Sehemu | Maana kwa lugha rahisi | Katika onyesho |
|------|------------------------|-------------|
| Modeli | Injini ya kufikiri inayotafsiri ombi la mtumiaji | Huelewa kwamba mwanafunzi anataka masomo kuhusu matumizi ya zana |
| Zana | Vitendaji, API, faili, vivinjari au huduma ambazo wakala anaweza kutumia | Hutafuta kwenye hazina ya msimbo au kupata maudhui ya somo |
| Maarifa | Nyaraka au data zinazotumiwa kutoa msingi wa jibu | Faili za README za kozi na nyenzo za masomo |
| Muktadha | Taarifa zinazojumuishwa katika mwito unaofuata wa modeli | Lengo la mtumiaji na matokeo ya zana |
| Kumbukumbu | Taarifa zinazohifadhiwa kwa matumizi ya baadaye | Mwanafunzi anapendelea mifano ya Python ya vitendo |
| Upangaji | Kugawa lengo kubwa katika hatua ndogo | Kutafuta masomo, kuyafupisha na kupendekeza mazoezi |
| Urkestrasheni | Kuelekeza kazi kupitia zana, hatua au mawakala | Mpangaji huita zana ya utafutaji, kisha kifupishaji |
| Uaminifu | Usalama, tathmini na uwezo wa kuona kinachoendelea | Hurekodi miito ya zana na kuuliza kabla ya vitendo vyenye athari kubwa |

## Modeli, Watoa Huduma na Kuingia

Mifano mingi ya Python inayotumia wingu hutumia **Microsoft Agent Framework (MAF)** pamoja na
`FoundryChatClient` na uwekaji wa modeli katika mradi wa **Microsoft Foundry** .
Msimbo wa wakala na zana zake hutekelezwa katika programu yako au kernel ya daftari; kuuita
`as_agent()` hakutengenezi wakala wa Foundry aliyehifadhiwa. Masomo machache huita Azure
OpenAI moja kwa moja kupitia Responses API, ilhali Somo la 17 hutekelezwa ndani ya kompyuta kwa kutumia
Foundry Local. Fuata masharti ya awali ya kila somo na [Usanidi wa Kozi](./00-course-setup/README.md).

Kwa Foundry, ingia ukitumia `az login` katika mazingira sawa na kernel yako ya Jupyter
. Akaunti binafsi ya Microsoft iliyo na usajili wa Azure inaungwa mkono;
huhitaji akaunti ya kazini au ya shuleni wala tenant mpya. Mradi wa Foundry
lazima uwe katika tenant na usajili uliochaguliwa, na mtumiaji aliyeingia anahitaji
jukumu la **Foundry User** — (zamani liliitwa **Azure AI User**) — au ruhusa sawa za data plane
katika mradi. Usanidi wa Kozi unaeleza kuchagua tenant, jukumu la hiari
`AZURE_TENANT_ID`, kupewa jukumu na kuthibitisha usanidi.

Kozi imebainisha matoleo ya utegemezi mkuu wa SDK katika [`requirements.txt`](../../requirements.txt).
Baadhi ya masomo yana masharti tofauti ya awali. Kwa mfano, mtiririko wa kazi wa Somo la 11
unaonyesha ushirikiano ndani ya mchakato na hauhitaji A2A SDK; sakinisha
mahitaji ya hiari ya [A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
yaliyobainishwa kando ikiwa tu unaunganisha na wakala wa A2A wa mbali.

Chagua mtoa huduma kulingana na somo na mazingira yako:

- **Microsoft Foundry** — njia kuu ya wingu kwa daftari za agent-framework.
- **Azure OpenAI** — hutumiwa moja kwa moja na mifano mahususi; mipangilio yake ya endpoint na deployment
  ni tofauti na mipangilio ya mradi wa Foundry.
- **Foundry Local** — huendesha modeli kwenye kifaa kupitia API inayooana na OpenAI,
  bila mradi wa wingu. Tazama [Usanidi wa Kozi](./00-course-setup/README.md).
- **MiniMax** — mtoa huduma wa hiari anayeoana na OpenAI kwa baadhi ya mifano.

Mifano ya kozi haitumii tena GitHub Models, ambayo ilisitishwa Julai 2026 na
haiungi mkono Responses API. Maelezo ya matoleo ya zamani bado yanaweza kutaja
uhamishaji huo.

Ili kulinganisha **prompt agents za Foundry**, **mawakala wenyeji**, na
**Microsoft Copilot harness** ya hiari, anza na muhtasari wa [aina za mawakala katika Somo la 02
unaopatikana](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness ni chaguo la runtime kwa prompt agent, si aina tofauti ya wakala;
bado ni toleo la majaribio na haipendekezwi kwa matumizi ya uzalishaji.

## Chagua Njia Yako ya Kujifunza

Unaweza kupitia kozi nzima kwa mpangilio, au kuruka hadi kwenye njia inayolingana na unachotaka
kujenga.

| Ikiwa lengo lako ni... | Anza na | Kisha soma |
|-----------------------|------------|------------|
| Kuelewa mawakala ni nini | 01, 02, 03 | 04, 05, 06 |
| Kujenga wakala anayetumia zana | 04 | 05, 07, 14 |
| Kujenga wakala unaotegemea RAG | 05 | 04, 06, 12 |
| Kubuni mitiririko ya kazi ya hatua nyingi | 07 | 08, 09, 14 |
| Kuelewa mifumo ya mawakala wengi | 08 | 07, 09, 11 |
| Kuandaa mawakala kwa matumizi ya uzalishaji | 06, 10 | 12, 13, 16, 18 |
| Kusambaza na kupanua mawakala kwenye Foundry | 10, 16 | 06, 13, 18 |
| Kujenga mawakala wa ndani / wanaofanya kazi bila mtandao kwanza | 17 | 04, 05, 11 |
| Kuchunguza itifaki na uendeshaji wa kivinjari kiotomatiki | 11, 15 | 10, 18 |

Kidokezo: ikiwa wewe ni mgeni katika mawakala, usiruke Masomo 01-06. Yanakupa
msamiati utakaohitaji kwa sehemu iliyosalia ya kozi.

## Mwongozo wa Kila Somo

| Somo | Unachojifunza | Jaribu hili baada ya somo |
|--------|----------------|---------------------------|
| [01 - Utangulizi wa AI Agents](./01-intro-to-ai-agents/README.md) | Ni nini kinachotofautisha wakala na chatbot ya kawaida. | Eleza wazo lako la onyesho kama wakala, si programu ya mazungumzo tu. |
| [02 - Agentic Frameworks](./02-explore-agentic-frameworks/README.md) | Jinsi mifumo hurahisisha matumizi ya modeli, zana, hali na mitiririko ya kazi, pamoja na tofauti kati ya aina za mawakala wa Microsoft. | Chagua kama onyesho lako linahitaji wakala wa ndani ya mchakato, prompt agent iliyohifadhiwa, runtime ya harness ya majaribio, au wakala mwenyeji. |
| [03 - Miundo ya Usanifu wa Kiajenti](./03-agentic-design-patterns/README.md) | Miundo ya kawaida ya kubuni tabia ya wakala. | Chora safari ya mtumiaji kabla ya kuandika msimbo. |
| [04 - Matumizi ya Zana](./04-tool-use/README.md) | Jinsi mawakala wanavyoita zana ili kupata data au kutekeleza vitendo. | Fafanua zana moja ambayo wakala wa onyesho lako angehitaji. |
| [05 - RAG ya Kiajenti](./05-agentic-rag/README.md) | Jinsi urejeshaji wa taarifa unavyoweka majibu ya wakala kwenye msingi wa nyaraka au data. | Amua ni chanzo gani cha maarifa ambacho onyesho lako linapaswa kutafuta. |
| [06 - Mawakala Wanaoaminika](./06-building-trustworthy-agents/README.md) | Jinsi ya kuongeza vizuizi vya usalama, uangalizi na tabia salama zaidi. | Ongeza kanuni moja ya kubainisha wakati wakala anapaswa kwanza kumuuliza mtumiaji. |
| [07 - Usanifu wa Upangaji](./07-planning-design/README.md) | Jinsi mawakala wanavyogawa malengo makubwa katika hatua ndogo. | Andika mpango wa hatua tatu kwa ombi la onyesho lako. |
| [08 - Usanifu wa Mawakala Wengi](./08-multi-agent/README.md) | Jinsi utegemeano wa mfuatano na usambazaji wa kazi sambamba/na ukusanyaji wa matokeo unavyoratibu mawakala waliobobea. | Amua kama mawakala wanaweza kufanya kazi kwa kujitegemea au kama mmoja lazima apokee matokeo ya mwingine. |
| [09 - Metacognition](./09-metacognition/README.md) | Jinsi mawakala wanavyoweza kukagua na kuboresha matokeo yao wenyewe. | Ongeza ukaguzi wa mwisho kabla wakala hajajibu. |
| [10 - AI Agents katika Matumizi ya Uzalishaji](./10-ai-agents-production/README.md) | Mabadiliko yanayotokea wakala anapohama kutoka onyesho hadi matumizi ya uzalishaji. | Orodhesha utakachofuatilia: ubora, gharama, muda wa majibu na hitilafu. |
| [11 - Itifaki za Kiajenti](./11-agentic-protocols/README.md) | Jinsi MCP, A2A na NLWeb zinavyounganisha mawakala na zana, data na mawakala wengine. Mifano ya MCP hutumia Python SDK ya sasa ya 2.x; mtiririko wa kazi wa daftari hutekelezwa ndani ya mchakato, na utegemezi wa A2A ya mbali ni wa hiari. | Tambua mahali ambapo itifaki ya kawaida inaweza kurahisisha ujumuishaji, na tofautisha ushirikiano wa ndani na mawasiliano ya A2A ya mbali. |
| [12 - Uhandisi wa Muktadha](./12-context-engineering/README.md) | Jinsi ya kuchagua, kufupisha, kutenga na kudhibiti muktadha. | Amua kipi kinapaswa kuwekwa kwenye prompt na kipi kinapaswa kuachwa nje. |
| [13 - Kumbukumbu ya Mawakala](./13-agent-memory/README.md) | Jinsi mawakala wanavyoweza kuhifadhi taarifa zenye manufaa kati ya mawasiliano. | Chagua upendeleo mmoja salama ambao onyesho lako linaweza kukumbuka. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Vipengele vya ujenzi vya mfumo mahususi kwa mawakala na mitiririko ya kazi, pamoja na upangishaji wa mawakala wa LangChain/na LangGraph kwenye Microsoft Foundry. | Linganishia hatua za onyesho lako na dhana za mfumo. |
| [15 - Mawakala wa Matumizi ya Kompyuta](./15-browser-use/README.md) | Jinsi mawakala wanavyoweza kuingiliana na vivinjari au violesura vya UI, pamoja na mifano ya ulimwengu halisi kama Microsoft Project Opal. | Chagua kazi moja ya kivinjari ambayo bado inapaswa kuhitaji uthibitisho wa mtumiaji. |
| [16 - Kusambaza Mawakala Wanaoweza Kupanuliwa](./16-deploying-scalable-agents/README.md) | Jinsi ya kuhamisha wakala kutoka mfano wa awali hadi deployment ya uzalishaji inayoweza kupanuliwa na kufuatiliwa kwenye Microsoft Foundry (mawakala wenyeji, uelekezaji wa modeli, uhifadhi wa matokeo kwenye akiba, vizingiti vya tathmini na majaribio ya awali). | Orodhesha mambo ya uzalishaji ambayo onyesho lako bado linahitaji: upangishaji, uelekezaji, gharama na tathmini. |
| [17 - Kuunda Mawakala wa AI wa Ndani](./17-creating-local-ai-agents/README.md) | Jinsi ya kujenga mawakala wanaotanguliza matumizi ya ndani, wanaotekelezwa kikamilifu kwenye mashine yako kwa kutumia Foundry Local na Qwen (zana za ndani, RAG ya ndani, MCP ya ndani). | Amua ni sehemu zipi za onyesho lako zinapaswa kubaki za faragha na kutekelezwa ndani ya kifaa. |
| [18 - Kulinda AI Agents](./18-securing-ai-agents/README.md) | Jinsi ya kufanya vitendo vya wakala viwe rahisi zaidi kukaguliwa na vigumu kubadilishwa bila kutambuliwa. | Amua ni vitendo gani katika onyesho lako vinapaswa kurekodiwa au kupewa risiti. |

## Kuthibitisha Mawakala Waliosambazwa kwa Majaribio ya Awali

Unaposambaza wakala (Somo la 16), **jaribio la awali** ndilo ukaguzi wa kwanza wa gharama nafuu zaidi
wa kuthibitisha kuwa deployment inajibu kweli. Hazina hii inatoa katalogi zilizo tayari kuendeshwa
chini ya [tests/](./tests/README.md) kwa mawakala wanaoweza kusambazwa katika Masomo
01, 04, 05 na 16, zilizounganishwa na
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ya GitHub
. Zitekeleze kutoka kwenye kichupo cha **Actions** baada ya kusambaza wakala wa somo.
Majaribio ya awali ni kizingiti cha kwanza — tathmini za nje ya mtandao na mtandaoni katika (Masomo ya 10 na 16)
yanakueleza jinsi *wakala* alivyo mzuri.

## Mawazo Muhimu kwa Lugha Rahisi

### Zana

Zana ni kitu ambacho wakala anaweza kuita ili kufanya kazi nje ya modeli. Zana nzuri
ina jina lililo wazi, kazi mahususi, ingizo zenye aina zilizobainishwa, matokeo yanayotabirika na njia salama
ya kushughulikia hitilafu.

Kwa onyesho la msaidizi wa kozi, zana inaweza kuwa:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG na Maarifa

RAG husaidia wakala kujibu kwa kutegemea nyenzo za chanzo badala ya kubahatisha. Katika
kozi hii, nyenzo hizo za chanzo zinaweza kuwa README za masomo, sampuli za msimbo au
rasilimali za nje zilizounganishwa kutoka kwenye masomo.

Tumia RAG wakati jibu linapaswa kutegemea nyaraka, data au faili za sasa za
mradi.

### Upangaji

Upangaji ni muhimu ombi linapokuwa na zaidi ya hatua moja. Weka mipango mifupi na
inayoonekana vya kutosha ili msanidi au mtumiaji aweze kuikagua.

Kwa onyesho, mpango unaweza kuwa:

1. Tafuta masomo yanayohusiana na matumizi ya zana.
2. Fupisha masomo yanayofaa zaidi.
3. Pendekeza kazi moja ya mazoezi.

### Muktadha

Muktadha ni kile ambacho modeli inaona kwa sasa. Muktadha mchache sana unaweza kusababisha wakala
kukosa maelezo muhimu. Muktadha mwingi sana unaweza kufanya wakala awe wa polepole zaidi, wa gharama kubwa zaidi,
au rahisi zaidi kuchanganyikiwa.

Uhandisi mzuri wa muktadha unamaanisha kuchagua taarifa zinazofaa kwa mwito wa modeli
unaofuata.

### Kumbukumbu

Kumbukumbu ni taarifa zinazohifadhiwa kwa matumizi ya baadaye. Usihifadhi kila kitu. Hifadhi taarifa
tu ikiwa zina manufaa, ni salama na ni rahisi kusasisha au kufuta.

Kwa mfano, kukumbuka "mwanafunzi anapendelea mifano ya Python" kunaweza kuwa na manufaa.
Kwa kawaida, data nyeti za kibinafsi hazipaswi kukumbukwa.

### Tathmini na Uwezo wa Kuchunguza

Tathmini huuliza: je, wakala alifanya jambo sahihi?

Uwezo wa kuchunguza huuliza: je, tunaweza kuona jinsi lilivyotokea?

Kwa mawakala wa uzalishaji, fuatilia miito ya modeli, miito ya zana, muktadha uliorejeshwa,
muda wa majibu, gharama, hitilafu na maoni ya watumiaji.

### Uaminifu na Usalama

Mawakala wanaoaminika wanahitaji zaidi ya kidokezo chenye manufaa. Tumia zana zenye ruhusa za kiwango cha chini kabisa,
idhini ya binadamu kwa vitendo vyenye athari kubwa, ufichaji wa data inapohitajika, na kumbukumbu au
stakabadhi za vitendo vinavyopaswa kukaguliwa.

## Utaratibu wa Mapitio wa Dakika 15

Tumia utaratibu huu baada ya kila somo:

1. **Fupisha somo kwa sentensi moja.**
2. **Taja uwezo mpya wa wakala.** Kwa mfano: matumizi ya zana, utafutaji wa taarifa,
   upangaji, kumbukumbu, uwezo wa kuchunguza au usalama.
3. **Uongeze kwenye onyesho la msaidizi wa kozi.** Ni nini kinabadilika kwenye onyesho hilo sasa?
4. **Tambua hatari.** Ni nini kinaweza kwenda mrama ikiwa uwezo huu utatumiwa vibaya?
5. **Andika swali moja la majaribio.** Ungeangaliaje kama wakala anatenda vizuri?

## Kujipima kwa Haraka

Kabla ya kuendelea, jaribu kujibu maswali haya:

1. Wakala anaweza kufanya nini ambacho chatbot ya kawaida haiwezi kufanya yenyewe?
2. Wakala wako atahitaji zana gani kwanza, na kwa nini?
3. Ni chanzo gani cha maarifa kinachopaswa kuunga mkono jibu la wakala?
4. Ni muktadha gani unaopaswa kujumuishwa katika mwito unaofuata wa modeli?
5. Wakala anapaswa kukumbuka nini, na anapaswa kuepuka kuhifadhi nini?
6. Wakala anapaswa kuomba idhini ya binadamu lini?
7. Ni kumbukumbu zipi, vifuatilizi au stakabadhi zipi zitakazokusaidia kutatua hitilafu au kukagua wakala baadaye?

## Zoezi la Mwisho Linalopendekezwa

Mwishoni mwa kozi, tengeneza wakala mdogo anayemsaidia mwanafunzi kuvinjari
hazina hii.

Toleo la chini kabisa:

- Pokea mada kutoka kwa mtumiaji.
- Tafuta masomo yanayohusiana zaidi.
- Fupisha kile cha kusoma kwanza.
- Pendekeza kazi moja ya mazoezi ya vitendo.
- Onyesha faili za masomo au viungo vilivyotumika.

Toleo la ziada:

- Kumbuka lugha ya programu anayopendelea mwanafunzi.
- Tumia mpango rahisi kabla ya kujibu.
- Ongeza hatua ya kujipima kabla ya jibu la mwisho.
- Weka kumbukumbu za miito ya zana na vyanzo vilivyorejeshwa.
- Omba uthibitisho kabla ya kufungua kivinjari au kutekeleza kazi za kiotomatiki kwenye kiolesura.

Hii inakupa njia ndogo lakini halisi ya kufanya mazoezi ya zana, RAG, upangaji,
muktadha, kumbukumbu, uwezo wa kuchunguza na uaminifu katika mradi mmoja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->