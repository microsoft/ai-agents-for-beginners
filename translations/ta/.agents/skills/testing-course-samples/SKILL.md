---
name: testing-course-samples
---
# பாடநெறி மாதிரிகளைச் சோதித்தல்

பாடப் பயிற்சி நோட்புக்குகளும் குறியீட்டு மாதிரிகளும் நேரடி
Microsoft Foundry / Azure OpenAI அமைப்பில் இயங்குகின்றனவா என்பதைச் சரிபார்க்கவும். இந்தக் களஞ்சியத்தில் runner உள்ளது:
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) இது
ஒவ்வொரு Python நோட்புக்கையும் தலைஇல்லாமல் இயக்கி PASS/FAIL அட்டவணையை அச்சிடுகிறது.

## எப்போது பயன்படுத்துவது
- "எனது Azure சந்தாவில் உள்ள அனைத்து நோட்புக்குகளையும் / மாதிரிகளையும் சரிபார்க்கவும்."
- "தொகுப்புகளை மேம்படுத்திய பிறகு அல்லது மாதிரிகளை மாற்றிய பிறகு பாடநெறியை விரைவாகச் சோதிக்கவும்."
- "நேரடியாக எந்தப் பாடங்கள் இன்னும் தேர்ச்சி பெறுகின்றன / தோல்வியடைகின்றன?"

பயன்படுத்த **வேண்டாம்** AI Smoke Test GitHub Action-க்காக (சரிபார்ப்பது *deployed*
hosted agents-ஐ — பார்க்கவும் [`tests/README.md`](../../../tests/README.md)). இந்தத் திறன்
நோட்புக்குகளை உள்ளூரில் இயக்குகிறது.

## முன்தேவைகள் (முதலில் சரிபார்க்கவும்)
Python-ஐத் தொடங்குவதற்கு அல்லது சார்புகளை நிறுவுவதற்கு முன், runner-ஐயும்
நீங்கள் இயக்கத் திட்டமிடும் ஒவ்வொரு நோட்புக்கின் உள்ளடக்கத்தையும் மதிப்பாய்வு செய்யவும். தேர்வை `-List` Python-ஐத் தொடங்காமல் முன்னோட்டமிட இதைப் பயன்படுத்தவும்.
மதிப்பாய்வு செய்யப்படாத PR கிளைகளையோ மாற்றப்பட்ட clone-களையோ சான்றளிப்புகள் உள்ள சூழலில் இயக்க வேண்டாம்
.

