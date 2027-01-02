# Agenttien savutestit

## Notebook-suorittimen regressiotarkistukset

Suorita `python -m unittest discover -s tests -p test_validate_notebooks.py` käyttäen
PowerShellia (`pwsh`) PATH-muuttujassa. Nämä offline-tarkistukset käyttävät tulkkia jäljittelevää tynkää ja
väliaikaisia notebookeja; ne eivät suorita notebook-solujen koodia, käytä Azure-tunnistetietoja
eivätkä edellytä kurssin riippuvuuksia. Ne varmistavat, että suorittaminen edellyttää nimenomaista
luottamusta ja valintaa, mutta `-List` ei koskaan käynnistä Pythonia. Notebookien suorittaminen käytännössä
on erillinen vaihe, joka edellyttää suorittimen ja valittujen notebookien tarkistamista ensin; katso
opas [validointiin](../.agents/skills/testing-course-samples/SKILL.md).

## Isännöityjen agenttien savutestit

Tämä kansio sisältää **savutestiluetteloita** kurssilla rakentamillesi agenteille.
Savutesti on edullinen ja nopea tarkistus, jolla varmistetaan, että **käyttöönotettu Microsoft Foundry -isännöity
agentti** on tavoitettavissa, vastaa ja noudattaa kehotteen keskeisimpiä
odotuksia. Se on ensimmäinen tarkistuspiste — ei korvaa koko arviointiputkea,
jonka opit [oppitunnilla 10](../10-ai-agents-production/README.md) ja
[oppitunnilla 16](../16-deploying-scalable-agents/README.md).

Luettelot käyttää [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action -toiminto, joka käyttää [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
työnkulkua.

## Näin suoritat

1. **Ota oppitunnin agentti käyttöön** Microsoft Foundryssa isännöitynä agenttina (katso
   oppitunnilta 16 käyttöönottotyönkulku). Merkitse muistiin **agentin nimi** ja
   **Foundry-projektin päätepiste**.
2. Lisää nämä tietovaraston salaisuudet (Asetukset → Salaisuudet ja muuttujat → Toiminnot):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federatiivinen
   identiteetti kutsuu vain käyttöönotettua agenttia; määritä sille **Foundry Agent Consumer**
   agentin laajuudessa tai projektin laajuudessa, jos se testaa useita agentteja. Se ei
   tarvitse kehittäjän **Foundry User** roolia. Katso [Foundryn RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Valitse **Toiminnot** -välilehdeltä, suorita **Isännöityjen agenttien savutesti** ja valitse
   `tests_file` oppitunnille sopiva vaihtoehto; anna sitten vastaava `agent_name` ja
   `project_endpoint`.

## Luettelo → oppitunti → agentin nimi

| Luettelo | Oppitunti | Ota agentti käyttöön muodossa |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Tekoälyagenttien esittely](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Työkalujen käyttö](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agenttipohjainen RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Skaalautuvien agenttien käyttöönotto](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Millä oppitunneilla on savutestejä?

Savutestejä käytetään oppitunneilla, joilla **otat käyttöön agentin,** jonka tekstivastauksia voidaan
verrata tunnettuun sisältöön. Oppitunnit, jotka ovat käsitteellisiä, toimivat vain paikallisesti
tai tuottavat epädeterminististä luovaa sisältöä, on tarkoituksella jätetty pois:

- **Oppitunti 17 (Paikallisten tekoälyagenttien luominen)** suoritetaan kokonaan työasemallasi käyttäen
  Foundry Localia, eikä se **paljasta** Foundry Responses -päätepistettä, joten tämä
  toiminto ei sovellu siihen. Validoi se suorittamalla notebook paikallisesti.
- Suunnittelumallien ja teorian oppitunnit (02, 03, 06, 07, 09, 12) eivät sisällä yhtä ainoaa
  käyttöönotettavaa agenttia savutestattavaksi.

## Luettelon skeema (pikaopas)

Jokainen luettelo on JSON-asiakirja, jonka ylimmän tason elementti on `tests` taulukko. Jokainen tietue lähettää POST-pyynnön
yhdellä kehotteella ja tarkistaa vastauksen:

| Kenttä | Merkitys |
|-------|---------|
| `id` | Yksilöllinen vaihetunniste, joka tulostetaan lokiin. |
| `description` | Ihmiselle luettava tarkoitus. |
| `prompt` | Agentille lähetettävä viesti. |
| `assertions.status` | Odotettu HTTP-tilakoodi ((oletus 200).). |
| `assertions.contains_any` | Hyväksytään, jos vastaus sisältää jonkin näistä osajonoista. |
| `assertions.contains_all` | Hyväksytään, jos vastaus sisältää jokaisen osajonon. |
| `assertions.contains_none` | Hyväksytään, jos vastaus ei sisällä yhtäkään näistä osajonoista. |
| `save_response_id_as` | Tallenna vastauksen tunniste myöhempää monivuorovaikutteista vaihetta varten. |
| `use_previous_response_id` | Lähetä tämä vuoro ketjutettuna tallennettuun vastaustunnisteeseen. |

Tarkistukset etsivät kirjainkoosta riippumattomia osajonojen esiintymiä. Katso
[toiminnon dokumentaatiosta](https://github.com/marketplace/actions/ai-smoke-test) lisätietoja
koko skeemasta, mukaan lukien Foundryn hallitsemat keskusteluresurssit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->