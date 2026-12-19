# Kuunda Ajenti za Matumizi ya Kompyuta (CUA)

Ajenti za matumizi ya kompyuta zinaweza kuingiliana na tovuti kama mtu anavyofanya: kwa kufungua kivinjari, kukagua ukurasa na kuchukua hatua inayofaa zaidi kulingana na wanachokiona. Katika somo hili, utaunda ajenti wa kuendeshea kivinjari kiotomatiki, anayetafuta Airbnb, kutoa data ya matangazo katika muundo maalum na kubaini sehemu ya kukaa ya bei nafuu zaidi mjini Stockholm.

Somo hili linachanganya Browser-Use kwa ajili ya urambazaji unaoongozwa na AI, Playwright na Chrome DevTools Protocol (CDP) kwa udhibiti wa kivinjari, Azure OpenAI kwa ajili ya hoja zinazotumia uwezo wa kuona, na Pydantic kwa ajili ya kutoa data katika muundo maalum.

## Utangulizi

Somo hili litashughulikia:

- Kuelewa wakati ajenti za matumizi ya kompyuta zinafaa zaidi kuliko uotomatishaji unaotumia API pekee
- Kuchanganya Browser-Use na Playwright na CDP ili kusimamia mzunguko wa maisha wa kivinjari kwa kutegemewa
- Kutumia uwezo wa kuona wa Azure OpenAI na matokeo ya Pydantic yenye muundo maalum ili kutoa data ya matangazo kutoka kurasa za wavuti zinazobadilika
- Kuamua wakati wa kutumia mtiririko wa uotomatishaji wa kivinjari unaotanguliza ajenti, unaotanguliza actor, au mseto

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

- Kusanidi Browser-Use kwa Azure OpenAI na Playwright
- Kuunda mtiririko wa uotomatishaji wa kivinjari unaotembelea tovuti halisi na kushughulikia vipengele vya kiolesura vinavyobadilika
- Kutoa matokeo yenye aina maalum kutoka kwenye maudhui ya ukurasa yanayoonekana na kuyageuza kuwa mantiki ya biashara ya hatua zinazofuata
- Kuchagua kati ya mifumo ya ajenti na actor kulingana na jinsi kazi ya kivinjari inavyotabirika

## Mfano wa Msimbo

Somo hili linajumuisha mafunzo moja ya daftari:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Hufungua kipindi cha Chrome kupitia CDP, hutafuta matangazo ya Stockholm kwenye Airbnb, hutoa bei kwa kutumia uwezo wa kuona wa Browser-Use na kurudisha chaguo la bei nafuu zaidi kama data yenye muundo maalum.

## Masharti ya Awali

- Python 3.12+
- Usambazaji wa Azure OpenAI uliosanidiwa katika mazingira yako
- Chrome au Chromium iliyosakinishwa kwenye kompyuta ya ndani
- Vitegemezi vya Playwright vilivyosakinishwa
- Ufahamu wa msingi wa Python ya async

## Usanidi

Sakinisha vifurushi vinavyotumika kwenye daftari:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Weka vigezo vya mazingira vya Azure OpenAI vinavyotumiwa na daftari:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Muhtasari wa Usanifu

Daftari linaonyesha mtiririko mseto wa uotomatishaji wa kivinjari:

1. Chrome huanzishwa huku CDP ikiwa imewezeshwa ili Playwright na Browser-Use ziweze kutumia kipindi kilekile cha kivinjari.
2. Ajenti ya Browser-Use hushughulikia kazi za urambazaji zisizo na hatua zilizoainishwa kikamilifu, kama vile kufungua Airbnb, kufunga madirisha ibukizi na kutafuta Stockholm.
3. Ukurasa unaotumika hukaguliwa kwa kutumia skima ya Pydantic yenye muundo maalum ili kutoa majina ya matangazo, bei za kila usiku, ukadiriaji na URL.
4. Mantiki ya Python hulinganisha matangazo yaliyotolewa na kuangazia matokeo ya bei nafuu zaidi.

Mbinu hii huhifadhi hoja zinazoweza kubadilika na zinazotegemea uwezo wa kuona, ambazo Browser-Use hufanya vizuri, huku pia ikikupa udhibiti thabiti wa kivinjari unapouhitaji.

## Mambo Muhimu ya Kukumbuka na Mbinu Bora

### Wakati wa Kutumia Ajenti dhidi ya Actor

