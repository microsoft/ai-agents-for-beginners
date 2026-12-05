---
name: local-ai-agents
license: MIT
---
# Paglikha ng Lokal na AI Agents gamit ang Foundry Local at Qwen

> Kasangkapang kaakibat para sa [Lesson 17 – Paglikha ng Lokal na AI Agents](../../../17-creating-local-ai-agents/README.md).
> Gamitin ito upang tulungan ang isang nag-aaral na bumuo ng ahente na nagrereason, tumatawag ng mga tool, at naghahanap
> ng dokumentasyon nang ganap sa kanilang sariling makina — walang cloud inference. Ibatay ang bawat
> rekomendasyon sa nilalaman ng lesson at sa runnable notebook.

## Mga Trigger

I-activate ang kasanayang ito kapag ang nag-aaral ay nais:
- Magpatakbo ng ahente **buong-lokal sa device** para sa privacy, gastos, o offline na dahilan.
- Maglingkod ng modelo nang lokal gamit ang **Foundry Local** at kumonekta sa pamamagitan ng OpenAI-compatible endpoint.
- Gumamit ng **Qwen function-calling** na modelo para magpatakbo ng maaasahang local tool calls.
- Magdagdag ng **local RAG** (Chroma) o isang **lokal na MCP server**.
- Magdisenyo ng **hybrid** na lokal/cloud routing strategy.

## Pangunahing mental na modelo

Ang SLM ay nagpapalitan ng lawak para sa privacy, gastos, at offline na operasyon. Ang panalong
estratehiya: **hayaan ang SLM ang mag-orchestrate at hayaang ang mga tool ang pangunahan ang mabibigat na gawain.** Ang
modelo ay hindi kailangang *malaman* ang codebase — kailangan nitong malaman kung kailan tumawag
`read_file` at `search_docs`. Ito ay pumapabor sa lakas ng SLM (mga nakatakdang desisyon
tulad ng pagpili ng tool) at iniiwasan ang kahinaan nito (malawak na kaalaman, mahahabang multi-hop
na pangangatwiran).

## Bakit ang mga partikular na piraso na ito

- **Foundry Local** ay naglalantad ng **OpenAI-compatible HTTP endpoint**, kaya ang code ng cloud agent ay naililipat sa pamamagitan ng pagbabago lamang ng `base_url` (at paggamit ng lokal na placeholder API key). Pinipili rin nito ang pinakamahusay na build (CPU/GPU/NPU) para sa makina.
- Ang mga modelo ng **Qwen** ay sinanay para sa pagtawag ng function at palaging naglalabas ng maayos na mga tawag sa tool — ito ang dahilan kung bakit ang lokal na *chat* model ay nagiging lokal na *agent*.
- Ang **Chroma** ay tumatakbo nang in-process at nag-iimbak ng mga vector sa disk, kaya ang buong RAG pipeline (embed → store → retrieve → reason) ay nananatiling lokal.
- Ang **MCP** ay isang transport, hindi isang cloud service: maaaring tumakbo ang MCP server nang lokal sa ibabaw ng `stdio`.

## Mga mahahalagang setup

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

~8 GB RAM ang isang realistiko minimum; nakatutulong ang GPU/NPU ngunit hindi kinakailangan.

## Mga pangunahing pattern na dapat ulitin

Ituro ang nag-aaral sa notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Sandboxed tools**: bawat file tool ay nireresolba ang mga path at tinatanggihan ang anumang labas sa isang root ng proyekto lamang — kahit na lokal, tumatakbo ang tool sa mga permiso ng gumagamit.
- **Tool-calling loop**: irehistro ang mga tool gamit ang OpenAI tools schema, patakbuhin ang mga hinihinging tools nang lokal, ibalik ang mga resulta, ulitin hanggang sa makuha ang panghuling sagot.
- **Local RAG**: i-upsert ang mga docs sa isang Chroma collection; ang `search_docs` ay nagbabalik ng top-k chunks.
- **Local MCP**: kumonekta sa lokal na server sa ibabaw ng `stdio`; itakda ito sa direktoryo ng proyekto at i-validate ang mga output nito.

## Hybrid routing (lokal bilang isa sa mga modelo)

| Sitwasyon | Saan ito tumatakbo |
|-----------|---------------|
| Sensitibong data / offline | Lokal na SLM |
| Simpleng, saklaw na gawain | Lokal na SLM (murang, mabilis) |
| Mahirap na multi-hop na pangangatwiran sa hindi sensitibong data | Modelo sa cloud |
| Pagka-outage ng cloud | Lokal na SLM (mahinahong pagbaba ng kalidad) |

Tinatayang ginagaya nito ang ideya ng model-routing mula sa Lesson 16, na may workstation bilang isa
sa mga ruta. Mas gusto ang mga disenyo na bumabalik sa lokal upang ang ahente ay bahagyang bumaba sa
kalidad kaysa tuluyang mabigo.

## Mga panangga para sa katulong

- Panatilihin ang bawat operasyon ng file/tool na nasa loob ng sandbox na direktoryo ng proyekto.
- Huwag magpadala ng code o data sa cloud kapag ang layunin ng nag-aaral ay privacy/offline — panatilihing lokal ang buong pipeline.
- Magtakda ng realistiko na mga inaasahan para sa kalidad ng SLM; umasa sa mga tool at RAG kaysa sa na-memorize na kaalaman ng modelo.
- Tandaan na ang Lesson 17 ay **walang** Foundry Responses endpoint, kaya ang cloud smoke-test na aksyon ay hindi naaangkop — i-validate sa pamamagitan ng pagpapatakbo ng notebook nang lokal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->