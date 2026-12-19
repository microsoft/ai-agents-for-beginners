---
name: testing-course-samples
description: Použite, keď vás požiadajú o overenie, testovanie, smoke test alebo spustenie
  kurzového notebooku a ukážok kódu v konfigurácii Microsoft Foundry / Azure OpenAI.
  Zahŕňa nastavenie prostredia (.env, az login, balíky), spúšťací skript scripts/validate-notebooks.ps1,
  interpretáciu výsledkov PASS/FAIL a informácie o tom, ktoré lekcie vyžadujú ďalšie
  zdroje (Azure AI Search, GitHub MCP, Foundry Local, Playwright).
---
# Testovanie ukážok kurzu

Overte, či výukové notebooky a ukážky kódu fungujú voči aktívnemu
Microsoft Foundry / nastaveniu Azure OpenAI. Repo obsahuje spúšťač na
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ktorý
spúšťa každý notebook Pythonu bez používateľského rozhrania a vypisuje maticu PASS/FAIL

## Kedy použiť
- „Overiť všetky notebooky / a ukážky v mojom predplatnom Azure.“
- „Rýchlo otestovať kurz po aktualizácii balíkov alebo zmene modelov.“
- „Ktoré lekcie stále fungujú / alebo zlyhávajú v reálnom prostredí?“

Toto **nepoužívajte** na akciu AI Smoke Test GitHub Action (ktorá overuje *nasadených*
hostovaných agentov — pozrite si [`tests/README.md`](../../../tests/README.md)). Táto zručnosť
spúšťa notebooky lokálne.

## Predpoklady (najprv skontrolujte)
Pred spustením Pythonu alebo inštaláciou závislostí skontrolujte spúšťač a
obsah každého notebooku, ktorý plánujete spustiť. Použite `-List` na zobrazenie výberu
bez spustenia Pythonu. Nespúšťajte neskontrolované vetvy PR ani upravené klony
v prostredí s prístupovými údajmi.

1. **Python 3.12+** so závislosťami kurzu: `python -m pip install -r requirements.txt`
   a tiež spúšťač: `python -m pip install nbconvert ipykernel`.
2. **`.env` v koreňovom adresári repozitára** (skopírujte z [`.env.example`](../../../../../.env.example)) aspoň s týmito položkami:
   - `AZURE_AI_PROJECT_ENDPOINT` — koncový bod projektu Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — neukončené nasadenie (napr. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) a `AZURE_OPENAI_DEPLOYMENT`
     pre lekcie, ktoré priamo volajú Azure OpenAI (Lekcia 06, 02-azure-openai, odovzdanie v lekcii 14, ľudská kontrola/človek v slučke).
3. **`az login`** dokončené — ukážky sa overujú pomocou `AzureCliCredential` (Entra ID, bez kľúča).
4. Overte, či nasadenie modelu existuje:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Spustenie overenia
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
Spúšťanie sa bezpečne ukončí bez `-TrustSelectedNotebooks` a výberu
(`-Filter`, `-Only`ani `-All`). `-All` nemožno kombinovať s filtrami výberu.
Filtre slúžia na pohodlný výber, nie sú bezpečnostnými hranicami; široké zástupné znaky môžu
zahrnúť aj novo pridané notebooky. Skontrolujte vybraný obsah, nielen názvy súborov.

Potvrdenie dôveryhodnosti **nie je sandbox**, kontrola podpisu ani záruka, že
je notebook bezpečný. Kód notebooku sa spúšťa s oprávneniami vášho používateľského účtu a môže pristupovať k
súborom, ktoré možno čítať (vrátane `.env`), zdedených premenných prostredia, sieťových
zdrojov a dostupných poverení Azure. Sledovanie notebooku v Gite ani čistý pracovný strom Git
nezaručujú dôveryhodnosť. Škodlivo upravený spúšťač môže odstrániť vlastnú ochrannú bránu.
Ak potrebujete skúmať alebo spúšťať skutočne nedôveryhodný kód, použite dôveryhodný spúšťač a samostatne vynútenú izoláciu bez poverení či
citlivých pripojených zväzkov.

Skript zapisuje spustené kópie, protokoly pre jednotlivé notebooky a `results.json` do
`$env:TEMP\aiab-nbval` a skončí s počtom zlyhaní.

Dočasné zlyhania (limity HTTP 429 pri zdieľanom predplatnom, občasné
`AzureCliCredential` zaseknutie tokenu alebo časový limit) sa automaticky opakujú
(`-Retries`, predvolene 2-krát, s `-RetryDelaySeconds` oneskorením medzi pokusmi, predvolene 20). Ak sa
nasadenie modelu pravidelne stretáva s chybou 429, skontrolujte GlobalStandard v predplatnom
kvótu TPM (`az cognitiveservices usage list -l <region>`) — zvýšenie kapacity jedného
nasadenia nepomôže, keď je *predplatné* vyčerpané.

## Interpretácia výsledkov
- `PASS` — notebook sa spustil od začiatku do konca bez chyby v bunke.
- `FAIL` — zobrazí sa prvý `*Error` / `*Exception` riadok; úplné trasovanie otvorte v zodpovedajúcom
  `log_*.txt` v adresári s výstupmi.
- Zlyhanie jedného notebooku je obmedzené `-Timeout` (na jednu bunku), takže zaseknutá bunka
  s ľudskou kontrolou sa prejaví ako `StdinNotImplementedError` namiesto nekonečného čakania.

## Lekcie, ktoré vyžadujú ďalšie zdroje (očakáva sa, že bez nich zlyhajú)
| Lekcia | Ďalšia požiadavka |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, kľúč) — má záložnú cestu využívajúcu pamäť |
| 11 MCP / GitHub | server GitHub MCP + PAT |
| 13 pamäť (cognee) | `cognee` nakonfigurované s poskytovateľom modelu |
| 15 browser-use | nainštalované prehliadače Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 lokálny agent | prostredie Foundry Local + stiahnutý model Qwen (priamo v zariadení, bez cloudu) |
| `*-dotnet-*` notebooky | jadro .NET Interactive (predvolene vylúčené; použite `-IncludeDotnet`) |

## Nahlásenie výsledkov
Zhrňte výsledky do tabuľky PASS/a FAIL zoradenej podľa lekcií. Oddeľte skutočné regresie
(kódu/a konfiguračné chyby, ktoré treba opraviť,) od nedostatkov prostredia (chýbajúce Search/Foundry Local/PAT),
a pri každom skutočnom zlyhaní uveďte neúspešný `log_*.txt` pre každé skutočné zlyhanie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->