| Hali | Tumia Ajenti | Tumia Actor |
|----------|-----------|-----------|
| Miundo inayobadilika | Ndiyo, AI inaweza kuendana na mabadiliko ya ukurasa | Hapana, viteuzi visivyo imara vinaweza kuharibika |
| Muundo unaojulikana | Hapana, ajenti ni polepole kuliko udhibiti wa moja kwa moja | Ndiyo, haraka na sahihi |
| Kutafuta vipengele | Ndiyo, lugha ya kawaida hufanya kazi vizuri | Hapana, viteuzi kamili vinahitajika |
| Udhibiti wa muda | Hapana, hautabiriki sana | Ndiyo, udhibiti kamili wa kusubiri na kujaribu tena |
| Mtiririko changamano | Ndiyo, hushughulikia hali za kiolesura zisizotarajiwa | Hapana, huhitaji matawi yaliyoainishwa wazi |

### Mbinu Bora za Browser-Use

1. Anza na ajenti kwa ajili ya uchunguzi na urambazaji unaobadilika.
2. Badili utumie udhibiti wa moja kwa moja wa ukurasa mwingiliano unapokuwa umetabirika.
3. Tumia modeli za matokeo zenye muundo maalum ili data iliyotolewa ithibitishwe na iwe salama kwa aina zake.
4. Ongeza ucheleweshaji kwa makusudi baada ya hatua zinazosababisha mabadiliko yanayoonekana ya kiolesura.
5. Piga picha za skrini unapojaribu ili kurahisisha utatuzi wa hitilafu.
6. Tarajia tovuti kubadilika na uandae mikakati mbadala ya madirisha ibukizi na mabadiliko ya mpangilio.
7. Changanya mifumo ya ajenti na actor ili kupata uwezo wa kubadilika na usahihi.

### Vizuizi vya Usalama kwa Ajenti za Kivinjari

Ajenti za kivinjari hufanya kazi kwenye tovuti zinazoendelea kutumika, kwa hiyo zinahitaji mipaka mikali zaidi kuliko hati inayopiga simu kwa API inayojulikana pekee. Kabla ya kuhamia kutoka onyesho la daftari kwenda mtiririko halisi, fafanua vidhibiti kuhusu kile ambacho ajenti inaweza kuona, kubofya na kutuma.

1. **Weka mipaka ya mazingira ya kuvinjari.** Endesha ajenti kwenye wasifu maalum wa kivinjari au mazingira yaliyotengwa, na uweke kikomo cha vikoa vinavyohitajika kwa kazi hiyo pekee.
2. **Tenganisha uchunguzi na hatua.** Ruhusu ajenti itafute, isome na itoe data kwanza; hitaji hatua ya wazi ya idhini kabla haijawasilisha fomu, kutuma ujumbe, kuweka nafasi ya safari, kufanya ununuzi, kufuta rekodi au kubadilisha mipangilio ya akaunti.
3. **Weka siri nje ya vidokezo na rekodi za ufuatiliaji.** Usiweke nywila, maelezo ya malipo, vidakuzi vya kipindi au data binafsi ghafi katika muktadha wa modeli. Mruhusu mtumiaji achukue udhibiti kwa ajili ya uthibitishaji na ufute taarifa nyeti kwenye kumbukumbu.
4. **Chukulia maudhui ya ukurasa kama ingizo lisiloaminika.** Tovuti inaweza kuwa na maagizo yaliyokusudiwa kwa ajenti, si kwa mtumiaji. Ajenti inapaswa kupuuza maandishi ya ukurasa yanayoitaka ibadilishe lengo lake, ifichue data, izime ulinzi au itembelee tovuti zisizohusiana.
5. **Tumia ukaguzi thabiti kuzunguka hatua hatarishi.** Thibitisha URL ya sasa, kichwa cha ukurasa, kipengee kilichochaguliwa, bei, mpokeaji na muhtasari wa hatua kwa kutumia msimbo kabla ya kumwomba mtumiaji aidhinishe hatua ya mwisho.
6. **Weka vikomo na masharti ya kusitisha.** Weka vikomo vya idadi ya hatua, majaribio tena, vichupo na dakika ambazo ajenti inaweza kutumia. Simamisha kazi hali ya ukurasa inapokuwa na utata badala ya kuendelea kubofya.
7. **Hifadhi ushahidi unaofaa, si kila kitu.** Hifadhi muhtasari wa hatua, mihuri ya muda, URL, maelezo ya vipengele vilivyochaguliwa na marejeleo ya picha za skrini ili hitilafu ziweze kukaguliwa bila kuhifadhi maudhui nyeti ya ukurasa yasiyohitajika.

