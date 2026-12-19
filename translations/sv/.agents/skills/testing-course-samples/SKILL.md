---
name: testing-course-samples
description: Används när du ombeds att validera, testa, röktesta eller köra kursens
  anteckningsböcker och kodexempel mot en aktiv Microsoft Foundry-/Azure OpenAI-konfiguration.
  Omfattar miljökonfiguration (.env, az login, paket), skriptet scripts/validate-notebooks.ps1,
  tolkning av PASS/FAIL-resultat och vilka lektioner som behöver ytterligare resurser
  (Azure AI Search, GitHub MCP, Foundry Local, Playwright).
---
# Testa kursens exempel

Kontrollera att lektionsanteckningsböckerna och kodexemplen körs mot en aktiv
Microsoft Foundry / Azure OpenAI-konfiguration. Repot innehåller en körning via
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) som
kör varje Python-anteckningsbok utan gränssnitt och skriver ut en PASS/FAIL-matris.

## När du ska använda
- ”Validera alla anteckningsböcker / exempel mot min Azure-prenumeration.”
- ”Gör ett röktest av kursen efter att ha uppgraderat paket eller ändrat modeller.”
- ”Vilka lektioner klarar fortfarande / misslyckas i en livekörning?”

Använd **inte** detta för GitHub-åtgärden AI Smoke Test (som validerar *distribuerade*
värdbaserade agenter – se [`tests/README.md`](../../../tests/README.md)). Den här färdigheten
kör anteckningsböckerna lokalt.

## Förutsättningar (kontrollera först)
Innan du startar Python eller installerar beroenden granskar du köraren och
innehållet i varje anteckningsbok som du planerar att köra. Använd `-List` för att förhandsgranska urvalet
utan att starta Python. Kör inte ogranskade PR-grenar eller manipulerade kloner
i en miljö med autentiseringsuppgifter.

1. **Python 3.12+** med kursens beroenden: `python -m pip install -r requirements.txt`
   plus exekveraren: `python -m pip install nbconvert ipykernel`.
2. **`.env` i repots rot** (kopiera från [`.env.example`](../../../../../.env.example)) med minst:
   - `AZURE_AI_PROJECT_ENDPOINT` – Foundry-projektets slutpunkt
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — en icke inaktuell distribution (t.ex. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) och `AZURE_OPENAI_DEPLOYMENT`
     för lektioner som anropar Azure OpenAI direkt (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** slutfört — exemplen autentiserar med `AzureCliCredential` (Entra ID, utan nyckel).
4. Verifiera att modelldistributionen finns:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Köra valideringen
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
Körningen misslyckas säkert utan `-TrustSelectedNotebooks` och ett urval
(`-Filter`, `-Only`eller `-All`). `-All` kan inte kombineras med urvalsfilter.
Filter är bekvämlighetsfunktioner, inte säkerhetsgränser; breda jokertecken kan
inkludera nyligen tillagda anteckningsböcker. Granska det valda innehållet, inte bara filnamnen.

Förtroendebekräftelsen är **inte en sandlåda**, signaturkontroll eller garanti för att
en anteckningsbok är säker. Anteckningsbokskod körs med dina användarbehörigheter och kan komma åt
läsbara filer (inklusive `.env`), ärvda miljövariabler och nätverksresurser
samt tillgängliga Azure-autentiseringsuppgifter. En spårad anteckningsbok eller ett rent Git-träd
etablerar inte förtroende. En skadligt modifierad körning kan ta bort sin egen spärr.
Använd en betrodd körning och separat upprätthållen isolering utan autentiseringsuppgifter eller
känsliga monteringar om du behöver granska eller köra genuint opålitlig kod.

Skriptet skriver körda kopior, loggar per anteckningsbok och `results.json` till
`$env:TEMP\aiab-nbval` och avslutas med antalet fel.

Tillfälliga fel (HTTP 429-begränsningar för delade prenumerationer, enstaka
`AzureCliCredential` tokenproblem eller tidsgränsöverskridanden) försöks automatiskt igen
(`-Retries`, standardvärde 2, med `-RetryDelaySeconds` backoff, standardvärde 20). Om en
modelldistribution regelbundet får 429, kontrollera prenumerationens GlobalStandard
TPM-kvot (`az cognitiveservices usage list -l <region>`) — att höja kapaciteten för en enskild
distribution hjälper inte när prenumerationens *prenumeration* kvot är uttömd.

## Tolka resultaten
- `PASS` — anteckningsboken kördes från början till slut utan cellfel.
- `FAIL` — den första `*Error` / `*Exception` raden visas; öppna motsvarande
  `log_*.txt` i utdatakatalogen för hela stackspårningen.
- Ett enskilt fel i en anteckningsbok begränsas av `-Timeout` (per cell), så en cell som har fastnat i
  human-in-the-loop-processen visas som `StdinNotImplementedError` i stället för att hänga.

## Lektioner som kräver extra resurser (förväntas misslyckas utan dem)
| Lektion | Extra krav |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, nyckel) — har en reservväg i minnet |
| 11 MCP / GitHub | GitHub MCP-server + PAT |
| 13 minne (cognee) | `cognee` konfigurerad med en modellprovider |
| 15 browser-use | Playwright-webbläsare installerade (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 lokal agent | Foundry Local-körmiljö + en nedladdad Qwen-modell (på enheten, inget moln) |
| `*-dotnet-*` anteckningsböcker | .NET Interactive-kärna (utesluten som standard; använd `-IncludeDotnet`) |

## Återrapportering
Sammanfatta som en PASS/FAIL-tabell grupperad efter lektion. Skilj verkliga regressioner
(i kod/och konfigurationsfel som ska åtgärdas) från miljöbrister (Search saknas/Foundry Local/PAT),
och ange den felande `log_*.txt` för varje verkligt fel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->