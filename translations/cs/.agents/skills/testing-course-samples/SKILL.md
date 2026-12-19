---
name: testing-course-samples
description: Použijte, když máte ověřit, otestovat, provést smoke test nebo spustit
  notebook kurzu a ukázky kódu v živé konfiguraci Microsoft Foundry / Azure OpenAI.
  Zahrnuje nastavení prostředí (.env, az login, balíčky), skript scripts/validate-notebooks.ps1,
  interpretaci výsledků PASS/FAIL a informace o tom, které lekce vyžadují další prostředky
  (Azure AI Search, GitHub MCP, Foundry Local, Playwright).
---
# Testování ukázkových materiálů kurzu

Ověřte, že výukové notebooky a ukázky kódu fungují s aktivním
Microsoft Foundry / nastavením Azure OpenAI. Repo obsahuje spouštěč na adrese
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) který
spustí každý notebook Python bezobslužně a vypíše matici PASS/FAIL.

## Kdy použít
- „Ověřit všechny notebooky / ukázky v rámci mého předplatného Azure.“
- „Otestovat kurz po aktualizaci balíčků nebo změně modelů.“
- „Které lekce stále procházejí / selhávají při běhu naživo?“

V žádném případě **ne** používejte toto pro akci GitHub AI Smoke Test (která ověřuje *nasazené*
hostované agenty — viz [`tests/README.md`](../../../tests/README.md)). Tato dovednost
spouští notebooky lokálně.

## Předpoklady (nejprve zkontrolujte)
Než spustíte Python nebo nainstalujete závislosti, zkontrolujte spouštěč a
obsah každého notebooku, který chcete spustit. Pomocí `-List` si můžete zobrazit náhled výběru
bez spuštění Pythonu. Nespouštějte nezkontrolované větve PR ani upravené klony
v prostředí s přístupovými údaji.

1. **Python 3.12+** se závislostmi kurzu: `python -m pip install -r requirements.txt`
   a také spouštěč: `python -m pip install nbconvert ipykernel`.
2. **`.env` v kořenové složce repozitáře** (zkopírujte z [`.env.example`](../../../../../.env.example)) s alespoň těmito údaji:
   - `AZURE_AI_PROJECT_ENDPOINT` — koncový bod projektu Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — nasazení, jehož používání nebylo ukončeno (např. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) a `AZURE_OPENAI_DEPLOYMENT`
     pro lekce, které volají Azure OpenAI přímo (Lekce 06, 02-azure-openai, předání v lekci 14/člověku).
3. **`az login`** dokončeno — ukázky se ověřují pomocí `AzureCliCredential` (Entra ID bez klíče).
4. Ověřte, že nasazení modelu existuje:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Spuštění ověření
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
Provádění se při absenci údajů ukončí bez spuštění `-TrustSelectedNotebooks` a výběru
(`-Filter`, `-Only`, nebo `-All`). `-All` nelze kombinovat s filtry výběru.
Filtry slouží k pohodlnému výběru, nejsou bezpečnostní hranicí; široké zástupné znaky mohou
zahrnout nově přidané notebooky. Zkontrolujte vybraný obsah, nejen názvy souborů.

Potvrzení důvěryhodnosti není **izolované prostředí**, ověření podpisu ani záruka, že
je notebook bezpečný. Kód notebooku se spouští s oprávněními vašeho uživatelského účtu a může přistupovat k
čitelným souborům (včetně `.env`), zděděných proměnných prostředí, síťovým
prostředkům a dostupným přihlašovacím údajům Azure. Sledovaný notebook ani čistý strom Git
nezaručují důvěryhodnost. Škodlivě upravený spouštěč může odstranit vlastní ochrannou bránu.
Pokud potřebujete kontrolovat nebo spouštět skutečně nedůvěryhodný kód, použijte důvěryhodný spouštěč a samostatně vynucené izolované prostředí bez přihlašovacích údajů či
citlivých připojených svazků.

Skript ukládá spuštěné kopie, protokoly pro jednotlivé notebooky a `results.json` do
`$env:TEMP\aiab-nbval` a končí s návratovým kódem odpovídajícím počtu chyb.

Dočasné chyby (omezení HTTP 429 při sdílení předplatného, občasné potíže s
`AzureCliCredential` tokenem nebo překročení časového limitu) se automaticky opakují
(`-Retries`, výchozí počet je 2, s `-RetryDelaySeconds` prodlevou, výchozí je 20). Pokud
nasazení modelu pravidelně vrací chybu 429, zkontrolujte kvótu GlobalStandard
TPM (`az cognitiveservices usage list -l <region>`) — navýšení kapacity jednoho
nasazení nepomůže, pokud je vyčerpaná *kvóta* předplatného.

## Interpretace výsledků
- `PASS` — notebook proběhl od začátku do konce bez chyby v buňce.
- `FAIL` — zobrazí se první `*Error` / `*Exception` řádek; úplný výpis chyby otevřete v odpovídajícím
  `log_*.txt` ve výstupním adresáři.
- Selhání jednoho notebooku je omezeno na `-Timeout` (za buňku), takže zaseknutá buňka s člověkem v procesu se zobrazí jako
  místo toho, aby způsobila zablokování. `StdinNotImplementedError` místo zablokování.

## Lekce vyžadující další prostředky (očekává se, že bez nich selžou)
| Lekce | Další požadavek |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, klíč) — má záložní cestu s využitím paměti |
| 11 MCP / GitHub | server GitHub MCP + PAT |
| 13 memory (cognee) | `cognee` nakonfigurovaný s poskytovatelem modelu |
| 15 browser-use | nainstalované prohlížeče Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | prostředí Foundry Local + stažený model Qwen (lokálně, bez cloudu) |
| `*-dotnet-*` notebooky | jádro .NET Interactive (ve výchozím nastavení vyloučeno; použijte `-IncludeDotnet`) |

## Zpětné hlášení
Shrňte výsledky v tabulce PASS/FAIL seskupené podle lekcí. Oddělte skutečné regrese
(kódu/chyby konfigurace, které je třeba opravit) od nedostatků prostředí (chybějící Search/Foundry Local/PAT),
a u každého skutečného selhání uveďte příslušný `log_*.txt` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->