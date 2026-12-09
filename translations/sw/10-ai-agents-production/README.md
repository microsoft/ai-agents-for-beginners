# Mawakala wa AI katika Uzalishaji: Uangalizi na Tathmini

[![Mawakala wa AI katika Uzalishaji](../../../translated_images/sw/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Mawakala wa AI wanapohama kutoka kwenye mifano ya majaribio hadi kwenye matumizi ya ulimwengu halisi, uwezo wa kuelewa tabia zao, kufuatilia utendaji wao na kutathmini matokeo yao kwa utaratibu huwa muhimu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya/kuelewa:
- Dhana kuu za uangalizi na tathmini ya mawakala
- Mbinu za kuboresha utendaji, gharama na ufanisi wa mawakala
- Nini cha kutathmini na jinsi ya kutathmini mawakala wako wa AI kwa utaratibu
- Jinsi ya kudhibiti gharama unapopeleka mawakala wa AI kwenye uzalishaji
- Jinsi ya kuongeza zana za uchunguzi kwa mawakala waliojengwa kwa Microsoft Agent Framework

Lengo ni kukupa maarifa ya kubadilisha mawakala wako wa "kisanduku cheusi" kuwa mifumo iliyo wazi, inayoweza kudhibitiwa na kutegemewa.

_**Dokezo:** Ni muhimu kupeleka Mawakala wa AI walio salama na wanaoaminika. Pia angalia somo la [Kujenga Mawakala wa AI Wanaoaminika](../06-building-trustworthy-agents/README.md)._

## Ufuatiliaji na Vipindi

Zana za uangalizi kama vile [Langfuse](https://langfuse.com/) au [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) kwa kawaida huwakilisha uendeshaji wa wakala kama ufuatiliaji na vipindi.

- **Ufuatiliaji** huwakilisha kazi nzima ya wakala kuanzia mwanzo hadi mwisho (kama vile kushughulikia swali la mtumiaji).
- **Vipindi** ni hatua mahususi ndani ya ufuatiliaji (kama vile kuita modeli ya lugha au kupata data).

![Mti wa ufuatiliaji katika Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bila uangalizi, wakala wa AI anaweza kuonekana kama "kisanduku cheusi" - hali yake ya ndani na mchakato wake wa kufikiri havionekani, hivyo kufanya iwe vigumu kutambua matatizo au kuboresha utendaji. Kwa uangalizi, mawakala huwa "visanduku vya kioo," vinavyotoa uwazi ambao ni muhimu kwa kujenga uaminifu na kuhakikisha wanafanya kazi kama ilivyokusudiwa. 

## Kwa Nini Uangalizi Ni Muhimu Katika Mazingira ya Uzalishaji

Kuhamishia mawakala wa AI kwenye mazingira ya uzalishaji huleta changamoto na mahitaji mapya. Uangalizi si tena jambo la "kupendeza kuwa nalo" bali ni uwezo muhimu:

*   **Utatuzi wa Hitilafu na Uchambuzi wa Chanzo cha Tatizo**: Wakala anaposhindwa au kutoa matokeo yasiyotarajiwa, zana za uangalizi hutoa ufuatiliaji unaohitajika kubainisha chanzo cha hitilafu. Hili ni muhimu hasa katika mawakala changamano ambao huenda wakahusisha miito mingi ya LLM, mwingiliano na zana na mantiki ya masharti.
*   **Udhibiti wa Muda wa Kusubiri na Gharama**: Mawakala wa AI mara nyingi hutegemea LLM na API nyingine za nje ambazo hutoza kwa kila tokeni au kila mwito. Uangalizi huruhusu ufuatiliaji sahihi wa miito hii, na kusaidia kutambua shughuli zinazochukua muda mrefu kupita kiasi au zilizo ghali. Hii huwezesha timu kuboresha vidokezo, kuchagua modeli zenye ufanisi zaidi au kubuni upya mtiririko wa kazi ili kudhibiti gharama za uendeshaji na kuhakikisha matumizi mazuri kwa mtumiaji.
*   **Uaminifu, Usalama na Uzingatiaji wa Kanuni**: Katika programu nyingi, ni muhimu kuhakikisha kuwa mawakala hutenda kwa usalama na maadili. Uangalizi hutoa rekodi ya ukaguzi ya hatua na maamuzi ya wakala. Hii inaweza kutumiwa kugundua na kupunguza matatizo kama vile kudungwa kwa vidokezo, kuzalishwa kwa maudhui hatari au kushughulikiwa vibaya kwa taarifa zinazoweza kumtambulisha mtu binafsi (PII). Kwa mfano, unaweza kukagua ufuatiliaji ili kuelewa kwa nini wakala alitoa jibu fulani au alitumia zana mahususi.
*   **Mizunguko ya Uboreshaji Endelevu**: Data ya uangalizi ndiyo msingi wa mchakato wa maendeleo unaorudiwa. Kwa kufuatilia jinsi mawakala wanavyofanya kazi katika ulimwengu halisi, timu zinaweza kutambua maeneo yanayohitaji kuboreshwa, kukusanya data ya kurekebisha modeli vizuri na kuthibitisha athari za mabadiliko. Hili hutengeneza mzunguko wa mrejesho ambapo maarifa ya uzalishaji kutoka kwenye tathmini ya mtandaoni huelekeza majaribio na uboreshaji wa nje ya mtandao, na hivyo kusababisha utendaji bora zaidi wa wakala hatua kwa hatua.

## Vipimo Muhimu vya Kufuatilia

Ili kufuatilia na kuelewa tabia ya wakala, vipimo na ishara mbalimbali vinapaswa kufuatiliwa. Ingawa vipimo mahususi vinaweza kutofautiana kulingana na madhumuni ya wakala, baadhi yake ni muhimu kwa wote.

Hivi ni baadhi ya vipimo vya kawaida ambavyo zana za uangalizi hufuatilia:

**Muda wa Kusubiri:** Wakala hujibu kwa haraka kiasi gani? Kusubiri kwa muda mrefu huathiri vibaya uzoefu wa mtumiaji. Unapaswa kupima muda wa kusubiri kwa kazi na hatua mahususi kwa kufuatilia uendeshaji wa wakala. Kwa mfano, wakala anayechukua sekunde 20 kutekeleza miito yote ya modeli anaweza kuharakishwa kwa kutumia modeli ya kasi zaidi au kwa kutekeleza miito ya modeli kwa wakati mmoja.

**Gharama:** Gharama ya kila uendeshaji wa wakala ni kiasi gani? Mawakala wa AI hutegemea miito ya LLM inayotozwa kwa kila tokeni au API za nje. Matumizi ya mara kwa mara ya zana au vidokezo vingi vinaweza kuongeza gharama haraka. Kwa mfano, ikiwa wakala anaita LLM mara tano ili kuboresha ubora kwa kiasi kidogo tu, lazima utathmini kama gharama hiyo inafaa au kama unaweza kupunguza idadi ya miito au kutumia modeli ya bei nafuu. Ufuatiliaji wa wakati halisi pia unaweza kusaidia kutambua ongezeko lisilotarajiwa (k.m., hitilafu zinazosababisha mizunguko mingi ya API).

**Hitilafu za Maombi:** Ni maombi mangapi ambayo wakala ameshindwa kuyatimiza? Haya yanaweza kujumuisha hitilafu za API au miito ya zana iliyoshindwa. Ili kuufanya wakala wako uwe imara zaidi dhidi ya hitilafu hizi katika uzalishaji, unaweza kuweka njia mbadala au majaribio ya kurudia. Kwa mfano, ikiwa mtoa huduma wa LLM A hatumiki, unabadilisha na kutumia mtoa huduma wa LLM B kama mbadala.

**Mrejesho wa Mtumiaji:** Kutekeleza tathmini za moja kwa moja za watumiaji hutoa maarifa muhimu. Hii inaweza kujumuisha ukadiriaji wa wazi (👍kidole gumba juu/👎chini, ⭐nyota 1-5) au maoni ya maandishi. Mrejesho hasi unaojirudia unapaswa kukuonya kwa kuwa ni ishara kwamba wakala hafanyi kazi kama inavyotarajiwa. 

**Mrejesho Usio wa Moja kwa Moja wa Mtumiaji:** Tabia za watumiaji hutoa mrejesho usio wa moja kwa moja hata bila ukadiriaji wa wazi. Hii inaweza kujumuisha kuuliza swali upya mara moja, kuuliza maswali yale yale mara kwa mara au kubofya kitufe cha kujaribu tena. Kwa mfano, ukiona kuwa watumiaji wanauliza swali lilelile mara kwa mara, hii ni ishara kwamba wakala hafanyi kazi kama inavyotarajiwa.

**Usahihi:** Wakala hutoa matokeo sahihi au yanayofaa mara ngapi? Ufafanuzi wa usahihi hutofautiana (k.m., usahihi wa utatuzi wa matatizo, usahihi wa upatikanaji wa taarifa, kuridhika kwa mtumiaji). Hatua ya kwanza ni kufafanua mafanikio yanamaanisha nini kwa wakala wako. Unaweza kufuatilia usahihi kupitia ukaguzi wa kiotomatiki, alama za tathmini au lebo za ukamilishaji wa kazi. Kwa mfano, kuweka alama kwenye ufuatiliaji kuwa "umefaulu" au "umeshindwa". 

**Vipimo vya Tathmini ya Kiotomatiki:** Unaweza pia kuweka tathmini za kiotomatiki. Kwa mfano, unaweza kutumia LLM kupima matokeo ya wakala, k.m., kama yanafaa, ni sahihi au la. Pia kuna maktaba kadhaa huria zinazokusaidia kupima vipengele tofauti vya wakala. Kwa mfano, [RAGAS](https://docs.ragas.io/) kwa mawakala wa RAG au [LLM Guard](https://github.com/protectai/llm-guard) ili kugundua lugha hatari au kudungwa kwa vidokezo. 

Kwa vitendo, mchanganyiko wa vipimo hivi hutoa picha kamili zaidi ya hali ya wakala wa AI. Katika [daftari la mfano](./code_samples/10-expense_claim-demo.ipynb) la sura hii, tutakuonyesha jinsi vipimo hivi vinavyoonekana katika mifano halisi, lakini kwanza tutajifunza mtiririko wa kawaida wa tathmini unavyokuwa.

## Weka Zana za Uchunguzi kwa Wakala Wako

Ili kukusanya data ya ufuatiliaji, utahitaji kuweka zana za uchunguzi kwenye msimbo wako. Lengo ni kuweka zana za uchunguzi kwenye msimbo wa wakala ili utoe ufuatiliaji na vipimo vinavyoweza kunaswa, kuchakatwa na kuonyeshwa kwa kutumia jukwaa la uangalizi.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) imeibuka kuwa kiwango cha sekta cha uangalizi wa LLM. Hutoa seti ya API, SDK na zana za kuzalisha, kukusanya na kuhamisha data ya telemetry. 

Kuna maktaba nyingi za uwekaji wa zana za uchunguzi ambazo hufunika mifumo iliyopo ya mawakala na kurahisisha kuhamisha vipindi vya OpenTelemetry kwenda kwenye zana ya uangalizi. Microsoft Agent Framework inaunganishwa na OpenTelemetry moja kwa moja. Hapa chini kuna mfano wa kuweka zana za uchunguzi kwenye wakala wa MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Daftari la mfano](./code_samples/10-expense_claim-demo.ipynb) katika sura hii litaonyesha jinsi ya kuweka zana za uchunguzi kwenye wakala wako wa MAF.

**Uundaji wa Vipindi kwa Mkono:** Ingawa maktaba za uwekaji wa zana za uchunguzi hutoa msingi mzuri, mara nyingi kuna hali zinazohitaji maelezo ya kina zaidi au maalum. Unaweza kuunda vipindi kwa mkono ili kuongeza mantiki maalum ya programu. Muhimu zaidi, vinaweza kuboresha vipindi vilivyoundwa kiotomatiki au kwa mkono kwa sifa maalum (pia hujulikana kama lebo au metadata). Sifa hizi zinaweza kujumuisha data mahususi ya biashara, hesabu za kati au muktadha wowote unaoweza kuwa muhimu kwa utatuzi au uchanganuzi, kama vile `user_id`, `session_id` au `model_version`.

Mfano wa kuunda ufuatiliaji na vipindi kwa mkono kwa kutumia [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Tathmini ya Wakala

Uangalizi hutupatia vipimo, lakini tathmini ni mchakato wa kuchanganua data hiyo (na kufanya majaribio) ili kubaini jinsi wakala wa AI anavyofanya kazi na jinsi anavyoweza kuboreshwa. Kwa maneno mengine, baada ya kupata ufuatiliaji na vipimo hivyo, unavitumiaje kumhukumu wakala na kufanya maamuzi? 

Tathmini ya mara kwa mara ni muhimu kwa sababu mawakala wa AI mara nyingi hawatoi matokeo yale yale kila wakati na wanaweza kubadilika (kupitia masasisho au kubadilika kwa tabia ya modeli) – bila tathmini, hungejua kama "wakala wako mahiri" anafanya kazi yake vizuri au kama utendaji wake umerudi nyuma.

Kuna aina mbili za tathmini za mawakala wa AI: **tathmini ya mtandaoni** na **tathmini ya nje ya mtandao**. Zote zina thamani na hukamilishana. Kwa kawaida tunaanza na tathmini ya nje ya mtandao, kwani hii ndiyo hatua ya chini kabisa inayohitajika kabla ya kupeleka wakala yeyote.

### Tathmini ya Nje ya Mtandao

![Vipengee vya seti ya data katika Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Hii inahusisha kutathmini wakala katika mazingira yanayodhibitiwa, kwa kawaida kwa kutumia seti za data za majaribio badala ya maswali halisi ya watumiaji. Unatumia seti za data zilizochaguliwa kwa makini ambapo unajua matokeo yanayotarajiwa au tabia sahihi, kisha unamfanyisha wakala majaribio kwa kutumia hizo. 

Kwa mfano, ikiwa umeunda wakala wa maswali ya hisabati, unaweza kuwa na [seti ya data ya majaribio](https://huggingface.co/datasets/openai/gsm8k) ya matatizo 100 yenye majibu yanayojulikana. Tathmini ya nje ya mtandao mara nyingi hufanywa wakati wa uundaji (na inaweza kuwa sehemu ya mifumo ya CI/CD) ili kuangalia maboresho au kuzuia kurudi nyuma kwa utendaji. Faida yake ni kwamba **inaweza kurudiwa na unaweza kupata vipimo wazi vya usahihi kwa kuwa una majibu sahihi ya marejeo**. Unaweza pia kuiga maswali ya watumiaji na kupima majibu ya wakala dhidi ya majibu bora au kutumia vipimo vya kiotomatiki kama ilivyoelezwa hapo juu. 

Changamoto kuu ya tathmini ya nje ya mtandao ni kuhakikisha kuwa seti yako ya data ya majaribio ni pana na inaendelea kuwa muhimu – wakala anaweza kufanya vizuri kwenye seti ya majaribio isiyobadilika lakini akakutana na maswali tofauti kabisa katika uzalishaji. Kwa hiyo, unapaswa kusasisha seti za majaribio kwa mifano mipya ya hali zisizo za kawaida na mifano inayoakisi hali za ulimwengu halisi​. Mchanganyiko wa mifano midogo ya "jaribio la haraka" na seti kubwa za tathmini ni muhimu: seti ndogo kwa ukaguzi wa haraka na kubwa zaidi kwa vipimo pana vya utendaji​.

### Tathmini ya Mtandaoni 

![Muhtasari wa vipimo vya uangalizi](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Hii inamaanisha kumtathmini wakala katika mazingira halisi ya ulimwengu, yaani wakati wa matumizi halisi katika uzalishaji. Tathmini ya mtandaoni inahusisha kufuatilia utendaji wa wakala katika mwingiliano halisi na watumiaji na kuchanganua matokeo mfululizo. 

Kwa mfano, unaweza kufuatilia viwango vya mafanikio, alama za kuridhika kwa watumiaji au vipimo vingine katika trafiki ya moja kwa moja. Faida ya tathmini ya mtandaoni ni kwamba **hunasa mambo ambayo huenda hukuyatarajia katika mazingira ya maabara** – unaweza kuona mabadiliko ya modeli kadiri muda unavyopita (ikiwa ufanisi wa wakala unapungua kadiri mifumo ya ingizo inavyobadilika) na kugundua maswali au hali zisizotarajiwa ambazo hazikuwamo kwenye data yako ya majaribio​. Hutoa picha halisi ya jinsi wakala anavyotenda katika mazingira halisi. 

Tathmini ya mtandaoni mara nyingi huhusisha kukusanya mrejesho wa wazi na usio wa moja kwa moja kutoka kwa watumiaji, kama ilivyojadiliwa, na huenda pia ikahusisha majaribio ya kivuli au majaribio ya A/B (ambapo toleo jipya la wakala hutumika sambamba ili kulinganisha na la zamani). Changamoto ni kwamba inaweza kuwa vigumu kupata lebo au alama za kuaminika kwa mwingiliano wa moja kwa moja – huenda ukategemea mrejesho wa watumiaji au vipimo vya hatua zinazofuata (kama vile iwapo mtumiaji alibofya matokeo). 

### Kuunganisha Aina Hizi Mbili

Tathmini za mtandaoni na za nje ya mtandao hazitengani; zinakamilishana sana. Maarifa kutoka kwenye ufuatiliaji wa mtandaoni (k.m., aina mpya za maswali ya watumiaji ambayo wakala hafanyi vizuri kuyajibu) yanaweza kutumiwa kuongeza na kuboresha seti za data za majaribio ya nje ya mtandao. Kinyume chake, mawakala wanaofanya vizuri katika majaribio ya nje ya mtandao wanaweza kupelekwa kwa kujiamini zaidi na kufuatiliwa mtandaoni. 

Kwa hakika, timu nyingi hutumia mzunguko huu: 

_tathmini nje ya mtandao -> peleka -> fuatilia mtandaoni -> kusanya visa vipya vya kushindwa -> ongeza kwenye seti ya data ya nje ya mtandao -> boresha wakala -> rudia_.

## Matatizo ya Kawaida

Unapopeleka mawakala wa AI kwenye uzalishaji, unaweza kukumbana na changamoto mbalimbali. Haya ni baadhi ya matatizo ya kawaida na suluhisho zinazoweza kutumika:

| **Tatizo**    | **Suluhisho Linalowezekana**   |
| ------------- | ------------------ |
| Wakala wa AI hafanyi kazi kwa uthabiti | - Boresha kidokezo kilichotolewa kwa Wakala wa AI; fafanua malengo kwa uwazi.<br>- Tambua pale ambapo kugawa kazi katika kazi ndogo na kuzishughulikia kwa kutumia mawakala wengi kunaweza kusaidia. |
| Wakala wa AI anajikuta katika mizunguko isiyokwisha  | - Hakikisha una masharti na vigezo wazi vya kusitisha ili Wakala ajue wakati wa kusimamisha mchakato.<br>- Kwa kazi changamano zinazohitaji kufikiri na kupanga, tumia modeli kubwa zaidi iliyobobea katika kazi za kufikiri. |
| Miito ya zana za Wakala wa AI haifanyi kazi vizuri   | - Jaribu na uthibitishe matokeo ya zana nje ya mfumo wa wakala.<br>- Boresha vigezo vilivyofafanuliwa, vidokezo na majina ya zana.  |
| Mfumo wa Mawakala Wengi haufanyi kazi kwa uthabiti | - Boresha vidokezo vinavyopewa kila wakala ili kuhakikisha ni mahususi na tofauti kutoka kwa vya mawakala wengine.<br>- Jenga mfumo wa ngazi kwa kutumia wakala wa "uelekezaji" au mdhibiti ili kubaini ni wakala gani anayefaa. |

Matatizo mengi kati ya haya yanaweza kutambuliwa kwa ufanisi zaidi kwa kutumia uangalizi. Ufuatiliaji na vipimo tulivyojadili awali husaidia kubainisha hasa mahali ambapo matatizo hutokea katika mtiririko wa kazi wa wakala, na kufanya utatuzi wa hitilafu na uboreshaji kuwa wenye ufanisi zaidi.

## Kudhibiti Gharama

Hizi ni baadhi ya mbinu za kudhibiti gharama za kupeleka mawakala wa AI kwenye uzalishaji:

**Kutumia Miundo Midogo:** Miundo Midogo ya Lugha (SLMs) inaweza kufanya vizuri katika baadhi ya matumizi ya mawakala na kupunguza gharama kwa kiasi kikubwa. Kama ilivyotajwa awali, kujenga mfumo wa tathmini ili kubaini na kulinganisha utendaji dhidi ya miundo mikubwa ndiyo njia bora ya kuelewa jinsi SLM itakavyofanya kazi katika matumizi yako. Fikiria kutumia SLM kwa kazi rahisi zaidi kama vile kuainisha nia au kutoa vigezo, huku ukitumia miundo mikubwa zaidi kwa hoja changamano.

**Kutumia Muundo wa Kuelekeza:** Mkakati sawia ni kutumia miundo yenye aina na ukubwa mbalimbali. Unaweza kutumia LLM/SLM au kipengele cha kukokotoa kisicho na seva kuelekeza maombi kulingana na ugumu wake kwenye miundo inayofaa zaidi. Hii pia itasaidia kupunguza gharama huku ikihakikisha utendaji mzuri katika kazi zinazofaa. Kwa mfano, elekeza maswali rahisi kwenye miundo midogo na ya haraka zaidi, na utumie miundo mikubwa ya gharama kubwa kwa kazi za hoja changamano pekee.

**Kuweka Majibu kwenye Akiba:** Kutambua maombi na kazi za kawaida na kutoa majibu yake kabla hayajapitia mfumo wako wa mawakala ni njia nzuri ya kupunguza idadi ya maombi yanayofanana. Unaweza hata kutekeleza mtiririko wa kazi wa kutambua jinsi ombi linavyofanana na maombi yako yaliyohifadhiwa kwenye akiba, kwa kutumia miundo ya msingi zaidi ya AI. Mkakati huu unaweza kupunguza kwa kiasi kikubwa gharama za maswali yanayoulizwa mara kwa mara au mitiririko ya kawaida ya kazi.

## Hebu tuone jinsi hii inavyofanya kazi kiutendaji

Ili kuendesha [daftari la tathmini la Foundry](./code_samples/10-python-agent-framework.ipynb), kamilisha [usanidi wa kozi](../00-course-setup/README.md#verify-your-setup). Kichanganuzi chake kinatumia utumiaji huo huo wa muundo na hakihitaji huduma ya nje ya telemetry.

Katika [daftari la mfano la sehemu hii](./code_samples/10-expense_claim-demo.ipynb), tutaona mifano ya jinsi tunavyoweza kutumia zana za uangalizi kufuatilia na kutathmini wakala wetu.


### Una Maswali Zaidi Kuhusu Mawakala wa AI Katika Mazingira ya Uzalishaji?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya maswali na majibu, na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Somo Lililotangulia

[Muundo wa Usanifu wa Metakognishaji](../09-metacognition/README.md)

## Somo Linalofuata

[Itifaki za Mawakala](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->