---
name: testing-course-samples
---
# A kurzuspéldák tesztelése

Ellenőrizze, hogy az oktatóanyagok jegyzetfüzetei és kódmintái működnek-e egy élő
Microsoft Foundry / Azure OpenAI-beállítással. A tárház tartalmaz egy futtatót itt:
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) amely
minden Python-jegyzetfüzetet headless módban futtat, és PASS/FAIL mátrixot ír ki.

## Mikor használja
- „Ellenőrizze az összes jegyzetfüzetet / mintát az Azure-előfizetésemmel.”
- „Futtassa le a kurzus gyors tesztjét csomagfrissítés vagy modellváltás után.”
- „Mely leckék mennek át / a valós környezetben?”

Ne **használja** ezt az AI Smoke Test GitHub Actionhöz, (amely az élesített *üzemeltetett*
ügynököket ellenőrzi — lásd [`tests/README.md`](../../../tests/README.md)). Ez a készség
helyben futtatja a jegyzetfüzeteket.

## Előfeltételek (előzetes ellenőrzése)
A Python indítása vagy a függőségek telepítése előtt tekintse át a futtatót és minden végrehajtani kívánt jegyzetfüzet
tartalmát. Használja a `-List` kiválasztás előnézetéhez
a Python elindítása nélkül. Ne hajtson végre át nem vizsgált PR-ágakat vagy manipulált klónokat
hitelesítő adatokat tartalmazó környezetben.

1. **Python 3.12+** a kurzus függőségeivel: `python -m pip install -r requirements.txt`
   valamint a végrehajtóval: `python -m pip install nbconvert ipykernel`.
2. **`.env` a tárház gyökérkönyvtárában** (másolja innen: [`.env.example`](../../../../../.env.example)) legalább a következőkkel:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry-projektvégpont
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — nem elavult üzembe helyezés (például `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) és `AZURE_OPENAI_DEPLOYMENT`
     azokhoz a leckékhez, amelyek közvetlenül hívják az Azure OpenAI-t (06. lecke, 02-azure-openai, 14 handoff/emberi közreműködést igénylő folyamat).
3. **`az login`** befejeződött — a minták hitelesítése a következővel történik: `AzureCliCredential` (Entra ID, kulcs nélkül).
4. Ellenőrizze, hogy létezik-e a modell üzembe helyezése:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Az ellenőrzés futtatása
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
A végrehajtás biztonságosan leáll, ha nincs megadva `-TrustSelectedNotebooks` és egy kiválasztás
(`-Filter`, `-Only`, vagy `-All`). `-All` nem kombinálható kiválasztási szűrőkkel.
A szűrők kényelmi kiválasztók, nem biztonsági határok; a széles helyettesítő karakterek
újonnan hozzáadott jegyzetfüzeteket is bevonhatnak. A kiválasztott tartalmat vizsgálja át, ne csak a fájlneveket.

A megbízhatósági nyilatkozat **nem jelent homokozót,**, aláírás-ellenőrzést vagy garanciát arra, hogy
a jegyzetfüzet biztonságos. A jegyzetfüzet kódja az Ön felhasználói jogosultságaival fut, és hozzáférhet
az olvasható fájlokhoz, (beleértve `.env`)az örökölt környezeti változókat, a hálózati
erőforrásokat és a rendelkezésre álló Azure-hitelesítő adatokat. Egy verziókövetés alatt álló jegyzetfüzet vagy tiszta Git-fa
nem garantálja a megbízhatóságot. Egy rosszindulatúan módosított futtató eltávolíthatja a saját védelmi korlátozását.
Használjon megbízható futtatót, és külön érvényesített elkülönítést hitelesítő adatok és
érzékeny csatolások nélkül, ha valóban nem megbízható kódot kell megvizsgálnia vagy végrehajtania.

A parancsfájl az elvégzett futtatások másolatait, jegyzetfüzetenkénti naplókat és `results.json` ide
`$env:TEMP\aiab-nbval` írja ki az eredményeket, majd a hibák számával lép ki.

Az átmeneti hibákat (— a megosztott előfizetés HTTP 429-es korlátozásait, az esetenkénti
`AzureCliCredential` tokenhibát vagy időtúllépést —) automatikusan újrapróbálja
(`-Retries`a következővel: `-RetryDelaySeconds` várakozás, alapértelmezés szerint 20). Ha egy
modell üzembe helyezése rendszeresen 429-es hibát ad, ellenőrizze az előfizetés GlobalStandard
TPM-kvótáját (`az cognitiveservices usage list -l <region>`) — egyetlen
üzembe helyezés kapacitásának növelése nem segít, ha az előfizetés *előfizetési* kvótája kimerült.

## Az eredmények értelmezése
- `PASS` — a jegyzetfüzet az elejétől a végéig hiba nélkül lefutott.
- `FAIL` — az első `*Error` / `*Exception` sor jelenik meg; a teljes hibakövetésért nyissa meg a kimeneti könyvtárban a megfelelő
  `log_*.txt` fájlt.
- Egy jegyzetfüzet hibáját a következő korlátozza: `-Timeout` (cellánként), így az elakadt
  emberi közreműködést igénylő cella `StdinNotImplementedError` hibaként jelenik meg

## További erőforrásokat igénylő leckék (ezek nélkül várhatóan hibát jeleznek)
| Lecke | További követelmény |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, kulcs) — memóriabeli tartalék útvonallal rendelkezik |
| 11 MCP / GitHub | GitHub MCP-kiszolgáló + PAT |
| 13 memory (cognee) | `cognee` modell-szolgáltatóval konfigurálva |
| 15 browser-use | telepített Playwright-böngészők (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local futtatókörnyezet + letöltött Qwen-modell (eszközön fut, felhő nélkül) |
| `*-dotnet-*` jegyzetfüzetek | .NET Interactive kernel (alapértelmezés szerint kihagyva; használja a `-IncludeDotnet`) |

## Visszajelzés
Foglalja össze egy PASS/FAIL táblázatban, leckék szerint csoportosítva. Különítse el a valódi regressziókat
(a kódban/és a javítandó konfigurációs hibákat) a környezeti hiányosságoktól (a hiányzó Search-/és Foundry Local-/vagy PAT-),
és hivatkozzon a hibás `log_*.txt` elemre minden valódi hiba esetén.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->