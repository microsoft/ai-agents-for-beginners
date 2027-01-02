---
name: testing-course-samples
---
# Kursuse näidiste testimine

Kontrollige, et õppetundide märkmikud ja koodinäited töötavad aktiivse
Microsoft Foundry / Azure OpenAI seadistusega. Repos on käivitaja aadressil
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) mis
käivitab kõik Pythoni märkmikud peata režiimis ja väljastab PASS-/FAIL-maatriksi.

## Millal kasutada
- „Kontrolli kõiki märkmikke / ja näidiseid minu Azure'i tellimuse vastu.”
- „Testi kursust pärast pakettide täiendamist või mudelite muutmist.”
- „Millised õppetunnid töötavad / või ebaõnnestuvad reaalajas?”

Ära **mitte** kasuta seda GitHub Actionsi AI Smoke Testi toimingu jaoks, (mis valideerib *juurutatud*
hostitud agente — vt [`tests/README.md`](../../../tests/README.md)). See oskus
käivitab märkmikud kohalikult.

## Eeltingimused (kontrolli esmalt)
Enne Pythoni käivitamist või sõltuvuste paigaldamist vaata üle käivitaja ja
iga käivitada plaanitava märkmiku sisu. Kasuta `-List` valiku eelvaateks
ilma Pythoni käivitamata. Ära käivita üle vaatamata PR-i harusid ega rikutud kloone
keskkonnas, kus on mandaadid.

1. **Python 3.12+** kursuse sõltuvustega: `python -m pip install -r requirements.txt`
   ning käivitaja: `python -m pip install nbconvert ipykernel`.
2. **`.env` repositooriumi juurkaustas** (koopia alusel [`.env.example`](../../../../../.env.example)) vähemalt järgmisega:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry projekti endpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — mitte aegunud juurutus (nt `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) ja `AZURE_OPENAI_DEPLOYMENT`
     õppetundide jaoks, mis kutsuvad Azure OpenAI-d otse (Õppetund 06, 02-azure-openai, 14 üleandmine/human-loop).
3. **`az login`** lõpetatud — näidised autentivad `AzureCliCredential` (Entra ID-ga, võtmeta).
4. Veendu, et mudeli juurutus on olemas:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Valideerimise käivitamine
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
Käivitamine ebaõnnestub turvaliselt, kui puudub `-TrustSelectedNotebooks` ja valik
(`-Filter`, `-Only`või `-All`). `-All` ei saa kasutada koos valikufiltritega.
Filtrid on mugavaks valimiseks, mitte turvapiirideks; laiad metamärgid võivad
kaasata äsja lisatud märkmikke. Vaata üle valitud sisu, mitte ainult failinimed.

Usalduse kinnitus **ei ole liivakast,**, allkirjakontroll ega garantii, et
märkmik on ohutu. Märkmiku kood töötab sinu kasutajaõigustes ja pääseb ligi
loetavatele failidele, (sealhulgas `.env`)päritud keskkonnamuutujatele, võrguressurssidele
ja saadaolevatele Azure'i mandaatidele. Jälgitav märkmik või puhas Giti tööpuu
ei tõenda usaldusväärsust. Pahatahtlikult muudetud käivitaja võib oma kaitse eemaldada.
Kasuta usaldusväärset käivitajat ja eraldi jõustatud isoleerimist ilma mandaatide või
tundlike ühendatud kaustadeta, kui pead kontrollima või käivitama tõesti ebausaldusväärset koodi.

Skript kirjutab käivitatud koopiad, märkmikupõhised logid ja `results.json` kausta
`$env:TEMP\aiab-nbval` ning väljub tõrgete arvuga.

Ajutised tõrked (jagatud tellimuse HTTP 429 piirangud, aeg-ajalt esinev
`AzureCliCredential` loa tõrge või ajalõpp) proovitakse automaatselt uuesti
(`-Retries`, vaikimisi 2 korda, koos `-RetryDelaySeconds` viivitusega, vaikimisi 20). Kui
mudeli juurutus saab pidevalt 429 vastuseid, kontrolli tellimuse GlobalStandardi
TPM-kvooti (`az cognitiveservices usage list -l <region>`) — ühe
juurutuse võimsuse suurendamine ei aita, kui *tellimuse* kvoot on ammendatud.

## Tulemuste tõlgendamine
- `PASS` — märkmik käivitati algusest lõpuni ilma lahtritõrgeteta.
- `FAIL` — esimene `*Error` / `*Exception` rida kuvatakse; täieliku veajälje nägemiseks ava väljundkataloogis vastav
  `log_*.txt` .
- Ühe märkmiku tõrget piirab `-Timeout` (lahtripõhine ajalõpp), seega hangunud
  human-in-the-loop-lahter kuvatakse kujul `StdinNotImplementedError` , selle asemel et käivitumine jääks rippuma.

## Õppetunnid, mis vajavad lisaressursse (eeldatavalt ebaõnnestuvad ilma nendeta)
| Õppetund | Lisanõue |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`võtmega) — sisaldab mälusisest varuteed |
| 11 MCP / GitHub | GitHubi MCP-server + PAT |
| 13 memory (cognee) | `cognee` konfigureeritud mudelipakkujaga |
| 15 browser-use | Playwrighti brauserid installitud (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Locali käituskeskkond + allalaaditud Qweni mudel (seadmes, pilveta) |
| `*-dotnet-*` märkmikud | .NET Interactive'i kernel (vaikimisi välistatud; kasuta `-IncludeDotnet`) |

## Tagasiside
Võta kokku PASS- ja/FAIL-tabelina, mis on rühmitatud õppetunni järgi. Erista tegelikud regressioonid
(koodi-/ja parandamist vajavatest seadistusvigadest) keskkonna puudujääkidest (puuduv Search/Foundry Local/PAT),
ja viita iga tegeliku tõrke puhul ebaõnnestunud `log_*.txt` üksusele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->