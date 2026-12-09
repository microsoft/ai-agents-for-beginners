# Agenttien savutestit

Tässä kansiossa on **savutestiluetteloita** kurssilla rakentamillesi agenteille.
Savutesti on edullinen ja nopea tarkistus, jolla varmistetaan, että **Microsoft Foundryyn käyttöönotettu isännöity
agentti** on tavoitettavissa, vastaa ja noudattaa kehotteiden perusodotuksia.
Se on ensimmäinen tarkistusvaihe — ei korvaa koko arviointia
työnkulkua, jonka opit oppitunnilla [Oppitunti 10](../10-ai-agents-production/README.md) ja
[Oppitunti 16](../16-deploying-scalable-agents/README.md).

Luetteloita käyttää [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Actions -toiminto tämän [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
työnkulun kautta.

## Suorittaminen

1. **Ota oppitunnin agentti käyttöön** Microsoft Foundryssa isännöitynä agenttina (katso
   oppitunnista 16 käyttöönoton työnkulku). Merkitse muistiin **agentin nimi** sekä
   **Foundry-projektin päätepiste**.
2. Lisää nämä repositorion salaisuudet (Asetukset → Salaisuudet ja muuttujat → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federated
   identiteetti kutsuu vain käyttöönotettua agenttia; määritä rooli **Foundry Agent Consumer**
   agentin tasolla tai projektin tasolla, jos se testaa useita agentteja. Se ei
   tarvitse kehittäjän **Foundry User** roolia. Katso [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Valitse **Actions** -välilehdellä suorita **Isännöityjen agenttien savutestaus** ja valitse
   `tests_file` oppitunnille ja anna sitä vastaava `agent_name` ja
   `project_endpoint`.

## Luettelo → oppitunti → agentin nimi

| Luettelo | Oppitunti | Ota agentti käyttöön muodossa |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Johdatus AI-agentteihin](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Työkalujen käyttö](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agenttinen RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Skaalautuvien agenttien käyttöönotto](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Millä oppitunneilla on savutestejä?

Savutestit soveltuvat oppitunneille, joilla **otetaan agentti käyttöön** jonka tekstivastauksia voidaan
verrata tunnettuun sisältöön. Oppitunnit, jotka ovat käsitteellisiä tai suoritetaan vain paikallisesti,
tai tuottavat epädeterminististä luovaa sisältöä, on tarkoituksella jätetty pois:

- **Oppitunti 17 (Paikallisten AI-agenttien luominen)** suoritetaan kokonaan työasemallasi käyttäen
  Foundry Localia, eikä se **ei** tarjoa Foundry Responses -päätepistettä, joten tämä
  toiminto ei sovellu siihen. Vahvista toiminta suorittamalla muistikirja paikallisesti.
- Suunnittelumalli- ja teoriapainotteiset oppitunnit (02, 03, 06, 07, 09, 12) eivät sisällä yhtä ainoaa
  käyttöönotettavaa agenttia savutestattavaksi.

## Luettelon skeema (pikaopas)

Jokainen luettelo on JSON-dokumentti, jossa on ylimmän tason `tests` taulukko. Kukin merkintä lähettää POST-pyynnöllä
yhden kehotteen ja tarkistaa vastauksesta:

| Kenttä | Merkitys |
|-------|---------|
| `id` | Yksilöllinen vaihetunniste, joka tulostetaan lokiin. |
| `description` | Ihmisluettava tarkoitus. |
| `prompt` | Agentille lähetettävä viesti. |
| `assertions.status` | Odotettu HTTP-tila (oletusarvoisesti 200). |
| `assertions.contains_any` | Hyväksytään, jos vastaus sisältää jonkin näistä osamerkkijonoista. |
| `assertions.contains_all` | Hyväksytään, jos vastaus sisältää kaikki osamerkkijonot. |
| `assertions.contains_none` | Hyväksytään, jos vastaus ei sisällä mitään näistä osamerkkijonoista. |
| `save_response_id_as` | Tallenna vastauksen tunnus myöhempää monivuoroista vaihetta varten. |
| `use_previous_response_id` | Lähetä tämä vuoro ketjutettuna tallennettuun vastauksen tunnukseen. |

Tarkistuksissa etsitään osamerkkijonoja kirjainkoosta riippumatta. Katso
[toiminnon dokumentaatiosta](https://github.com/marketplace/actions/ai-smoke-test) lisätietoja
koko skeemasta, mukaan lukien Foundryn hallinnoimat keskusteluresurssit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->