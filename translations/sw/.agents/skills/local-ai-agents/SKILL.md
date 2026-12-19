---
name: local-ai-agents
license: MIT
---
# Kuunda Mawakala wa AI wa Ndani kwa Foundry Local na Qwen

> Ujuzi saidizi wa [Somo la 17 – Kuunda Mawakala wa AI wa Ndani](../../../17-creating-local-ai-agents/README.md).
> Tumia kusaidia mwanafunzi kujenga wakala unaofikiri, unaotumia zana, na kutafuta
> nyaraka kwenye mashine yake pekee — bila makisio ya modeli ya wingu. Weka kila
> pendekezo kwenye maudhui ya somo na daftari linaloweza kuendeshwa.

## Vichochezi

Washa ujuzi huu mwanafunzi anapotaka:
- Kuendesha wakala **kwenye kifaa chenyewe** kwa sababu za faragha, gharama au matumizi bila mtandao.
- Kutoa modeli ndani ya kifaa kwa kutumia **Foundry Local** na kuunganisha kupitia kituo cha mwisho kinachoendana na OpenAI.
- Kutumia modeli ya **Qwen ya kuita vitendaji** ili kuwezesha miito ya zana ya ndani inayotegemeka.
- Kuongeza **RAG ya ndani** (ya Chroma) au **seva ya ndani ya MCP**.
- Kubuni mkakati wa uelekezaji **mseto** wa ndani/na wa wingu.

## Mfano mkuu wa kiakili

SLM hubadilisha upana wa uwezo kwa faragha, gharama nafuu na utendaji bila mtandao. Mkakati unaofaa
ni: **iache SLM iratibu na zana zifanye kazi nzito.** Modeli
haihitaji *kujua* msimbo wote — inahitaji kujua wakati wa kuita
`read_file` na `search_docs`. Hilo linatumia vizuri uwezo wa SLM wa kufanya maamuzi yenye mipaka (yenye upeo maalum
kama vile kuchagua zana) na kuepuka udhaifu wake wa (maarifa mapana na hoja ndefu za hatua nyingi
.).

## Kwa nini vipengele hivi mahususi

- **Foundry Local** hutoa **kituo cha mwisho cha HTTP kinachoendana na OpenAI**, ili msimbo wa wakala wa wingu uweze kutumiwa kwa kubadilisha tu `base_url` (na kutumia ufunguo wa API wa ndani wa majaribio). Pia huchagua kiotomatiki muundo bora wa ujenzi (CPU/GPU/NPU) kwa mashine hiyo.
- **Modeli za Qwen** hufunzwa kwa ajili ya kuita vitendaji na hutoa miito ya zana iliyoundwa vizuri kwa uthabiti — hili ndilo linalogeuza modeli ya ndani ya *mazungumzo* kuwa wakala wa ndani wa *kiwakala*.
- **Chroma** huendeshwa ndani ya mchakato na kuhifadhi vekta kwenye diski, kwa hiyo mchakato mzima wa RAG (kupachika → kuhifadhi → kupata → kufikiri) hubaki ndani ya kifaa.
- **MCP** ni njia ya mawasiliano, si huduma ya wingu: seva ya MCP inaweza kuendeshwa ndani ya kifaa kupitia `stdio`.

## Mambo muhimu ya usanidi

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~GB 8 za RAM ni kiwango cha chini kinachowezekana; GPU/au NPU husaidia lakini haihitajiki.

## Miundo muhimu ya kuiga

Mwelekeze mwanafunzi kwenye daftari
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Zana zilizowekewa sandbox**: kila zana ya faili hutatua njia za faili na kukataa chochote kilicho nje ya mzizi mmoja wa mradi — hata ikiwa inatumika ndani ya kifaa, zana huendeshwa kwa ruhusa za mtumiaji.
- **Mzunguko wa kuita zana**: sajili zana kwa kutumia taratibu za zana za OpenAI, endesha zana zilizoombwa ndani ya kifaa, rudisha matokeo, kisha rudia hadi jibu la mwisho lipatikane.
- **RAG ya ndani**: ongeza au sasisha hati kwenye mkusanyiko wa Chroma; `search_docs` hurejesha vipande k bora zaidi.
- **MCP ya ndani**: unganisha kwenye seva ya ndani kupitia `stdio`; iweke kwenye saraka ya mradi na uthibitishe matokeo yake.

## Uelekezaji mseto (ya ndani ikiwa mojawapo ya modeli)

| Hali | Huendeshwa wapi |
|-----------|---------------|
| Data nyeti / bila mtandao | SLM ya ndani |
| Kazi rahisi yenye mipaka | SLM ya ndani (nafuu, ya haraka) |
| Hoja ngumu za hatua nyingi kuhusu data isiyo nyeti | Modeli ya wingu |
| Wingu likikosekana | SLM ya ndani (kudorora kwa utendaji kwa njia inayokubalika) |

Hii inafanana na wazo la kuelekeza modeli kutoka Somo la 16, huku kituo cha kazi kikiwa mojawapo
ya njia. Pendelea miundo inayorejea kwenye modeli ya ndani ili wakala apungue
ubora badala ya kushindwa kabisa.

## Vizuizi vya usalama kwa msaidizi

- Weka kila zana ya/uendeshaji wa faili kwenye saraka ya mradi iliyowekewa sandbox.
- Usitume msimbo au data kwenye wingu ikiwa lengo lililotajwa na mwanafunzi ni faragha/au matumizi bila mtandao — weka mchakato mzima ndani ya kifaa.
- Weka matarajio halisi kuhusu ubora wa SLM; tegemea zana na RAG badala ya maarifa yaliyokaririwa na modeli.
- Kumbuka kuwa Somo la 17 halina **mwisho** wa Foundry Responses, kwa hiyo hatua ya majaribio ya wingu haitumiki — thibitisha kwa kuendesha daftari ndani ya kifaa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->