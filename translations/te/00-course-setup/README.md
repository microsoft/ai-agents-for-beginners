# కోర్సు సెటప్

## పరిచయం

ఈ పాఠంలో ఈ కోర్సు కోడ్ నమూనాలను ఎలా అమలు చేయాలో తెలుసుకుంటారు.

## ఇతర అభ్యాసకులతో చేరి సహాయం పొందండి

మీ repoను క్లోన్ చేయడం ప్రారంభించే ముందు, [ప్రారంభకుల కోసం AI Agents Discord ఛానెల్‌లో](https://aka.ms/ai-agents/discord) సెటప్ సహాయం, కోర్సుకు సంబంధించిన ప్రశ్నలు అడగడం లేదా ఇతర అభ్యాసకులతో పరిచయం కావడం కోసం చేరండి.

## ఈ repoను క్లోన్ చేయండి లేదా ఫోర్క్ చేయండి

ప్రారంభించడానికి, GitHub Repositoryని క్లోన్ చేయండి లేదా ఫోర్క్ చేయండి. దీంతో కోర్సు విషయాల మీ స్వంత కాపీ ఏర్పడుతుంది; అందులో కోడ్‌ను అమలు చేయవచ్చు, పరీక్షించవచ్చు, మార్చవచ్చు!

దీనిని <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repoను ఫోర్క్ చేయండి</a>

ఇప్పుడు ఈ కోర్సు యొక్క మీ స్వంత ఫోర్క్ చేసిన సంస్కరణ ఈ లింక్‌లో ఉండాలి:

![ఫోర్క్ చేసిన repo](../../../translated_images/te/forked-repo.33f27ca1901baa6a.webp)

### షాలో క్లోన్ (వర్క్‌షాప్‌కు సిఫార్సు చేయబడింది / Codespaces)

  >పూర్తి repository చాలా పెద్దదిగా ఉండవచ్చు (~3 GB) పూర్తి చరిత్ర, అన్ని ఫైళ్లను డౌన్‌లోడ్ చేసినప్పుడు. మీరు వర్క్‌షాప్‌లో మాత్రమే పాల్గొంటున్నా లేదా కొన్ని పాఠాల ఫోల్డర్‌లు మాత్రమే అవసరమైనా, షాలో క్లోన్ (లేదా స్పార్స్ క్లోన్) చాలా తక్కువ డేటాను డౌన్‌లోడ్ చేస్తుంది.

#### త్వరిత షాలో క్లోన్ — కనిష్ఠ చరిత్ర, అన్ని ఫైళ్లు

క్రింది ఆదేశాల్లో `<your-username>` ని మీ ఫోర్క్ URLతో భర్తీ చేయండి (లేదా మీకు ఇష్టమైతే upstream URLతో).

ఇటీవలి కమిట్ చరిత్రను మాత్రమే క్లోన్ చేయడానికి (చిన్న డౌన్‌లోడ్):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

ఒక నిర్దిష్ట బ్రాంచ్‌ను క్లోన్ చేయడానికి:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### పాక్షిక (స్పార్స్) క్లోన్ — కనిష్ఠ బ్లాబ్‌లు + ఎంచుకున్న ఫోల్డర్‌లు మాత్రమే

ఇది పాక్షిక క్లోన్, sparse-checkout ఉపయోగిస్తుంది (దీనికి Git 2.25+ అవసరం; పాక్షిక క్లోన్‌కు మద్దతు ఉన్న ఆధునిక Gitను ఉపయోగించడం సిఫార్సు చేయబడింది):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo ఫోల్డర్‌లోకి వెళ్లండి:

```bash
cd ai-agents-for-beginners
```

తర్వాత మీకు కావలసిన ఫోల్డర్‌లను పేర్కొనండి (క్రింది ఉదాహరణలో రెండు ఫోల్డర్‌లు ఉన్నాయి):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

క్లోన్ చేసి ఫైళ్లను ధృవీకరించిన తర్వాత, మీకు ఫైళ్లు మాత్రమే అవసరమై స్థలాన్ని ఖాళీ చేయాలనుకుంటే (git చరిత్ర లేకుండా), repository మెటాడేటాను తొలగించండి (💀తిరిగి మార్చలేనిది — Git కార్యాచరణ మొత్తం కోల్పోతారు):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces ఉపయోగించడం (స్థానికంగా పెద్ద డౌన్‌లోడ్‌లను నివారించడానికి సిఫార్సు చేయబడింది)

- ఈ repo కోసం కొత్త Codespaceను సృష్టించండి: [GitHub UI](https://github.com/codespaces).  

- కొత్తగా సృష్టించిన codespace టెర్మినల్‌లో, పై షాలో/స్పార్స్ క్లోన్ ఆదేశాల్లో ఒకదాన్ని అమలు చేసి, మీకు అవసరమైన పాఠాల ఫోల్డర్‌లను మాత్రమే Codespace వర్క్‌స్పేస్‌లోకి తీసుకురండి.
- ఐచ్ఛికం: Codespacesలో క్లోన్ చేసిన తర్వాత, అదనపు స్థలాన్ని తిరిగి పొందడానికి .gitను తొలగించండి (తొలగింపు ఆదేశాలను పైన చూడండి).
- గమనిక: అదనపు క్లోన్ లేకుండా repoను నేరుగా Codespacesలో తెరవాలనుకుంటే (అదనపు క్లోన్ లేకుండా), Codespaces devcontainer వాతావరణాన్ని నిర్మించి, మీకు అవసరమైన దానికంటే ఎక్కువ వనరులను కేటాయించవచ్చని గమనించండి.

#### చిట్కాలు

- సవరణలు చేసి కమిట్ చేయాలనుకుంటే, క్లోన్ URL స్థానంలో మీ ఫోర్క్ URLను ఎల్లప్పుడూ ఉపయోగించండి/చేయండి.
- తర్వాత మరింత చరిత్ర లేదా ఫైళ్లు అవసరమైతే, వాటిని పొందవచ్చు లేదా అదనపు ఫోల్డర్‌లను చేర్చేందుకు sparse-checkoutను సర్దుబాటు చేయవచ్చు.

## కోడ్‌ను అమలు చేయడం

AI Agents నిర్మించడంలో ప్రత్యక్ష అనుభవం పొందేందుకు అమలు చేయగల Jupyter Notebooks శ్రేణిని ఈ కోర్సు అందిస్తుంది.

Foundry నోట్‌బుక్‌లు **Microsoft Agent Framework (MAF)**. `FoundryChatClient` మీ Foundry ప్రాజెక్ట్‌లోని **Responses APIకి అభ్యర్థనలు పంపుతుంది**. ఏజెంట్, దాని Python సాధనాలు kernelలో అమలవుతాయి; `as_agent()` అని పిలవడం హోస్ట్ చేసిన ఏజెంట్‌ను ప్రచురించదు.

క్రింది సూచనలు `*-python-agent-framework.ipynb` నోట్‌బుక్‌లకు వర్తిస్తాయి. ప్రత్యేక Azure OpenAI, స్థానిక మోడల్ నోట్‌బుక్‌లతో సహా ఇతర Python నమూనాలకు వాటి స్వంత ముందస్తు అవసరాలు ఉన్నాయి.

## అవసరాలు

- Python 3.12+
  - **గమనిక**: మీరు Python3.12 ఇన్‌స్టాల్ చేయకపోతే, దాన్ని ఇన్‌స్టాల్ చేయండి. requirements.txt ఫైల్ నుంచి సరైన వెర్షన్‌లు ఇన్‌స్టాల్ అయ్యేలా, python3.12 ఉపయోగించి మీ venvను సృష్టించండి.
  
    >ఉదాహరణ

    Python venv డైరెక్టరీని సృష్టించండి:

    ```bash
    python -m venv venv
    ```

    తర్వాత దీనికోసం venv వాతావరణాన్ని సక్రియం చేయండి:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET ఉపయోగించే నమూనా కోడ్‌ల కోసం, మీరు [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) లేదా తదుపరి వెర్షన్‌ను ఇన్‌స్టాల్ చేశారని నిర్ధారించుకోండి. తర్వాత, ఇన్‌స్టాల్ చేసిన .NET SDK వెర్షన్‌ను తనిఖీ చేయండి:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — ప్రామాణీకరణకు అవసరం. ఇక్కడి నుంచి ఇన్‌స్టాల్ చేయండి: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure సబ్‌స్క్రిప్షన్** — Microsoft Foundry, Microsoft Foundry Agent Serviceలను యాక్సెస్ చేయడానికి.
- **Microsoft Foundry ప్రాజెక్ట్** — మోడల్‌ను డిప్లాయ్ చేసిన ప్రాజెక్ట్ (ఉదా., `gpt-5-mini`). చూడండి [దశ 1](#step-1-create-a-microsoft-foundry-project) క్రింద.

ఈ repository మూలంలో `requirements.txt` ఫైల్‌ను చేర్చాము; కోడ్ నమూనాలను అమలు చేయడానికి అవసరమైన అన్ని Python ప్యాకేజీలు అందులో ఉన్నాయి.

repository మూలంలోని టెర్మినల్‌లో క్రింది ఆదేశాన్ని అమలు చేసి వాటిని ఇన్‌స్టాల్ చేయవచ్చు:

```bash
pip install -r requirements.txt
```

వైరుధ్యాలు, సమస్యలను నివారించడానికి Python వర్చువల్ వాతావరణాన్ని సృష్టించాలని సిఫార్సు చేస్తున్నాము.

## VSCode సెటప్ చేయండి

VSCodeలో Python యొక్క సరైన వెర్షన్‌ను ఉపయోగిస్తున్నారని నిర్ధారించుకోండి.

![చిత్రం](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry, Microsoft Foundry Agent Serviceలను సెటప్ చేయండి

### దశ 1: Microsoft Foundry ప్రాజెక్ట్‌ను సృష్టించండి

నోట్‌బుక్‌లను అమలు చేయడానికి, డిప్లాయ్ చేసిన మోడల్‌తో కూడిన Microsoft Foundry **ప్రాజెక్ట్** అవసరం. మీకు ఇప్పటికే అలాంటి ప్రాజెక్ట్‌కు యాక్సెస్ ఉంటే, దశ 2కి వెళ్లండి. లేకపోతే, ప్రస్తుత Microsoft Foundry అనుభవంలో ప్రాజెక్ట్‌ను సృష్టించండి; హబ్ అవసరం లేదు.

1. వెళ్లండి [ai.azure.com](https://ai.azure.com) మీ Azure ఖాతాతో సైన్ ఇన్ చేయండి.
2. ఎంచుకోండి **ప్రాజెక్ట్‌ను సృష్టించండి** మీ ప్రాజెక్ట్‌ను సృష్టించేందుకు సూచనలను అనుసరించండి.
3. ప్రాజెక్ట్‌లో, వెళ్లండి **బిల్డ్** → **మోడల్స్**, మద్దతు ఉన్న మోడల్‌ను ఎంచుకుని డిప్లాయ్ చేయండి.

### దశ 2: మీ ప్రాజెక్ట్ ఎండ్‌పాయింట్, మోడల్ డిప్లాయ్‌మెంట్ పేరును పొందండి

Microsoft Foundry పోర్టల్‌లోని మీ ప్రాజెక్ట్ నుంచి:

- **ప్రాజెక్ట్ ఎండ్‌పాయింట్** — వెళ్లండి **అవలోకనం** పేజీకి వెళ్లి ఎండ్‌పాయింట్ URLను కాపీ చేయండి.

![ప్రాజెక్ట్ కనెక్షన్ స్ట్రింగ్](../../../translated_images/te/project-endpoint.8cf04c9975bbfbf1.webp)

- **మోడల్ డిప్లాయ్‌మెంట్ పేరు** — వెళ్లండి **బిల్డ్** → **మోడల్స్**, మీ డిప్లాయ్ చేసిన మోడల్‌ను ఎంచుకుని, దాని డిప్లాయ్‌మెంట్ పేరును గమనించండి.

### దశ 3: Azureలో సైన్ ఇన్ చేయండి `az login`

టెర్మినల్‌లో `az login` ను అమలు చేయండి **Jupyter kernelను అమలు చేసే కంప్యూటర్‌లో లేదా Codespaceలో**. దశ 1లోని ప్రాజెక్ట్ ఉన్న సబ్‌స్క్రిప్షన్‌ను ఎంచుకోండి.

#### వ్యక్తిగత Microsoft ఖాతాలు

వ్యక్తిగత Microsoft ఖాతా (వంటి `@hotmail.com` లేదా `@outlook.com`) Azure ఉచిత లేదా చెల్లించినంత చెల్లించే సబ్‌స్క్రిప్షన్‌తో ఈ నోట్‌బుక్‌లను ఉపయోగించవచ్చు. మీకు **అవసరం** పని లేదా పాఠశాల ఖాతా లేదా కొత్త tenant లేదు. మీ సబ్‌స్క్రిప్షన్ ఇప్పటికే Microsoft Entra tenantతో అనుబంధించబడి ఉంటుంది; దాన్ని తరచుగా **డిఫాల్ట్ డైరెక్టరీ**. అని పిలుస్తారు. అయినప్పటికీ, అందుబాటులో ఉన్న మోడల్ డిప్లాయ్‌మెంట్, కోటా అవసరం; మోడల్ కాల్‌లకు ఛార్జీలు పడవచ్చు.

Azure పోర్టల్‌లో, మీ సబ్‌స్క్రిప్షన్ ఉన్న డైరెక్టరీకి మారి కాపీ చేయండి **Microsoft Entra ID → అవలోకనం → Tenant ID**. CLIలో ఇప్పటికే సరైన సబ్‌స్క్రిప్షన్ ఎంచుకుని ఉంటే, `az account show --query tenantId -o tsv` అదే IDని ఇస్తుంది. క్రింది ప్లేస్‌హోల్డర్‌లను భర్తీ చేయండి (కోణ బ్రాకెట్‌లతో సహా):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **ఎందుకు `az login`?** ఈ నోట్‌బుక్‌లు `AzureCliCredential` ను ఉపయోగిస్తాయి కాబట్టి, మీ ఎడిటర్‌లో క్యాష్ అయిన మరో ఖాతా కాకుండా మీరు ఎంచుకున్న CLI గుర్తింపును ఉపయోగిస్తాయి. మోడల్ API కీ అవసరం లేదు. సాధారణంగా, మీరు **అవసరం** లేదు `--scope`: SDK సేవ కోసం టోకెన్‌ను అభ్యర్థిస్తుంది. Foundry ఆడియన్స్ కోసం మళ్లీ సైన్ ఇన్ చేయమని CLI స్పష్టంగా అడిగితే, ఉపయోగించండి `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. `https://` ప్రిఫిక్స్‌ను అలాగే ఉంచండి.

#### అభ్యాసకుడికి ప్రాజెక్ట్ యాక్సెస్ ఇవ్వండి

ఇప్పటికే ఉన్న డిప్లాయ్‌మెంట్‌పై ఈ నోట్‌బుక్‌లను అమలు చేయడానికి, ఉపయోగించండి **Foundry User** (గతంలో **Azure AI User**) పాత్రను **Foundry ప్రాజెక్ట్‌లో**, లేదా దాని పేరెంట్ వనరు నుంచి సంక్రమించిన సమానమైన డేటా-ప్లేన్ అనుమతులను ఉపయోగించండి. ఈ పాత్ర ప్రాజెక్ట్ ఇన్‌ఫరెన్స్, ఏజెంట్‌ల నిర్మాణానికి మద్దతు ఇస్తుంది. Azure వనరును వీక్షించడానికి లేదా నిర్వహించడానికి అనుమతి ఉండటం వల్ల మాత్రమే డేటా-ప్లేన్ యాక్సెస్ లభించదు. దశ 1లో ప్రాజెక్ట్ సృష్టించడం, మోడల్ డిప్లాయ్ చేయడం వేర్వేరు పరిపాలనా పనులు.

ప్రాజెక్ట్‌లోని **యాక్సెస్ నియంత్రణ (IAM)**, పాత్రను జోడించే ముందు అభ్యాసకుడికి ఉన్న యాక్సెస్‌ను తనిఖీ చేయండి. అవసరమైతే, ఆ పరిధిలో పాత్రలు కేటాయించే అనుమతి ఉన్నవారిని అడగండి (ఉదాహరణకు, అక్కడి **Owner** ను) క్రింది ఆదేశాన్ని అమలు చేయడానికి. అభ్యాసకుడి **ప్రాజెక్ట్ tenantలోని user object IDని**, ఉపయోగించండి; వారి ఇమెయిల్, tenant ID లేదా subscription IDని కాదు. సైన్ ఇన్ చేసిన తర్వాత అభ్యాసకుడు దీన్ని పొందవచ్చు `az ad signed-in-user show --query id -o tsv`. ప్రాజెక్ట్‌కి సంబంధించిన పూర్తి Azure **resource IDని** (తో ముగిసేలా `/accounts/<account>/projects/<project>`) దాని పోర్టల్ ప్రాపర్టీల నుంచి కాపీ చేయండి; అది **కాదు** HTTPS ఎండ్‌పాయింట్.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

ఇది సిఫార్సు చేయబడిన స్థిరమైన పాత్ర ID [Microsoft Learn: Foundry కోసం పాత్ర-ఆధారిత యాక్సెస్ నియంత్రణ](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)లో ఉంది. కొత్త కేటాయింపు అమల్లోకి రావడానికి కొన్ని నిమిషాలు వేచి ఉండండి.

### దశ 4: మీ `.env` ఫైల్‌ను సృష్టించండి

ఉదాహరణ ఫైల్‌ను కాపీ చేయండి:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

తెరిచి `.env` ఈ రెండు విలువలను పూరించండి:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| వేరియబుల్ | ఎక్కడ కనుగొనాలి |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry పోర్టల్ → మీ ప్రాజెక్ట్ → **అవలోకనం** పేజీ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry పోర్టల్ → **బిల్డ్** → **మోడల్స్** → మీ డిప్లాయ్ చేసిన మోడల్ డిప్లాయ్‌మెంట్ పేరు |
| `AZURE_TENANT_ID` (ఐచ్ఛికం) | టోకెన్ అభ్యర్థనలను ప్రాజెక్ట్ డైరెక్టరీకే పరిమితం చేయడానికి దశ 3లోని tenant IDగా సెట్ చేయండి. సక్రియ CLI డైరెక్టరీని ఉపయోగించడానికి సెట్ చేయకుండా వదిలేయండి. |

చాలా పాఠాల కోసం ఇంతే! నోట్‌బుక్‌లు మీ `az login` సెషన్‌ ద్వారా స్వయంచాలకంగా ప్రామాణీకరిస్తాయి.

### దశ 5: Python ఆధారాలను ఇన్‌స్టాల్ చేయండి

```bash
pip install -r requirements.txt
```

మీరు ముందుగా సృష్టించిన వర్చువల్ వాతావరణంలో దీన్ని అమలు చేసి, ఆ వాతావరణాన్ని నోట్‌బుక్ Jupyter kernelగా ఎంచుకోండి.

### మీ సెటప్‌ను ధృవీకరించండి

- [ ] అమలు చేయండి `az account show` kernel వాతావరణంలో. తనిఖీ చేయండి `tenantId` మరియు సబ్‌స్క్రిప్షన్‌ను `id` Azure పోర్టల్‌లో Foundry ప్రాజెక్ట్ కోసం చూపిన డైరెక్టరీ, సబ్‌స్క్రిప్షన్‌తో సరిపోల్చండి.
- [ ] అమలు చేయండి `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. టైమ్‌స్టాంప్ కనిపిస్తే, Entra Foundry టోకెన్ ఇచ్చిందని అర్థం; ఈ ప్రశ్న టోకెన్‌ను ప్రింట్ చేయదు. ఇది **కాదు** ప్రాజెక్ట్ అనుమతులను పరీక్షించదు.
- [ ] ఆ సబ్‌స్క్రిప్షన్‌లోని Foundry వనరు, ప్రాజెక్ట్‌ను తెరవండి. దానిలోని **అవలోకనం → ప్రాజెక్ట్ ఎండ్‌పాయింట్** ను `AZURE_AI_PROJECT_ENDPOINT` మీ `.env`లోని ఖాతా హోస్ట్‌నేమ్, `/api/projects/<project-name>`తో సహా సరిపోల్చండి. అదే ప్రాజెక్ట్‌లో డిప్లాయ్‌మెంట్ పేరును తనిఖీ చేయండి. URL ఒక్కటే సబ్‌స్క్రిప్షన్ లేదా tenantను గుర్తించదు.
- [ ] తర్వాత `az login`, `az account set` లేదా `.env` సవరణ తర్వాత, Jupyter kernelను పునఃప్రారంభించి, మొదటి సెల్ నుంచి నోట్‌బుక్‌ను అమలు చేయండి. ప్రీ-ఫ్లైట్ తనిఖీలు కాన్ఫిగరేషన్, టోకెన్ పొందడాన్ని పరీక్షిస్తాయి; మొదటి ఏజెంట్ రన్ సేవా యాక్సెస్‌ను పరీక్షిస్తుంది. సహాయం అడిగేటప్పుడు టోకెన్‌లను లేదా దాచని ఖాతా వివరాలను పంచుకోవద్దు.

## ఐచ్ఛిక సెటప్: Foundry IQ (Azure AI Search; పాఠాలు 5, 16)

పాఠాలు 5, 16లో **ఇన్-మెమరీ నాలెడ్జ్ బేస్** డిఫాల్ట్‌గా ఉపయోగించబడుతుంది. పాఠం 5 ఎప్పుడూ Search సేవను సంప్రదించదు. పాఠం 16 ఇప్పటికే ఉన్న ఇండెక్స్‌కు మారేది అప్పుడే **రెండూ** `AZURE_SEARCH_SERVICE_ENDPOINT` మరియు `AZURE_SEARCH_API_KEY` సెట్ చేయబడితే. ఇది ఇండెక్స్‌ను మాత్రమే ప్రశ్నిస్తుంది కాబట్టి, **ప్రశ్న కీని**, ఉపయోగించండి; అడ్మిన్ కీని కాదు. చూడండి [పాఠం 16 ముందస్తు అవసరాలు](../16-deploying-scalable-agents/README.md#prerequisites) ఇండెక్స్ ఫీల్డ్‌ల కోసం.

క్రింది RBAC దశలు ప్రత్యేక ఇండెక్స్-సృష్టి మార్గదర్శికి, మీ స్వంత కోడ్‌కు వర్తిస్తాయి. పాఠాల నోట్‌బుక్‌ల కోసం వీటిని దాటవేయండి; ఇవి పాఠం 16లో కీ లేకుండా Searchను ఉపయోగించుకునేలా చేయవు.

1. **పాత్ర-ఆధారిత యాక్సెస్‌ను ప్రారంభించండి** మీ Search సేవలో:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **అవసరమైన పాత్రలను మీకు కేటాయించండి** (సృష్టించడానికి/ఇండెక్స్‌లను లోడ్ చేసి ప్రశ్నించడానికి):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **ఎండ్‌పాయింట్‌ను జోడించండి** మీ `.env` ఫైల్‌కు:

| వేరియబుల్ | ఎక్కడ కనుగొనాలి |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure పోర్టల్ → మీ **Azure AI Search** వనరు → **అవలోకనం** → URL |
| `AZURE_SEARCH_API_KEY` | ఐచ్ఛిక పాఠం 16 ఇంటిగ్రేషన్ కోసం: Azure పోర్టల్ → మీ Search సేవ → **సెట్టింగ్‌లు** → **కీలు** → **ప్రశ్న కీలను నిర్వహించండి** |

> **కీ లేకుండా ఎందుకు?** అడ్మిన్ కీలు మీ Search సేవకు పూర్తి రైట్ యాక్సెస్‌ను ఇస్తాయి; అవి `.env` ఫైళ్ల ద్వారా బయటపడవచ్చు. RBACతో మీ `az login` గుర్తింపునే ఉపయోగిస్తారు — కోర్సు నోట్‌బుక్‌లు ఉపయోగించే అదే కీ-రహిత Entra ID విధానం (ద్వారా `AzureCliCredential` / `DefaultAzureCredential`). చూడండి [పాత్రలను ఉపయోగించి Azure AI Searchకు కనెక్ట్ అవ్వండి](https://learn.microsoft.com/azure/search/search-security-rbac).

చూడండి [Azure AI Search సెటప్ మార్గదర్శిని](./AzureSearch.md) Python, .NETలో పూర్తి ఇండెక్స్-సృష్టి నమూనాల కోసం.

## Azure OpenAIని నేరుగా పిలిచే నోట్‌బుక్‌ల కోసం అదనపు సెటప్

లెసన్ 2లోని Azure OpenAI వేరియంట్ మరియు లెసన్ 6లోని system-message నోట్‌బుక్ నేరుగా పిలుస్తాయి **Azure OpenAI** Foundry ప్రాజెక్ట్ ద్వారా వెళ్లకుండా. వాటిని ఉపయోగించే నమూనాల కోసం మాత్రమే కింది వేరియబుల్స్‌ను సెట్ చేయండి; వీటిని ఉపయోగించని వాటికి అవి అవసరం లేదు `*-python-agent-framework.ipynb`.

| వేరియబుల్ | ఎక్కడ కనుగొనాలి |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure పోర్టల్ → మీ **Azure OpenAI** రిసోర్స్ → **కీలు మరియు ఎండ్‌పాయింట్** → ఎండ్‌పాయింట్ (ఉదా. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | మీరు డిప్లాయ్ చేసిన మోడల్ పేరు (ఉదా. `gpt-5-mini`) Responses APIకి మద్దతు ఇచ్చేది |
| `AZURE_OPENAI_API_KEY` | ఐచ్ఛికం — మీరు `az login` / Entra ID |

> Responses API స్థిరమైన `/openai/v1/` ఎండ్‌పాయింట్‌ను ఉపయోగిస్తుంది, కాబట్టి `api-version` అవసరం లేదు. దీనితో సైన్ ఇన్ చేయండి `az login` కీ లేని Entra ID ప్రమాణీకరణను ఉపయోగించడానికి.

## ప్రత్యామ్నాయ ప్రొవైడర్: MiniMax (OpenAI-అనుకూలమైనది)

[MiniMax](https://platform.minimaxi.com/) విస్తృత సందర్భం కలిగిన మోడళ్లను అందిస్తుంది (204K టోకెన్ల వరకు) OpenAI-అనుకూల API ద్వారా. Microsoft Agent Framework యొక్క `OpenAIChatClient` ఏదైనా OpenAI-అనుకూల ఎండ్‌పాయింట్‌తో పనిచేస్తుంది కాబట్టి, ఉపయోగించే లెసన్‌లలో MiniMax‌ను నేరుగా ప్రత్యామ్నాయంగా ఉపయోగించవచ్చు `OpenAIChatClient`.

ఈ వేరియబుల్స్‌ను మీ `.env` ఫైల్‌కు జోడించండి:

| వేరియబుల్ | ఎక్కడ కనుగొనాలి |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax ప్లాట్‌ఫారమ్](https://platform.minimaxi.com/) → API కీలు |
| `MINIMAX_BASE_URL` | ఉపయోగించండి `https://api.minimax.io/v1` (డిఫాల్ట్ విలువ) |
| `MINIMAX_MODEL_ID` | ఉపయోగించాల్సిన మోడల్ పేరు (ఉదా., `MiniMax-M3`) |

**ఉదాహరణ మోడళ్లు**: `MiniMax-M3` (సిఫార్సు చేయబడినది), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (వేగవంతమైన ప్రతిస్పందనలు). మోడల్ పేర్లు, అందుబాటు కాలక్రమేణా మారవచ్చు; నిర్దిష్ట మోడల్‌ను పొందగలగడం మీ ఖాతాపై ఆధారపడి ఉండవచ్చు.

ఉపయోగించే కోడ్ నమూనాలు `OpenAIChatClient` (ఉదా., లెసన్ 14 హోటల్ బుకింగ్ వర్క్‌ఫ్లో) మీ MiniMax కాన్ఫిగరేషన్‌ను స్వయంచాలకంగా గుర్తించి ఉపయోగిస్తాయి, ఎప్పుడు అంటే `MINIMAX_API_KEY` సెట్ చేసినప్పుడు.

## ప్రత్యామ్నాయ ప్రొవైడర్: Novita AI (OpenAI-అనుకూలమైనది)

[Novita AI](https://novita.ai/llm-api) ఓపెన్-సోర్స్ మరియు అత్యాధునిక LLMల కోసం OpenAI-అనుకూల APIని అందిస్తుంది (DeepSeek, Llama, Qwen మరియు మరిన్ని). Microsoft Agent Framework యొక్క `OpenAIChatClient` ఏదైనా OpenAI-అనుకూల ఎండ్‌పాయింట్‌తో పనిచేస్తుంది కాబట్టి, Azure OpenAI లేదా OpenAIకి నేరుగా ప్రత్యామ్నాయంగా Novita AIని ఉపయోగించవచ్చు.

ఈ వేరియబుల్స్‌ను మీ `.env` ఫైల్‌కు జోడించండి:

| వేరియబుల్ | ఎక్కడ కనుగొనాలి |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI డాష్‌బోర్డ్](https://novita.ai/settings/key-management) → API కీలు |
| `NOVITA_BASE_URL` | ఉపయోగించండి `https://api.novita.ai/openai/v1` (డిఫాల్ట్ విలువ) |
| `NOVITA_MODEL_ID` | ఉపయోగించాల్సిన మోడల్ పేరు (ఉదా., `moonshotai/kimi-k3`) |

**ఉదాహరణ మోడళ్లు**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI అనేక ఇతర ఓపెన్-సోర్స్ మోడల్ కుటుంబాలను కూడా హోస్ట్ చేస్తుంది (Llama, Qwen, GLM మరియు మరిన్ని) — ప్రస్తుత అందుబాటులో ఉన్న మోడళ్లు, వాటి మోడల్ IDల జాబితా కోసం [Novita AI మోడల్ లైబ్రరీని](https://novita.ai/llm-api) చూడండి.

ప్రస్తుత నమూనాలు స్వయంచాలకంగా `NOVITA_*` వేరియబుల్స్‌ను ఉపయోగించవు. Novita AIని ఉపయోగించడానికి, మీరు నడుపుతున్న నమూనాలో `OpenAIChatClient` ని రూపొందించేటప్పుడు ఈ విలువలను స్పష్టంగా అందించండి.

## ప్రత్యామ్నాయ ప్రొవైడర్: Foundry Local (పరికరంలోనే మోడళ్లను అమలు చేయండి)

[Foundry Local](https://foundrylocal.ai) భాషా మోడళ్లను డౌన్‌లోడ్ చేసి, నిర్వహించి, అందించే తేలికైన రన్‌టైమ్ **పూర్తిగా మీ స్వంత కంప్యూటర్‌లో** OpenAI-అనుకూల API ద్వారా — క్లౌడ్ అవసరం లేదు.

Microsoft Agent Framework యొక్క `OpenAIChatClient` ఏదైనా OpenAI-అనుకూల ఎండ్‌పాయింట్‌తో పనిచేస్తుంది కాబట్టి, Azure OpenAIకి బదులుగా Foundry Localను మీ కంప్యూటర్‌లోనే ఉపయోగించవచ్చు.

**1. Foundry Localను ఇన్‌స్టాల్ చేయండి**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ఒక మోడల్‌ను డౌన్‌లోడ్ చేసి అమలు చేయండి** (ఇది స్థానిక సేవను కూడా ప్రారంభిస్తుంది):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDKని ఇన్‌స్టాల్ చేయండి** మోడల్‌ను లోడ్ చేసి స్థానిక ఎండ్‌పాయింట్‌ను ప్రారంభించడానికి ఉపయోగించేది:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Frameworkను మీ స్థానిక మోడల్‌కు అనుసంధానించండి:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **గమనిక:** Foundry Local OpenAI-అనుకూల **Chat Completions** ఎండ్‌పాయింట్‌ను అందిస్తుంది. స్థానిక అభివృద్ధి, ఆఫ్‌లైన్ సందర్భాల కోసం దీన్ని ఉపయోగించండి. పూర్తి **Responses API** ఫీచర్ల కోసం (స్టేట్‌ఫుల్ సంభాషణలు మొదలైనవి), Azure OpenAI లేదా Microsoft Foundry ప్రాజెక్ట్‌ను ఉపయోగించండి.

## లెసన్ 8 కోసం అదనపు సెటప్ (Bing గ్రౌండింగ్ వర్క్‌ఫ్లో)

లెసన్ 8లోని షరతులతో కూడిన వర్క్‌ఫ్లో నమూనా **Bing Searchతో గ్రౌండింగ్‌ను**. ఉపయోగిస్తుంది. మీ Foundry ప్రాజెక్ట్‌కు అనుసంధానించిన ప్రత్యేకమైన, చెల్లింపు Bing రిసోర్స్‌తో పాటు, ఆ టూల్‌కు మద్దతు ఇచ్చే మోడల్ డిప్లాయ్‌మెంట్ కూడా అవసరం. రిసోర్స్‌ను కేటాయించి అనుసంధానించమని ప్రాజెక్ట్ అడ్మినిస్ట్రేటర్‌ను అడగండి; రోజువారీ నోట్‌బుక్ వినియోగదారులకు ఇప్పటికే ఉన్న ప్రాజెక్ట్ కనెక్షన్‌ను ఉపయోగించడానికి అనుమతి మాత్రమే అవసరం. చూడండి [Bing Search టూల్స్‌తో గ్రౌండింగ్ ఏజెంట్లు](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) ప్రస్తుత సెటప్ దశల కోసం.

ఈ వేరియబుల్‌ను `.env` లో సెట్ చేయండి, నమూనాను నడపాలని అనుకుంటే:

| వేరియబుల్ | ఎక్కడ కనుగొనాలి |
|----------|-----------------|
| `BING_CONNECTION_ID` | మీ Foundry ప్రాజెక్ట్‌లో, **కనెక్షన్‌లు**, తెరిచి, Bing Search కనెక్షన్‌ను ఎంచుకుని, దాని పూర్తి ప్రాజెక్ట్ కనెక్షన్ IDని కాపీ చేయండి. చూడండి [Bing Search సెటప్ గైడ్](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## సమస్య పరిష్కారం

### “టెనెంట్‌కు వ్యతిరేకంగా ప్రమాణీకరణ విఫలమైంది” లేదా AADSTS లోపాలు

ప్రాజెక్ట్ డైరెక్టరీని తనిఖీ చేసి, ఆపై అమలు చేయండి `az login --tenant "<tenant-id>"` మరియు దాని సబ్‌స్క్రిప్షన్‌ను మళ్లీ ఎంచుకోండి. మీరు `AZURE_TENANT_ID`ని సెట్ చేస్తే, అది సరిపోలాలి. ఏవైనా ఇంటరాక్టివ్ MFA లేదా సమ్మతి అభ్యర్థనలను పూర్తి చేయండి. లోపం అలాగే ఉంటే, దాన్ని గుర్తించడానికి నిర్దిష్ట AADSTS కోడ్‌ను ఉపయోగించండి; కొత్త డైరెక్టరీని సృష్టించడం వల్ల ఇప్పటికే ఉన్న ప్రాజెక్ట్‌కు యాక్సెస్ లభించదు.

### 401 లేదా 403 PermissionDenied

సాధారణంగా **401** సేవ టోకెన్‌ను అంగీకరించలేదని అర్థం: [మీ సెటప్‌ను ధృవీకరించండి](#verify-your-setup)లో సైన్-ఇన్, టెనెంట్, ప్రాజెక్ట్ ఎండ్‌పాయింట్, టోకెన్ ఆడియెన్స్‌ను తనిఖీ చేయండి. విజయవంతంగా టోకెన్ పొందిన తర్వాత **403** సాధారణంగా, సైన్ ఇన్ చేసిన ప్రిన్సిపల్‌కు ఆ ప్రాజెక్ట్‌లో **Foundry User** అనుమతి లేదని అర్థం. మళ్లీ ప్రయత్నించే ముందు అమల్లో ఉన్న కేటాయింపు, స్కోప్, అది వర్తించడానికి పట్టే సమయాన్ని తనిఖీ చేయండి. Azure OpenAI మోడల్‌కు నేరుగా విజయవంతమైన కాల్ చేయగలగడం, Foundry Agent Serviceకు యాక్సెస్ ఉందని నిరూపించదు.

### టెర్మినల్ పనిచేస్తుంది, కానీ నోట్‌బుక్ పనిచేయదు

VS Codeలో, **కెర్నల్‌ను ఎంచుకోండి** ని ఉపయోగించి, మీరు `requirements.txt`ని ఇన్‌స్టాల్ చేసిన Python ఎన్విరాన్‌మెంట్‌ను ఎంచుకోండి. సందేహం ఉంటే నోట్‌బుక్‌లోని `import sys; print(sys.executable)` ని తనిఖీ చేయండి. స్థానిక టెర్మినల్, రిమోట్ కెర్నల్, Codespace—వీటిలో ఒక్కొక్కదానికి వేర్వేరు CLI సెషన్‌లు ఉండవచ్చు. కెర్నల్ నడుస్తున్న చోట సైన్ ఇన్ చేయండి; పాత షెల్ వేరియబుల్స్ `.env`ని తప్పుగా మార్చుతున్నాయేమో తనిఖీ చేయండి; కెర్నల్‌ను పునఃప్రారంభించి, మొదటి సెల్ నుంచి మళ్లీ అమలు చేయండి. VS Code Azure ఖాతా `az account show`కు భిన్నంగా ఉండవచ్చు; ఈ నోట్‌బుక్‌లు ఉద్దేశపూర్వకంగా రెండోదానినే ఉపయోగిస్తాయి.

వేరొక నమూనా `DefaultAzureCredential`, [దాని క్రెడెన్షియల్ చైన్](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) ను ఉపయోగిస్తే, CLIకి ముందుగా ఎన్విరాన్‌మెంట్‌లో కాన్ఫిగర్ చేసిన సర్వీస్ ప్రిన్సిపల్, మేనేజ్‌డ్ ఐడెంటిటీ లేదా కాష్ చేసిన VS Code ఐడెంటిటీని ఎంచుకోవచ్చు. ఏ ఐడెంటిటీకి ప్రాజెక్ట్ పాత్ర ఉందో తనిఖీ చేయండి. స్థానిక CLI ఆధారిత అభ్యాసం కోసం, అనుకోని ఐడెంటిటీకి అనుమతులు కేటాయించకుండా `AzureCliCredential` ను ఉపయోగించండి.

### Windowsలో సైన్-ఇన్ విండో విఫలమవుతుంది లేదా రిమోట్‌గా తెరుచుకోదు

Windows Web Account Manager (WAM) లోపం వస్తే, బ్రౌజర్ ద్వారా సైన్ ఇన్ చేయడానికి ప్రయత్నించండి: అమలు చేయండి `az config set core.enable_broker_on_windows=false`ఆపై `az login --tenant "<tenant-id>"`కు తిరిగి సెట్ చేయండి `true` WAMను మళ్లీ ప్రారంభించడానికి. Codespaces, SSH లేదా బ్రౌజర్ లేని మరొక ఎన్విరాన్‌మెంట్ కోసం, రిమోట్ టెర్మినల్‌లో `az login --tenant "<tenant-id>" --use-device-code` **ను** అమలు చేసి, దాని సూచనలను అనుసరించండి. చూడండి [ఇంటరాక్టివ్ Azure CLI సైన్-ఇన్](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOSలో SSL సర్టిఫికేట్ ధృవీకరణ లోపాలు

మీరు macOS ఉపయోగిస్తుంటే, ఇలాంటి లోపం ఎదురైతే:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

macOSలో Pythonకు సంబంధించిన తెలిసిన సమస్య ఇది; సిస్టమ్ SSL సర్టిఫికెట్లు స్వయంచాలకంగా విశ్వసించబడవు. కింది పరిష్కారాలను ఈ క్రమంలో ప్రయత్నించండి:

**ఎంపిక 1: Python Install Certificates స్క్రిప్ట్‌ను అమలు చేయండి (సిఫార్సు చేయబడినది)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ఎంపిక 2: ఇన్‌స్టాల్ చేసి ఉపయోగించండి `truststore`**

```bash
pip install truststore
```

ఆ తర్వాత, ఏదైనా నెట్‌వర్క్ కాల్ చేయడానికి ముందు మీ నోట్‌బుక్ లేదా స్క్రిప్ట్ ప్రారంభంలో కిందివి జోడించండి:

```python
import truststore
truststore.inject_into_ssl()
```

## ఎక్కడైనా ఇరుక్కుపోయారా?

ఈ సెటప్‌ను అమలు చేయడంలో ఏవైనా సమస్యలు ఉంటే, మా <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI కమ్యూనిటీ Discord</a> లో చేరండి లేదా <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ఒక సమస్యను నమోదు చేయండి</a>.

## తదుపరి లెసన్

ఈ కోర్సు కోసం కోడ్‌ను అమలు చేయడానికి ఇప్పుడు మీరు సిద్ధంగా ఉన్నారు. AI ఏజెంట్ల ప్రపంచం గురించి మరింత తెలుసుకోవడం ఆనందంగా సాగాలి! 

[AI ఏజెంట్లు మరియు ఏజెంట్ వినియోగ సందర్భాల పరిచయం](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->