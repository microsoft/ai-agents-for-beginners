---
name: testing-course-samples
---
# Test af kursuseksemplerne

Kontrollér, at lektionsnotebooks og kodeeksempler kører mod en aktiv
Microsoft Foundry / Azure OpenAI-opsætning. Repoet indeholder en runner på
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) der
udfører hver Python-notebook uden brugergrænseflade og udskriver en PASS/FAIL-matrix.

## Hvornår skal det bruges
- "Validér alle notebooks / eksempler mod mit Azure-abonnement."
- "Smoke-test kurset efter opgradering af pakker eller ændring af modeller."
- "Hvilke lektioner består stadig / fejler live?"

Brug **ikke** dette til GitHub-handlingen AI Smoke Test (der validerer *udrullede*
hostede agenter — se [`tests/README.md`](../../../tests/README.md)). Denne færdighed
kører notebooks lokalt.

## Forudsætninger (kontrollér først)
Før du starter Python eller installerer afhængigheder, skal du gennemgå runneren og
indholdet af hver notebook, du planlægger at køre. Brug `-List` for at få vist udvalget
uden at starte Python. Kør ikke ikke-gennemgåede PR-grene eller manipulerede kloner
i et miljø med adgangsoplysninger.

1. **Python 3.12+** med kursusafhængigheder: `python -m pip install -r requirements.txt`
   samt eksekveringsværktøjet: `python -m pip install nbconvert ipykernel`.
2. **`.env` i repoets rodmappe** (kopiér fra [`.env.example`](../../../../../.env.example)) med mindst:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry-projektets endpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — en ikke-forældet deployment (f.eks. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) og `AZURE_OPENAI_DEPLOYMENT`
     til lektioner, der kalder Azure OpenAI direkte (Lektion 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** fuldført — eksemplerne godkender med `AzureCliCredential` (Entra ID, uden nøgle).
4. Kontrollér, at modeldeploymenten findes:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Kørsel af valideringen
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
Kørsel fejler lukket uden `-TrustSelectedNotebooks` og et udvalg
(`-Filter`, `-Only`, eller `-All`). `-All` kan ikke kombineres med udvalgsfiltre.
Filtre er bekvemmelighedsbaserede udvælgere, ikke sikkerhedsgrænser; brede jokertegn kan
inkludere nyligt tilføjede notebooks. Gennemgå det valgte indhold, ikke kun filnavnene.

Tillidserklæringen er **ikke en sandbox**, signaturkontrol eller garanti for, at
en notebook er sikker. Notebook-kode kører med dine brugerrettigheder og kan få adgang til
læsbare filer (herunder `.env`), nedarvede miljøvariabler, netværksressourcer
og tilgængelige Azure-legitimationsoplysninger. En versionsstyret notebook eller et rent Git-træ
etablerer ikke tillid. En ondsindet ændret runner kan fjerne sin egen spærring.
Brug en betroet runner og separat håndhævet isolation uden legitimationsoplysninger eller
følsomme mounts, hvis du skal inspicere eller køre reelt ikke-betroet kode.

Scriptet skriver kørte kopier, logfiler for hver notebook og `results.json` til
`$env:TEMP\aiab-nbval` og afslutter med antallet af fejl.

Forbigående fejl (HTTP 429-ratebegrænsninger for delte abonnementer, et lejlighedsvist
`AzureCliCredential` tokenproblem eller timeout) forsøges automatisk igen
(`-Retries`, standard 2, med `-RetryDelaySeconds` backoff, standard 20). Hvis en
modeldeployment regelmæssigt giver 429-fejl, skal du kontrollere abonnementets GlobalStandard
TPM-kvote (`az cognitiveservices usage list -l <region>`) — at øge kapaciteten for en enkelt
deployment hjælper ikke, når *abonnementets* kvote er opbrugt.

## Fortolkning af resultater
- `PASS` — notebooken kørte fra start til slut uden cellefejl.
- `FAIL` — den første `*Error` / `*Exception` linje vises; åbn den tilsvarende
  `log_*.txt` i outputmappen for hele stacktracen.
- En enkelt notebooks fejl begrænses af `-Timeout` (pr. celle), så en fastlåst
  human-in-the-loop-celle vises som `StdinNotImplementedError` i stedet for at hænge.

## Lektioner, der kræver ekstra ressourcer (forventes at fejle uden dem)
| Lektion | Ekstra krav |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, nøgle) — har en fallbacksti i hukommelsen |
| 11 MCP / GitHub | GitHub MCP-server + PAT |
| 13 memory (cognee) | `cognee` konfigureret med en modeludbyder |
| 15 browser-use | Playwright-browsere installeret (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local-runtime + en downloadet Qwen-model (på enheden, ingen sky) |
| `*-dotnet-*` notebooks | .NET Interactive-kerne (udeladt som standard; brug `-IncludeDotnet`) |

## Rapportering
Opsummér som en PASS/FAIL-tabel grupperet efter lektion. Adskil reelle regressioner
(kode/konfigurationsfejl, der skal rettes) fra mangler i miljøet (manglende Search/Foundry Local/PAT),
og angiv den fejlende `log_*.txt` for hver reel fejl.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->