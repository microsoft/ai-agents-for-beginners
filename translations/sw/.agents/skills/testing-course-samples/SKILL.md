---
name: testing-course-samples
---
# Kujaribu Sampuli za Kozi

Thibitisha kuwa daftari za masomo na sampuli za msimbo zinafanya kazi dhidi ya huduma hai ya
Microsoft Foundry / usanidi wa Azure OpenAI. Repo ina runner kwenye
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ambayo
huendesha kila daftari la Python bila kiolesura na kuchapisha matriki ya PASS/FAIL.

## Wakati wa kutumia
- "Thibitisha daftari zote / sampuli dhidi ya usajili wangu wa Azure."
- "Jaribu kozi baada ya kusasisha vifurushi au kubadilisha modeli."
- "Ni masomo gani bado yanafaulu / au kushindwa moja kwa moja?"

Us **itumie** kwa GitHub Action ya AI Smoke Test (inayothibitisha *zilizotumika*
— tazama [`tests/README.md`](../../../tests/README.md)). Ujuzi huu
huendesha madaftari ndani ya kompyuta yako.

## Mahitaji ya awali (kagua kwanza)
Kabla ya kuanzisha Python au kusakinisha vitegemezi, kagua runner na
yaliyomo katika kila daftari unalopanga kutekeleza. Tumia `-List` kuhakiki uteuzi
bila kuanzisha Python. Usitimize matawi ya PR ambayo hayajakaguliwa au nakala zilizobadilishwa
katika mazingira yenye vitambulisho vya kuingia.

1. **Python 3.12+** pamoja na vitegemezi vya kozi: `python -m pip install -r requirements.txt`
   pamoja na kitekelezaji: `python -m pip install nbconvert ipykernel`.
2. **`.env` kwenye mzizi wa repo** (nakili kutoka [`.env.example`](../../../../../.env.example)) zenye angalau:
   - `AZURE_AI_PROJECT_ENDPOINT` — mwisho wa mradi wa Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — deployment isiyopitwa na wakati (k.m. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) na `AZURE_OPENAI_DEPLOYMENT`
     kwa masomo yanayoita Azure OpenAI moja kwa moja (Somo 06, 02-azure-openai, 14 handoff/mzunguko wa binadamu).
3. **`az login`** yamekamilika — sampuli huthibitisha utambulisho kwa kutumia `AzureCliCredential` (Entra ID, bila ufunguo).
4. Thibitisha kuwa deployment ya modeli ipo:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Kuendesha uthibitishaji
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
Utekelezaji hukataa kuendelea bila `-TrustSelectedNotebooks` na uteuzi
(`-Filter`, `-Only`, au `-All`). `-All` haviwezi kuunganishwa na vichujio vya uteuzi.
Vichujio ni viteuzi vya urahisi, si mipaka ya usalama; vibambo pori pana vinaweza
kujumuisha madaftari yaliyoongezwa hivi karibuni. Kagua yaliyoteuliwa, si majina ya faili pekee.

Tamko la kuthibitisha uaminifu ni **si**, uthibitishaji wa sahihi, wala hakikisho kwamba
daftari ni salama. Msimbo wa daftari hutekelezwa kwa ruhusa za mtumiaji wako na unaweza kufikia
faili zinazoweza kusomwa (ikiwemo `.env`), vigeu vya mazingira vilivyorithiwa, rasilimali za mtandao,
na vitambulisho vinavyopatikana vya Azure. Daftari linalofuatiliwa au mti safi wa Git
hauthibitishi uaminifu. Runner iliyobadilishwa kwa nia mbaya inaweza kuondoa kizuizi chake yenyewe.
Tumia runner unayoamini na utengaji unaotekelezwa kando bila vitambulisho au
miunganisho nyeti ikiwa unahitaji kukagua au kutekeleza msimbo usioaminika kweli.

Hati huandika nakala zilizotekelezwa, kumbukumbu za kila daftari, na `results.json` kwenye
`$env:TEMP\aiab-nbval` na hutoka ikiwa na idadi ya hitilafu.

Hitilafu za muda (vikomo vya kiwango vya HTTP 429 vya usajili unaoshirikiwa, hitilafu ya mara chache ya
`AzureCliCredential` tokeni, au kuisha kwa muda) hujaribiwa tena kiotomatiki
(`-Retries`, chaguo-msingi 2, kwa kutumia `-RetryDelaySeconds` muda wa kusubiri unaoongezeka, chaguo-msingi 20). Ikiwa
deployment ya modeli inakumbana na makosa ya 429 mara kwa mara, angalia kiwango cha GlobalStandard
cha TPM (`az cognitiveservices usage list -l <region>`) — kuongeza uwezo wa
deployment moja *hakusaidii wakati kiwango cha* usajili kimeisha.

## Kutafsiri matokeo
- `PASS` — daftari limeendeshwa kuanzia mwanzo hadi mwisho bila hitilafu ya seli.
- `FAIL` — mstari wa `*Error` / `*Exception` unaonyeshwa; fungua inayolingana
  `log_*.txt` kwenye saraka ya matokeo ili kuona traceback kamili.
- Hitilafu ya daftari moja inadhibitiwa na `-Timeout` (kwa kila seli), kwa hivyo seli iliyokwama ya
  mzunguko wa binadamu `StdinNotImplementedError` huonekana kama

## Masomo yanayohitaji rasilimali za ziada (yanatarajiwa kushindwa bila rasilimali hizo)
| Somo | Sharti la ziada |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, ufunguo) — ina njia mbadala inayotumia kumbukumbu ya ndani |
| 11 MCP / GitHub | Seva ya GitHub MCP + PAT |
| 13 kumbukumbu (cognee) | `cognee` iliyosanidiwa na mtoa huduma wa modeli |
| 15 browser-use | Vivinjari vya Playwright vimesakinishwa (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 wakala wa ndani | Runtime ya Foundry Local + modeli ya Qwen iliyopakuliwa (kwenye kifaa, bila cloud) |
| `*-dotnet-*` madaftari | kernel ya .NET Interactive (imeondolewa kwa chaguo-msingi; tumia `-IncludeDotnet`) |

## Kuripoti
Fupisha kama jedwali la PASS/FAIL lililopangwa kwa somo. Tenganisha regressions halisi
(za msimbo/na hitilafu za usanidi zinazopaswa kurekebishwa) na mapengo ya mazingira (Search inayokosekana/Foundry Local/PAT),
na taja daftari linaloshindwa `log_*.txt` kwa kila hitilafu halisi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->