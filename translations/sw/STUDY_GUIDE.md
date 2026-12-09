# Mawakala wa AI kwa Wanaoanza - Mwongozo wa Kujifunza

Tumia mwongozo huu kama nyenzo ya vitendo unapoendelea na kozi. Haukusudiwi
kuchukua nafasi ya masomo. Unakusaidia kuamua pa kuanzia, mambo ya
kuzingatia katika kila somo, na jinsi ya kuunganisha mawazo kuwa mfano mdogo unaofanya kazi
wa wakala.

Ikiwa ni mara yako ya kwanza hapa, anza kwa njia rahisi:

1. Soma [Maandalizi ya Kozi](./00-course-setup/README.md).
2. Kamilisha Masomo 01-06 kwa mpangilio.
3. Kuwa na wazo moja dogo la mfano akilini unapojifunza.
4. Baada ya kila somo, jiulize: "Wakala wangu anaweza kufanya nini sasa ambacho hakuweza kufanya
   kabla?"

## Mfano Rahisi wa Kuzingatia

Njia nzuri ya kujifunza kuhusu mawakala ni kufuatilia wazo moja la mfano katika kozi nzima.

Mfano: **wakala msaidizi wa kozi**.

Mtumiaji anauliza:

> "Nataka kujifunza jinsi mawakala wanavyotumia zana. Tafuta masomo yanayofaa, fupisha kile
> ninachopaswa kusoma kwanza, na unipe zoezi fupi."

Chatbot ya kawaida inaweza kujibu kutokana na kile ambacho tayari inajua. Wakala anaweza kufanya zaidi:

1. **Kusoma au kutafuta faili za kozi** ili kupata masomo yanayofaa.
2. **Kutumia zana** kupata viungo vya masomo, mifano, au nyenzo za ziada.
3. **Kupanga** njia fupi ya kujifunza badala ya kutoa jibu moja refu.
4. **Kutumia muktadha** wa mazungumzo ya sasa ili kuendelea kuzingatia
   lengo la mwanafunzi.
5. **Kukumbuka mapendeleo muhimu** ikiwa programu inatumia kumbukumbu.
6. **Kuonyesha ufuatiliaji, marejeo, au kumbukumbu za matukio** ili mtumiaji aweze kuelewa kilichotokea.
7. **Kutumia kanuni za ulinzi** kabla ya kuchukua hatua hatari au kutumia data nyeti.

Unapojifunza kila somo, rudi kwenye mfano huu na ujiulize: somo hili lingeongeza
uwezo gani mpya?

## Unachojitayarisha Kujenga

Mwisho wa kozi, unapaswa kuweza kueleza na kujenga mifumo ya mawakala
inayounganisha sehemu hizi:

| Sehemu | Maana kwa lugha rahisi | Katika mfano |
|------|------------------------|-------------|
| Modeli | Injini ya kufikiri inayotafsiri ombi la mtumiaji | Inaelewa kuwa mwanafunzi anataka masomo kuhusu matumizi ya zana |
| Zana | Vitendakazi, API, faili, vivinjari, au huduma ambazo wakala anaweza kutumia | Hutafuta katika repo au kupata maudhui ya somo |
| Maarifa | Nyaraka au data zinazotumiwa kuwa msingi wa jibu | Faili za README za kozi na nyenzo za masomo |
| Muktadha | Taarifa zinazojumuishwa katika mwito unaofuata wa modeli | Lengo la mtumiaji na matokeo ya zana |
| Kumbukumbu | Taarifa zilizohifadhiwa kwa matumizi ya baadaye | Mwanafunzi anapendelea mifano ya vitendo ya Python |
| Kupanga | Kugawa lengo kubwa katika hatua ndogo | Tafuta masomo, yafupishe, pendekeza mazoezi |
| Uratibu | Kuelekeza kazi kati ya zana, hatua, au mawakala | Mpangaji huita zana ya kutafuta, kisha kifupishaji |
| Uaminifu | Usalama, ulinzi, tathmini, na uwezo wa kufuatilia | Hurekodi miito ya zana na huuliza kabla ya hatua zenye athari kubwa |

## Modeli, Watoa Huduma, na Kuingia

