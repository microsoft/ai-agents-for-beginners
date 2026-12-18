---
name: deploying-scalable-agents
license: MIT
---
# Skaalautuvien agenttien käyttöönotto Microsoft Foundryssa

> Oheistaito oppitunnille [Oppitunti 16 – Skaalautuvien agenttien käyttöönotto](../../../16-deploying-scalable-agents/README.md).
> Käytä tätä auttaaksesi oppijaa siirtämään agentin prototyypistä skaalautuvaan ja havainnoitavaan
> tuotantokäyttöönottoon. Perusta jokainen suositus oppitunnin sisältöön ja
> suoritettavaan muistikirjaan; älä keksi Foundry-rajapintoja.

## Käynnistimet

Aktivoi tämä taito, kun oppija haluaa:
- ottaa agentin käyttöön Microsoft Foundryssa **isännöitynä agenttina** ja versioida sen/sekä tehdä siitä havainnoitavan.
- Valita seuraavista **asiakaskoneessa isännöidyn agentin, isännöidyn agentin ja agenttityönkulun** käyttöönottomalleista.
- Lisätä **mallin reititys**, **vastausten välimuistitus**, tai **rajoitettu samanaikaisuus** viiveen ja kustannusten hallitsemiseksi.
- Lisätä **arviointitarkistuksen** jotta huonoa agenttiversiota ei voida julkaista.
- Lisätä **ihmisen hyväksyntävaiheen** korkean riskin toimintoja varten.
- Instrumentoida agentti **OpenTelemetry** -jäljityksellä tuotannon havainnoitavuutta varten.
- **Testata käyttöönotto** nopeasti savutestillä käyttöönoton jälkeen.

## Keskeinen ajatusmalli

Tuotantoagentti on enimmäkseen operatiivinen runko *mallin* ympärillä (~80%),
– ei itse malli. Yhdistä jokainen suositus johonkin seuraavista huolenaiheista:

| Huolenaihe | Prototyypistä tuotantoon |
|---------|------------------------|
| Isännöinti | muistikirja → versioitu isännöity palvelu |
| Identiteetti | oma `az login` → hallittu identiteetti + rajattu RBAC |
| Tila | muistissa → ulkoistettu keskusteluketjun/muistivarasto |
| Virhetilanteet | pinon jäljitys → uudelleenyritykset, varajärjestelyt, hälytykset |
| Kustannukset | ”muutama sentti” → seurattu, reititetty, välimuistissa ja budjetoitu |
| Laatu | silmämääräinen arviointi → automaattinen arviointitarkistus |
| Luottamus | sinä hyväksyt → käytäntö + ihmisen osallistuminen |

## Käyttöönottomallit (valitse yksi tai yhdistele)

1. **Asiakaskoneessa isännöity** — päättelysilmukka suoritetaan omassa prosessissasi. Eniten hallintaa; vastaat itse skaalauksesta ja/tilasta.
2. **Isännöity agentti (Foundry Agent Service)** — Foundry isännöi silmukkaa, tallentaa keskusteluketjut, valvoo RBAC:ia ja/sisällön turvallisuutta sekä näyttää agentin portaalissa. Vähemmän hallintaa, mutta huomattavasti pienempi operatiivinen vastuualue.
3. **Agenttityönkulku** — useita agentteja ja/työkaluja yhdistettynä haarautumisia, hyväksyntäsolmuja ja pysyviä tarkistuspisteitä sisältäväksi graafiksi.

## Elinkaari (agentin julkaisemiseen johtava silmukka)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline-arviointi on tarkistuspiste, ei jälkikäteen lisättävä asia** — versiota ei julkaista,
ellei se ylitä kynnysarvoa. Verkkotason havainnoitavuus palauttaa todelliset virheet
offline-testijoukkoon.

## Skaalauksen ja kustannusten hallintakeinot (tärkeysjärjestyksessä)

1. **Valitse mallin koko oikein** — käytä pienintä mallia, joka läpäisee arviointitarkistuksen.
2. **Reititä monimutkaisuuden mukaan** — pieni/ja nopea malli yksinkertaisiin pyyntöihin, suuri malli varsinaiseen päättelyyn (itse tehty luokitin tai Foundry Model Router).
3. **Välimuisti** — käsittele lähes samanlaiset pyynnöt ilman mallikutsua.
4. **Tilaton rakenne + rajoitettu samanaikaisuus** — ulkoista tila; yritä uudelleen kasvavalla viiveellä.

## Keskeiset toteutettavat mallit

Ohjaa oppija muistikirjasta näiden pariin
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Pyyntökäsittelijä**: välimuisti → reititys monimutkaisuuden mukaan → jäljitysväli → suoritus → välimuisti.
- **Arviointitarkistus**: arvioi offline-testijoukko; palauta `pass_rate >= threshold` ja ota käyttöön vain, jos tulos on tosi.
- **Ihmisen hyväksyntä**: `@tool(approval_mode="always_require")` esimerkiksi suurten hyvitysten kaltaisille toiminnoille.
- **Jäljitys**: ympäröi jokainen pyyntö `tracer.start_as_current_span(...)` ja määritä esimerkiksi seuraavat attribuutit: `routed.model`, `customer.id`.

## Käyttöönotetun agentin savutestaus

Varmista käyttöönoton jälkeen, että päätepiste todella vastaa (onnistunut käyttöönotto voi silti olla
hiljainen). Käytä [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
-toimintoa kohteen [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
kanssa, kun luettelo on kohteessa [`tests/`](../../../tests/README.md). Testiohjelma lähettää jokaisen
kehotteen kohteeseen `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ja tarkistaa vastaustekstin. Käytä **Foundry Agent Consumer** agentissa tai
projektissa, jos agentteja on useita. Pyydä tunnusta Foundry-kohdeyleisölle.

Aseta tarkistukset kerroksittain: **savutesti** (saavutettavissa/ja vastaa; jokaisessa käyttöönotossa) → **offline
arviointi** (riittävän hyvä julkaistavaksi ennen ylennystä) → **online-arviointi** (miten
se toimii käytännössä, jatkuvasti).

## Yritystason hallintakeinot

- **RBAC**: anna jokaiselle isännöidylle agentille vähimmän oikeuden periaatetta noudattava hallittu identiteetti.
- **MCP tuotannossa**: käsittele jokaista MCP-palvelinta epäluotettuna rajapintana — kiinnitä versio, rajaa sen identiteetin oikeudet, validoi tulosteet, rajoita pyyntötaajuutta äläkä koskaan paljasta salaisuuksia.

## Avustajan suojakaiteet

- Suosi kanonista `FoundryChatClient(...)` + `provider.as_agent(...)` kurssilla käytettyä mallia.
- Älä lupaa vahvistamattomia reaaliaikaisia Azure-tuloksia; suosittele savutestaustyönkulkua käyttöönoton varmistamiseksi.
- Pidä arviointia ja kustannusneuvontaa sidoksissa toisiinsa: arviointi määrittää laadun vähimmäistason, reititys/ja välimuistitus pitävät kustannukset lähellä tätä tasoa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->