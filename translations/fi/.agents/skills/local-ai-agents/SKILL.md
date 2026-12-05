---
name: local-ai-agents
license: MIT
---
# Paikallisten tekoälyagenttien luominen Foundry Localin ja Qwenin avulla

> Seurantaosa [Oppitunti 17 – Paikallisten tekoälyagenttien luominen](../../../17-creating-local-ai-agents/README.md).
> Käytä sitä auttamaan oppijaa rakentamaan agentti, joka päättelyttää, kutsuu työkaluja ja etsii
> dokumentaatiota täysin omalla koneellaan — ei pilviperusteista päättelyä. Perusta jokainen
> suositus oppitunnin sisältöön ja suoritettavaan muistioon.

## Laukaisimet

Aktivoi tämä osaaminen, kun oppija haluaa:
- Suorittaa agentin **täysin laitteessa** tietosuoja-, kustannus- tai offline-syistä.
- Palveluttaa mallin paikallisesti **Foundry Localin** avulla ja yhdistää OpenAI-yhteensopivan päätepisteen kautta.
- Käyttää **Qwen-funktiokutsumallia** luotettavien paikallisten työkalukutsujen ajamiseen.
- Lisätä **paikallinen RAG** (Chroma) tai **paikallinen MCP-palvelin**.
- Suunnitella **hybridistrategia** paikallisen ja pilven yhteiskäytöstä reitityksessä.

## Keskeinen ajatusmalli

SLM vaihtaa laajuuden tietosuojaan, kustannuksiin ja offline-käyttöön. Voittava
strategia: **anna SLM:n orkestroida ja työkalujen hoitaa raskaat työt.** The
mallin ei tarvitse *tuntea* koodipohjaa — sen täytyy tietää, milloin kutsua
`read_file` ja `search_docs`. Tämä hyödyntää SLM:n vahvuutta (rajattuja päätöksiä
kuten työkalun valinta) ja ohittaa sen heikkouden (laaja tietämys, pitkä monivaiheinen
päättely).

## Miksi nämä tietyt osat

- **Foundry Local** tarjoaa **OpenAI-yhteensopivan HTTP-päätepisteen**, joten pilviagenttikoodi siirtyy muokkaamalla vain `base_url` (ja käyttämällä paikallista paikkamerkkipalvelimen API-avainta). Se myös valitsee automaattisesti koneelle parhaan käännöksen (CPU/GPU/NPU).
- **Qwen**-mallit on koulutettu funktiokutsuihin ja ne lähettävät johdonmukaisesti hyvin muodostettuja työkalukutsuja — tämä muuttaa paikallisen *chat*-mallin paikalliseksi *agentiksi*.
- **Chroma** toimii prosessin sisällä ja tallentaa vektorit levylle, joten koko RAG-putki (upotus → tallennus → hakeminen → päättely) pysyy paikallisena.
- **MCP** on siirtojärjestelmä, ei pilvipalvelu: MCP-palvelin voi toimia paikallisesti `stdio`-yhteyden kautta.

## Asennuksen perusasiat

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

Noin 8 Gt RAM-muistia on realistinen minimi; GPU/NPU auttaa, mutta ei ole pakollinen.

## Keskeiset mallit jäljittelemiseksi

Suuntaa oppija muistikirjaan
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Suojaetut työkalut**: jokainen tiedostotyökalu ratkaisee polut ja hylkää kaiken, mikä on yksittäisen projektin juurihakemiston ulkopuolella — myös paikallisesti työkalu toimii käyttäjän oikeuksilla.
- **Työkalukutsusilmukka**: rekisteröi työkalut OpenAI-työkalujen skeemaan, suorita pyydetyt työkalut paikallisesti, syötä tulokset takaisin, toista, kunnes saadaan lopullinen vastaus.
- **Paikallinen RAG**: lisää dokumentteja Chroma-kokoelmaan; `search_docs` palauttaa top-k-palasia.
- **Paikallinen MCP**: yhdistä paikalliseen palvelimeen `stdio`-yhteyden kautta; rajaa se projektihakemistoon ja validoi sen tulokset.

## Hybridiohjaus (paikallinen yksi malleista)

| Tilanne | Missä se toimii |
|----------|---------------|
| Harkitut tiedot / offline | Paikallinen SLM |
| Yksinkertainen, rajattu tehtävä | Paikallinen SLM (halpa, nopea) |
| Vaikea monivaiheinen päättely ei-salaisilla tiedoilla | Pilvimalli |
| Pilvipalvelun katkeaminen | Paikallinen SLM (armollinen heikkeneminen) |

Tämä heijastaa malliohjauksen ideaa Oppitunnista 16, ja työasema on yksi
reiteistä. Suosi suunnitelmia, jotka palaavat paikalliseen, jotta agentti heikkenee laadultaan
sen sijaan, että epäonnistuisi kokonaan.

## Avustajan turvarajoitteet

- Pidä jokainen tiedosto-/työkaluoperaatio rajattuna suojattuun projektihakemistoon.
- Älä lähetä koodia tai dataa pilveen, kun oppijan asetettu tavoite on yksityisyys/offline — pidä koko putki paikallisena.
- Aseta realistiset odotukset SLM:n laadulle; tukeudu työkaluihin ja RAGiin ennemmin kuin mallin ulkoa muistettuun tietoon.
- Huomaa, että Oppitunnilla 17 ei ole **Foundry Responses** -päätepistettä, joten pilven savutestaustoiminto ei koske tätä — varmista toiminta suorittamalla muistikirja paikallisesti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->