Mifano mingi ya Python ya wingu hutumia **Microsoft Agent Framework (MAF)** pamoja na
`FoundryChatClient` na modeli iliyowekwa katika mradi wa **Microsoft Foundry** .
Msimbo na zana za wakala huendeshwa katika programu yako au kernel ya notebook; kuita
`as_agent()` hakutengenezi wakala wa Foundry aliyehifadhiwa. Masomo machache hutumia Azure
OpenAI moja kwa moja kupitia Responses API, huku Somo la 17 likiendesha ndani ya kifaa kwa
Foundry Local. Fuata mahitaji ya awali ya kila somo na [Maandalizi ya Kozi](./00-course-setup/README.md).

Kwa Foundry, ingia kwa kutumia `az login` katika mazingira sawa na kernel yako ya Jupyter
. Akaunti binafsi ya Microsoft yenye usajili wa Azure inakubaliwa;
huhitaji akaunti ya kazini au ya shule wala tenant mpya. Mradi wa Foundry
lazima uwe katika tenant na usajili uliochaguliwa, na mtumiaji aliyeingia anahitaji
jukumu la **Foundry User** katika mradi (zamani **Azure AI User**) au ruhusa sawia za data-plane
. Maandalizi ya Kozi yanaeleza uteuzi wa tenant,
`AZURE_TENANT_ID`ya hiari, ugawaji wa majukumu, na uthibitishaji wa usanidi.

