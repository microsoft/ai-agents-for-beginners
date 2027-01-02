---
name: testing-course-samples
description: Naudokite, kai prašoma patikrinti, išbandyti, atlikti greitąjį testą
  arba paleisti kurso bloknotą ir kodo pavyzdžius naudojant veikiančią Microsoft Foundry
  / Azure OpenAI konfigūraciją. Apima aplinkos nustatymą (.env, az login, paketai),
  scripts/validate-notebooks.ps1 vykdyklę, PASS/FAIL rezultatų interpretavimą ir tai,
  kurioms pamokoms reikia papildomų išteklių (Azure AI Search, GitHub MCP, Foundry
  Local, Playwright).
---
# Kursų pavyzdžių testavimas

Patikrinkite, ar pamokų bloknotai ir kodo pavyzdžiai veikia su veikiančia
Microsoft Foundry / Azure OpenAI sąranka. Saugykloje pateikiama vykdymo priemonė adresu
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) kuri
vykdo kiekvieną Python bloknotą be grafinės sąsajos ir pateikia PASS/FAIL rezultatų matricą.

## Kada naudoti
- „Patikrinti visus bloknotus / pavyzdžius pagal mano Azure prenumeratą.“
- „Patikrinti kursą po paketų atnaujinimo arba modelių pakeitimo.“
- „Kurios pamokos vis dar veikia / ar neveikia realioje aplinkoje?“

Nereikėtų **naudoti** šiam AI Smoke Test GitHub veiksmui (kuris tikrina *įdiegtus*
priglobtus agentus — žr. [`tests/README.md`](../../../tests/README.md)). Šis įgūdis
vykdo bloknotus vietoje.

## Būtinosios sąlygos (pirmiausia patikrinkite)
Prieš paleisdami Python arba diegdami priklausomybes, peržiūrėkite vykdymo priemonę ir
visų bloknotų, kuriuos planuojate vykdyti, turinį. Naudokite `-List` pasirinkimui peržiūrėti
nepaleisdami Python. Nevykdykite neperžiūrėtų PR šakų ar modifikuotų klonų
aplinkoje, kurioje yra prisijungimo duomenų.

1. **Python 3.12+** su kurso priklausomybėmis: `python -m pip install -r requirements.txt`
   ir vykdiklį: `python -m pip install nbconvert ipykernel`.
2. **`.env` saugyklos šakniniame kataloge** (nukopijuokite iš [`.env.example`](../../../../../.env.example)) su bent šiomis reikšmėmis:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry projekto galinis punktas
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — nepasenęs diegimas (pvz. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) ir `AZURE_OPENAI_DEPLOYMENT`
     pamokoms, kurios tiesiogiai naudoja Azure OpenAI (06 pamoka, 02-azure-openai, 14 handoff/žmogaus įtraukimu į ciklą).
3. **`az login`** užbaigtos — pavyzdžiai autentifikuojami naudojant `AzureCliCredential` (Entra ID, be raktų).
4. Patikrinkite, ar modelio diegimas yra:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Tikrinimo vykdymas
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
Vykdymas saugiai nutraukiamas, jei nėra `-TrustSelectedNotebooks` ir pasirinkimo
(`-Filter`, `-Only`, arba `-All`). `-All` negali būti derinami su pasirinkimo filtrais.
Filtrai yra patogūs pasirinkimo kriterijai, o ne saugumo ribos; platūs pakaitos simboliai gali
įtraukti naujai pridėtus bloknotus. Peržiūrėkite pasirinktą turinį, ne tik failų vardus.

Pasitikėjimo patvirtinimas **nėra smėliadėžė**, parašo patikra ar garantija, kad
bloknoto kodas yra saugus. Bloknoto kodas vykdomas su jūsų naudotojo teisėmis ir gali pasiekti
skaitomus failus (įskaitant `.env`), paveldėtus aplinkos kintamuosius, tinklo
išteklius ir pasiekiamus Azure prisijungimo duomenis. Sekamas bloknotas arba švari Git medžio būsena
neįrodo, kad turinys patikimas. Kenkėjiškai pakeista vykdymo priemonė gali panaikinti savo pačios apsaugą.
Naudokite patikimą vykdymo priemonę ir atskirai užtikrinamą izoliaciją be prisijungimo duomenų ar
jautrių prijungtų išteklių, jei reikia tikrinti arba vykdyti iš tikrųjų nepatikimą kodą.

Scenarijus įrašo įvykdytas kopijas, kiekvieno bloknoto žurnalus ir `results.json` į
`$env:TEMP\aiab-nbval` bei baigia darbą, nurodydamas nesėkmių skaičių.

Laikinosios nesėkmės (bendros prenumeratos HTTP 429 dažnio apribojimai, retkarčiais pasitaikantis
`AzureCliCredential` prieigos rakto nesklandumas arba skirtasis laikas) bandomi dar kartą automatiškai
(`-Retries`, pagal numatytuosius nustatymus 2 kartus, taikant `-RetryDelaySeconds` eksponentinį laukimą, pagal numatytuosius nustatymus 20). Jei
modelio diegimas nuolat gauna 429 klaidas, patikrinkite prenumeratos GlobalStandard
TPM kvotą (`az cognitiveservices usage list -l <region>`) — didinant vieno
diegimo pajėgumą nepadės, kai *prenumeratos* kvota išnaudota.

## Rezultatų aiškinimas
- `PASS` — bloknotas įvykdytas nuo pradžios iki pabaigos be langelio klaidų.
- `FAIL` — rodoma pirmoji `*Error` / `*Exception` eilutė; atidarykite atitinkamą
  `log_*.txt` išvesties kataloge, kad pamatytumėte visą traceback.
- Vieno bloknoto nesėkmę riboja `-Timeout` (kiekviename langelyje), todėl užstrigęs
  žmogaus įtraukimo į ciklą langelis rodomas kaip `StdinNotImplementedError` , o ne užstringa.

## Pamokos, kurioms reikia papildomų išteklių (tikimasi, kad be jų nepavyks)
| Pamoka | Papildomas reikalavimas |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, raktas) — yra atsarginis kelias naudojant atmintį |
| 11 MCP / GitHub | GitHub MCP serveris + PAT |
| 13 memory (cognee) | `cognee` sukonfigūruotas naudojant modelio teikėją |
| 15 browser-use | įdiegtos Playwright naršyklės (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local vykdymo aplinka + atsisiųstas Qwen modelis (įrenginyje, be debesijos) |
| `*-dotnet-*` bloknotai | .NET Interactive branduolys (pagal numatytuosius nustatymus neįtraukiama; naudokite `-IncludeDotnet`) |

## Atsiskaitymas
Apibendrinkite PASS/FAIL lentelėje, sugrupuotoje pagal pamokas. Atskirkite tikrąsias regresijas
(kodo/konfigūracijos klaidų, kurias reikia taisyti) nuo aplinkos trūkumų (trūkstamos Search/Foundry Local/PAT),
ir nurodykite nepavykusį `log_*.txt` kiekvienai tikrai nesėkmei.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->