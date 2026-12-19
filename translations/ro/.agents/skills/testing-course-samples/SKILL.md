---
name: testing-course-samples
---
# Testarea exemplelor cursului

Validați că notebookurile lecțiilor și exemplele de cod rulează cu o instanță activă de
Microsoft Foundry / și o configurație Azure OpenAI. Depozitul include un runner la
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) care
execută fiecare notebook Python fără interfață grafică și afișează o matrice/PASS/FAIL.

## Când se utilizează
- „Validați toate notebookurile / și exemplele folosind abonamentul meu Azure.”
- „Testați rapid cursul după actualizarea pachetelor sau schimbarea modelelor.”
- „Ce lecții încă trec / sau eșuează în mediul activ?”

Nu **folosiți** această funcționalitate pentru acțiunea GitHub AI Smoke Test (care validează *agenți găzduiți*
implementați — consultați [`tests/README.md`](../../../tests/README.md)). Această competență
rulează notebookurile local.

## Cerințe preliminare (de verificat mai întâi)
Înainte de a porni Python sau de a instala dependențe, examinați runnerul și
conținutul fiecărui notebook pe care intenționați să-l executați. Folosiți `-List` pentru a previzualiza selecția
fără a porni Python. Nu executați ramuri PR neverificate sau clone modificate
într-un mediu cu acreditări.

1. **Python 3.12+** cu dependențele cursului: `python -m pip install -r requirements.txt`
   plus executorul: `python -m pip install nbconvert ipykernel`.
2. **`.env` în rădăcina depozitului** (copiat din [`.env.example`](../../../../../.env.example)) cu cel puțin:
   - `AZURE_AI_PROJECT_ENDPOINT` — endpointul proiectului Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — o implementare care nu este depreciată (de exemplu, `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) și `AZURE_OPENAI_DEPLOYMENT`
     pentru lecțiile care apelează direct Azure OpenAI (Lecția 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** finalizat — exemplele se autentifică folosind `AzureCliCredential` (Entra ID, fără cheie).
4. Verificați dacă implementarea modelului există:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Rularea validării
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
Execuția eșuează în mod implicit fără `-TrustSelectedNotebooks` și o selecție
(`-Filter`, `-Only`sau `-All`). `-All` nu pot fi combinate cu filtrele de selecție.
Filtrele sunt selectori de conveniență, nu limite de securitate; caracterele joker largi pot
include notebookuri nou adăugate. Examinați conținutul selectat, nu doar numele fișierelor.

Confirmarea de încredere **nu este un sandbox,**, o verificare a semnăturii sau o garanție că
un notebook este sigur. Codul notebookului rulează cu privilegiile utilizatorului și poate accesa
fișierele care pot fi citite, (inclusiv `.env`)variabilele de mediu moștenite, resursele de rețea
și acreditările Azure disponibile. Un notebook urmărit în Git sau un arbore Git curat
nu constituie o dovadă de încredere. Un runner modificat cu intenții malițioase își poate elimina propria barieră.
Folosiți un runner de încredere și o izolare aplicată separat, fără acreditări sau
montări sensibile, dacă trebuie să inspectați sau să executați cod cu adevărat neverificat.

Scriptul scrie copii executate, jurnale pentru fiecare notebook și `results.json` în
`$env:TEMP\aiab-nbval` și se închide cu numărul de eșecuri.

Eșecurile tranzitorii (limitele de rată HTTP 429 ale abonamentului partajat, o întrerupere ocazională a
`AzureCliCredential` tokenului sau o expirare a timpului de așteptare) sunt reîncercate automat
(`-Retries`, valoarea implicită fiind 2, cu `-RetryDelaySeconds` retragere exponențială, valoarea implicită fiind 20). Dacă o
implementare de model primește frecvent răspunsuri 429, verificați cota GlobalStandard a abonamentului
TPM (`az cognitiveservices usage list -l <region>`) — creșterea capacității unei singure
implementări nu ajută atunci când *abonamentul* și-a epuizat cota.

## Interpretarea rezultatelor
- `PASS` — notebookul a rulat de la un capăt la altul fără erori în celule.
- `FAIL` — este afișată prima `*Error` / `*Exception` linie; deschideți fișierul corespunzător
  `log_*.txt` din directorul de ieșire pentru întreaga urmă a stivei.
- Eșecul unui singur notebook este limitat la `-Timeout` (fiecare celulă), astfel încât o celulă blocată
  cu intervenție umană este semnalată ca `StdinNotImplementedError` în loc să blocheze execuția.

## Lecții care necesită resurse suplimentare (se așteaptă să eșueze fără acestea)
| Lecție | Cerință suplimentară |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, cheie) — are o cale de rezervă în memorie |
| 11 MCP / GitHub | server GitHub MCP + PAT |
| 13 memorie (cognee) | `cognee` configurat cu un furnizor de modele |
| 15 browser-use | browsere Playwright instalate (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 agent local | runtime Foundry Local + un model Qwen descărcat (pe dispozitiv, fără cloud) |
| `*-dotnet-*` notebookurile | nucleul .NET Interactive (exclus în mod implicit; folosiți `-IncludeDotnet`) |

## Raportare
Rezumați într-un tabel PASS//FAIL grupat după lecție. Separați regresiile reale
(de cod/și erorile de configurare care trebuie remediate) de lipsurile din mediu (Search lipsă/Foundry Local/PAT),
și citați `log_*.txt` pentru fiecare eșec real.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->