1. **Python 3.12+** பாடநெறி சார்புகளுடன்: `python -m pip install -r requirements.txt`
   மேலும் executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` களஞ்சியத்தின் root-இல்** (இதிலிருந்து நகலெடுக்கவும் [`.env.example`](../../../../../.env.example)) குறைந்தபட்சம் இவற்றுடன்:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry திட்ட endpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — deprecated ஆகாத deployment (எ.கா. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) மற்றும் `AZURE_OPENAI_DEPLOYMENT`
     Azure OpenAI-ஐ நேரடியாக அழைக்கும் பாடங்களுக்கு (பாடம் 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** முடிந்தது — மாதிரிகள் இதைப் பயன்படுத்தி அங்கீகரிக்கின்றன `AzureCliCredential` (Entra ID, keyless).
4. மாதிரி deployment இருப்பதைச் சரிபார்க்கவும்:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## சரிபார்ப்பை இயக்குதல்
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
இல்லையெனில் இயக்கம் fail-closed ஆகும் `-TrustSelectedNotebooks` மற்றும் தேர்வு
(`-Filter`, `-Only`அல்லது `-All`). `-All` தேர்வு வடிப்பான்களுடன் சேர்த்துப் பயன்படுத்த முடியாது.
வடிப்பான்கள் வசதிக்கான தேர்விகள் மட்டுமே, பாதுகாப்பு எல்லைகள் அல்ல; பரந்த wildcard-கள்
புதிதாகச் சேர்க்கப்பட்ட நோட்புக்குகளையும் உள்ளடக்கலாம். கோப்புப் பெயர்களை மட்டும் அல்ல, தேர்ந்தெடுக்கப்பட்ட உள்ளடக்கத்தையும் மதிப்பாய்வு செய்யவும்.

நம்பிக்கை ஒப்புதல் **sandbox அல்ல**, signature check அல்ல, அல்லது
நோட்புக் பாதுகாப்பானது என்பதற்கான உத்தரவாதமும் அல்ல. நோட்புக் குறியீடு உங்கள் பயனர் உரிமைகளுடன் இயங்கி, அணுகக்கூடிய
கோப்புகளை (உட்பட `.env`), மரபாகப் பெறப்பட்ட environment variables, network
வளங்கள் மற்றும் கிடைக்கக்கூடிய Azure சான்றளிப்புகளை அணுகலாம். கண்காணிக்கப்படும் நோட்புக் அல்லது சுத்தமான Git tree
நம்பிக்கையை உறுதிப்படுத்தாது. தீங்கிழைக்கும் வகையில் மாற்றப்பட்ட runner அதன் சொந்தத் தடையை நீக்கலாம்.
நம்பகமான runner-ஐயும், சான்றளிப்புகள் அல்லது
முக்கியமான mounts இல்லாத தனியாக அமல்படுத்தப்பட்ட தனிமைப்படுத்தலையும் பயன்படுத்தவும்; உண்மையிலேயே நம்பகமற்ற குறியீட்டை ஆய்வு செய்யவோ இயக்கவோ வேண்டுமெனில்.

Script இயக்கப்பட்ட பிரதிகள், ஒவ்வொரு நோட்புக்குக்குமான பதிவுகள், மற்றும் `results.json` எழுதுகிறது
`$env:TEMP\aiab-nbval` மேலும் தோல்விகளின் எண்ணிக்கையுடன் வெளியேறுகிறது.

தற்காலிக தோல்விகள் (பகிரப்பட்ட subscription-இல் HTTP 429 rate limit-கள், எப்போதாவது ஏற்படும்
`AzureCliCredential` token தடுமாற்றம் அல்லது timeout) தானாக மீண்டும் முயற்சிக்கப்படும்
(`-Retries`, இயல்புநிலை 2 முறை, உடன் `-RetryDelaySeconds` backoff, இயல்புநிலை 20). ஒரு
model deployment அடிக்கடி 429 பிழை கொடுத்தால், subscription-இன் GlobalStandard
TPM ஒதுக்கீட்டைச் சரிபார்க்கவும் (`az cognitiveservices usage list -l <region>`) — ஒரு
deployment-இன் திறனை உயர்த்துவது உதவாது; subscription *இன்* ஒதுக்கீடு தீர்ந்துவிட்டால்.

## முடிவுகளைப் புரிந்துகொள்வது
- `PASS` — நோட்புக் முழுமையாக, cell பிழையின்றி இயங்கியது.
- `FAIL` முதல் `*Error` / `*Exception` வரி காட்டப்படும்; பொருத்தமான
  `log_*.txt` கோப்பைத் திறந்து, முழு traceback-ஐ வெளியீட்டு கோப்பகத்தில் பார்க்கவும்.
- ஒரு நோட்புக்கின் தோல்வி வரம்பிடப்படுகிறது `-Timeout` (ஒவ்வொரு cell-க்கும்), எனவே முடங்கிய
  human-in-the-loop cell இவ்வாறு தோன்றும் `StdinNotImplementedError` , முடிவில்லாமல் காத்திருக்காது.

## கூடுதல் வளங்கள் தேவைப்படும் பாடங்கள் (அவை இல்லாமல் தோல்வியடையும் என எதிர்பார்க்கப்படுகிறது)
| பாடம் | கூடுதல் தேவை |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, key) — நினைவகத்திலுள்ள fallback பாதை உள்ளது |
| 11 MCP / GitHub | GitHub MCP server + PAT |
| 13 memory (cognee) | `cognee` model provider உடன் உள்ளமைக்கப்பட்டது |
| 15 browser-use | Playwright உலாவிகள் நிறுவப்பட்டுள்ளன (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local runtime + பதிவிறக்கம் செய்யப்பட்ட Qwen model (சாதனத்திலேயே, cloud இல்லை) |
| `*-dotnet-*` நோட்புக்குகள் | .NET Interactive kernel (இயல்பாக விலக்கப்பட்டுள்ளது; பயன்படுத்தவும் `-IncludeDotnet`) |

## அறிக்கை அளித்தல்
பாடம் வாரியாகத் தொகுக்கப்பட்ட PASS/FAIL அட்டவணையாகச் சுருக்கவும். உண்மையான பின்னடைவுகளைப் பிரித்துக் காட்டவும்
(குறியீடு/சரிசெய்ய வேண்டிய config பிழைகள்) சூழல் குறைபாடுகளிலிருந்து (Search விடுபட்டது/Foundry Local/PAT),
மேலும் தோல்வியுற்ற `log_*.txt` ஒவ்வொரு உண்மையான தோல்விக்கும்

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->