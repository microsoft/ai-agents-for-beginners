---
name: testing-course-samples
---
# Testing av kurseksemplene

Kontroller at leksjonsnotatbøkene og kodeeksemplene kjører mot en aktiv
Microsoft Foundry / Azure OpenAI-konfigurasjon. Repoet inneholder en kjører på
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) som
kjører alle Python-notatbøkene uten brukergrensesnitt og skriver ut en PASS/FAIL-matrise.

## Når du skal bruke
- «Valider alle notatbøkene / og eksemplene mot Azure-abonnementet mitt.»
- «Røyk-test kurset etter oppgradering av pakker eller endring av modeller.»
- «Hvilke leksjoner består / eller stryker i et aktivt miljø?»

Ikke **bruk** dette til GitHub-handlingen AI Smoke Test (som validerer *distribuerte*
vertsagenter – se [`tests/README.md`](../../../tests/README.md)). Denne ferdigheten
kjører notatbøkene lokalt.

## Forutsetninger (sjekk først)
Før du starter Python eller installerer avhengigheter, bør du gjennomgå kjøreren og
innholdet i hver notatbok du planlegger å kjøre. Bruk `-List` for å forhåndsvise utvalget
uten å starte Python. Ikke kjør uprøvde PR-grener eller manipulerte kloner
i et miljø med tilgang til legitimasjonsopplysninger.

1. **Python 3.12+** med kursavhengigheter: `python -m pip install -r requirements.txt`
   samt kjøreren: `python -m pip install nbconvert ipykernel`.
2. **`.env` i rotkatalogen til repoet** (kopier fra [`.env.example`](../../../../../.env.example)) med minst:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry-prosjektendepunkt
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — en distribusjon som ikke er foreldet (f.eks. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) og `AZURE_OPENAI_DEPLOYMENT`
     for leksjoner som kaller Azure OpenAI direkte (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** fullført — eksemplene autentiserer med `AzureCliCredential` (Entra ID, uten nøkkel).
4. Kontroller at modelldistribusjonen finnes:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Kjøre valideringen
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
Kjøringen stopper uten `-TrustSelectedNotebooks` og et utvalg
(`-Filter`, `-Only`, eller `-All`). `-All` kan ikke kombineres med utvalgsfiltre.
Filtre er praktiske utvelgere, ikke sikkerhetsgrenser; brede jokertegn kan
inkludere nylig tilføyde notatbøker. Gjennomgå det valgte innholdet, ikke bare filnavnene.

Tillitserklæringen er **ingen sandkasse,**, signaturkontroll eller garanti for at
en notatbok er trygg. Notatbokskode kjører med brukerrettighetene dine og kan få tilgang til
filer som kan leses (inkludert `.env`), arvede miljøvariabler, nettverksressurser
og tilgjengelige Azure-legitimasjonsopplysninger. En sporet notatbok eller et rent Git-tre
beviser ikke at noe er til å stole på. En ondsinnet endret kjører kan fjerne sin egen sperre.
Bruk en pålitelig kjører og separat håndhevet isolasjon uten legitimasjonsopplysninger eller
sensitive monteringer hvis du må undersøke eller kjøre faktisk ikke-klarert kode.

Skriptet skriver kjørte kopier, logger per notatbok og `results.json` til
`$env:TEMP\aiab-nbval` og avslutter med antall feil.

Forbigående feil (HTTP 429-begrensninger på et delt abonnement, en og annen
`AzureCliCredential` token-hikke eller tidsavbrudd) prøves automatisk på nytt
(`-Retries`, standard 2, med `-RetryDelaySeconds` tilbakekobling, standard 20). Hvis en
modelldistribusjon regelmessig får 429-feil, kontroller GlobalStandard-
TPM-kvoten (`az cognitiveservices usage list -l <region>`) — å øke kapasiteten til én enkelt
distribusjonskapasitet hjelper ikke når *abonnementets* kvote er oppbrukt.

## Tolke resultater
- `PASS` — notatboken kjørte fra start til slutt uten cellefeil.
- `FAIL` — den første `*Error` / `*Exception` linjen vises; åpne den tilhørende
  `log_*.txt` i utdatakatalogen for hele stacktracen.
- Feil i én enkelt notatbok begrenses av `-Timeout` (per celle), slik at en fastlåst
  human-in-the-loop-celle vises som `StdinNotImplementedError` i stedet for å henge.

## Leksjoner som trenger ekstra ressurser (forventes å feile uten dem)
| Leksjon | Ekstra krav |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, nøkkel) — har en reservebane i minnet |
| 11 MCP / GitHub | GitHub MCP-server + PAT |
| 13 memory (cognee) | `cognee` konfigurert med en modelltilbyder |
| 15 browser-use | Playwright-nettlesere installert (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local-kjøretid + en nedlastet Qwen-modell (på enheten, ingen sky) |
| `*-dotnet-*` notatbøker | .NET Interactive-kjerne (utelatt som standard; bruk `-IncludeDotnet`) |

## Rapportering tilbake
Oppsummer som en PASS/FAIL-tabell gruppert etter leksjon. Skill reelle regresjoner
(kode/og konfigurasjonsfeil som må rettes) fra mangler i miljøet (manglende Search/Foundry Local/PAT),
og oppgi den feilende `log_*.txt` for hver reelle feil.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->