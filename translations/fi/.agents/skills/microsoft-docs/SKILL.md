---
name: microsoft-docs
---
# Microsoft Docs

Tutkimustaito Microsoft-teknologiaympäristöön. Kattaa learn.microsoft.com-sivuston ja sen ulkopuolella olevan dokumentaation (VS Code-, GitHub- ja Aspire-repositoriot sekä Agent Framework -repositoriot).

---

## Oletus: Microsoft Learn MCP

Käytä näitä työkaluja **kaikkeen learn.microsoft.com-sivuston sisältöön** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows ja paljon muuta. Tämä on ensisijainen työkalu valtaosaan Microsoftin dokumentaatiota koskevista kyselyistä.

| Työkalu | Tarkoitus |
|------|---------|
| `microsoft_docs_search` | Hae learn.microsoft.com-sivustolta käsitteitä, oppaita, opastusartikkeleita ja määrityksiä |
| `microsoft_code_sample_search` | Etsi toimivia koodikatkelmia Learn-dokumenteista. Välitä `language` (`python`, `csharp`jne.) parhaiden tulosten saamiseksi |
| `microsoft_docs_fetch` | Hae tietyn URL-osoitteen koko sivun sisältö (kun hakutulosten katkelmat eivät riitä) |

Käytä `microsoft_docs_fetch` haun jälkeen, kun tarvitset kokonaisia opastusartikkeleita, kaikkia määritysvaihtoehtoja tai kun hakutulosten katkelmat on katkaistu.

---

## Poikkeukset: milloin käyttää muita työkaluja

Seuraavat kategoriat ovat **muualla kuin** learn.microsoft.com-sivustolla. Käytä sen sijaan määritettyä työkalua.

### Aspire — käytä Aspire MCP Serveriä (ensisijainen) tai Context7

Aspire-dokumentaatio on osoitteessa **aspire.dev**, ei Learnissa. Paras työkalu riippuu Aspire CLI -versiostasi:

**CLI 13.2+** (suositeltu) — Aspire MCP -palvelimessa on sisäänrakennetut dokumentaatiohakutyökalut:

| MCP-työkalu | Kuvaus |
|----------|-------------|
| `list_docs` | Luettelee kaiken aspire.dev-sivustolla saatavilla olevan dokumentaation |
| `search_docs` | Painotettu leksikaalinen haku aspire.dev-sivuston sisällöstä |
| `get_doc` | Hakee tietyn dokumentin sen slug-tunnisteen perusteella |

Nämä sisältyvät Aspire CLI 13.2:een ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Päivittäminen: `aspire update --self --channel daily`.

**CLI 13.1** — MCP-palvelin tarjoaa integraatioiden haun (`list_integrations`, `get_integration_docs`) mutta **ei** dokumentaatiohakua. Käytä sen sijaan Context7:ää:

| Kirjaston tunnus | Käyttötarkoitus |
|---|---|
| `/microsoft/aspire.dev` | Ensisijainen — oppaat, integraatiot, CLI-viite ja käyttöönotto |
| `/microsoft/aspire` | Suorituksenaikainen lähdekoodi — API:n sisäiset yksityiskohdat ja toteutustiedot |
| `/communitytoolkit/aspire` | Yhteisön integraatiot — Go, Java, Node.js, Ollama |

### VS Code — käytä Context7:ää

VS Code -dokumentaatio on osoitteessa **code.visualstudio.com**, ei Learnissa.

| Kirjaston tunnus | Käyttötarkoitus |
|---|---|
| `/websites/code_visualstudio` | Käyttäjädokumentaatio — asetukset, ominaisuudet, virheenjäljitys ja etäkehitys |
| `/websites/code_visualstudio_api` | Laajennusten API — webview-näkymät, TreeView-näkymät, komennot ja osallistumiskohdat |

### GitHub — käytä Context7:ää

GitHub-dokumentaatio on osoitteessa **docs.github.com** ja **cli.github.com**.

| Kirjaston tunnus | Käyttötarkoitus |
|---|---|
| `/websites/github_en` | Actions, API, repositoriot, tietoturva, hallinta ja Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) komennot ja liput |

### Agent Framework — käytä Learn MCP:tä ja Context7:ää

Agent Framework -opastusartikkelit ovat learn.microsoft.com-sivustolla (käytä `microsoft_docs_search`), mutta **GitHub-repositoriossa** on API-tason yksityiskohtia, jotka ovat usein julkaistua dokumentaatiota ajantasaisempia — erityisesti DevUI REST API -viite, CLI-asetukset ja .NET-integraatio.

| Kirjaston tunnus | Käyttötarkoitus |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Opastusartikkelit — DevUI-oppaat, jäljitys ja työnkulkujen orkestrointi |
| `/microsoft/agent-framework` | API-yksityiskohdat — DevUI REST -päätepisteet, CLI-liput, todennus ja .NET `AddDevUI`/`MapDevUI` |

**DevUI-vinkki:** Hae Learn-sivuston lähteestä toimintaohjeita ja sitten repositorion lähteestä API-tason lisätietoja (päätepisteiden skeemat, välityspalvelimen määritys ja todennustunnukset).

---

## Context7:n määritys

Selvitä Context7-kyselyissä ensin kirjaston tunnus (kerran istuntoa kohden):

1. Kutsu `mcp_context7_resolve-library-id` ja anna teknologian nimi
2. Kutsu `mcp_context7_query-docs` ja anna palautettu kirjaston tunnus sekä täsmällinen kysely

---

## Tehokkaiden kyselyjen kirjoittaminen

Ole täsmällinen — sisällytä versio, tavoite ja kieli:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Sisällytä konteksti:
- **Versio** tarvittaessa (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Tehtävän tavoite** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Kieli** monikielistä dokumentaatiota varten (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->