---
name: microsoft-docs
description: Søk i offisiell Microsoft-dokumentasjon for å finne konsepter, veiledninger
  og kodeeksempler på tvers av Azure, .NET, Agent Framework, Aspire, VS Code, GitHub
  og mer. Bruker Microsoft Learn MCP som standard, med Context7 og Aspire MCP for
  innhold som ligger utenfor learn.microsoft.com.
---
# Microsoft Docs

Researchferdighet for Microsoft-teknologiøkosystemet. Dekker learn.microsoft.com og dokumentasjon som finnes andre steder (VS Code-, GitHub-, Aspire- og Agent Framework-repoer).

---

## Standard: Microsoft Learn MCP

Bruk disse verktøyene for **alt på learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows med mer. Dette er det primære verktøyet for de aller fleste spørsmål om Microsoft-dokumentasjon.

| Verktøy | Formål |
|------|---------|
| `microsoft_docs_search` | Søk på learn.microsoft.com — konsepter, veiledninger, opplæringer, konfigurasjon |
| `microsoft_code_sample_search` | Finn fungerende kodeeksempler fra Learn-dokumentasjon. Send med `language` (`python`, `csharp`, osv.) for best resultat |
| `microsoft_docs_fetch` | Hent hele sideinnholdet fra en bestemt URL (når søkeresultatene ikke er nok) |

Bruk `microsoft_docs_fetch` etter søk når du trenger komplette opplæringer, alle konfigurasjonsalternativer eller når søkeresultatene er avkortet.

---

## Unntak: Når du bør bruke andre verktøy

Følgende kategorier finnes **utenfor** learn.microsoft.com. Bruk det angitte verktøyet i stedet.

### Aspire — bruk Aspire MCP Server (foretrukket) eller Context7

Aspire-dokumentasjonen finnes på **aspire.dev**, ikke Learn. Det beste verktøyet avhenger av Aspire CLI-versjonen din:

**CLI 13.2+** (anbefalt) — Aspire MCP-serveren har innebygde verktøy for dokumentsøk:

| MCP-verktøy | Beskrivelse |
|----------|-------------|
| `list_docs` | Viser all tilgjengelig dokumentasjon fra aspire.dev |
| `search_docs` | Vektet leksikalsk søk på tvers av innholdet på aspire.dev |
| `get_doc` | Henter et bestemt dokument etter slug |

Disse følger med Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Slik oppdaterer du: `aspire update --self --channel daily`.

**CLI 13.1** — MCP-serveren tilbyr integrasjonsoppslag (`list_integrations`, `get_integration_docs`) men **ikke** dokumentsøk. Bruk Context7 i stedet:

| Bibliotek-ID | Brukes til |
|---|---|
| `/microsoft/aspire.dev` | Primært — veiledninger, integrasjoner, CLI-referanse, utrulling |
| `/microsoft/aspire` | Kildekoden for kjøretiden — API-interner, implementasjonsdetaljer |
| `/communitytoolkit/aspire` | Integrasjoner fra fellesskapet — Go, Java, Node.js, Ollama |

### VS Code — bruk Context7

VS Code-dokumentasjonen finnes på **code.visualstudio.com**, ikke Learn.

| Bibliotek-ID | Brukes til |
|---|---|
| `/websites/code_visualstudio` | Brukerdokumentasjon — innstillinger, funksjoner, feilsøking, ekstern utvikling |
| `/websites/code_visualstudio_api` | Utvidelses-API — webvisninger, TreeViews, kommandoer, utvidelsespunkter |

### GitHub — bruk Context7

GitHub-dokumentasjonen finnes på **docs.github.com** og **cli.github.com**.

| Bibliotek-ID | Brukes til |
|---|---|
| `/websites/github_en` | Actions, API, repoer, sikkerhet, administrasjon, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) kommandoer og flagg |

### Agent Framework — bruk Learn MCP + Context7

Opplæringene for Agent Framework finnes på learn.microsoft.com (bruk `microsoft_docs_search`), men **GitHub-repoet** har API-detaljer som ofte er mer oppdaterte enn den publiserte dokumentasjonen — særlig referansen for DevUI REST API, CLI-alternativer og .NET-integrasjon.

| Bibliotek-ID | Brukes til |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Opplæringer — DevUI-veiledninger, sporing, arbeidsflytorkestrering |
| `/microsoft/agent-framework` | API-detaljer — DevUI REST-endepunkter, CLI-flagg, autentisering, .NET `AddDevUI`/`MapDevUI` |

**Tips om DevUI:** Spør i Learn-nettkildekoden om veiledninger, og deretter i repoets kildekode om API-detaljer (endepunktskjemaer, proxykonfigurasjon, autentiseringstokener).

---

## Konfigurering av Context7

For alle Context7-spørsmål må du først slå opp bibliotek-ID-en (én gang per økt):

1. Kall `mcp_context7_resolve-library-id` med teknologinavnet
2. Kall `mcp_context7_query-docs` med den returnerte bibliotek-ID-en og et konkret spørsmål

---

## Slik skriver du effektive spørsmål

Vær konkret — ta med versjon, formål og språk:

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

Ta med kontekst:
- **Versjon** når det er relevant (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Oppgaveformål** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Språk** for dokumentasjon på flere språk (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->