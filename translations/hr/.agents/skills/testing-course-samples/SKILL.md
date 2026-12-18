---
name: testing-course-samples
---
# Testiranje oglednih primjera tečaja

Provjerite rade li bilježnice lekcija i uzorci koda uz aktivno
Microsoft Foundry / okruženje Azure OpenAI. Repozitorij sadrži pokretač na
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) koji
izvršava svaku Python bilježnicu bez grafičkog sučelja i ispisuje matricu PROLAZ/NEUSPJEH.

## Kada upotrijebiti
- "Provjeriti sve bilježnice / i uzorke u odnosu na moju pretplatu Azure."
- "Brzo testirati tečaj nakon nadogradnje paketa ili promjene modela."
- "Koje lekcije i dalje prolaze / ili padaju u stvarnom okruženju?"

Nemojte **koristiti** ovo za GitHub Action AI Smoke Test (koji provjerava *implementirane*
hostirane agente — pogledajte [`tests/README.md`](../../../tests/README.md)). Ova vještina
pokreće bilježnice lokalno.

## Preduvjeti (prvo provjerite)
Prije pokretanja Pythona ili instaliranja ovisnosti pregledajte pokretač i
sadržaj svake bilježnice koju planirate izvršiti. Upotrijebite `-List` za pregled odabira
bez pokretanja Pythona. Nemojte izvršavati nepregledane grane PR-a ili izmijenjene klonove
u okruženju koje sadrži vjerodajnice.

1. **Python 3.12+** s ovisnostima tečaja: `python -m pip install -r requirements.txt`
   uz izvršitelj: `python -m pip install nbconvert ipykernel`.
2. **`.env` u korijenu repozitorija** (kopirajte iz [`.env.example`](../../../../../.env.example)) s barem:
   - `AZURE_AI_PROJECT_ENDPOINT` — krajnja točka projekta Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — implementacija koja nije zastarjela (npr. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) i `AZURE_OPENAI_DEPLOYMENT`
     za lekcije koje izravno pozivaju Azure OpenAI (Lekcija 06, 02-azure-openai, 14 predaja/petlja s čovjekom).
3. **`az login`** dovršeno — uzorci se autentificiraju pomoću `AzureCliCredential` (Entra ID-a, bez ključa).
4. Provjerite postoji li implementacija modela:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Pokretanje provjere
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
Izvršavanje se odbija bez `-TrustSelectedNotebooks` i odabira
(`-Filter`, `-Only`, ili `-All`). `-All` se ne mogu kombinirati s filtrima odabira.
Filtri su praktični odabirači, a ne sigurnosne granice; široki zamjenski znakovi mogu
uključiti novododane bilježnice. Pregledajte odabrani sadržaj, a ne samo nazive datoteka.

Potvrda povjerenja je **nije sandbox**, provjera potpisa ni jamstvo da
je bilježnica sigurna. Kod bilježnice izvršava se s ovlastima vašeg korisnika i može pristupati
čitljivim datotekama (uključujući `.env`), naslijeđenim varijablama okruženja, mrežnim
resursima i dostupnim vjerodajnicama Azurea. Bilježnica praćena u repozitoriju ili čisto Git stablo
ne uspostavlja povjerenje. Zlonamjerno izmijenjen pokretač može ukloniti vlastitu zaštitu.
Upotrijebite pouzdan pokretač i zasebno nametnutu izolaciju bez vjerodajnica ili
osjetljivih montiranih resursa ako trebate pregledati ili izvršiti doista nepouzdan kod.

Skripta zapisuje izvršene kopije, zapisnike za svaku bilježnicu i `results.json` u
`$env:TEMP\aiab-nbval` te završava s brojem neuspjeha.

Privremeni neuspjesi (ograničenja HTTP 429 na zajedničkoj pretplati, povremeni
`AzureCliCredential` problem s tokenom ili vremensko ograničenje) automatski se ponavljaju
(`-Retries`, zadano 2, uz `-RetryDelaySeconds` odgodu, zadano 20). Ako
implementacija modela redovito vraća 429, provjerite kvotu GlobalStandard
TPM-a (`az cognitiveservices usage list -l <region>`) — povećanje kapaciteta jedne
implementacije ne pomaže kada je *pretplate* kvota potrošena.

## Tumačenje rezultata
- `PASS` — bilježnica se izvršila od početka do kraja bez pogreške u ćeliji.
- `FAIL` — prikazuje se prvi `*Error` / `*Exception` redak; otvorite odgovarajući
  `log_*.txt` u izlaznom direktoriju da biste vidjeli cijeli ispis praćenja stoga.
- Neuspjeh pojedine bilježnice ograničen je na `-Timeout` (po ćeliji), pa se zaglavljena
  ćelija s ljudskom intervencijom prikazuje kao `StdinNotImplementedError` umjesto da se izvršavanje zaglavi.

## Lekcije koje zahtijevaju dodatne resurse (za koje se očekuje neuspjeh bez njih)
| Lekcija | Dodatni zahtjev |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, ključ) — ima rezervni put s pohranom u memoriji |
| 11 MCP / GitHub | GitHub MCP poslužitelj + PAT |
| 13 memorija (cognee) | `cognee` konfiguriran s pružateljem modela |
| 15 browser-use | instalirani preglednici Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 lokalni agent | Foundry Local runtime + preuzeti model Qwen (na uređaju, bez oblaka) |
| `*-dotnet-*` bilježnice | .NET Interactive kernel (isključen prema zadanim postavkama; upotrijebite `-IncludeDotnet`) |

## Izvještavanje
Sažmite u tablicu PROLAZ/NEUSPJEH grupiranu prema lekciji. Odvojite stvarne regresije
(koda/pogreške konfiguracije koje treba ispraviti) od nedostataka okruženja (nedostaje Search/Foundry Local/PAT),
i navedite neuspjelu `log_*.txt` za svaki stvarni neuspjeh.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->