Kozi inaweka matoleo maalumu ya vitegemezi vyake vikuu vya SDK katika [`requirements.txt`](../../requirements.txt).
Baadhi ya masomo yana mahitaji tofauti ya awali. Kwa mfano, mtiririko wa kazi wa Somo la 11
unaonyesha ushirikiano ndani ya mchakato na hauhitaji A2A SDK; sakinisha
mahitaji ya [A2A ya hiari yenye matoleo yaliyowekwa kando](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
tu unapounganisha na wakala wa A2A wa mbali.

Chagua mtoa huduma kulingana na somo na mazingira yako:

- **Microsoft Foundry** — njia kuu ya wingu kwa notebook za agent-framework.
- **Azure OpenAI** — hutumiwa moja kwa moja na baadhi ya mifano; mipangilio yake ya endpoint na deployment
  ni tofauti na mipangilio ya mradi wa Foundry.
- **Foundry Local** — huendesha modeli kwenye kifaa kupitia API inayooana na OpenAI,
  bila mradi wa wingu. Angalia [Maandalizi ya Kozi](./00-course-setup/README.md).
- **MiniMax** — mtoa huduma wa hiari anayooana na OpenAI kwa mifano iliyochaguliwa.

Mifano ya kozi haitumii tena GitHub Models, ambayo ilistaafishwa Julai 2026 na
haitumii Responses API. Vidokezo vya matoleo ya awali bado vinaweza kutaja
uhamishaji huo.

Ili kulinganisha **mawakala wa prompt wa Foundry**, **mawakala wanaopangishwa**, na mazingira ya utekelezaji ya hiari ya
**Microsoft Copilot harness** , anza na [muhtasari wa aina za mawakala
katika Somo la 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness ni chaguo la mazingira ya utekelezaji kwa wakala wa prompt, si aina tofauti ya wakala;
bado ni toleo la majaribio na haipendekezwi kwa kazi za uzalishaji.

## Chagua Njia Yako ya Kujifunza

Unaweza kuchukua kozi nzima kwa mpangilio, au kurukia njia kulingana na kile unachotaka
kujenga.

| Ikiwa lengo lako ni... | Anza na | Kisha jifunze |
|-----------------------|------------|------------|
| Kuelewa mawakala ni nini | 01, 02, 03 | 04, 05, 06 |
| Kujenga wakala anayetumia zana | 04 | 05, 07, 14 |
| Kujenga wakala anayetegemea RAG | 05 | 04, 06, 12 |
| Kubuni mitiririko ya kazi yenye hatua nyingi | 07 | 08, 09, 14 |
| Kuelewa mifumo ya mawakala wengi | 08 | 07, 09, 11 |
| Kuandaa mawakala kwa uzalishaji | 06, 10 | 12, 13, 16, 18 |
| Kuweka na kupanua mawakala kwenye Foundry | 10, 16 | 06, 13, 18 |
| Kujenga mawakala wa ndani / wanaotanguliza matumizi bila mtandao | 17 | 04, 05, 11 |
| Kuchunguza itifaki na uendeshaji otomatiki wa kivinjari | 11, 15 | 10, 18 |

Kidokezo: ikiwa mawakala ni wapya kwako, usiruke Masomo 01-06. Yanakupa
msamiati utakaohitaji katika kozi iliyosalia.

## Mwongozo wa Kila Somo

| Somo | Unachojifunza | Jaribu hili baada ya somo |
|--------|----------------|---------------------------|
| [01 - Utangulizi wa Mawakala wa AI](./01-intro-to-ai-agents/README.md) | Kinachomtofautisha wakala na chatbot ya msingi. | Eleza wazo la mfano wako kama wakala, si programu ya mazungumzo tu. |
| [02 - Mifumo ya Mawakala](./02-explore-agentic-frameworks/README.md) | Jinsi mifumo inavyosaidia katika modeli, zana, hali, mitiririko ya kazi, na tofauti kati ya aina za mawakala wa Microsoft. | Chagua ikiwa mfano wako unahitaji wakala wa ndani ya mchakato, wakala wa prompt aliyehifadhiwa, mazingira ya utekelezaji ya harness ya majaribio, au wakala anayepangishwa. |
| [03 - Mifumo ya Ubunifu wa Mawakala](./03-agentic-design-patterns/README.md) | Mifumo ya kawaida ya kubuni tabia ya wakala. | Chora muhtasari wa safari ya mtumiaji kabla ya kuandika msimbo. |
| [04 - Matumizi ya Zana](./04-tool-use/README.md) | Jinsi mawakala wanavyoita zana kupata data au kuchukua hatua. | Fafanua zana moja ambayo wakala wa mfano wako angehitaji. |
| [05 - RAG ya Mawakala](./05-agentic-rag/README.md) | Jinsi urejeshaji unavyoweka majibu ya wakala katika msingi wa nyaraka au data. | Amua chanzo cha maarifa ambacho mfano wako unapaswa kutafuta. |
| [06 - Mawakala Wanaotegemeka](./06-building-trustworthy-agents/README.md) | Jinsi ya kuongeza kanuni za ulinzi, usimamizi, na tabia salama zaidi. | Ongeza kanuni moja kuhusu wakati wakala anapaswa kumuuliza mtumiaji kwanza. |
| [07 - Ubunifu wa Upangaji](./07-planning-design/README.md) | Jinsi mawakala wanavyogawa malengo makubwa katika hatua ndogo. | Andika mpango wa hatua tatu kwa ombi la mfano wako. |
| [08 - Ubunifu wa Mawakala Wengi](./08-multi-agent/README.md) | Jinsi utegemezi wa mfuatano na mitiririko ya kazi ya fan-out ya wakati mmoja/na fan-in inavyoratibu mawakala waliobobea. | Amua ikiwa mawakala wanaweza kufanya kazi kwa kujitegemea au ikiwa mmoja lazima apokee matokeo ya mwingine. |
| [09 - Kufikiri Kuhusu Kufikiri](./09-metacognition/README.md) | Jinsi mawakala wanavyoweza kukagua na kuboresha matokeo yao wenyewe. | Ongeza ukaguzi wa mwisho wa kujitathmini kabla wakala hajajibu. |
| [10 - Mawakala wa AI Katika Uzalishaji](./10-ai-agents-production/README.md) | Kinachobadilika wakala anapohama kutoka mfano kwenda uzalishaji. | Orodhesha utakachofuatilia: ubora, gharama, muda wa kusubiri, hitilafu. |
| [11 - Itifaki za Mawakala](./11-agentic-protocols/README.md) | Jinsi MCP, A2A, na NLWeb zinavyounganisha mawakala na zana, data, na mawakala wengine. Mifano ya MCP hutumia Python SDK ya sasa ya 2.x; mtiririko wa kazi wa notebook uko ndani ya mchakato, na vitegemezi vya A2A ya mbali ni vya hiari. | Tambua mahali ambapo itifaki ya kawaida inaweza kurahisisha ujumuishaji, na utofautishe ushirikiano wa ndani na mawasiliano ya A2A ya mbali. |
| [12 - Uhandisi wa Muktadha](./12-context-engineering/README.md) | Jinsi ya kuchagua, kupunguza, kutenganisha, na kusimamia muktadha. | Amua kinachopaswa kuwa katika prompt na kinachopaswa kuachwa nje. |
| [13 - Kumbukumbu ya Wakala](./13-agent-memory/README.md) | Jinsi mawakala wanavyoweza kuhifadhi taarifa muhimu katika mwingiliano mbalimbali. | Chagua pendeleo moja salama ambalo mfano wako unaweza kukumbuka. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Vipengele vya mfumo vya kujenga mawakala na mitiririko ya kazi, pamoja na kupangisha mawakala wa LangChain/na LangGraph kwenye Microsoft Foundry. | Oanisha hatua za mfano wako na dhana za mfumo. |
| [15 - Mawakala wa Kutumia Kompyuta](./15-browser-use/README.md) | Jinsi mawakala wanavyoweza kuingiliana na vivinjari au UI, ikiwemo mifano halisi kama Microsoft Project Opal. | Chagua kazi moja ya kivinjari ambayo bado inapaswa kuhitaji uthibitisho wa mtumiaji. |
| [16 - Kuweka Mawakala Wanaoweza Kupanuliwa](./16-deploying-scalable-agents/README.md) | Jinsi ya kuhamisha wakala kutoka mfano wa awali hadi uwekaji wa uzalishaji unaoweza kupanuliwa na kufuatiliwa kwenye Microsoft Foundry (mawakala wanaopangishwa, uelekezaji wa modeli, uhifadhi wa muda, vipimo vya tathmini, majaribio ya awali). | Orodhesha mahitaji ya uzalishaji ambayo mfano wako bado unahitaji: upangishaji, uelekezaji, gharama, tathmini. |
| [17 - Kuunda Mawakala wa AI wa Ndani](./17-creating-local-ai-agents/README.md) | Jinsi ya kujenga mawakala wanaotanguliza matumizi ya ndani na kuendeshwa kabisa kwenye mashine yako kwa Foundry Local na Qwen (zana za ndani, RAG ya ndani, MCP ya ndani). | Amua ni sehemu zipi za mfano wako zinapaswa kubaki za faragha na kuendeshwa ndani ya kifaa. |
| [18 - Kulinda Mawakala wa AI](./18-securing-ai-agents/README.md) | Jinsi ya kufanya hatua za wakala ziwe rahisi zaidi kukaguliwa na mabadiliko yasiyoidhinishwa yaonekane. | Amua ni hatua zipi katika mfano wako zinapaswa kurekodiwa au kupewa risiti. |

## Kuthibitisha Mawakala Waliowekwa kwa Majaribio ya Awali

Unapoweka wakala (Somo la 16), **jaribio la awali** ndilo ukaguzi wa kwanza wenye gharama ndogo zaidi
wa kuthibitisha kuwa uwekaji unajibu kweli. Repo hii ina katalogi zilizo tayari kuendeshwa
chini ya [tests/](./tests/README.md) kwa mawakala wanaoweza kuwekwa katika Masomo
01, 04, 05, na 16, zilizounganishwa na GitHub Action ya
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) .
Ziendeshe kutoka kwenye kichupo cha **Actions** baada ya kuweka wakala wa somo.
Majaribio ya awali ni hatua ya kwanza ya ukaguzi — tathmini ya nje ya mtandao na mtandaoni (Masomo 10 na 16)
hukuambia jinsi wakala alivyo *mzuri* .

## Dhana Kuu kwa Lugha Rahisi kwa Wanaoanza

### Zana

Zana ni kitu ambacho wakala anaweza kuita kufanya kazi nje ya modeli. Zana nzuri
ina jina linaloeleweka, kazi maalumu, ingizo zenye aina zilizobainishwa, matokeo yanayotabirika, na njia salama
ya kushughulikia hitilafu.

Kwa mfano wa msaidizi wa kozi, zana inaweza kuwa:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG na Maarifa

RAG humsaidia wakala kujibu kutokana na nyenzo chanzo badala ya kubahatisha. Katika
kozi hii, nyenzo hizo zinaweza kuwa README za masomo, mifano ya msimbo, au
rasilimali za nje zilizounganishwa kutoka kwenye masomo.

Tumia RAG wakati jibu linapaswa kutegemea nyaraka, data, au
faili za sasa za mradi.

### Kupanga

Kupanga kunafaa wakati ombi lina zaidi ya hatua moja. Weka mipango mifupi na
inayoonekana vya kutosha kwa msanidi au mtumiaji kuikagua.

Kwa mfano huu, mpango unaweza kuwa:

1. Tafuta masomo yanayohusiana na matumizi ya zana.
2. Fupisha masomo yanayofaa zaidi.
3. Pendekeza zoezi moja.

### Muktadha

Muktadha ni kile ambacho modeli inaona sasa hivi. Muktadha mdogo mno unaweza kumfanya wakala
akose maelezo muhimu. Muktadha mwingi mno unaweza kumfanya wakala awe polepole, agharimu zaidi,
au achanganyikiwe kwa urahisi zaidi.

Uhandisi mzuri wa muktadha unamaanisha kuchagua taarifa zinazofaa kwa mwito
unaofuata wa modeli.

### Kumbukumbu

Kumbukumbu ni taarifa zilizohifadhiwa kwa matumizi ya baadaye. Usihifadhi kila kitu. Hifadhi taarifa
tu zinapokuwa muhimu, salama, na rahisi kusasisha au kufuta.

Kwa mfano, kukumbuka kwamba "mwanafunzi anapendelea mifano ya Python" kunaweza kuwa muhimu.
Kukumbuka data binafsi nyeti kwa kawaida si jambo linalofaa.

### Tathmini na Ufuatiliaji

Tathmini huuliza: je, wakala alifanya jambo sahihi?

Ufuatiliaji huuliza: je, tunaweza kuona jinsi lilivyotokea?

Kwa mawakala wanaotumika kwenye mazingira ya uzalishaji, fuatilia miito ya modeli, miito ya zana, muktadha uliorejeshwa,
muda wa kusubiri, gharama, hitilafu na maoni ya watumiaji.

### Uaminifu na Usalama

Mawakala wanaoaminika wanahitaji zaidi ya kidokezo kinachosaidia. Tumia zana zenye ruhusa za kiwango cha chini,
idhini ya binadamu kwa vitendo vyenye athari kubwa, ufichaji wa data inapohitajika, na kumbukumbu au
stakabadhi za vitendo vinavyopaswa kukaguliwa.

## Utaratibu wa Mapitio wa Dakika 15

Tumia utaratibu huu baada ya kila somo:

1. **Fupisha somo kwa sentensi moja.**
2. **Taja uwezo mpya wa wakala.** Kwa mfano: matumizi ya zana, urejeshaji,
   upangaji, kumbukumbu, ufuatiliaji au usalama.
3. **Uongeze kwenye onyesho la msaidizi wa kozi.** Nini kinabadilika sasa kwenye onyesho?
4. **Tambua hatari.** Nini kinaweza kwenda vibaya uwezo huu ukitumiwa vibaya?
5. **Andika swali moja la majaribio.** Ungeangaliaje kama wakala anatenda vizuri?

## Kujipima kwa Haraka

Kabla ya kuendelea, jaribu kujibu maswali haya:

1. Wakala anaweza kufanya nini ambacho chatbot ya kawaida haiwezi kufanya yenyewe?
2. Wakala wako angehitaji zana gani kwanza, na kwa nini?
3. Ni chanzo gani cha maarifa kinachopaswa kuwa msingi wa jibu la wakala?
4. Ni muktadha gani unapaswa kujumuishwa kwenye mwito unaofuata wa modeli?
5. Wakala anapaswa kukumbuka nini, na anapaswa kuepuka kuhifadhi nini?
6. Wakala anapaswa kuomba idhini ya binadamu lini?
7. Ni kumbukumbu, michoro ya mtiririko au stakabadhi zipi zingekusaidia kutatua hitilafu au kukagua wakala baadaye?

## Zoezi la Mwisho Linalopendekezwa

Mwishoni mwa kozi, tengeneza wakala mdogo anayemsaidia mwanafunzi kuvinjari hazina hii ya faili.


Toleo la chini kabisa:

- Pokea mada kutoka kwa mtumiaji.
- Tafuta masomo yanayohusiana zaidi.
- Fupisha mambo ya kusoma kwanza.
- Pendekeza kazi moja ya mazoezi ya vitendo.
- Onyesha faili za masomo au viungo vilivyotumika.

Toleo lililopanuliwa:

- Kumbuka lugha ya programu anayopendelea mwanafunzi.
- Tumia mpango rahisi kabla ya kujibu.
- Ongeza hatua ya kujipima kabla ya jibu la mwisho.
- Rekodi miito ya zana na vyanzo vilivyorejeshwa.
- Omba uthibitisho kabla ya kufungua kivinjari au kutekeleza kazi za kuendesha kiotomatiki kiolesura cha mtumiaji.

Hii inakupa njia ndogo lakini halisi ya kufanya mazoezi ya zana, RAG, upangaji,
muktadha, kumbukumbu, ufuatiliaji na uaminifu katika mradi mmoja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->