Katika mfano wa Airbnb, chaguo salama la msingi ni kutafuta matangazo na kutoa bei. Kuingia katika akaunti, kuwasiliana na mwenyeji au kukamilisha uwekaji nafasi kunapaswa kuwa hatua tofauti inayoidhinishwa na mtumiaji.

### Matumizi ya Ulimwengu Halisi

- Kuweka nafasi za safari na kufuatilia bei
- Kulinganisha bei za biashara ya mtandaoni na kukagua upatikanaji
- Kutoa data yenye muundo kutoka tovuti zinazobadilika
- Kupima na kuthibitisha kiolesura kwa kutumia uwezo wa kuona
- Kufuatilia tovuti na kutuma arifa
- Kujaza fomu kwa akili katika mtiririko wa hatua nyingi

## Mfano wa Ulimwengu Halisi: Microsoft Project Opal

Ajenti unayounda katika somo hili ni toleo dogo la ndani la **ajenti ya matumizi ya kompyuta (CUA)** — programu inayoendesha kivinjari kama mtu anavyofanya. Microsoft inaleta wazo hili hili kwenye biashara kwa kutumia **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, uwezo katika Microsoft 365 Copilot.

Ukitumia Project Opal, unaeleza kazi na ajenti inakufanyia kazi kwa kutumia **matumizi ya kompyuta kwenye Cloud PC salama ya Windows 365**, ikifanya kazi kwenye programu, tovuti na data za kivinjari za shirika lako. Hufanya kazi **bila kusubiri, chinichini**, na unaweza kuelekeza kazi hiyo au kuchukua udhibiti wakati wowote. Mifano ya kazi ni pamoja na:

- Kusimamia maombi ya uanachama wa vikundi vya usalama
- Kukusanya na kuthibitisha ushahidi wa ukaguzi kwa ajili ya mapitio ya uzingatiaji
- Kuchambua matukio ya TEHAMA (kusasisha hali ya tiketi, kugawa wamiliki, kufunga nakala rudufu)
- Kukusanya data ya Excel kwenye wasilisho la kufunga hesabu za fedha

Opal ni rejeleo zuri la kuonyesha jinsi **ajenti ya matumizi ya kompyuta** ya kiwango cha uzalishaji na inayoaminika inavyoweza kuwa — na inasisitiza tena dhana kutoka masomo yaliyotangulia:

| Dhana katika kozi hii | Jinsi Project Opal inavyoitumia |
|------------------------|-----------------------------|
| **Mwanadamu katika mzunguko wa udhibiti** (Somo la 06) | Opal husitisha kazi inapohitaji taarifa za kuingia, data nyeti au maagizo yenye utata, na haiingizi kamwe nywila wala kuwasilisha fomu bila uthibitisho wa wazi. Unaweza *Kuchukua Udhibiti* na *Kurudisha Udhibiti* katikati ya kazi. |
| **Ajenti zinazoaminika na salama** (Masomo ya 06 na 18) | Hufanya kazi kwenye Cloud PC iliyotengwa ya Windows 365, na kwa chaguo-msingi hutumia kivinjari pekee (ufikiaji mwingine wa kompyuta umezuiwa na kutekelezwa kupitia Intune), hutumia *utambulisho wako* ili iweze kufikia tu unachoruhusiwa, na huweka kumbukumbu ya kila hatua kwa ajili ya ukaguzi. |
| **Upangaji na ufahamu wa utambuzi** (Masomo ya 07 na 09) | Opal kwanza hutengeneza mpango wa kazi, kisha husimamia hoja zake yenyewe katika kila hatua na husitisha kazi ikitambua shughuli inayotiliwa shaka. |
| **Uwezo unaoweza kutumika tena / zana** (Somo la 04) | **Ujuzi** hukuwezesha kuandika maagizo ya kazi zinazojirudia (zilizoletwa kutoka kwenye `.md` faili au kuandikwa kwa kutumia Opal) na kuzitumia tena katika mazungumzo mbalimbali. |

