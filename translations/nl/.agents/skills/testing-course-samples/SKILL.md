---
name: testing-course-samples
---
# Cursusvoorbeelden testen

Controleer of de lesnotebooks en codevoorbeelden werken met een actieve
Microsoft Foundry / Azure OpenAI-configuratie. De repo bevat een runner op
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) die
elke Python-notebook headless uitvoert en een matrix met GESLAAGD//MISLUKT afdrukt.

## Wanneer te gebruiken
- "Controleer alle notebooks / voorbeelden met mijn Azure-abonnement."
- "Voer een smoke-test van de cursus uit na het bijwerken van packages of wijzigen van modellen."
- "Welke lessen slagen nog / falen live?"

Gebruik **dit** niet voor de GitHub Action AI Smoke Test (die *geïmplementeerde*
gehoste agents valideert — zie [`tests/README.md`](../../../tests/README.md)). Deze skill
voert de notebooks lokaal uit.

## Vereisten (eerst controleren)
Voordat je Python start of afhankelijkheden installeert, bekijk je de runner en de
inhoud van elke notebook die je wilt uitvoeren. Gebruik `-List` om de selectie vooraf te bekijken
zonder Python te starten. Voer geen niet-beoordeelde PR-branches of gemanipuleerde clones
uit in een omgeving met inloggegevens.

1. **Python 3.12+** met cursusdependencies: `python -m pip install -r requirements.txt`
   plus de executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` in de repo-hoofdmap** (kopieer van [`.env.example`](../../../../../.env.example)) met ten minste:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry-projectendpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — een niet-verouderde deployment (bijv. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) en `AZURE_OPENAI_DEPLOYMENT`
     voor lessen die rechtstreeks Azure OpenAI aanroepen (Les 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** voltooid — voorbeelden verifiëren zich met `AzureCliCredential` (Entra ID, zonder sleutel).
4. Controleer of de modeldeployment bestaat:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## De validatie uitvoeren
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
Uitvoering wordt veilig afgebroken zonder `-TrustSelectedNotebooks` en een selectie
(`-Filter`, `-Only`, of `-All`). `-All` kan niet worden gecombineerd met selectiefilters.
Filters zijn handige selectors, geen beveiligingsgrenzen; brede wildcards kunnen
nieuw toegevoegde notebooks bevatten. Controleer de geselecteerde inhoud, niet alleen bestandsnamen.

De vertrouwensbevestiging is **geen sandbox**, handtekeningcontrole of garantie dat
een notebook veilig is. Notebookcode wordt uitgevoerd met de rechten van je gebruiker en heeft toegang tot
leesbare bestanden (waaronder `.env`), overgeërfde omgevingsvariabelen, netwerkbronnen
en beschikbare Azure-inloggegevens. Een bijgehouden notebook of schone Git-boom
bewijst geen vertrouwen. Een kwaadwillig aangepaste runner kan zijn eigen beveiligingsbarrière verwijderen.
Gebruik een vertrouwde runner en afzonderlijk afgedwongen isolatie zonder inloggegevens of
gevoelige mounts als je echt niet-vertrouwde code moet inspecteren of uitvoeren.

Het script schrijft uitgevoerde kopieën, logs per notebook en `results.json` naar
`$env:TEMP\aiab-nbval` en eindigt met het aantal fouten.

Tijdelijke fouten (HTTP 429-limieten op een gedeeld abonnement, een incidentele
`AzureCliCredential` tokenstoring of time-out) worden automatisch opnieuw geprobeerd
(`-Retries`, standaard 2 keer, met `-RetryDelaySeconds` back-off, standaard 20). Als een
modeldeployment regelmatig 429-fouten geeft, controleer dan het GlobalStandard-
TPM-quotum (`az cognitiveservices usage list -l <region>`) — het verhogen van de capaciteit van één
deployment helpt niet wanneer het *abonnements-* quotum is uitgeput.

## Resultaten interpreteren
- `PASS` — de notebook is van begin tot eind uitgevoerd zonder cel-fout.
- `FAIL` — de eerste `*Error` / `*Exception` regel wordt weergegeven; open de bijbehorende
  `log_*.txt` in de uitvoermap voor de volledige stacktrace.
- Een fout in één notebook wordt begrensd door `-Timeout` (per cel), zodat een vastgelopen
  human-in-the-loop-cel wordt weergegeven als `StdinNotImplementedError` in plaats van dat deze blijft hangen.

## Lessen die extra resources nodig hebben (zullen naar verwachting zonder deze mislukken)
| Les | Extra vereiste |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, sleutel) — heeft een terugvalpad in het geheugen |
| 11 MCP / GitHub | GitHub MCP-server + PAT |
| 13 memory (cognee) | `cognee` geconfigureerd met een modelprovider |
| 15 browser-use | Playwright-browsers geïnstalleerd (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local-runtime + een gedownload Qwen-model (op apparaat, geen cloud) |
| `*-dotnet-*` notebooks | .NET Interactive-kernel (standaard uitgesloten; gebruik `-IncludeDotnet`) |

## Terugrapporteren
Vat samen als een tabel met GESLAAGD//MISLUKT, gegroepeerd per les. Scheid echte regressies
(in code/van configuratiefouten om op te lossen) van ontbrekende omgevingsvereisten (ontbrekende Search/Foundry Local/PAT),
en vermeld de falende `log_*.txt` voor elke echte fout.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->