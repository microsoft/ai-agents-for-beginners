---
name: local-ai-agents
license: MIT
---
# Kuunda Maajenti ya AI wa Ndani kwa kutumia Foundry Local na Qwen

> Ujuzi wa msaidizi kwa [Somo la 17 – Kuunda Maajenti ya AI wa Ndani](../../../17-creating-local-ai-agents/README.md).
> Tumia kusaidia mwanafunzi kujenga ajenti anayefikiria, kuitisha zana, na kutafuta
> nyaraka kabisa kwenye mashine yao wenyewe — hakuna utabiri wa wingu. Weka kila
> mapendekezo kwa msingi wa maudhui ya somo na daftari linaloweza kuendeshwa.

## Vichocheo

Washa ujuzi huu wakati mwanafunzi anapotaka:
- Kuendesha ajenti **kabisa kwenye kifaa** kwa sababu za faragha, gharama, au kutokuwa mtandaoni.
- Hudumia mfano ndani kwa kutumia **Foundry Local** na kuunganishwa kupitia sehemu ya OpenAI inayolingana.
- Tumia mfano wa **Qwen unaoitisha kazi** kuendesha miito thabiti ya zana za ndani.
- Ongeza **RAG ya ndani** (Chroma) au **seva ya MCP ya ndani**.
- Buni mkakati wa routing **mchanganyiko** wa ndani/wingu.

## Mfano wa msingi wa akili

SLM huuziana upana kwa ajili ya faragha, gharama, na uendeshaji wa kutokuwa mtandaoni. Mkakati unaoshinda:
**mruhusu SLM kuamua na ruhusu zana zifanye kazi ngumu.** The
mfano hauitaji *kujua* msimbo wa chanzo — unahitaji kujua wakati wa kuita
`read_file` na `search_docs`. Hiyo hufanya kazi kwa nguvu ya SLM (maamuzi yaliyopimwa
kama uchaguzi wa zana) na kuondoa udhaifu wake (maarifa makubwa, hoja ndefu za marudio mengi).


## Kwa nini vipande hivi maalum

- **Foundry Local** inaonyesha **kiunganishi cha HTTP kinacholingana na OpenAI**, kwa hivyo msimbo wa wakala wa wingu huhamishwa kwa kubadilisha tu `base_url` (na kutumia ufunguo wa API wa sehemu ya eneo la karibu). Pia huchagua kwa moja kwa moja ujenzi bora zaidi (CPU/GPU/NPU) kwa mashine.
- Mifano ya **Qwen** imefunzwa kwa ajili ya kuita kazi na kutoa maombi ya zana yaliyoandikwa vizuri kila mara — hii ndiyo inayoifanya mfano wa *chat* wa eneo la karibu kuwa *wakala* wa eneo la karibu.
- **Chroma** hufanya kazi ndani ya mchakato na kuhifadhi vector kwenye diski, hivyo mchakato wote wa RAG (weka → hifadhi → lipua → tata) unabaki kuwa wa eneo la karibu.
- **MCP** ni usafirishaji, si huduma ya wingu: seva ya MCP inaweza kuendeshwa kwa karibu kupitia `stdio`.

## Mambo muhimu ya kuanzisha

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

~8 GB RAM ni kiwango cha chini halisi; GPU/NPU husaidia lakini haijalishi.

## Mifumo muhimu ya kuiga

Elekeza mwanafunzi kwenye daftari
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Zana zilizotengwa**: kila zana ya faili hutatua njia na kukataa chochote nje ya mizizi moja ya mradi — hata kwa karibu, zana hufanya kazi kwa ruhusa za mtumiaji.
- **Mzunguko wa kuita zana**: sajili zana na muundo wa zana wa OpenAI, fanya kazi za zana zilizoombwa kwa karibu, rudisha matokeo, rudia hadi jibu la mwisho.
- **RAG ya karibu**: ongeza hati katika mkusanyiko wa Chroma; `search_docs` hurejesha vipande vya juu-k.
- **MCP ya karibu**: ungana na seva ya karibu kupitia `stdio`; elekeza kwenye saraka ya mradi na thibitisha matokeo yake.

## Usanifu mchanganyiko (eneo la karibu kama mojawapo ya mifano)

| Hali | Ambapo inaendeshwa |
|-----------|---------------|
| Data nyeti / isiyo mtandaoni | SLM ya karibu |
| Kazi rahisi, iliyopimwa | SLM ya karibu (cheap, fast) |
| Hoja ngumu ya marudio mengi juu ya data isiyo nyeti | Mfano wa wingu |
| Tukio la kutokea kwa hitilafu kwenye wingu | SLM ya karibu (kuharibika kwa heshima) |

Hii inaakisi wazo la kuongoza modeli kutoka Somo la 16, na sehemu ya kazi kama moja
ya njia. Pendelea miundo inayorejea eneo la karibu ili wakala aendelee kuwa na
ubora duni kuliko kushindwa kabisa.

## Mipaka kwa msaidizi

- Hifadhi kila operesheni ya faili/zana ikiwa ndani ya saraka iliyotengwa kwa mradi.
- Usitume msimbo au data kwenda kwenye wingu wakati lengo lililotajwa la mwanafunzi ni faragha/isiyo mtandaoni — hifadhi mchakato mzima eneo la karibu.
- Weka matarajio halisi kwa ubora wa SLM; tegemea zana na RAG kuliko maarifa yaliyohifadhiwa ya mfano.
- Kumbuka kuwa Somo la 17 halina **kiunganishi cha Majibu ya Foundry**, hivyo jaribio la moshi la wingu halihitaji kutekelezwa — thibitisha kwa kuendesha daftari kwa karibu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->