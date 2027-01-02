---
name: local-ai-agents
license: MIT
---
# Paikallisten tekoälyagenttien luominen Foundry Localilla ja Qwenillä

> Täydentävä taito oppitunnille [Oppitunti 17 – Paikallisten tekoälyagenttien luominen](../../../17-creating-local-ai-agents/README.md).
> Auta oppijaa rakentamaan agentti, joka päättelee, kutsuu työkaluja ja etsii
> dokumentaatiosta täysin omalla koneellaan – ilman pilvipäättelyä. Perusta kaikki
> suositukset oppitunnin sisältöön ja suoritettavaan muistikirjaan.

## Käyttötilanteet

Ota tämä taito käyttöön, kun oppija haluaa:
- Suorittaa agentin **kokonaan laitteella** yksityisyyden, kustannusten tai verkkoyhteydettömyyden vuoksi.
- Tarjota mallia paikallisesti käyttäen **Foundry Localia** ja yhdistää se OpenAI-yhteensopivan päätepisteen kautta.
- Käyttää **Qwenin funktiokutsumismallia** luotettavien paikallisten työkalukutsujen tekemiseen.
- Lisätä **paikallisen RAG:n** (Chroman) tai **paikallisen MCP-palvelimen**.
- Suunnitella **hybridinen** paikallisen ja/pilvipalvelun reititysstrategia.

## Keskeinen ajattelumalli

Pienen kielimallin (SLM) myötä laajuudesta tingitään yksityisyyden, kustannusten ja verkkoyhteydettömän toiminnan hyväksi. Toimiva
strategia on: **anna SLM:n ohjata toimintaa ja anna työkalujen tehdä raskas työ.** Mallin
ei tarvitse *tuntea* koodikantaa – sen on tiedettävä, milloin kutsua
`read_file` ja `search_docs`. Näin hyödynnetään SLM:n vahvuutta (rajattuja päätöksiä, kuten
työkalun valintaa) ja vältetään sen heikkouksia: (laajaa tietämystä ja pitkää monivaiheista
päättelyä).

## Miksi juuri nämä osat

- **Foundry Local** tarjoaa **OpenAI-yhteensopivan HTTP-päätepisteen**, joten pilviagentin koodi toimii, kun muutetaan vain `base_url` (ja käytetään paikallista paikkamerkki-API-avainta). Se valitsee myös automaattisesti parhaan suoritustavan (suorittimelle/näytönohjaimelle/NPU:lle) laitteessa.
- **Qwen** -mallit on koulutettu funktiokutsuihin, ja ne tuottavat johdonmukaisesti hyvin muodostettuja työkalukutsuja – tämä muuttaa paikallisen *chat-* mallin paikalliseksi *agentiksi*.
- **Chroma** toimii saman prosessin sisällä ja tallentaa vektorit levylle, joten koko RAG-putki (upotus → tallennus → haku → päättely) pysyy paikallisena.
- **MCP** on siirtotapa, ei pilvipalvelu: MCP-palvelin voi toimia paikallisesti käyttäen `stdio`.

## Asennuksen perusteet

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

~8 Gt RAM-muistia on realistinen vähimmäisvaatimus; näytönohjain/tai NPU auttaa, mutta ei ole välttämätön.

## Keskeiset toimintamallit

Ohjaa oppija muistikirjan pariin
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Eristetyt työkalut**: jokainen tiedostotyökalu ratkaisee polut ja hylkää kaikki yhden projektin juuren ulkopuolelle johtavat polut – myös paikallisesti työkalu toimii käyttäjän oikeuksilla.
- **Työkalukutsusilmukka**: rekisteröi työkalut OpenAI-työkalujen skeemalla, suorita pyydetyt työkalut paikallisesti, palauta tulokset ja toista, kunnes saat lopullisen vastauksen.
- **Paikallinen RAG**: lisää dokumentit Chroma-kokoelmaan; `search_docs` palauttaa k parasta tekstijaksoa.
- **Paikallinen MCP**: muodosta yhteys paikalliseen palvelimeen käyttäen `stdio`-yhteyttä; rajaa se projektihakemistoon ja tarkista sen tulosteet.

## Hybridireititys (paikallinen yhtenä malleista)

| Tilanne | Suorituspaikka |
|-----------|---------------|
| Arkaluonteiset tiedot / verkkoyhteydettömyys | Paikallinen SLM |
| Yksinkertainen, rajattu tehtävä | Paikallinen SLM (edullinen ja nopea) |
| Vaikea monivaiheinen päättely ei-arkaluonteisilla tiedoilla | Pilvimalli |
| Pilvipalvelun käyttökatko | Paikallinen SLM (hallittu heikkeneminen) |

Tämä muistuttaa oppitunnin 16 mallien reititysajatusta, jossa työasema on yksi
reititysvaihtoehdoista. Suosi ratkaisuja, jotka siirtyvät paikalliseen käyttöön, jotta agentin
laatu heikkenee sen sijaan, että se lakkaisi toimimasta kokonaan.

## Avustajan suojakaiteet

- Rajaa jokainen tiedosto-/työkalun toiminto eristettyyn projektihakemistoon.
- Älä lähetä koodia tai tietoja pilveen, jos oppijan ilmoittama tavoite on yksityisyys/tai verkkoyhteydettömyys – pidä koko putki paikallisena.
- Aseta realistiset odotukset SLM:n laadulle; hyödynnä työkaluja ja RAG:ia mallin muistiin tallentuneen tiedon sijaan.
- Huomaa, että oppitunnilla 17 ei ole **Foundry Responses -päätepistettä** joten pilven toimintatestitoiminto ei sovellu – varmista toiminta suorittamalla muistikirja paikallisesti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->