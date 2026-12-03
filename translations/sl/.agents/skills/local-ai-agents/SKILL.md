---
name: local-ai-agents
license: MIT
---
# Ustvarjanje lokalnih AI agentov s Foundry Local in Qwen

> Spremljevalna veščina za [Lekcija 17 – Ustvarjanje lokalnih AI agentov](../../../17-creating-local-ai-agents/README.md).
> Uporabite jo za pomoč učencu pri ustvarjanju agenta, ki samostojno sklepa, kliče orodja in išče
> dokumentacijo povsem na svojem računalniku — brez oblačnega sklepanja. Vsak
> nasvet temelji na vsebini lekcije in na zagonljivem zvezku.

## Sprožilci

Aktivirajte to veščino, ko učenec želi:
- Zažene agenta **popolnoma na napravi** zaradi zasebnosti, stroškov ali delovanja brez povezave.
- Storiti model lokalno z **Foundry Local** in se povezati prek OpenAI združljivega vmesnika.
- Uporabiti model **Qwen za klic funkcij**, ki omogoča zanesljive lokalne klice orodij.
- Dodati **lokalni RAG** (Chroma) ali **lokalni MCP strežnik**.
- Oblikovati **hibridno** strategijo usmerjanja med lokalnim in oblačnim delom.

## Osnovni miselni model

SLM žrtvuje širino za zasebnost, stroške in delovanje brez povezave. Uspešna
strategija: **naj SLM usmerja in naj orodja opravijo težko delo.** Model
ne potrebuje, da *pozna* kodo — potrebuje, da ve, kdaj kliče
`read_file` in `search_docs`. To ustreza moči SLM (omejene odločitve
kot je izbira orodja) in ne ustreza njegovim slabostim (splošno znanje, dolgi večstopenjski
sklepi).

## Zakaj ravno ti sestavni deli

- **Foundry Local** izpostavlja **OpenAI združljiv HTTP vmesnik**, zato se koda agenta iz oblaka prenese z le spremembo `base_url` (in uporabo lokalnega začasnega API ključa). Prav tako samodejno izbere najboljšo gradnjo (CPU/GPU/NPU) za napravo.
- **Qwen** modeli so usposobljeni za klicanje funkcij in dosledno pošiljajo dobro oblikovane klice orodij — to je tisto, kar spremeni lokalni *pogovor* model v lokalnega *agenta*.
- **Chroma** deluje v procesu in shranjuje vektorje na disku, tako da celotna RAG veriga (vstavljanje → shranjevanje → iskanje → sklepanje) ostane lokalna.
- **MCP** je transport, ne oblačna storitev: MCP strežnik lahko teče lokalno prek `stdio`.

## Osnovna nastavitev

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

~8 GB RAM je realističen minimum; GPU/NPU pomaga, vendar ni obvezno.

## Ključni vzorci za ponovitev

Usmerite učenca na zvezek
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Orodja v peskovniku**: vsako datotečno orodje razrešuje poti in zavrača karkoli zunaj enega samega korenskega projekta — tudi lokalno orodje deluje z dovoljenji uporabnika.
- **Zanka klicev orodij**: registrirajte orodja v skladu z OpenAI shemo orodij, izvajajte zahtevana orodja lokalno, pošljite rezultate nazaj, ponavljajte do končnega odgovora.
- **Lokalni RAG**: vnesite dokumente v Chroma zbirko; `search_docs` vrne najpomembnejše kose.
- **Lokalni MCP**: povežite se na lokalni strežnik prek `stdio`; omejite ga na projektno mapo in preverite njegove izhode.

## Hibridno usmerjanje (lokalno kot en izmed modelov)

| Situacija | Kje teče |
|-----------|---------------|
| Zaupni podatki / brez povezave | Lokalni SLM |
| Preprosto, omejeno opravilo | Lokalni SLM (ceneje, hitreje) |
| Zahtevni večstopenjski sklepi z nezaupni podatki | Oblačni model |
| Izpad oblaka | Lokalni SLM (variantno upadanje kakovosti) |

To odseva idejo usmerjanja modelov iz Lekcije 16, s tem da je delovna postaja ena
od poti. Prednost dajte oblikam, ki se vračajo na lokalno, tako da agent zaostaja v
kakovosti namesto da bi popolnoma odpovedal.

## Zaščitne meje za asistenta

- Vsako operacijo s datotekami/orodji naj omejuje projektna mapa v peskovniku.
- Ne pošiljajte kode ali podatkov v oblak, kadar je učencu cilj zasebnost/brez povezave — ohranite celotno verigo lokalno.
- Postavite realna pričakovanja glede kakovosti SLM; zanašajte se na orodja in RAG, ne na zapomnjeno znanje modela.
- Upoštevajte, da Lekcija 17 nima **Foundry Responses** vmesnika, zato testiranje v oblaku ne velja — preverite z zagonom zvezka lokalno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->