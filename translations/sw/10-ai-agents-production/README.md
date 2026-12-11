# Mawakala wa AI katika Mazingira ya Uzalishaji: Ufuatiliaji na Tathmini

[![Mawakala wa AI katika Mazingira ya Uzalishaji](../../../translated_images/sw/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Mawakala wa AI wanapohama kutoka kwenye mifano ya majaribio hadi kwenye programu za ulimwengu halisi, uwezo wa kuelewa tabia zao, kufuatilia utendaji wao na kutathmini matokeo yao kwa utaratibu huwa muhimu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza/kuelewa:
- Dhana kuu za ufuatiliaji na tathmini ya mawakala
- Mbinu za kuboresha utendaji, gharama na ufanisi wa mawakala
- Nini cha kutathmini kuhusu mawakala wako wa AI na jinsi ya kufanya tathmini hiyo kwa utaratibu
- Jinsi ya kudhibiti gharama unapoweka mawakala wa AI kwenye mazingira ya uzalishaji
- Jinsi ya kuongeza ufuatiliaji kwa mawakala walioundwa kwa Microsoft Agent Framework

Lengo ni kukupa maarifa ya kubadilisha mawakala wako wa “kisanduku cheusi” kuwa mifumo iliyo wazi, inayoweza kudhibitiwa na kutegemewa.

_**Kumbuka:** Ni muhimu kuweka Mawakala wa AI walio salama na wanaoaminika. Angalia pia somo la [Kuunda Mawakala wa AI Wanaoaminika](../06-building-trustworthy-agents/README.md) pia._

## Mifuatano ya Ufuatiliaji na Vipindi

Zana za ufuatiliaji kama vile [Langfuse](https://langfuse.com/) au [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) kwa kawaida huwakilisha utekelezaji wa wakala kama mifuatano ya ufuatiliaji na vipindi.

- **Mfuatano wa ufuatiliaji** huwakilisha kazi nzima ya wakala kuanzia mwanzo hadi mwisho (kama kushughulikia swali la mtumiaji).
- **Vipindi** ni hatua mahususi ndani ya mfuatano wa ufuatiliaji (kama kuita modeli ya lugha au kupata data).

![Mti wa mfuatano wa ufuatiliaji katika Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bila ufuatiliaji, wakala wa AI anaweza kuonekana kama “kisanduku cheusi” — hali yake ya ndani na namna anavyofikiri havionekani, hivyo kufanya iwe vigumu kutambua matatizo au kuboresha utendaji. Ufuatiliaji huwafanya mawakala kuwa “visanduku vya kioo” vinavyoonyesha kinachoendelea; uwazi huu ni muhimu ili kujenga uaminifu na kuhakikisha wanafanya kazi kama ilivyokusudiwa. 

## Kwa Nini Ufuatiliaji ni Muhimu katika Mazingira ya Uzalishaji

Kuhamishia mawakala wa AI kwenye mazingira ya uzalishaji huleta changamoto na mahitaji mapya. Ufuatiliaji si jambo la “ziada zuri kuwa nalo” tena, bali ni uwezo muhimu:

*   **Utatuzi wa Hitilafu na Uchambuzi wa Chanzo cha Tatizo**: Wakala anaposhindwa au kutoa matokeo yasiyotarajiwa, zana za ufuatiliaji hutoa mifuatano inayohitajika kubaini chanzo cha hitilafu. Hili ni muhimu hasa kwa mawakala changamano ambao wanaweza kuhusisha miito mingi ya LLM, mwingiliano na zana na mantiki yenye masharti.
*   **Udhibiti wa Muda wa Majibu na Gharama**: Mawakala wa AI mara nyingi hutegemea LLM na API nyingine za nje ambazo hutoza kwa kila tokeni au kila mwito. Ufuatiliaji huruhusu kufuatilia miito hii kwa usahihi, na kusaidia kutambua shughuli zinazochukua muda mwingi au kugharimu kupita kiasi. Hii huwezesha timu kuboresha vidokezo, kuchagua modeli zenye ufanisi zaidi au kubuni upya mtiririko wa kazi ili kudhibiti gharama za uendeshaji na kuhakikisha watumiaji wanapata huduma nzuri.
*   **Uaminifu, Usalama na Uzingatiaji wa Kanuni**: Katika programu nyingi, ni muhimu kuhakikisha mawakala wanatenda kwa usalama na kwa maadili. Ufuatiliaji hutoa rekodi ya ukaguzi wa vitendo na maamuzi ya wakala. Rekodi hii inaweza kutumika kugundua na kupunguza matatizo kama vile kudungwa kwa vidokezo, kuzalishwa kwa maudhui hatari au kushughulikiwa vibaya kwa taarifa zinazomtambulisha mtu binafsi (PII). Kwa mfano, unaweza kukagua mifuatano ya ufuatiliaji ili kuelewa kwa nini wakala alitoa jibu fulani au alitumia zana mahususi.
*   **Mizunguko ya Uboreshaji Endelevu**: Data ya ufuatiliaji ndiyo msingi wa mchakato wa maendeleo unaorudiwa. Kwa kufuatilia utendaji wa mawakala katika ulimwengu halisi, timu zinaweza kubaini maeneo ya kuboresha, kukusanya data ya kurekebisha modeli na kuthibitisha athari za mabadiliko. Hii huunda mzunguko wa mrejesho ambapo maarifa ya uzalishaji yanayotokana na tathmini ya mtandaoni huelekeza majaribio na uboreshaji wa nje ya mtandao, na hivyo kuboresha utendaji wa wakala hatua kwa hatua.

## Vipimo Muhimu vya Kufuatilia

Ili kufuatilia na kuelewa tabia ya wakala, vipimo na ishara mbalimbali zinapaswa kufuatiliwa. Ingawa vipimo mahususi vinaweza kutofautiana kulingana na madhumuni ya wakala, vingine ni muhimu kwa wote.

Hivi ni baadhi ya vipimo vya kawaida ambavyo zana za ufuatiliaji hufuatilia:

**Muda wa Majibu:** Wakala anajibu kwa haraka kiasi gani? Muda mrefu wa kusubiri huathiri vibaya uzoefu wa mtumiaji. Unapaswa kupima muda wa majibu wa kazi na hatua mahususi kwa kufuatilia utekelezaji wa wakala. Kwa mfano, wakala anayechukua sekunde 20 kufanya miito yote ya modeli anaweza kuharakishwa kwa kutumia modeli ya kasi zaidi au kwa kufanya miito ya modeli kwa wakati mmoja.

**Gharama:** Gharama ya kila utekelezaji wa wakala ni kiasi gani? Mawakala wa AI hutegemea miito ya LLM inayotozwa kwa kila tokeni au API za nje. Matumizi ya mara kwa mara ya zana au vidokezo vingi yanaweza kuongeza gharama haraka. Kwa mfano, ikiwa wakala anaita LLM mara tano ili kuboresha ubora kwa kiasi kidogo, unapaswa kutathmini kama gharama hiyo ina thamani au kama unaweza kupunguza idadi ya miito au kutumia modeli ya gharama nafuu. Ufuatiliaji wa wakati halisi pia unaweza kusaidia kutambua ongezeko lisilotarajiwa (kwa mfano, hitilafu zinazosababisha mizunguko mingi ya API isiyohitajika).

**Hitilafu za Maombi:** Wakala alishindwa kushughulikia maombi mangapi? Hii inaweza kujumuisha hitilafu za API au miito ya zana iliyoshindwa. Ili kuufanya wakala wako ustahimili zaidi hali hizi katika mazingira ya uzalishaji, unaweza kuweka njia mbadala au ujaribu tena. Kwa mfano, ikiwa mtoa huduma wa LLM A hayupo, unabadilisha na kutumia mtoa huduma wa LLM B kama mbadala.

**Mrejesho wa Mtumiaji:** Kukusanya tathmini za moja kwa moja kutoka kwa watumiaji hutoa maarifa muhimu. Hii inaweza kujumuisha ukadiriaji wa wazi (👍kupenda/👎kutopenda, ⭐nyota 1–5) au maoni ya maandishi. Mrejesho hasi unaojirudia unapaswa kukuarifu, kwani ni ishara kwamba wakala hafanyi kazi kama ilivyotarajiwa. 

**Mrejesho Usio wa Moja kwa Moja wa Mtumiaji:** Tabia za watumiaji hutoa mrejesho usio wa moja kwa moja hata bila ukadiriaji wa wazi. Hii inaweza kujumuisha kubadilisha swali mara moja, kuuliza maswali yale yale tena au kubofya kitufe cha kujaribu tena. Kwa mfano, ukiona watumiaji wanauliza swali lilelile mara kwa mara, hiyo ni ishara kwamba wakala hafanyi kazi kama ilivyotarajiwa.

**Usahihi:** Wakala hutoa matokeo sahihi au yanayofaa mara ngapi? Ufafanuzi wa usahihi hutofautiana (kwa mfano, usahihi wa utatuzi wa matatizo, usahihi wa kupata taarifa, kuridhika kwa mtumiaji). Hatua ya kwanza ni kufafanua mafanikio ya wakala wako yanaonekanaje. Unaweza kufuatilia usahihi kupitia ukaguzi wa kiotomatiki, alama za tathmini au lebo za kukamilika kwa kazi. Kwa mfano, kuweka lebo za mifuatano ya ufuatiliaji kuwa “imefanikiwa” au “imeshindwa”. 

**Vipimo vya Tathmini ya Kiotomatiki:** Unaweza pia kuweka tathmini za kiotomatiki. Kwa mfano, unaweza kutumia LLM kupima matokeo ya wakala, kama vile kama yana manufaa na ni sahihi au la. Pia kuna maktaba kadhaa huria zinazokusaidia kupima vipengele mbalimbali vya wakala. Kwa mfano, [RAGAS](https://docs.ragas.io/) kwa mawakala wa RAG au [LLM Guard](https://github.com/protectai/llm-guard) ili kugundua lugha hatari au kudungwa kwa vidokezo. 

Katika matumizi halisi, mchanganyiko wa vipimo hivi hutoa ufuatiliaji bora zaidi wa hali ya wakala wa AI. Katika sura hii [daftari la mfano](./code_samples/10-expense_claim-demo.ipynb), tutakuonyesha jinsi vipimo hivi vinavyoonekana katika mifano halisi, lakini kwanza tutajifunza mtiririko wa kawaida wa tathmini unavyokuwa.

## Ongeza Ufuatiliaji kwa Wakala Wako

Ili kukusanya data ya ufuatiliaji wa mifuatano, utahitaji kuongeza ufuatiliaji kwenye msimbo wako. Lengo ni kuweka msimbo wa wakala ili utoe mifuatano ya ufuatiliaji na vipimo vinavyoweza kunaswa, kuchakatwa na kuonyeshwa kwa taswira na jukwaa la ufuatiliaji.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) imekuwa kiwango cha sekta cha ufuatiliaji wa LLM. Hutoa seti ya API, SDK na zana za kuzalisha, kukusanya na kusafirisha data ya telemetry. 

Kuna maktaba nyingi za kuongeza ufuatiliaji ambazo hufunga mifumo iliyopo ya mawakala na kurahisisha kusafirisha vipindi vya OpenTelemetry kwenda kwenye zana ya ufuatiliaji. Microsoft Agent Framework ina muunganisho wa OpenTelemetry uliojengewa ndani. Hapa chini kuna mfano wa kuongeza ufuatiliaji kwa wakala wa MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Daftari la [mfano](./code_samples/10-expense_claim-demo.ipynb) katika sura hii litaonyesha jinsi ya kuongeza ufuatiliaji kwa wakala wako wa MAF.

**Uundaji wa Vipindi kwa Mkono:** Ingawa maktaba za kuongeza ufuatiliaji hutoa msingi mzuri, mara nyingi kuna hali zinazohitaji maelezo zaidi au maalum. Unaweza kuunda vipindi kwa mkono ili kuongeza mantiki maalum ya programu. Muhimu zaidi, vinaweza kuongezea vipindi vilivyoundwa kiotomatiki au kwa mkono sifa maalum (zinazojulikana pia kama lebo au metadata). Sifa hizi zinaweza kujumuisha data mahususi ya biashara, hesabu za kati au muktadha wowote unaoweza kusaidia katika utatuzi wa hitilafu au uchanganuzi, kama vile `user_id`, `session_id`, au `model_version`.

Mfano wa kuunda mifuatano ya ufuatiliaji na vipindi kwa mkono kwa kutumia [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Tathmini ya Wakala

Ufuatiliaji hutupatia vipimo, lakini tathmini ni mchakato wa kuchanganua data hiyo (na kufanya majaribio) ili kubaini utendaji wa wakala wa AI na jinsi unavyoweza kuboreshwa. Kwa maneno mengine, baada ya kuwa na mifuatano ya ufuatiliaji na vipimo hivyo, unavitumiaje kutathmini wakala na kufanya maamuzi? 

Tathmini ya mara kwa mara ni muhimu kwa sababu mawakala wa AI mara nyingi hawatoi matokeo yale yale kila wakati na wanaweza kubadilika (kutokana na masasisho au mabadiliko ya tabia ya modeli) — bila tathmini, hutajua kama “wakala wako mahiri” anafanya kazi yake vizuri au kama utendaji wake umerudi nyuma.

Kuna makundi mawili ya tathmini za mawakala wa AI: **tathmini ya mtandaoni** na **tathmini ya nje ya mtandao**. Yote yana thamani na yanakamilishana. Kwa kawaida tunaanza na tathmini ya nje ya mtandao, kwa kuwa hii ndiyo hatua ya chini kabisa inayohitajika kabla ya kuweka wakala wowote kwenye mazingira ya uzalishaji.

### Tathmini ya Nje ya Mtandao

![Vipengee vya seti ya data katika Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Hii inahusisha kutathmini wakala katika mazingira yanayodhibitiwa, kwa kawaida kwa kutumia seti za data za majaribio badala ya maswali halisi ya watumiaji. Unatumia seti za data zilizochaguliwa ambapo unajua matokeo yanayotarajiwa au tabia sahihi, kisha unaendesha wakala wako kwa kutumia data hizo. 

Kwa mfano, ikiwa umeunda wakala wa kutatua matatizo ya hesabu yaliyoelezwa kwa maneno, unaweza kuwa na [seti ya data ya majaribio](https://huggingface.co/datasets/openai/gsm8k) yenye matatizo 100 yenye majibu yanayojulikana. Tathmini ya nje ya mtandao mara nyingi hufanywa wakati wa uendelezaji (na inaweza kuwa sehemu ya/mifumo ya CI/CD) ili kukagua maboresho au kuzuia kurudi nyuma kwa utendaji. Faida yake ni kwamba **inaweza kurudiwa na unaweza kupata vipimo wazi vya usahihi kwa kuwa una majibu sahihi ya marejeo**. Unaweza pia kuiga maswali ya watumiaji na kupima majibu ya wakala dhidi ya majibu bora, au kutumia vipimo vya kiotomatiki vilivyoelezwa hapo juu. 

Changamoto kuu ya tathmini ya nje ya mtandao ni kuhakikisha seti yako ya data ya majaribio inajumuisha hali mbalimbali na inaendelea kuwa muhimu — wakala anaweza kufanya vizuri kwenye seti maalum ya majaribio lakini akakutana na maswali tofauti kabisa katika mazingira ya uzalishaji. Kwa hiyo, unapaswa kusasisha seti za majaribio kwa mifano mipya ya hali za kipekee na mifano inayoakisi hali halisi. Ni muhimu kuchanganya visa vichache vya “jaribio la haraka” na seti kubwa zaidi za tathmini: seti ndogo kwa ukaguzi wa haraka na kubwa zaidi kwa vipimo vipana vya utendaji.

### Tathmini ya Mtandaoni 

![Muhtasari wa vipimo vya ufuatiliaji](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Hii ni tathmini ya wakala katika mazingira halisi ya matumizi, yaani, wakati wa matumizi halisi katika mazingira ya uzalishaji. Tathmini ya mtandaoni inahusisha kufuatilia utendaji wa wakala katika mwingiliano halisi wa watumiaji na kuchanganua matokeo mfululizo. 

Kwa mfano, unaweza kufuatilia viwango vya mafanikio, alama za kuridhika kwa watumiaji au vipimo vingine kwenye trafiki ya moja kwa moja. Faida ya tathmini ya mtandaoni ni kwamba **hubaini mambo ambayo huenda hukuyatarajia katika mazingira ya maabara** — unaweza kuona mabadiliko ya modeli kadiri muda unavyopita (ikiwa ufanisi wa wakala unapungua kadiri mifumo ya ingizo inavyobadilika) na kugundua maswali au hali zisizotarajiwa ambazo hazikuwapo kwenye data yako ya majaribio. Hutoa picha halisi ya jinsi wakala anavyotenda katika matumizi ya ulimwengu halisi. 

Tathmini ya mtandaoni mara nyingi huhusisha kukusanya mrejesho wa moja kwa moja na usio wa moja kwa moja kutoka kwa watumiaji, kama ilivyojadiliwa, na huenda pia kuendesha majaribio ya kivuli au majaribio ya/A/B (ambapo toleo jipya la wakala huendeshwa sambamba na la zamani ili kulinganisha matokeo). Changamoto ni kwamba kupata lebo au alama za kuaminika kwa mwingiliano wa moja kwa moja kunaweza kuwa kugumu — huenda ukategemea mrejesho wa watumiaji au vipimo vya hatua zinazofuata (kama vile iwapo mtumiaji alibofya matokeo). 

### Kuchanganya Tathmini Hizi Mbili

Tathmini za mtandaoni na nje ya mtandao hazitengani; zinakamilishana sana. Maarifa yanayotokana na ufuatiliaji wa mtandaoni (kwa mfano, aina mpya za maswali ya watumiaji ambayo wakala anayashughulikia vibaya) yanaweza kutumiwa kuongeza na kuboresha seti za data za majaribio ya nje ya mtandao. Kinyume chake, mawakala wanaofanya vizuri kwenye majaribio ya nje ya mtandao wanaweza kuwekwa kwenye uzalishaji na kufuatiliwa mtandaoni kwa uhakika zaidi. 

Kwa kweli, timu nyingi huanzisha mzunguko huu: 

_tathmini nje ya mtandao -> weka kwenye uzalishaji -> fuatilia mtandaoni -> kusanya visa vipya vya kushindwa -> ongeza kwenye seti ya data ya nje ya mtandao -> boresha wakala -> rudia_.

## Matatizo ya Kawaida

Unapoweka mawakala wa AI kwenye mazingira ya uzalishaji, unaweza kukutana na changamoto mbalimbali. Haya ni baadhi ya matatizo ya kawaida na suluhisho zinazoweza kutumika:

| **Tatizo**    | **Suluhisho Linalowezekana**   |
| ------------- | ------------------ |
| Wakala wa AI hafanyi kazi kwa uthabiti | - Boresha kidokezo kinachotolewa kwa Wakala wa AI; fafanua malengo kwa uwazi.<br>- Tambua maeneo ambayo kugawa kazi katika vijukumu na kuvishughulikia kwa kutumia mawakala wengi kunaweza kusaidia. |
| Wakala wa AI anaingia kwenye mizunguko isiyoisha  | - Hakikisha unaweka masharti yaliyo wazi ya kusitisha ili Wakala ajue wakati wa kusimamisha mchakato.<br>- Kwa kazi changamano zinazohitaji kufikiri na kupanga, tumia modeli kubwa zaidi iliyobobea katika kazi za kufikiri. |
| Miito ya zana ya Wakala wa AI haifanyi kazi vizuri   | - Jaribu na uthibitishe matokeo ya zana nje ya mfumo wa wakala.<br>- Boresha vigezo vilivyofafanuliwa, vidokezo na majina ya zana.  |
| Mfumo wa Mawakala Wengi haufanyi kazi kwa uthabiti | - Boresha vidokezo vinavyopewa kila wakala ili kuhakikisha ni mahususi na vinatofautiana kati ya mawakala.<br>- Jenga mfumo wa ngazi kwa kutumia wakala wa “uelekezaji” au mdhibiti ili kubaini ni wakala yupi anayefaa. |

Mengi ya matatizo haya yanaweza kutambuliwa kwa ufanisi zaidi ikiwa ufuatiliaji umewekwa. Mifuatano ya ufuatiliaji na vipimo tulivyojadili awali husaidia kubaini mahali hasa matatizo yanapotokea katika mtiririko wa kazi wa wakala, na kufanya utatuzi wa hitilafu na uboreshaji kuwa na ufanisi zaidi.

## Kudhibiti Gharama

Hizi ni baadhi ya mbinu za kudhibiti gharama za kuweka mawakala wa AI kwenye mazingira ya uzalishaji:

**Kutumia Miundo Midogo:** Miundo Midogo ya Lugha (SLMs) zinaweza kufanya vizuri katika baadhi ya matumizi ya mawakala na zitapunguza gharama kwa kiasi kikubwa. Kama ilivyotajwa awali, kujenga mfumo wa tathmini ili kubaini na kulinganisha utendaji dhidi ya miundo mikubwa ndiyo njia bora ya kuelewa jinsi SLM itakavyofanya kazi katika matumizi yako. Fikiria kutumia SLM kwa kazi rahisi zaidi kama vile uainishaji wa nia au utoaji wa vigezo, huku ukihifadhi miundo mikubwa kwa ajili ya hoja changamano.

**Kutumia Muundo wa Kielekezaji:** Mkakati unaofanana ni kutumia miundo ya aina na ukubwa mbalimbali. Unaweza kutumia LLM/SLM au function isiyo na seva kuelekeza maombi kulingana na ugumu wake kwa miundo inayofaa zaidi. Hii pia itasaidia kupunguza gharama huku ikihakikisha utendaji mzuri katika kazi zinazofaa. Kwa mfano, elekeza maswali rahisi kwa miundo midogo na ya haraka, na utumie miundo mikubwa ya gharama kubwa kwa kazi za hoja changamano pekee.

**Kuweka Majibu kwenye Akiba:** Kubaini maombi na kazi zinazojirudia na kutoa majibu kabla hayajapitia mfumo wako wa mawakala ni njia nzuri ya kupunguza idadi ya maombi yanayofanana. Unaweza hata kutekeleza mtiririko wa kazi ili kubaini jinsi ombi linavyofanana na maombi yaliyohifadhiwa kwenye akiba yako kwa kutumia miundo msingi zaidi ya AI. Mkakati huu unaweza kupunguza gharama kwa kiasi kikubwa kwa maswali yanayoulizwa mara kwa mara au mitiririko ya kawaida ya kazi.

## Hebu tuone jinsi hili linavyofanya kazi kwa vitendo

Ili kuendesha [daftari la tathmini la Foundry](./code_samples/10-python-agent-framework.ipynb), kamilisha [usanidi wa kozi](../00-course-setup/README.md#verify-your-setup). Kifaa chake cha tathmini hutumia uwekaji wa modeli uleule na hakihitaji huduma ya nje ya telemetry.

Katika [daftari la mfano la sehemu hii](./code_samples/10-expense_claim-demo.ipynb), tutaona mifano ya jinsi tunavyoweza kutumia zana za uangalizi kufuatilia na kutathmini wakala wetu.


### Una Maswali Zaidi kuhusu Mawakala wa AI Katika Mazingira ya Uzalishaji?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Uko Tayari Kuzindua?

Sasa unajua jinsi ya kufuatilia wakala kwa kutumia traces, spans na metrics, na jinsi ya kumtathmini nje ya mtandao na mtandaoni. Mawazo haya yanajengana katika masomo yanayofuata, ikiwemo Somo la 16 kuhusu deployment kwa kiwango kikubwa. Kwa kozi tofauti ya kuanzia mwanzo hadi mwisho inayoweka pamoja mbinu za uzalishaji kwa wakala mmoja, angalia:

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** imeundwa kufuatwa kwa mpangilio, kwa kutumia mfano mmoja: wakala wa **Developer Onboarding**. Inampitisha wakala huyo katika mzunguko wake wote wa maisha:

- **Ubunifu**, kisha **ujenzi** kwa kutumia Microsoft Agent Framework.
- **Tathmini** katika Microsoft Foundry, kwa kutumia mawazo ya tathmini ya nje ya mtandao na mtandaoni kutoka katika somo hili.
- **Peleka** kama wakala mwenyeji na umtayarishe kwa uzalishaji: utawala, kumbukumbu, kisanduku cha zana kupitia MCP, na A2A.

Ingawa kozi hii inatambulisha dhana za uzalishaji katika masomo mengi, Zero To Production huzikusanya pamoja katika safari ya kuanzia mwanzo hadi mwisho kwa kutumia wakala mmoja.

## Somo Lililotangulia

[Muundo wa Ubunifu wa Metacognition](../09-metacognition/README.md)

## Somo Linalofuata

[Itifaki za Mawakala](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->