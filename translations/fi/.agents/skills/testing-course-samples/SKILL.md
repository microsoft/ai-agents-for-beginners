---
name: testing-course-samples
---
# Kurssin näytteiden testaaminen

Varmista, että oppituntien muistikirjat ja koodinäytteet toimivat käytössä olevan
Microsoft Foundry / Azure OpenAI -asetuksen kanssa. Repo sisältää suorittimen osoitteessa
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) joka
suorittaa jokaisen Python-muistikirjan ilman käyttöliittymää ja tulostaa PASS/FAIL-matriisin.

## Milloin tätä kannattaa käyttää
- ”Validoi kaikki muistikirjat / näytteet Azure-tilauksessani.”
- ”Testaa kurssi nopeasti pakettien päivityksen tai mallien muuttamisen jälkeen.”
- ”Mitkä oppitunnit läpäisevät yhä / epäonnistuvat käytössä?”

Älä **käytä** tätä AI Smoke Test GitHub Actionia varten, (joka validoi *käyttöönotettuja*
isännöityjä agentteja — katso [`tests/README.md`](../../../tests/README.md)). Tämä taito
suorittaa muistikirjat paikallisesti.

## Edellytykset (tarkista ensin)
Ennen Pythonin käynnistämistä tai riippuvuuksien asentamista tarkista suoritin ja
kaikkien suoritettavaksi suunniteltujen muistikirjojen sisältö. Käytä `-List` valinnan esikatseluun
käynnistämättä Pythonia. Älä suorita tarkistamattomia PR-haaroja tai peukaloituja klooneja
ympäristössä, jossa on tunnistetietoja.

1. **Python 3.12+** kurssin riippuvuuksilla: `python -m pip install -r requirements.txt`
   sekä suorittimella: `python -m pip install nbconvert ipykernel`.
2. **`.env` repon juuressa** (kopioi lähteestä [`.env.example`](../../../../../.env.example)) jossa on vähintään:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry-projektin päätepiste
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — ei-vanhentunut käyttöönotto (esim. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) ja `AZURE_OPENAI_DEPLOYMENT`
     oppitunneille, jotka kutsuvat Azure OpenAIta suoraan (Oppitunti 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** valmis — näytteet todentavat käyttäjän `AzureCliCredential` (Entra ID:llä, avaimettomasti).
4. Varmista, että mallin käyttöönotto on olemassa:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Validoinnin suorittaminen
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
Suoritus epäonnistuu turvallisesti, ellei käytössä ole `-TrustSelectedNotebooks` ja valintaa
(`-Filter`, `-Only`, tai `-All`). `-All` ei voi yhdistää valintasuodattimiin.
Suodattimet ovat kätevyyttä varten, eivät turvallisuusrajoja; laajat jokerimerkit voivat
sisällyttää uusia muistikirjoja. Tarkista valittujen kohteiden sisältö, älä vain tiedostonimiä.

Luottamuksen vahvistus ei ole **hiekkalaatikko,**, allekirjoituksen tarkistus tai tae siitä,
että muistikirja on turvallinen. Muistikirjan koodi toimii käyttäjäoikeuksillasi ja voi käyttää
luettavissa olevia tiedostoja (mukaan lukien `.env`), perityt ympäristömuuttujat, verkko-
resursseja ja käytettävissä olevia Azure-tunnistetietoja. Se, että muistikirja on seurattu tai Git-työpuu puhdas,
ei osoita luotettavuutta. Haitallisesti muokattu suoritin voi poistaa oman estoporttinsa.
Käytä luotettua suoritinta ja erikseen pakotettua eristystä ilman tunnistetietoja tai
arkaluonteisia liitoksia, jos sinun on tarkasteltava tai suoritettava aidosti epäluotettavaa koodia.

Komentosarja kirjoittaa suoritetut kopiot, muistikirjakohtaiset lokit ja `results.json` tiedostoon
`$env:TEMP\aiab-nbval` ja poistuu virheiden lukumäärää vastaavalla koodilla.

Tilapäiset virheet (jaetun tilauksen HTTP 429 -nopeusrajoitukset, satunnainen
`AzureCliCredential` tunnisteongelma tai aikakatkaisu) yritetään uudelleen automaattisesti
(`-Retries`, oletusarvoisesti 2 kertaa, käyttäen `-RetryDelaySeconds` viivettä, oletusarvoisesti 20). Jos
mallin käyttöönotto saa jatkuvasti 429-virheitä, tarkista tilauksen GlobalStandard-
TPM-kiintiö (`az cognitiveservices usage list -l <region>`) — yhden
käyttöönoton kapasiteetin kasvattaminen ei auta, kun *tilauksen* kiintiö on täynnä.

## Tulosten tulkinta
- `PASS` — muistikirja suoritettiin alusta loppuun ilman solun virhettä.
- `FAIL` — ensimmäinen `*Error` / `*Exception` rivi näytetään; avaa vastaava
  `log_*.txt` tulostehakemistosta nähdäksesi koko pinon jäljityksen.
- Yksittäisen muistikirjan epäonnistumisen enimmäiskesto on `-Timeout` (solua kohti), joten jumiutunut
  human-in-the-loop-solu näkyy muodossa `StdinNotImplementedError` sen sijaan, että suoritus jäisi jumiin.

## Oppitunnit, jotka vaativat lisäresursseja (joiden odotetaan epäonnistuvan ilman niitä)
| Oppitunti | Lisävaatimus |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, avain) — käytettävissä on muistissa toimiva varapolku |
| 11 MCP / GitHub | GitHub MCP -palvelin + PAT |
| 13 memory (cognee) | `cognee` määritettynä mallipalveluntarjoajalla |
| 15 browser-use | Playwright-selaimet asennettuina (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local -suoritusaika + ladattu Qwen-malli (laitteessa, ei pilvessä) |
| `*-dotnet-*` muistikirjat | .NET Interactive -ydin (oletusarvoisesti poissuljettu; käytä `-IncludeDotnet`) |

## Raportointi
Tee yhteenveto PASS/FAIL-taulukkona oppitunnin mukaan ryhmiteltynä. Erota todelliset regressiot
(koodi-/ja määritysvirheistä, jotka on korjattava) ympäristöpuutteista (puuttuva Search/Foundry Local/PAT),
ja mainitse epäonnistuva `log_*.txt` kunkin todellisen virheen osalta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->