---
name: testing-course-samples
---
# Preskušanje vzorcev tečaja

Preverite, ali se zvezki lekcij in vzorci kode izvajajo v okolju z aktivno
Microsoft Foundry / nastavitvijo Azure OpenAI. Repozitorij vključuje izvajalnik na
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ki
brez grafičnega vmesnika izvede vsak Pythonov zvezek in izpiše matriko PASS/FAIL.

## Kdaj uporabiti
- »Preveri vse zvezke / in vzorce glede na mojo naročnino Azure.«
- »Preizkusi tečaj po nadgradnji paketov ali spremembi modelov.«
- »Katere lekcije v živem okolju še uspejo / in katere ne?«

Tega **ne** uporabljajte za dejanje GitHub AI Smoke Test (ki preverja *uvedene*
gostovane agente — glejte [`tests/README.md`](../../../tests/README.md)). Ta veščina
izvaja zvezke lokalno.

## Predpogoji (najprej preverite)
Pred zagonom Pythona ali nameščanjem odvisnosti preglejte izvajalnik in
vsebino vsakega zvezka, ki ga nameravate izvesti. Uporabite `-List` za predogled izbora
brez zagona Pythona. Ne izvajajte nepregledanih vej PR ali spremenjenih klonov
v okolju s poverilnicami.

1. **Python 3.12+** z odvisnostmi tečaja: `python -m pip install -r requirements.txt`
   ter izvajalnik: `python -m pip install nbconvert ipykernel`.
2. **`.env` v korenu repozitorija** (kopirajte iz [`.env.example`](../../../../../.env.example)) z vsaj:
   - `AZURE_AI_PROJECT_ENDPOINT` — končno točko projekta Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — uvedeno različico, ki ni zastarela (npr. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) in `AZURE_OPENAI_DEPLOYMENT`
     za lekcije, ki neposredno kličejo Azure OpenAI (Lekcija 06, 02-azure-openai, predaja 14/človek-v-zanki).
3. **`az login`** dokončano — vzorci se overjajo z `AzureCliCredential` (Entra ID, brez ključa).
4. Preverite, ali uvedena različica modela obstaja:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Zagon preverjanja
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
Izvajanje se varno prekine brez `-TrustSelectedNotebooks` in izbora
(`-Filter`, `-Only`, ali `-All`). `-All` ni mogoče kombinirati s filtri izbora.
Filtri so priročni izbirniki, ne varnostne meje; široki nadomestni znaki lahko
vključijo na novo dodane zvezke. Preglejte izbrano vsebino, ne le imen datotek.

Potrditev zaupanja **ni peskovnik**, preverjanje podpisa ali jamstvo, da
se koda zvezka izvaja z vašimi uporabniškimi pravicami in lahko dostopa do
berljivih datotek (vključno z `.env`), podedovanih spremenljivk okolja, omrežnih
virov in razpoložljivih poverilnic Azure. Sleden zvezek ali čisto drevo Git
ne zagotavljata zaupanja. Zlonamerno spremenjen izvajalnik lahko odstrani lastno varovalo.
Uporabite zaupanja vreden izvajalnik in ločeno uveljavljeno izolacijo brez poverilnic ali
občutljivih priklopov, če morate pregledati ali izvesti resnično nezaupanja vredno kodo.

Skript zapiše izvedene kopije, dnevnike za posamezne zvezke in `results.json` v
`$env:TEMP\aiab-nbval` ter se zaključi s številom napak.

Začasne napake (omejitve hitrosti HTTP 429 pri skupni naročnini, občasna
`AzureCliCredential` težava z žetonom ali časovna omejitev) se samodejno znova poskusijo
(`-Retries`, privzeto 2-krat, z `-RetryDelaySeconds` zakasnitvijo, privzeto 20). Če
uvedena različica modela redno vrača 429, preverite kvoto GlobalStandard
TPM (`az cognitiveservices usage list -l <region>`) — povečanje zmogljivosti posamezne
uvedbe ne pomaga, kadar je *naročniška* kvota izčrpana.

## Razlaga rezultatov
- `PASS` — zvezek se je izvedel od začetka do konca brez napak v celicah.
- `FAIL` — prva `*Error` / `*Exception` vrstica je prikazana; za celoten sled sklada odprite ustrezni
  `log_*.txt` v izhodnem imeniku.
- Napaka posameznega zvezka je omejena na `-Timeout` (celico), zato se zataknjena celica
  človek-v-zanki prikaže kot `StdinNotImplementedError` namesto da bi povzročila zastoj.

## Lekcije, ki zahtevajo dodatne vire (pričakovano bodo brez njih odpovedale)
| Lekcija | Dodatna zahteva |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, ključ) — ima nadomestno pot v pomnilniku |
| 11 MCP / GitHub | strežnik GitHub MCP + PAT |
| 13 memory (cognee) | `cognee` konfiguriran s ponudnikom modela |
| 15 browser-use | nameščeni brskalniki Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 lokalni agent | izvajalno okolje Foundry Local + preneseni model Qwen (v napravi, brez oblaka) |
| `*-dotnet-*` zvezki | jedro .NET Interactive (privzeto izključeno; uporabite `-IncludeDotnet`) |

## Poročanje
Povzemite v tabeli PASS/FAIL, razvrščeni po lekciji. Ločite dejanske regresije
(kode/in napake konfiguracije, ki jih je treba odpraviti) od vrzeli v okolju (manjkajoči Search/Foundry Local/PAT),
in navedite neuspešni `log_*.txt` za vsako dejansko napako.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->