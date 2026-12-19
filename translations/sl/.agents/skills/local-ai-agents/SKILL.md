---
name: local-ai-agents
license: MIT
description: 'Zgradite lokalno usmerjene AI-agente, ki delujejo v celoti na razvijalski
  delovni postaji z Microsoft Foundry Local in modeli Qwen za klicanje funkcij. Obravnava
  male jezikovne modele (SLM), lokalno končno točko, združljivo z OpenAI, lokalna
  orodja v peskovniku, lokalni RAG s Chroma, lokalne strežnike MCP, hibridno usmerjanje
  med oblakom in lokalnim okoljem ter kompromise glede zasebnosti, stroškov in delovanja
  brez povezave. Temelji na 17. lekciji tečaja AI Agents for Beginners. UPORABITE
  ZA: lokalno izvajanje agenta, agenta brez povezave, agenta v napravi, Foundry Local,
  klicanje funkcij Qwen, lokalno klicanje orodij, lokalni RAG, vektorsko podatkovno
  zbirko Chroma, lokalni strežnik MCP, agenta, ki varuje zasebnost, hibridnega lokalnega
  agenta in agenta v oblaku, agenta z malim jezikovnim modelom, inženirskega pomočnika
  na mojem računalniku. NE UPORABLJAJTE ZA: uvajanje agentov v oblak v velikem obsegu
  (uporabite deploying-scalable-agents / 16. lekcijo), spoznavanje osnovne zasnove
  prvega agenta (1. lekcija), agente, ki gostujejo v storitvi Foundry (oblak), zagotavljanje
  gruč GPU / sklepanja na strani strežnika.'
---
# Ustvarjanje lokalnih agentov umetne inteligence s Foundry Local in Qwen

> Spremljevalna veščina za [Lekcijo 17 – Ustvarjanje lokalnih agentov umetne inteligence](../../../17-creating-local-ai-agents/README.md).
> Uporabite jo za pomoč učencu pri izdelavi agenta, ki sklepa, kliče orodja in išče
> po dokumentaciji povsem na svojem računalniku — brez sklepanja v oblaku. Vsako
> priporočilo utemeljite z vsebino lekcije in izvedljivim zvezkom.

## Sprožilci

To veščino aktivirajte, ko želi učenec:
- zagnati agenta **v celoti v napravi** zaradi zasebnosti, stroškov ali delovanja brez povezave.
- lokalno ponuditi model z **Foundry Local** in se povezati prek končne točke, združljive z OpenAI.
- uporabiti **model Qwen za klicanje funkcij** za zanesljivo izvajanje lokalnih klicev orodij.
- dodati **lokalni RAG** (Chroma) ali **lokalni strežnik MCP**.
- zasnovati **hibridno** lokalno/strategijo usmerjanja v oblak.

## Osnovni miselni model

SLM zamenja širino znanja za zasebnost, nižje stroške in delovanje brez povezave. Zmagovalna
strategija: **naj SLM usmerja izvajanje, orodja pa opravijo zahtevno delo.** Modelu
ni treba *poznati* kodne zbirke — vedeti mora, kdaj poklicati
`read_file` in `search_docs`. To izkorišča prednost SLM-a (omejene odločitve
kot je izbira orodja) in se izogne njegovi šibki točki (širokemu znanju in dolgotrajnemu večstopenjskemu
sklepanju).

## Zakaj prav ti elementi

- **Foundry Local** ponuja **končno točko HTTP, združljivo z OpenAI**, zato se koda za agente v oblaku prenese tako, da spremenite samo `base_url` (in uporabite lokalni nadomestni ključ API). Prav tako samodejno izbere najboljšo različico (CPE/GPE/NPE) za računalnik.
- **Modeli Qwen** so naučeni za klicanje funkcij in dosledno ustvarjajo pravilno oblikovane klice orodij — prav to lokalni *klepetalni* model spremeni v lokalnega *agenta*.
- **Chroma** se izvaja v istem procesu in shranjuje vektorje na disk, zato celoten cevovod RAG (vdelava → shranjevanje → priklic → sklepanje) ostane lokalen.
- **MCP** je transportni protokol, ne storitev v oblaku: strežnik MCP lahko lokalno deluje prek `stdio`.

## Osnove namestitve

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

~8 GB RAM-a je realistični minimum; GPE ali/NPE pomaga, vendar ni nujen.

## Ključni vzorci za ponovitev

Učenca usmerite k zvezku
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Orodja v peskovniku**: vsako datotečno orodje razreši poti in zavrne vse, ki so zunaj enega samega projektnega korenskega imenika — tudi lokalno se orodje izvaja z uporabnikovimi dovoljenji.
- **Zanka klicanja orodij**: registrirajte orodja s shemo orodij OpenAI, lokalno izvedite zahtevana orodja, vrnite rezultate in ponavljajte, dokler ne dobite končnega odgovora.
- **Lokalni RAG**: vstavite ali posodobite dokumente v zbirki Chroma; `search_docs` vrne odlomke z najvišjimi ocenami top-k.
- **Lokalni MCP**: povežite se z lokalnim strežnikom prek `stdio`; omejite ga na projektni imenik in preverite njegove rezultate.

## Hibridno usmerjanje (lokalni model kot eden od modelov)

| Situacija | Kje se izvaja |
|-----------|---------------|
| Občutljivi podatki / brez povezave | Lokalni SLM |
| Preprosta, omejena naloga | Lokalni SLM (poceni, hiter) |
| Zahtevno večstopenjsko sklepanje o neobčutljivih podatkih | Model v oblaku |
| Izpad oblaka | Lokalni SLM (postopno poslabšanje delovanja) |

To odraža zamisel o usmerjanju med modeli iz lekcije 16, pri čemer je delovna postaja ena
od možnosti. Dajte prednost zasnovam, ki preklopijo na lokalno izvajanje, tako da agentu upade
kakovost, namesto da povsem odpove.

## Varnostne omejitve za pomočnika

- Vsako operacijo/datotečnega orodja omejite na projektni imenik v peskovniku.
- Kodo ali podatke pošiljajte v oblak samo, če učenčev izrecni cilj ni zasebnost in/delovanje brez povezave — celoten cevovod naj ostane lokalen.
- Postavite realna pričakovanja glede kakovosti SLM-a; namesto da se zanašate na njegovo naučeno znanje, uporabite orodja in RAG.
- Upoštevajte, da lekcija 17 **nima** končne točke Foundry Responses, zato se dejanje za preizkus delovanja v oblaku ne uporablja — preverite delovanje z lokalnim zagonom zvezka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->