---
name: deploying-scalable-agents
license: MIT
---
# Skaalautuvien agenttien käyttöönotto Microsoft Foundrylla

> Täydentävä taito oppitunnille [Oppitunti 16 – Skaalautuvien agenttien käyttöönotto](../../../16-deploying-scalable-agents/README.md).
> Auta oppijaa viemään agentti prototyypistä skaalautuvaan ja havainnoitavaan
> tuotantokäyttöönottoon. Perusta kaikki suositukset oppitunnin sisältöön ja
> suoritettavaan muistikirjaan; älä keksi Foundry-rajapintoja.

## Käynnistimet

Aktivoi tämä taito, kun oppija haluaa:
- Ottaa agentin käyttöön Microsoft Foundryssa **isännöitynä agenttina** ja tehdä siitä versioidun ja havainnoitavan.
- Valita **asiakkaan isännöimän, isännöidyn agentin ja agenttityönkulun** käyttöönottomallien välillä.
- Lisätä **mallin reitityksen**, **vastausten välimuistin** tai **rajoitetun rinnakkaisuuden** viiveen ja kustannusten hallitsemiseksi.
- Lisätä **arviointiportin**, jotta huonoa agenttiversiota ei voida julkaista.
- Lisätä **ihmisen hyväksyntävaiheen** korkean riskin toiminnoille.
- Instrumentoida agentti **OpenTelemetry**-jäljityksellä tuotantokäytön havainnoitavuutta varten.
- **Savutestata** käyttöön otettu agentti nopeana käyttöönoton jälkeisenä porttina.

## Keskeinen ajatusmalli

Tuotantoagentti koostuu pääosin mallin *ympärillä* olevasta operatiivisesta rungosta (~80 %),
ei itse mallista. Yhdistä jokainen suositus johonkin näistä huolenaiheista:

| Huolenaihe | Prototyypistä tuotantoon |
|---------|------------------------|
| Isännöinti | muistikirja → versioitu isännöity palvelu |
| Identiteetti | sinun `az login` → hallittu identiteetti + rajattu RBAC |
| Tila | muistissa → ulkoistettu säie-/muistivarasto |
| Virhetilanteet | pinon jäljitys → uudelleenyritykset, vararatkaisut, hälytykset |
| Kustannukset | ”muutama sentti” → seurattu, reititetty, välimuistiin tallennettu, budjetoitu |
| Laatu | silmämääräinen arviointi → automaattinen arviointiportti |
| Luottamus | sinä hyväksyt → käytäntö + ihmisen osallistuminen |

## Käyttöönottomallit (valitse yksi tai yhdistele)

1. **Asiakkaan isännöimä** — päättelysilmukka suoritetaan omassa prosessissasi. Eniten hallintaa; vastaat itse skaalauksesta ja tilasta.
2. **Isännöity agentti (Foundry Agent Service)** — Foundry isännöi silmukkaa, tallentaa säikeet, valvoo RBAC-/sisältöturvallisuuskäytäntöjä ja näyttää agentin portaalissa. Vähemmän hallintaa, huomattavasti vähemmän operatiivista vastuuta.
3. **Agenttityönkulku** — useita agentteja/työkaluja yhdistetään haarautuvaksi kaavioksi, jossa on hyväksyntäsolmuja ja pysyviä tarkistuspisteitä.

## Elinkaari (agentin julkaisemiseen johtava silmukka)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline-arviointi on portti, ei jälkikäteen lisättävä vaihe** — versiota ei julkaista,
ellei se ylitä kynnysarvoa. Verkkokäytön havainnoitavuus syöttää todelliset virhetilanteet
takaisin offline-testijoukkoon.

## Skaalaus- ja kustannuskeinot (tärkeysjärjestyksessä)

1. **Valitse mallin koko oikein** — käytä pienintä mallia, joka läpäisee arviointiportin.
2. **Reititä monimutkaisuuden mukaan** — pieni/nopea malli yksinkertaisiin pyyntöihin, suuri malli varsinaiseen päättelyyn (oma luokitin tai Foundry Model Router).
3. **Käytä välimuistia** — vastaa lähes identtisiin pyyntöihin kutsumatta mallia.
4. **Tilaton suunnittelu + rajattu rinnakkaisuus** — ulkoista tila; yritä uudelleen viiveellä.

## Keskeiset toistettavat mallit

Ohjaa oppija muistikirjassa näiden pariin
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Pyyntöjen käsittelijä**: välimuisti → reititys monimutkaisuuden mukaan → jäljityksen span → suoritus → välimuisti.
- **Arviointiportti**: pisteytä offline-testijoukko; palauta `pass_rate >= threshold` ja ota käyttöön vain, jos tulos on true.
- **Ihmisen hyväksyntä**: `@tool(approval_mode="always_require")` esimerkiksi suurten hyvitysten kaltaisille toimille.
- **Jäljitys**: kääri jokainen pyyntö `tracer.start_as_current_span(...)`-rakenteeseen ja aseta määritteitä, kuten `routed.model` ja `customer.id`.

## Käyttöön otetun agentin savutestaus

Varmista käyttöönoton jälkeen, että päätepiste todella vastaa (vihreä käyttöönottotulos voi silti
olla hiljainen). Käytä [AI-savustesti](https://github.com/marketplace/actions/ai-smoke-test)
-toimintoa kohteen [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
avulla ja käytä luetteloa kohteessa [`tests/`](../../../tests/README.md). Suoritin lähettää jokaisen
kehotteen POST-pyynnöllä kohteeseen `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ja tarkistaa vastaustekstin. Käytä agentissa **Foundry Agent Consumer** -roolia tai
projektissa, jos agentteja on useita. Pyydä tunnusta Foundry-kohdeyleisölle.

Kerrosta portit: **savutesti** (tavoitettavissa/vastaa, jokaisessa käyttöönotossa) → **offline-
arviointi** (riittävän hyvä julkaistavaksi, ennen ylennystä) → **online-arviointi** (miten
se toimii käytännössä, jatkuvasti).

## Yritystason hallintakeinot

- **RBAC**: anna kullekin isännöidylle agentille vähimmät tarvittavat oikeudet sisältävä hallittu identiteetti.
- **MCP tuotannossa**: käsittele jokaista MCP-palvelinta epäluotettuna rajapintana — kiinnitä versio, rajaa sen identiteetin oikeudet, validoi tulosteet, rajoita pyyntötahtia äläkä koskaan paljasta salaisuuksia.

## Avustajan suojakaiteet

- Suosi kurssilla käytettyä vakiintunutta `FoundryChatClient(...)` + `provider.as_agent(...)` -mallia.
- Älä lupaa vahvistamattomia, reaaliaikaisia Azure-tuloksia; suosittele savutestaustyönkulkua käyttöönoton varmistamiseksi.
- Kytke arviointia ja kustannuksia koskevat neuvot toisiinsa: arviointi määrittää laadun alarajan, ja reititys/välimuisti pitävät kustannukset lähellä tätä tasoa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->