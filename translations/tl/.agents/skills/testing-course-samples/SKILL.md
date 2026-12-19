---
name: testing-course-samples
---
# Pagsubok sa mga Sample ng Kurso

Tiyaking tumatakbo ang mga notebook ng aralin at sample ng code sa isang live na
Microsoft Foundry / Azure OpenAI setup. May kasamang runner ang repo sa
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) na
nagpapatakbo sa bawat Python notebook nang walang UI at nagpi-print ng PASS/FAIL matrix.

## Kailan gagamitin
- "I-validate ang lahat ng notebook / sample laban sa aking Azure subscription."
- "Smoke-test ang kurso pagkatapos mag-upgrade ng mga package o magpalit ng mga modelo."
- "Aling mga aralin pa rin ang pumapasa / bumabagsak nang live?"

Huwag **itong** gamitin para sa GitHub Action na AI Smoke Test (na nagva-validate ng *naka-deploy*
na mga naka-host na agent — tingnan ang [`tests/README.md`](../../../tests/README.md)). Ang skill na ito
ay nagpapatakbo ng mga notebook nang lokal.

## Mga kailangan (suriin muna)
Bago simulan ang Python o mag-install ng mga dependency, suriin ang runner at ang
nilalaman ng bawat notebook na balak mong patakbuhin. Gamitin ang `-List` upang silipin ang pagpili
nang hindi sinisimulan ang Python. Huwag magpatakbo ng mga hindi nasuring PR branch o binagong clone
sa environment na may mga kredensyal.

1. **Python 3.12+** kasama ang mga dependency ng kurso: `python -m pip install -r requirements.txt`
   kasama ang executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` sa ugat ng repo** (kopyahin mula sa [`.env.example`](../../../../../.env.example)) na may kahit man lang:
   - `AZURE_AI_PROJECT_ENDPOINT` — endpoint ng proyekto sa Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — isang deployment na hindi deprecated (hal. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) at `AZURE_OPENAI_DEPLOYMENT`
     para sa mga araling direktang tumatawag sa Azure OpenAI (Aralin 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** nakumpleto — nag-a-authenticate ang mga sample gamit ang `AzureCliCredential` (Entra ID, nang walang key).
4. Tiyaking umiiral ang deployment ng modelo:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Pagpapatakbo ng validation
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
Nabibigo ang execution nang ligtas kung wala ang `-TrustSelectedNotebooks` at isang pagpili
(`-Filter`, `-Only`, o `-All`). `-All` hindi maaaring pagsamahin sa mga filter ng pagpili.
Mga pangpili lamang para sa kaginhawahan ang mga filter, hindi mga hangganan ng seguridad; maaaring
maisama ng malalawak na wildcard ang mga bagong idinagdag na notebook. Suriin ang napiling nilalaman, hindi lang ang mga filename.

Ang pagkilala sa tiwala ay **hindi sandbox**, pagsusuri ng lagda, o garantiya na
ligtas ang isang notebook. Tumatakbo ang code ng notebook nang may mga pribilehiyo ng iyong user at maa-access nito ang
mga nababasang file (kabilang ang `.env`)mga minanang environment variable, mga resource sa network,
at mga available na kredensyal sa Azure. Hindi nagpapatunay ng tiwala ang isang sinusubaybayang notebook o malinis na Git tree.
Maaaring alisin ng isang runner na binago nang may masamang layunin ang sarili nitong harang.
Gumamit ng pinagkakatiwalaang runner at hiwalay na ipinapatupad na isolation na walang mga kredensyal o
sensitibong mount kung kailangan mong siyasatin o patakbuhin ang code na tunay na hindi pinagkakatiwalaan.

Isinusulat ng script ang mga kinopyang na-execute na file, mga log para sa bawat notebook, at `results.json` sa
`$env:TEMP\aiab-nbval` at lumalabas ito na may bilang ng mga pagkabigo.

Mga pansamantalang pagkabigo (mga limitasyon sa rate na HTTP 429 ng shared subscription, paminsan-minsang
`AzureCliCredential` aberya sa token, o timeout) ay awtomatikong sinusubukang muli
(`-Retries`, default ay 2, na may `-RetryDelaySeconds` backoff, default ay 20). Kung ang isang
deployment ng modelo ay madalas makatanggap ng 429, tingnan ang GlobalStandard
TPM quota ng subscription (`az cognitiveservices usage list -l <region>`) — hindi nakatutulong ang pagtaas sa kapasidad ng isang
deployment kapag ubos na ang *subscription* quota.

## Pagpapakahulugan sa mga resulta
- `PASS` — tumakbo ang notebook mula simula hanggang dulo nang walang error sa cell.
- `FAIL` — ipinapakita ang unang `*Error` / `*Exception` linya; buksan ang katugmang
  `log_*.txt` sa output dir para sa buong traceback.
- Nalilimitahan sa bawat cell ang pagkabigo ng isang notebook `-Timeout` (bawat cell), kaya ang na-stuck na
  cell na human-in-the-loop ay lalabas bilang `StdinNotImplementedError` sa halip na manatiling naka-hang.

## Mga araling nangangailangan ng karagdagang resource (inaasahang mabibigo kapag wala ang mga ito)
| Aralin | Karagdagang kinakailangan |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, key) — may fallback path na nasa memorya |
| 11 MCP / GitHub | GitHub MCP server + PAT |
| 13 memory (cognee) | `cognee` na-configure gamit ang model provider |
| 15 browser-use | Mga naka-install na browser ng Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local runtime + na-download na modelong Qwen (sa device, walang cloud) |
| `*-dotnet-*` mga notebook | .NET Interactive kernel (hindi kasama bilang default; gamitin ang `-IncludeDotnet`) |

## Pag-uulat ng resulta
Ibuod bilang talahanayang PASS/FAIL na pinangkat ayon sa aralin. Ihiwalay ang mga tunay na regression
(code/at mga bug sa configuration na kailangang ayusin) sa mga kakulangan sa environment (nawawalang Search/Foundry Local/PAT),
at banggitin ang pumalyang `log_*.txt` para sa bawat tunay na pagkabigo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->