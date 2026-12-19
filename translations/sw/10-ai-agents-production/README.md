# Mawakala wa AI katika Mazingira ya Uzalishaji: Uangalizi na Tathmini

[![Mawakala wa AI katika Mazingira ya Uzalishaji](../../../translated_images/sw/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Mawakala wa AI wanapohama kutoka kwenye vielelezo vya majaribio hadi kwenye programu za ulimwengu halisi, uwezo wa kuelewa tabia zao, kufuatilia utendaji wao na kutathmini matokeo yao kwa utaratibu huwa muhimu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya/kuelewa:
- Dhana kuu za uangalizi na tathmini ya mawakala
- Mbinu za kuboresha utendaji, gharama na ufanisi wa mawakala
- Nini na jinsi ya kutathmini mawakala wako wa AI kwa utaratibu
- Jinsi ya kudhibiti gharama unapoweka mawakala wa AI katika mazingira ya uzalishaji
- Jinsi ya kuweka zana za upimaji kwa mawakala waliojengwa kwa Microsoft Agent Framework

Lengo ni kukupa maarifa ya kubadilisha mawakala wako wa "kisanduku cheusi" kuwa mifumo iliyo wazi, inayoweza kudhibitiwa na kutegemewa.

_**Dokezo:** Ni muhimu kupeleka Mawakala wa AI walio salama na wanaoaminika. Angalia pia somo la [Kujenga Mawakala wa AI Wanaoaminika](../06-building-trustworthy-agents/README.md) pia._

## Mifuatano ya Ufuatiliaji na Vipindi

Zana za uangalizi kama vile [Langfuse](https://langfuse.com/) au [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) kwa kawaida huwakilisha utekelezaji wa wakala kama mifuatano ya ufuatiliaji na vipindi.

- **Mfuatano wa ufuatiliaji** huonyesha kazi nzima ya wakala kuanzia mwanzo hadi mwisho (kama vile kushughulikia swali la mtumiaji).
- **Vipindi** ni hatua mahususi ndani ya mfuatano wa ufuatiliaji (kama vile kuita modeli ya lugha au kurejesha data).

![Mti wa mfuatano wa ufuatiliaji katika Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bila uangalizi, wakala wa AI anaweza kuonekana kama "kisanduku cheusi"—hali yake ya ndani na namna anavyofikiri havionekani, hivyo inakuwa vigumu kutambua matatizo au kuboresha utendaji. Uangalizi huwafanya mawakala kuwa "visanduku vya kioo," vinavyotoa uwazi muhimu kwa ajili ya kujenga uaminifu na kuhakikisha wanafanya kazi kama ilivyokusudiwa. 

## Kwa Nini Uangalizi Ni Muhimu Katika Mazingira ya Uzalishaji

Kuhamishia mawakala wa AI kwenye mazingira ya uzalishaji huleta changamoto na mahitaji mapya. Uangalizi si tena jambo la "ziada tu" bali ni uwezo muhimu:

*   **Utatuzi wa Hitilafu na Uchambuzi wa Chanzo Halisi**: Wakala anaposhindwa au kutoa matokeo yasiyotarajiwa, zana za uangalizi hutoa mifuatano ya ufuatiliaji inayohitajika ili kubaini chanzo cha hitilafu. Hili ni muhimu hasa kwa mawakala changamano ambao wanaweza kuhusisha miito mingi ya LLM, mwingiliano na zana na mantiki ya masharti.
*   **Udhibiti wa Muda wa Kusubiri na Gharama**: Mawakala wa AI mara nyingi hutegemea LLM na API nyingine za nje ambazo hutozwa kwa kila tokeni au kila mwito. Uangalizi huruhusu ufuatiliaji sahihi wa miito hii, na kusaidia kubaini shughuli zinazochukua muda mrefu au kugharimu kupita kiasi. Hili huiwezesha timu kuboresha vidokezo, kuchagua modeli zenye ufanisi zaidi au kubuni upya mtiririko wa kazi ili kudhibiti gharama za uendeshaji na kuhakikisha matumizi mazuri kwa mtumiaji.
*   **Uaminifu, Usalama na Uzingatiaji**: Katika programu nyingi, ni muhimu kuhakikisha kuwa mawakala wanafanya kazi kwa usalama na kwa maadili. Uangalizi hutoa rekodi ya ukaguzi ya vitendo na maamuzi ya wakala. Rekodi hii inaweza kutumika kugundua na kupunguza matatizo kama vile udungaji wa vidokezo, kutengeneza maudhui hatari au kushughulikia vibaya taarifa zinazomtambulisha mtu binafsi (PII). Kwa mfano, unaweza kupitia mifuatano ya ufuatiliaji ili kuelewa kwa nini wakala alitoa jibu fulani au alitumia zana mahususi.
*   **Mizunguko ya Uboreshaji Endelevu**: Data ya uangalizi ndiyo msingi wa mchakato wa maendeleo unaorudiwa. Kwa kufuatilia utendaji wa mawakala katika ulimwengu halisi, timu zinaweza kubaini maeneo ya kuboresha, kukusanya data ya kurekebisha modeli na kuthibitisha athari za mabadiliko. Hili huunda mzunguko wa mrejesho ambapo maarifa ya uzalishaji kutoka kwenye tathmini ya mtandaoni huelekeza majaribio na uboreshaji wa nje ya mtandao, na hivyo kuboresha utendaji wa wakala hatua kwa hatua.

## Vipimo Muhimu vya Kufuatilia

Ili kufuatilia na kuelewa tabia ya wakala, vipimo na ishara mbalimbali zinapaswa kufuatiliwa. Ingawa vipimo mahususi vinaweza kutofautiana kulingana na madhumuni ya wakala, vingine ni muhimu kwa wote.

Hivi ni baadhi ya vipimo vya kawaida vinavyofuatiliwa na zana za uangalizi:

**Muda wa Kusubiri:** Wakala hujibu kwa haraka kiasi gani? Kusubiri kwa muda mrefu huathiri vibaya matumizi ya mtumiaji. Unapaswa kupima muda wa kusubiri kwa kazi na hatua mahususi kwa kufuatilia utekelezaji wa wakala. Kwa mfano, wakala anayechukua sekunde 20 kwa miito yote ya modeli anaweza kuharakishwa kwa kutumia modeli ya kasi zaidi au kwa kuendesha miito ya modeli sambamba.

**Gharama:** Gharama ya kila utekelezaji wa wakala ni kiasi gani? Mawakala wa AI hutegemea miito ya LLM inayotozwa kwa kila tokeni au API za nje. Matumizi ya mara kwa mara ya zana au vidokezo vingi yanaweza kuongeza gharama haraka. Kwa mfano, ikiwa wakala anaita LLM mara tano ili kupata uboreshaji mdogo wa ubora, lazima utathmini kama gharama hiyo inafaa au kama unaweza kupunguza idadi ya miito au kutumia modeli ya bei nafuu. Ufuatiliaji wa wakati halisi pia unaweza kusaidia kubaini ongezeko lisilotarajiwa (k.m., hitilafu zinazosababisha mizunguko mingi ya API).

**Hitilafu za Maombi:** Wakala alishindwa kutimiza maombi mangapi? Hii inaweza kujumuisha hitilafu za API au miito ya zana iliyoshindwa. Ili kumfanya wakala wako awe imara zaidi dhidi ya hitilafu hizi katika uzalishaji, unaweza kuweka njia mbadala au majaribio ya kurudia. Kwa mfano, mtoa huduma wa LLM A akiwa chini, unahamia kwa mtoa huduma wa LLM B kama mbadala.

**Mrejesho wa Mtumiaji:** Kutekeleza tathmini za moja kwa moja za watumiaji hutoa maarifa muhimu. Hii inaweza kujumuisha ukadiriaji wa wazi (👍kupenda/👎kutopenda, ⭐nyota 1–5) au maoni ya maandishi. Mrejesho hasi unaojirudia unapaswa kukuarifu, kwani unaashiria kwamba wakala hafanyi kazi kama ilivyotarajiwa. 

**Mrejesho Usio wa Moja kwa Moja wa Mtumiaji:** Tabia za watumiaji hutoa mrejesho usio wa moja kwa moja hata bila ukadiriaji wa wazi. Hii inaweza kujumuisha kubadilisha swali mara moja, kuuliza maswali yale yale mara kwa mara au kubofya kitufe cha kujaribu tena. Kwa mfano, ukiona kwamba watumiaji wanauliza swali lilelile mara kwa mara, hiyo ni ishara kwamba wakala hafanyi kazi kama ilivyotarajiwa.

**Usahihi:** Wakala hutoa matokeo sahihi au yanayofaa mara ngapi? Ufafanuzi wa usahihi hutofautiana (k.m., usahihi wa utatuzi wa matatizo, usahihi wa urejeshaji wa taarifa, kuridhika kwa mtumiaji). Hatua ya kwanza ni kufafanua mafanikio yanamaanisha nini kwa wakala wako. Unaweza kufuatilia usahihi kupitia ukaguzi wa kiotomatiki, alama za tathmini au lebo za ukamilishaji wa kazi. Kwa mfano, kuweka alama kwenye mifuatano ya ufuatiliaji kama "imefaulu" au "imeshindwa". 

**Vipimo vya Tathmini ya Kiotomatiki:** Unaweza pia kusanidi tathmini za kiotomatiki. Kwa mfano, unaweza kutumia LLM kukadiria matokeo ya wakala, k.m. kama yana manufaa, ni sahihi au la. Pia kuna maktaba kadhaa za chanzo huria zinazokusaidia kukadiria vipengele mbalimbali vya wakala. Kwa mfano, [RAGAS](https://docs.ragas.io/) kwa mawakala wa RAG au [LLM Guard](https://github.com/protectai/llm-guard) ili kugundua lugha hatari au udungaji wa vidokezo. 

Kwa vitendo, mchanganyiko wa vipimo hivi hutoa ufuatiliaji bora zaidi wa hali ya wakala wa AI. Katika sura hii, [daftari la mfano](./code_samples/10-expense_claim-demo.ipynb)tutakuonyesha jinsi vipimo hivi vinavyoonekana katika mifano halisi, lakini kwanza tutajifunza jinsi mtiririko wa kawaida wa tathmini unavyofanya kazi.

## Weka Zana za Upimaji kwa Wakala Wako

Ili kukusanya data ya ufuatiliaji, utahitaji kuweka zana za upimaji kwenye msimbo wako. Lengo ni kuweka zana za upimaji kwenye msimbo wa wakala ili kutoa mifuatano ya ufuatiliaji na vipimo vinavyoweza kunaswa, kuchakatwa na kuonyeshwa kwa taswira na jukwaa la uangalizi.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) imeibuka kuwa kiwango cha sekta cha uangalizi wa LLM. Hutoa seti ya API, SDK na zana za kuzalisha, kukusanya na kusafirisha data ya telemetry. 

Kuna maktaba nyingi za upimaji zinazofunika mifumo iliyopo ya mawakala na kurahisisha usafirishaji wa vipindi vya OpenTelemetry kwenda kwenye zana ya uangalizi. Microsoft Agent Framework imeunganishwa moja kwa moja na OpenTelemetry. Hapa chini kuna mfano wa kuweka zana za upimaji kwa wakala wa MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Daftari la [mfano](./code_samples/10-expense_claim-demo.ipynb) katika sura hii litaonyesha jinsi ya kuweka zana za upimaji kwa wakala wako wa MAF.

**Uundaji wa Vipindi kwa Mkono:** Ingawa maktaba za upimaji hutoa msingi mzuri, mara nyingi kuna hali zinazohitaji maelezo ya kina zaidi au maalum. Unaweza kuunda vipindi kwa mkono ili kuongeza mantiki maalum ya programu. Muhimu zaidi, vinaweza kuongeza sifa maalum kwenye vipindi vilivyoundwa kiotomatiki au kwa mkono (pia hujulikana kama lebo au metadata). Sifa hizi zinaweza kujumuisha data mahususi ya biashara, hesabu za kati au muktadha wowote unaoweza kusaidia katika utatuzi wa hitilafu au uchanganuzi, kama vile `user_id`, `session_id`, au `model_version`.

Mfano wa kuunda mifuatano ya ufuatiliaji na vipindi kwa mkono kwa kutumia [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Tathmini ya Wakala

Uangalizi hutupatia vipimo, lakini tathmini ni mchakato wa kuchanganua data hiyo (na kufanya majaribio) ili kubaini jinsi wakala wa AI anavyofanya kazi na jinsi anavyoweza kuboreshwa. Kwa maneno mengine, baada ya kupata mifuatano ya ufuatiliaji na vipimo hivyo, unavitumiaje kumhukumu wakala na kufanya maamuzi? 

Tathmini ya mara kwa mara ni muhimu kwa sababu mawakala wa AI mara nyingi hawatoi matokeo yale yale kila wakati na wanaweza kubadilika (kupitia masasisho au kubadilika kwa tabia ya modeli) — bila tathmini, hutajua kama "wakala wako mahiri" anatimiza kazi yake vizuri au kama utendaji wake umedorora.

Kuna aina mbili za tathmini za mawakala wa AI: **tathmini ya mtandaoni** na **tathmini ya nje ya mtandao**. Zote zina thamani na hukamilishana. Kwa kawaida tunaanza na tathmini ya nje ya mtandao, kwa kuwa hii ndiyo hatua ya chini kabisa inayohitajika kabla ya kupeleka wakala wowote.

### Tathmini ya Nje ya Mtandao

![Vipengee vya seti ya data katika Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Hii inahusisha kutathmini wakala katika mazingira yanayodhibitiwa, kwa kawaida kwa kutumia seti za data za majaribio badala ya maswali ya watumiaji wa moja kwa moja. Unatumia seti za data zilizochaguliwa kwa makini, ambazo matokeo yanayotarajiwa au tabia sahihi inajulikana, kisha unaendesha wakala wako kwa kutumia seti hizo. 

Kwa mfano, ikiwa umeunda wakala wa kutatua matatizo ya hisabati kwa maneno, unaweza kuwa na [seti ya data ya majaribio](https://huggingface.co/datasets/openai/gsm8k) yenye matatizo 100 yenye majibu yanayojulikana. Tathmini ya nje ya mtandao mara nyingi hufanywa wakati wa uendelezaji (na inaweza kuwa sehemu ya mifumo ya CI/CD) ya kuangalia maboresho au kuzuia kurudi nyuma kwa utendaji. Faida yake ni kwamba **inaweza kurudiwa na unaweza kupata vipimo vya usahihi vilivyo wazi kwa kuwa una majibu sahihi ya marejeo**. Unaweza pia kuiga maswali ya watumiaji na kupima majibu ya wakala dhidi ya majibu bora, au kutumia vipimo vya kiotomatiki vilivyoelezwa hapo juu. 

Changamoto kuu ya tathmini ya nje ya mtandao ni kuhakikisha kuwa seti yako ya data ya majaribio ni pana vya kutosha na inaendelea kuwa na umuhimu—wakala anaweza kufanya vizuri kwenye seti maalum ya majaribio lakini akakutana na maswali tofauti kabisa katika uzalishaji. Kwa hiyo, unapaswa kusasisha seti za majaribio kwa visa vipya vya mipakani na mifano inayoakisi hali za ulimwengu halisi. Mchanganyiko wa visa vidogo vya "jaribio la haraka" na seti kubwa za tathmini ni muhimu: seti ndogo kwa ukaguzi wa haraka na seti kubwa kwa vipimo pana vya utendaji.

### Tathmini ya Mtandaoni 

![Muhtasari wa vipimo vya uangalizi](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Hii inahusu kutathmini wakala katika mazingira ya moja kwa moja, ya ulimwengu halisi, yaani wakati wa matumizi halisi katika uzalishaji. Tathmini ya mtandaoni huhusisha kufuatilia utendaji wa wakala katika mwingiliano halisi na watumiaji na kuchanganua matokeo mfululizo. 

Kwa mfano, unaweza kufuatilia viwango vya mafanikio, alama za kuridhika kwa watumiaji au vipimo vingine kwenye trafiki ya moja kwa moja. Faida ya tathmini ya mtandaoni ni kwamba **hubaini mambo ambayo huenda hukuyatarajia katika mazingira ya maabara** — unaweza kuona mabadiliko ya modeli kadiri muda unavyopita (ikiwa ufanisi wa wakala utapungua kadiri mifumo ya ingizo inavyobadilika) na kugundua maswali au hali zisizotarajiwa ambazo hazikuwepo kwenye data yako ya majaribio. Hutoa picha halisi ya jinsi wakala anavyofanya kazi katika mazingira halisi. 

Tathmini ya mtandaoni mara nyingi huhusisha kukusanya mrejesho wa moja kwa moja na usio wa moja kwa moja wa watumiaji, kama ilivyojadiliwa, na huenda pia kuendesha majaribio ya kivuli au majaribio ya A/B (ambapo toleo jipya la wakala huendeshwa sambamba ili kulinganisha na la zamani). Changamoto ni kwamba kupata lebo au alama za kuaminika kwa mwingiliano wa moja kwa moja kunaweza kuwa kugumu—huenda ukategemea mrejesho wa mtumiaji au vipimo vya hatua zinazofuata (kama vile iwapo mtumiaji alibofya matokeo). 

### Kuchanganya Aina Hizi Mbili

Tathmini za mtandaoni na nje ya mtandao hazitengani; zinakamilishana sana. Maarifa kutoka kwenye ufuatiliaji wa mtandaoni (k.m., aina mpya za maswali ya watumiaji ambayo wakala huyashughulikia vibaya) yanaweza kutumiwa kuongeza na kuboresha seti za data za majaribio ya nje ya mtandao. Kinyume chake, mawakala wanaofanya vizuri katika majaribio ya nje ya mtandao wanaweza kupelekwa na kufuatiliwa mtandaoni kwa uhakika zaidi. 

Kwa hakika, timu nyingi hutumia mzunguko huu: 

_tathmini nje ya mtandao -> peleka -> fuatilia mtandaoni -> kusanya visa vipya vya kushindwa -> ongeza kwenye seti ya data ya nje ya mtandao -> boresha wakala -> rudia_.

## Matatizo ya Kawaida

Unapopeleka mawakala wa AI katika mazingira ya uzalishaji, unaweza kukutana na changamoto mbalimbali. Haya ni baadhi ya matatizo ya kawaida na suluhisho zake zinazowezekana:

| **Tatizo**    | **Suluhisho Linalowezekana**   |
| ------------- | ------------------ |
| Wakala wa AI hatimizi kazi kwa uthabiti | - Boresha kidokezo kinachotolewa kwa Wakala wa AI; eleza malengo kwa uwazi.<br>- Bainisha mahali ambapo kugawa kazi katika kazi ndogo na kuzishughulikia kwa mawakala wengi kunaweza kusaidia. |
| Wakala wa AI unaingia kwenye mizunguko isiyoisha  | - Hakikisha una masharti na vigezo vya wazi vya kusitisha ili Wakala ajue wakati wa kusimamisha mchakato.<br>- Kwa kazi changamano zinazohitaji kufikiri na kupanga, tumia modeli kubwa zaidi iliyobobea katika kazi za kufikiri. |
| Miito ya zana ya Wakala wa AI haifanyi kazi vizuri   | - Jaribu na uthibitishe matokeo ya zana nje ya mfumo wa wakala.<br>- Boresha vigezo, vidokezo na majina ya zana yaliyobainishwa.  |
| Mfumo wa Mawakala Wengi haufanyi kazi kwa uthabiti | - Boresha vidokezo vinavyotolewa kwa kila wakala ili kuhakikisha ni mahususi na vinatofautiana.<br>- Jenga mfumo wa ngazi kwa kutumia wakala wa "uelekezaji" au kidhibiti ili kubaini wakala anayefaa. |

Mengi ya matatizo haya yanaweza kutambuliwa kwa ufanisi zaidi ikiwa uangalizi umewekwa. Mifuatano ya ufuatiliaji na vipimo tulivyojadili awali husaidia kubaini hasa mahali ambapo matatizo hutokea katika mtiririko wa kazi wa wakala, na kufanya utatuzi wa hitilafu na uboreshaji kuwa na ufanisi zaidi.

## Kudhibiti Gharama

Hizi ni baadhi ya mikakati ya kudhibiti gharama za kupeleka mawakala wa AI katika mazingira ya uzalishaji:

**Kutumia Miundo Midogo:** Miundo Midogo ya Lugha (SLMs) zinaweza kufanya vizuri katika baadhi ya matumizi ya mawakala, na zitapunguza gharama kwa kiasi kikubwa. Kama ilivyotajwa awali, kujenga mfumo wa tathmini ili kubaini na kulinganisha utendaji wake na wa miundo mikubwa ndiyo njia bora ya kuelewa jinsi SLM itakavyofanya kazi katika matumizi yako. Fikiria kutumia SLM kwa kazi rahisi kama kuainisha nia au kutoa vigezo, huku ukihifadhi miundo mikubwa kwa ajili ya hoja changamano.

**Kutumia Muundo wa Kuelekeza:** Mkakati mwingine ni kutumia aina mbalimbali za miundo na ukubwa. Unaweza kutumia LLM/SLM au kitendaji kisicho na seva kuelekeza maombi kulingana na uchangamano kwa miundo inayofaa zaidi. Hii pia itasaidia kupunguza gharama huku ikihakikisha utendaji kwenye kazi zinazofaa. Kwa mfano, elekeza maswali rahisi kwa miundo midogo na ya kasi zaidi, na utumie miundo mikubwa ya gharama kubwa tu kwa kazi changamano za hoja.

**Kuhifadhi Majibu kwenye Akiba:** Kutambua maombi na kazi zinazojirudia na kutoa majibu kabla hayajapitia mfumo wako wa mawakala ni njia nzuri ya kupunguza idadi ya maombi yanayofanana. Unaweza hata kutekeleza mtiririko wa kazi wa kubaini jinsi ombi linavyofanana na maombi yaliyohifadhiwa kwenye akiba yako kwa kutumia miundo ya msingi zaidi ya AI. Mkakati huu unaweza kupunguza kwa kiasi kikubwa gharama za maswali yanayoulizwa mara kwa mara au mtiririko wa kazi wa kawaida.

## Tuone jinsi hii inavyofanya kazi kwa vitendo

Ili kuendesha [daftari la tathmini la Foundry](./code_samples/10-python-agent-framework.ipynb), kamilisha [usanidi wa kozi](../00-course-setup/README.md#verify-your-setup). Kitathmini chake kinatumia utumaji uleule wa modeli na hakihitaji huduma ya nje ya telemetry.

Katika [daftari la mfano la sehemu hii](./code_samples/10-expense_claim-demo.ipynb), tutaona mifano ya jinsi tunavyoweza kutumia zana za uangalizi kufuatilia na kutathmini wakala wetu.


### Una Maswali Zaidi kuhusu Mawakala wa AI katika Mazingira ya Uzalishaji?

Jiunge na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Uko tayari kuanza?

Sasa unajua jinsi ya kuchunguza wakala kwa kutumia ufuatiliaji, vipindi na vipimo, na jinsi ya kumtathmini nje ya mtandao na mtandaoni. Mawazo haya yanaendelezwa katika masomo yanayofuata, yakiwemo Somo la 16 kuhusu usambazaji kwa kiwango kikubwa. Kwa kozi tofauti, ya mwanzo hadi mwisho, inayounganisha pamoja mbinu za uzalishaji kwa wakala mmoja, angalia:

**[Kujenga Mawakala wa AI kutoka Sifuri hadi Uzalishaji](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** imeundwa kufuatwa kwa mpangilio, kwa kutumia mfano mmoja: wakala wa **Developer Onboarding**. Inampeleka wakala huyo katika mzunguko mzima wa maisha:

- **Buni**, kisha **jenga** kwa kutumia Microsoft Agent Framework.
- **Tathmini** katika Microsoft Foundry, ukitumia mawazo ya tathmini ya nje ya mtandao na mtandaoni kutoka katika somo hili.
- **Sambaza** kama wakala mwenyeji na umtayarishe kwa matumizi ya uzalishaji: utawala, kumbukumbu, kisanduku cha zana kupitia MCP, na A2A.

Ingawa kozi hii inatanguliza dhana za uzalishaji katika masomo mengi, Zero To Production huzikusanya pamoja katika safari ya mwanzo hadi mwisho inayotumia wakala mmoja.

## Somo Lililopita

[Muundo wa Ubunifu wa Metakognisheni](../09-metacognition/README.md)

## Somo Linalofuata

[Itifaki za Uwakala](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->