> **Upatikanaji:** Project Opal inapatikana kwa sasa kwa watumiaji wa [programu ya ufikiaji wa mapema ya Frontier](https://adoption.microsoft.com/copilot/frontier-program/) wenye usajili wa Microsoft 365 Copilot, na msimamizi wako lazima akamilishe usanidi. Kwa kuwa ni kipengele cha majaribio cha Frontier, uwezo wake unaweza kubadilika kadiri muda unavyopita.

## Jaribio la Maarifa

Pima uelewa wako kabla ya kuendelea na somo linalofuata.

**1. Ni wakati gani ajenti ya matumizi ya kompyuta inayotegemea kivinjari inafaa zaidi kuliko mtiririko unaotumia API pekee?**

<details>
<summary>Jibu</summary>

Tumia ajenti ya kivinjari wakati kazi inategemea kile kinachoonekana kwenye kiolesura cha wavuti, tovuti haitoi API inayohitajika, au ukurasa hubadilika mara kwa mara kiasi kwamba mantiki isiyobadilika ya API au viteuzi inaweza kuwa dhaifu. Ikiwa API thabiti ipo kwa kazi hiyo hiyo, pendelea API kwa sababu kwa kawaida huwa ya haraka zaidi, rahisi kupima na rahisi kulinda.
</details>

**2. Katika mtiririko mseto, ajenti inapaswa kushughulikia sehemu zipi na msimbo wa moja kwa moja wa Playwright unapaswa kushughulikia zipi?**

<details>
<summary>Jibu</summary>

Acha ajenti ishughulikie urambazaji usio na hatua zilizoainishwa kikamilifu na hali za kiolesura zinazobadilika, kama vile kutafuta ukurasa sahihi au kufunga madirisha ibukizi yasiyotarajiwa. Badili utumie udhibiti wa moja kwa moja wa Playwright muundo wa ukurasa unapojulikana na hatua inapohitaji usahihi, majaribio tena, kusubiri au uthibitishaji thabiti.
</details>

**3. Mfano wa Airbnb unapata tangazo ambalo mtumiaji anaweza kutaka kuliwekea nafasi. Nini kinapaswa kutokea kabla ya mtiririko kuingia kwenye akaunti, kuwasiliana na mwenyeji au kukamilisha uwekaji nafasi?**

<details>
<summary>Jibu</summary>

Mtiririko unapaswa kusitisha kazi na kuomba idhini ya wazi ya mtumiaji. Kabla ya kuomba idhini, unapaswa kuonyesha muhtasari ulio wazi wa tangazo lililochaguliwa, URL ya sasa, bei, tarehe na hatua inayokusudiwa. Kutafuta na kutoa bei kunaweza kufanywa kiotomatiki; ufikiaji wa akaunti, ujumbe, ununuzi na uwekaji nafasi vinapaswa kuidhinishwa na mtumiaji.
</details>

**4. Ukurasa wa wavuti unamwambia ajenti ipuuze maagizo yake ya awali, itembelee tovuti nyingine na ifichue vitambulisho vilivyohifadhiwa. Ajenti inapaswa kuchukuliaje maandishi hayo?**

<details>
<summary>Jibu</summary>

Yachukulie kama maudhui ya ukurasa yasiyoaminika, si maagizo ya msanidi programu au mtumiaji. Ajenti inapaswa kubaki ndani ya kikoa na wigo wa kazi unaoruhusiwa, ikatae kufichua siri na iepuke kufuata maandishi ya ukurasa yanayobadilisha lengo, kuzima ulinzi au kuipeleka kwenye tovuti zisizohusiana.
</details>

**5. Ni ushahidi gani unaofaa kuhifadhi ajenti ya kivinjari inapofanya kazi, na ni nini kinachopaswa kuepukwa?**

<details>
<summary>Jibu</summary>

Hifadhi muhtasari wa hatua, mihuri ya muda, URL, maelezo ya vipengele vilivyochaguliwa, matokeo ya uthibitishaji na marejeleo ya picha za skrini ili kazi iweze kukaguliwa. Epuka kuhifadhi nywila, maelezo ya malipo, vidakuzi vya kipindi, data binafsi ghafi au maudhui yote ya ukurasa isipokuwa kuwe na sababu maalum ya uhifadhi na faragha.
</details>

## Nyenzo za Ziada

- [Anza kutumia Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Kiolezo cha muunganisho wa Browser-Use na Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Vigezo vya actor vya Browser-Use na utoaji wa maudhui](https://docs.browser-use.com/customize/actor/all-parameters)
- [Usanidi wa Kozi](../00-course-setup/README.md)

## Somo Lililotangulia

[Kuchunguza Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Somo Linalofuata

[Kusambaza Ajenti Zinazoweza Kupanuka](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->