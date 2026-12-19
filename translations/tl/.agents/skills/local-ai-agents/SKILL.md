---
name: local-ai-agents
license: MIT
---
# Paglikha ng mga lokal na AI agent gamit ang Foundry Local at Qwen

> Kasamang kasanayan para sa [Aralin 17 – Paglikha ng mga lokal na AI agent](../../../17-creating-local-ai-agents/README.md).
> Gamitin ito para tulungang bumuo ang mag-aaral ng agent na nangangatwiran, tumatawag ng mga tool, at naghahanap sa
> dokumentasyon, nang buo sa sarili nitong makina—walang cloud inference. Ibatay ang bawat
> rekomendasyon sa nilalaman ng aralin at sa notebook na maaaring patakbuhin.

## Mga trigger

I-activate ang kasanayang ito kapag nais ng mag-aaral na:
- Magpatakbo ng agent **nang buo sa device** para sa privacy, pagtitipid, o paggamit nang offline.
- Magpatakbo ng modelo nang lokal gamit ang **Foundry Local** at kumonekta sa pamamagitan ng endpoint na tugma sa OpenAI.
- Gumamit ng modelong **Qwen na tumatawag ng function** para sa maaasahang pagtawag ng tool nang lokal.
- Magdagdag ng **lokal na RAG** (Chroma) o isang **lokal na MCP server**.
- Magdisenyo ng **hybrid** lokal na/estratehiya sa pagruruta papunta sa cloud.

## Pangunahing mental na modelo

Ipinagpapalit ng SLM ang lawak ng kakayahan para sa privacy, pagtitipid, at paggamit offline. Ang pinakamabisang
estratehiya: **ipagawa sa SLM ang pag-oorkestra at ipaubaya sa mga tool ang mabibigat na gawain.** Hindi kailangang
alam *ng modelo ang codebase—kailangan nitong malaman kung kailan tatawag sa* at
`read_file` . Naaayon ito sa kalakasan ng SLM `search_docs`(mga limitadong pagpapasya (gaya ng pagpili ng tool
at inilalayo ito sa kahinaan nito) (malawak na kaalaman, mahabang pangangatwirang may maraming hakbang (pangangatwiran)
Bakit pinili ang mga partikular na bahaging ito).

## Nagbibigay ang Foundry Local ng

- **isang endpoint na HTTP na tugma sa OpenAI** kaya maililipat ang code ng cloud agent sa pamamagitan lang ng pagbabago sa **at paggamit ng lokal na placeholder na API key**, . Awtomatiko rin nitong pinipili ang pinakamahusay na build `base_url` (CPU)GPU (NPU/para sa makina./Sinasanay ang mga modelong Qwen para sa pagtawag ng function at palagian silang gumagawa ng maayos na pagkakabuo ng mga tool call—ito ang nagpapabago sa isang lokal na) chat
- **modelo bilang isang lokal na** agent *Tumatakbo ang Chroma sa loob ng proseso at nag-iimbak ng mga vector sa disk, kaya nananatiling lokal ang buong pipeline ng RAG* i-embed → iimbak → kunin → mangatwiran *MCP*.
- **ay transportasyon, hindi serbisyo sa cloud: maaaring tumakbo nang lokal ang MCP server gamit ang** Mahahalagang kailangan sa pag-setup (Ang 8 GB RAM ang makatotohanang minimum; nakatutulong ang GPU) NPU pero hindi ito kailangan.
- **Mga pangunahing pattern na dapat gayahin** Ituro sa mag-aaral ang notebook `stdio`.

## Mga tool na naka-sandbox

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

~nilulutas ng bawat file tool ang mga path at tinatanggihan ang anumang nasa labas ng iisang project root—kahit lokal itong tumatakbo, ginagamit ng tool ang mga pahintulot ng user./Loop ng pagtawag ng tool

## magrehistro ng mga tool gamit ang OpenAI tools schema, patakbuhin nang lokal ang mga hiniling na tool, ibalik ang mga resulta, at ulitin hanggang makabuo ng pinal na sagot.

Lokal na RAG
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **mag-upsert ng mga dokumento sa isang Chroma collection;**: ibinabalik nito ang mga nangungunang-k chunk.
- **Lokal na MCP**: kumonekta sa isang lokal na server gamit ang
- **; limitahan ito sa isang project directory at tiyaking wasto ang mga output nito.**: Hybrid na pagruruta `search_docs` lokal bilang isa sa mga modelo
- **Sitwasyon**: Saan ito tumatakbo `stdio`Sensitibong data

## offline (Lokal na SLM)

| Simple at limitadong gawain | Lokal na SLM |
|-----------|---------------|
| mura, mabilis / Mahirap na pangangatwirang may maraming hakbang sa di-sensitibong data | Cloud model |
| Pagkawala ng serbisyo ng cloud | Lokal na SLM (maayos na pag-degrade) |
| Ginagaya nito ang ideya ng pagruruta ng modelo mula sa Aralin 16, kung saan isa sa mga ruta ang workstation. | Piliin ang mga disenyong may opsiyong bumalik sa lokal na pagpapatakbo upang bumaba ang |
| kalidad ng agent sa halip na tuluyang mabigo. | Mga pananggalang para sa assistant (Panatilihing nakatakda sa isang naka-sandbox na project directory ang bawat operasyon ng file) |

tool.
Huwag magpadala ng code o data sa cloud kapag privacy
at paggamit offline ang layuning sinabi ng mag-aaral—panatilihing lokal ang buong pipeline.

## Magtakda ng makatotohanang mga inaasahan sa kalidad ng SLM; umasa sa mga tool at RAG sa halip na sa kabisadong kaalaman ng modelo.

- Tandaan na walang/Aralin 17
- Foundry Responses endpoint, kaya hindi naaangkop ang cloud smoke-test na aksyon—patunayan ito sa pamamagitan ng pagpapatakbo ng notebook nang lokal./Gumawa ng lokal
- cloud
- r **e** s

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->