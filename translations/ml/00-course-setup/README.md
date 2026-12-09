# കോഴ്‌സ് സജ്ജീകരണം

## ആമുഖം

ഈ പാഠത്തിൽ കോഴ്‌സിലെ കോഡ് സാമ്പിളുകൾ എങ്ങനെ പ്രവർത്തിപ്പിക്കാമെന്ന് പഠിക്കാം.

## മറ്റ് പഠിതാക്കളുമായി ചേരുകയും സഹായം നേടുകയും ചെയ്യുക

നിങ്ങളുടെ repo ക്ലോൺ ചെയ്യാൻ തുടങ്ങുന്നതിന് മുമ്പ്, [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) സജ്ജീകരണത്തിനുള്ള സഹായം നേടാനും കോഴ്‌സിനെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾ ചോദിക്കാനും മറ്റ് പഠിതാക്കളുമായി ബന്ധപ്പെടാനും ചേരുക.

## ഈ repo ക്ലോൺ ചെയ്യുകയോ ഫോർക്ക് ചെയ്യുകയോ ചെയ്യുക

തുടങ്ങാൻ, GitHub Repository ക്ലോൺ ചെയ്യുകയോ ഫോർക്ക് ചെയ്യുകയോ ചെയ്യുക. ഇതിലൂടെ കോഴ്‌സ് മെറ്റീരിയലിന്റെ സ്വന്തം പതിപ്പ് ലഭിക്കും; അതിൽ കോഡ് പ്രവർത്തിപ്പിക്കാനും പരിശോധിക്കാനും മാറ്റങ്ങൾ വരുത്താനും കഴിയും!

ഇത് ചെയ്യാൻ ഈ ലിങ്കിൽ ക്ലിക്ക് ചെയ്യുക <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo ഫോർക്ക് ചെയ്യുക</a>

ഇപ്പോൾ താഴെയുള്ള ലിങ്കിൽ ഈ കോഴ്‌സിന്റെ ഫോർക്ക് ചെയ്ത പതിപ്പ് ഉണ്ടായിരിക്കണം:

![ഫോർക്ക് ചെയ്ത repo](../../../translated_images/ml/forked-repo.33f27ca1901baa6a.webp)

### ഷാലോ ക്ലോൺ (വർക്ക്‌ഷോപ്പിന് ശുപാർശ ചെയ്യുന്നു / Codespaces)

  >പൂർണ്ണമായ repo വലുതായിരിക്കാം (~3 GB) പൂർണ്ണമായ ചരിത്രവും എല്ലാ ഫയലുകളും ഡൗൺലോഡ് ചെയ്യുമ്പോൾ. വർക്ക്‌ഷോപ്പിൽ പങ്കെടുക്കുക മാത്രമാണെങ്കിൽ, അല്ലെങ്കിൽ കുറച്ച് പാഠ ഫോൾഡറുകൾ മാത്രം ആവശ്യമാണെങ്കിൽ, ഷാലോ ക്ലോൺ (അല്ലെങ്കിൽ സ്പാർസ് ക്ലോൺ) വളരെ കുറച്ച് ഡാറ്റ മാത്രമേ ഡൗൺലോഡ് ചെയ്യൂ.

#### ദ്രുത ഷാലോ ക്ലോൺ — ഏറ്റവും കുറഞ്ഞ ചരിത്രം, എല്ലാ ഫയലുകളും

മാറ്റിസ്ഥാപിക്കുക `<your-username>` താഴെയുള്ള കമാൻഡുകളിൽ നിങ്ങളുടെ ഫോർക്ക് URL ഉപയോഗിച്ച് (അല്ലെങ്കിൽ നിങ്ങൾക്ക് താൽപ്പര്യമുണ്ടെങ്കിൽ അപ്‌സ്ട്രീം URL ഉപയോഗിച്ച്).

ഏറ്റവും പുതിയ commit ചരിത്രം മാത്രം ക്ലോൺ ചെയ്യാൻ (ചെറിയ ഡൗൺലോഡ്):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

ഒരു പ്രത്യേക ബ്രാഞ്ച് ക്ലോൺ ചെയ്യാൻ:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### ഭാഗിക (സ്പാർസ്) ക്ലോൺ — ഏറ്റവും കുറഞ്ഞ blobs + തിരഞ്ഞെടുത്ത ഫോൾഡറുകൾ മാത്രം

ഇതിൽ partial clone-ഉം sparse-checkout-ഉം ഉപയോഗിക്കുന്നു (Git 2.25+ ആവശ്യമാണ്; partial clone പിന്തുണയുള്ള ആധുനിക Git ഉപയോഗിക്കാൻ ശുപാർശ ചെയ്യുന്നു):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo ഫോൾഡറിലേക്ക് പ്രവേശിക്കുക:

```bash
cd ai-agents-for-beginners
```

പിന്നീട് നിങ്ങൾക്ക് ആവശ്യമുള്ള ഫോൾഡറുകൾ വ്യക്തമാക്കുക (താഴെയുള്ള ഉദാഹരണത്തിൽ രണ്ട് ഫോൾഡറുകളുണ്ട്):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

ക്ലോൺ ചെയ്ത് ഫയലുകൾ പരിശോധിച്ച ശേഷം, ഫയലുകൾ മാത്രം മതിയെങ്കിൽ ഇടം ഒഴിവാക്കാൻ (git ചരിത്രമില്ലാതെ), repo മെറ്റാഡാറ്റ ഇല്ലാതാക്കുക (💀തിരിച്ചെടുക്കാനാകില്ല — Git പ്രവർത്തനക്ഷമത മുഴുവനും നഷ്ടപ്പെടും):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces ഉപയോഗിക്കൽ (വലിയ ഫയലുകൾ ലോക്കലായി ഡൗൺലോഡ് ചെയ്യുന്നത് ഒഴിവാക്കാൻ ശുപാർശ ചെയ്യുന്നു)

- ഈ repo-യ്ക്കായി പുതിയൊരു Codespace സൃഷ്ടിക്കുക; അതിനായി ഉപയോഗിക്കുക [GitHub UI](https://github.com/codespaces).  

- പുതുതായി സൃഷ്ടിച്ച codespace-ന്റെ ടെർമിനലിൽ, മുകളിലെ ഷാലോ/സ്പാർസ് ക്ലോൺ കമാൻഡുകളിലൊന്ന് പ്രവർത്തിപ്പിച്ച് ആവശ്യമുള്ള പാഠ ഫോൾഡറുകൾ മാത്രം Codespace workspace-ലേക്ക് കൊണ്ടുവരിക.
- ഐച്ഛികം: Codespaces-ൽ ക്ലോൺ ചെയ്ത ശേഷം, അധിക ഇടം വീണ്ടെടുക്കാൻ .git നീക്കം ചെയ്യുക (നീക്കം ചെയ്യാനുള്ള കമാൻഡുകൾ മുകളിൽ കാണുക).
- ശ്രദ്ധിക്കുക: അധികമായി ക്ലോൺ ചെയ്യാതെ repo നേരിട്ട് Codespaces-ൽ തുറക്കാനാണ് നിങ്ങൾ ആഗ്രഹിക്കുന്നതെങ്കിൽ (വേറെ ക്ലോൺ ഒന്നുമില്ലാതെ), Codespaces devcontainer പരിസ്ഥിതി സജ്ജീകരിക്കുമെന്നും ആവശ്യത്തിലധികം വിഭവങ്ങൾ ലഭ്യമാക്കിയേക്കാമെന്നും ശ്രദ്ധിക്കുക.

#### നുറുങ്ങുകൾ

- മാറ്റങ്ങൾ വരുത്തി commit ചെയ്യാൻ ആഗ്രഹിക്കുന്നുവെങ്കിൽ, ക്ലോൺ URL-ന് പകരം നിങ്ങളുടെ ഫോർക്ക് URL നൽകുക./commit ചെയ്യുക.
- പിന്നീട് കൂടുതൽ ചരിത്രമോ ഫയലുകളോ ആവശ്യമുണ്ടെങ്കിൽ, അവ fetch ചെയ്യുകയോ അധിക ഫോൾഡറുകൾ ഉൾപ്പെടുത്താൻ sparse-checkout ക്രമീകരിക്കുകയോ ചെയ്യാം.

## കോഡ് പ്രവർത്തിപ്പിക്കൽ

AI Agents നിർമ്മിക്കുന്നതിൽ പ്രായോഗിക പരിചയം നേടാൻ പ്രവർത്തിപ്പിക്കാവുന്ന Jupyter Notebooks ഈ കോഴ്‌സിൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്.

Foundry notebooks ഉപയോഗിക്കുന്നത് **Microsoft Agent Framework (MAF)**. `FoundryChatClient` അഭ്യർത്ഥനകൾ അയയ്ക്കുന്നത് **നിങ്ങളുടെ Foundry പ്രോജക്റ്റിലെ Responses API-യിലേക്കാണ്**. agent-ഉം അതിന്റെ Python ടൂളുകളും kernel-ൽ പ്രവർത്തിക്കുന്നു; ഇത് വിളിക്കുന്നത് `as_agent()` ഹോസ്റ്റ് ചെയ്ത agent പ്രസിദ്ധീകരിക്കുന്നില്ല.

താഴെയുള്ള നിർദ്ദേശങ്ങൾ ബാധകമാകുന്നത് `*-python-agent-framework.ipynb` notebooks-നാണ്. വേർതിരിച്ചുള്ള Azure OpenAI, ലോക്കൽ മോഡൽ notebooks ഉൾപ്പെടെയുള്ള മറ്റ് Python സാമ്പിളുകൾക്ക് അവരുടേതായ മുൻവ്യവസ്ഥകളുണ്ട്.

## ആവശ്യകതകൾ

- Python 3.12+
  - **ശ്രദ്ധിക്കുക**: Python3.12 ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ലെങ്കിൽ, അത് ഇൻസ്റ്റാൾ ചെയ്യുക. ശരിയായ പതിപ്പുകൾ requirements.txt ഫയലിൽ നിന്ന് ഇൻസ്റ്റാൾ ചെയ്യപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കാൻ python3.12 ഉപയോഗിച്ച് venv സൃഷ്ടിക്കുക.
  
    >ഉദാഹരണം

    Python venv ഡയറക്ടറി സൃഷ്ടിക്കുക:

    ```bash
    python -m venv venv
    ```

    തുടർന്ന് ഇതിനായി venv പരിസ്ഥിതി സജീവമാക്കുക:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET ഉപയോഗിക്കുന്ന സാമ്പിൾ കോഡുകൾക്കായി, ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്. തുടർന്ന് ഇൻസ്റ്റാൾ ചെയ്ത .NET SDK പതിപ്പ് പരിശോധിക്കുക:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — പ്രാമാണീകരണത്തിന് ആവശ്യമാണ്. ഇവിടെ നിന്ന് ഇൻസ്റ്റാൾ ചെയ്യുക [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure സബ്‌സ്‌ക്രിപ്ഷൻ** — Microsoft Foundry-യും Microsoft Foundry Agent Service-ഉം ഉപയോഗിക്കാൻ.
- **Microsoft Foundry പ്രോജക്റ്റ്** — വിന്യസിച്ച മോഡലുള്ള ഒരു പ്രോജക്റ്റ് (ഉദാ., `gpt-5-mini`). കാണുക [ഘട്ടം 1](#step-1-create-a-microsoft-foundry-project) താഴെ.

ഞങ്ങൾ ഉൾപ്പെടുത്തിയിട്ടുണ്ട് `requirements.txt` ഈ repo-യുടെ റൂട്ട് ഡയറക്ടറിയിൽ, കോഡ് സാമ്പിളുകൾ പ്രവർത്തിപ്പിക്കാൻ ആവശ്യമായ എല്ലാ Python പാക്കേജുകളും ഉൾക്കൊള്ളുന്ന ഫയൽ.

repo-യുടെ റൂട്ട് ഡയറക്ടറിയിൽ നിന്ന് ടെർമിനലിൽ താഴെയുള്ള കമാൻഡ് പ്രവർത്തിപ്പിച്ച് അവ ഇൻസ്റ്റാൾ ചെയ്യാം:

```bash
pip install -r requirements.txt
```

സംഘർഷങ്ങളും പ്രശ്നങ്ങളും ഒഴിവാക്കാൻ Python virtual environment സൃഷ്ടിക്കാൻ ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നു.

## VSCode സജ്ജീകരിക്കുക

VSCode-ൽ Python-ന്റെ ശരിയായ പതിപ്പാണ് ഉപയോഗിക്കുന്നതെന്ന് ഉറപ്പാക്കുക.

![ചിത്രം](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry-യും Microsoft Foundry Agent Service-ഉം സജ്ജീകരിക്കുക

### ഘട്ടം 1: Microsoft Foundry പ്രോജക്റ്റ് സൃഷ്ടിക്കുക

notebooks പ്രവർത്തിപ്പിക്കാൻ, വിന്യസിച്ച മോഡലുള്ള ഒരു Microsoft Foundry **പ്രോജക്റ്റ്** ആവശ്യമാണ്. ഇതിനകം ഒരെണ്ണം ലഭ്യമാണെങ്കിൽ, ഘട്ടം 2-ലേക്ക് പോകുക. അല്ലെങ്കിൽ, ഇപ്പോഴുള്ള Microsoft Foundry അനുഭവത്തിൽ പ്രോജക്റ്റ് സൃഷ്ടിക്കുക; hub ആവശ്യമില്ല.

1. പോകുക [ai.azure.com](https://ai.azure.com) നിങ്ങളുടെ Azure അക്കൗണ്ട് ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക.
2. തിരഞ്ഞെടുക്കുക **പ്രോജക്റ്റ് സൃഷ്ടിക്കുക** നിങ്ങളുടെ പ്രോജക്റ്റ് സൃഷ്ടിക്കാൻ നിർദ്ദേശങ്ങൾ പാലിക്കുക.
3. പ്രോജക്റ്റിൽ, പോകുക **Build** → **Models**, പിന്തുണയ്ക്കുന്ന ഒരു മോഡൽ തിരഞ്ഞെടുത്ത് വിന്യസിക്കുക.

### ഘട്ടം 2: നിങ്ങളുടെ പ്രോജക്റ്റ് എൻഡ്‌പോയിന്റും മോഡൽ വിന്യാസത്തിന്റെ പേരും കണ്ടെത്തുക

Microsoft Foundry പോർട്ടലിലെ നിങ്ങളുടെ പ്രോജക്റ്റിൽ നിന്ന്:

- **പ്രോജക്റ്റ് എൻഡ്‌പോയിന്റ്** — പോകുക **Overview** പേജിലേക്ക് പോയി എൻഡ്‌പോയിന്റ് URL പകർത്തുക.

![പ്രോജക്റ്റ് കണക്ഷൻ സ്ട്രിംഗ്](../../../translated_images/ml/project-endpoint.8cf04c9975bbfbf1.webp)

- **മോഡൽ വിന്യാസത്തിന്റെ പേര്** — പോകുക **Build** → **Models**, വിന്യസിച്ച മോഡൽ തിരഞ്ഞെടുത്ത് അതിന്റെ വിന്യാസത്തിന്റെ പേര് കുറിച്ചുവെക്കുക.

### ഘട്ടം 3: Azure-ൽ സൈൻ ഇൻ ചെയ്യുക `az login`

പ്രവർത്തിപ്പിക്കുക `az login` ഒരു ടെർമിനലിൽ **Jupyter kernel പ്രവർത്തിപ്പിക്കുന്ന മെഷീനിലോ Codespace-ലോ**. ഘട്ടം 1-ലെ പ്രോജക്റ്റ് ഉൾപ്പെടുന്ന സബ്‌സ്‌ക്രിപ്ഷൻ തിരഞ്ഞെടുക്കുക.

#### വ്യക്തിഗത Microsoft അക്കൗണ്ടുകൾ

ഒരു വ്യക്തിഗത Microsoft അക്കൗണ്ട് (ഉദാഹരണത്തിന് `@hotmail.com` അല്ലെങ്കിൽ `@outlook.com`) Azure free അല്ലെങ്കിൽ pay-as-you-go സബ്‌സ്‌ക്രിപ്ഷനോടുകൂടിയ അക്കൗണ്ട് ഈ notebooks ഉപയോഗിക്കാം. നിങ്ങൾക്ക് **ആവശ്യമില്ല** ജോലിയുടെയോ പഠനസ്ഥാപനത്തിന്റെയോ അക്കൗണ്ടോ പുതിയ tenant-ഓ. നിങ്ങളുടെ സബ്‌സ്‌ക്രിപ്ഷൻ ഇതിനകം Microsoft Entra tenant-നോട് ബന്ധിപ്പിച്ചിരിക്കുന്നു; അതിനെ പലപ്പോഴും **Default Directory**. എന്ന് വിളിക്കുന്നു. ലഭ്യമായ മോഡൽ വിന്യാസവും ക്വോട്ടയും നിങ്ങൾക്കുണ്ടായിരിക്കണം; മോഡൽ കോളുകൾക്ക് നിരക്ക് ഈടാക്കിയേക്കാം.

Azure പോർട്ടലിൽ, നിങ്ങളുടെ സബ്‌സ്‌ക്രിപ്ഷൻ ഉൾപ്പെടുന്ന ഡയറക്ടറിയിലേക്ക് മാറി പകർത്തുക **Microsoft Entra ID → Overview → Tenant ID**. CLI-യിൽ ശരിയായ സബ്‌സ്‌ക്രിപ്ഷൻ ഇതിനകം തിരഞ്ഞെടുത്തിട്ടുണ്ടെങ്കിൽ, `az account show --query tenantId -o tsv` അതേ ID നൽകും. താഴെയുള്ള പ്ലേസ്‌ഹോൾഡറുകൾ മാറ്റിസ്ഥാപിക്കുക (ആംഗിൾ ബ്രാക്കറ്റുകൾ ഉൾപ്പെടെ):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **എന്തുകൊണ്ട് `az login`?** ഈ notebooks ഉപയോഗിക്കുന്നത് `AzureCliCredential` അതിനാൽ അവ നിങ്ങളുടെ എഡിറ്ററിൽ കാഷെ ചെയ്ത മറ്റൊരു അക്കൗണ്ടിനുപകരം, നിങ്ങൾ തിരഞ്ഞെടുത്ത CLI ഐഡന്റിറ്റിയാണ് ഉപയോഗിക്കുന്നത്. മോഡലിന്റെ API കീ ആവശ്യമില്ല. സാധാരണയായി, നിങ്ങൾ **ആവശ്യമില്ല** നൽകാൻ `--scope`: സേവനത്തിനുള്ള token SDK അഭ്യർത്ഥിക്കുന്നു. Foundry audience-നായി വീണ്ടും സൈൻ ഇൻ ചെയ്യാൻ CLI വ്യക്തമായി ആവശ്യപ്പെട്ടാൽ, ഉപയോഗിക്കുക `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. `https://` പ്രിഫിക്‌സ് അതേപടി നിലനിർത്തുക.

#### പഠിതാവിന് പ്രോജക്റ്റ് ആക്‌സസ് നൽകുക

നിലവിലുള്ള വിന്യാസം ഉപയോഗിച്ച് ഈ notebooks പ്രവർത്തിപ്പിക്കാൻ, ഉപയോഗിക്കുക **Foundry User** (മുമ്പ് **Azure AI User**) എന്ന റോൾ **Foundry പ്രോജക്റ്റിൽ**, അല്ലെങ്കിൽ അതിന്റെ മാതൃവിഭവത്തിൽ നിന്ന് ലഭിക്കുന്ന തത്തുല്യമായ data-plane അനുമതികൾ. ഈ റോൾ പ്രോജക്റ്റ് inference-നും agents നിർമ്മിക്കാനും സഹായിക്കുന്നു. Azure വിഭവം കാണാനോ കൈകാര്യം ചെയ്യാനോ ഉള്ള അനുമതി മാത്രം data-plane ആക്‌സസ് നൽകുന്നില്ല. ഘട്ടം 1-ൽ പ്രോജക്റ്റ് സൃഷ്ടിക്കുന്നതും മോഡൽ വിന്യസിക്കുന്നതും വേറിട്ട ഭരണപരമായ ജോലികളാണ്.

പ്രോജക്റ്റിന്റെ **ആക്‌സസ് നിയന്ത്രണം (IAM)**, ഒരു റോൾ ചേർക്കുന്നതിന് മുമ്പ് പഠിതാവിന്റെ ആക്‌സസ് പരിശോധിക്കുക. ആവശ്യമെങ്കിൽ, ആ scope-ൽ റോളുകൾ നൽകാൻ അനുമതിയുള്ള ഒരാളോട് ആവശ്യപ്പെടുക (ഉദാഹരണത്തിന്, ഒരു **Owner** അവിടെ) താഴെയുള്ള കമാൻഡ് പ്രവർത്തിപ്പിക്കാൻ. പഠിതാവിന്റെ **പ്രോജക്റ്റിന്റെ tenant-ലുള്ള user object ID**, ഉപയോഗിക്കുക; അവരുടെ ഇമെയിൽ, tenant ID, സബ്‌സ്‌ക്രിപ്ഷൻ ID എന്നിവയല്ല. സൈൻ ഇൻ ചെയ്ത ശേഷം പഠിതാവിന് ഇത് ലഭിക്കും `az ad signed-in-user show --query id -o tsv`. പ്രോജക്റ്റിന്റെ പൂർണ്ണ Azure **resource ID** (ഇതിൽ അവസാനിക്കുന്ന `/accounts/<account>/projects/<project>`) പോർട്ടൽ പ്രോപ്പർട്ടികളിൽ നിന്ന് പകർത്തുക; ഇത് **അല്ല** HTTPS എൻഡ്‌പോയിന്റ്.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

ഇതാണ് ശുപാർശ ചെയ്യുന്ന സ്ഥിരമായ role ID [Microsoft Learn: Foundry-ക്കായുള്ള role-based access control](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)പുതിയ അസൈൻമെന്റ് പ്രാബല്യത്തിൽ വരാൻ കുറച്ച് മിനിറ്റ് അനുവദിക്കുക.

### ഘട്ടം 4: നിങ്ങളുടെ `.env` ഫയൽ സൃഷ്ടിക്കുക

ഉദാഹരണ ഫയൽ പകർത്തുക:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

തുറക്കുക `.env` ഈ രണ്ട് മൂല്യങ്ങൾ പൂരിപ്പിക്കുക:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| വേരിയബിൾ | എവിടെ കണ്ടെത്താം |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry പോർട്ടൽ → നിങ്ങളുടെ പ്രോജക്റ്റ് → **Overview** പേജ് |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry പോർട്ടൽ → **Build** → **Models** → നിങ്ങളുടെ വിന്യസിച്ച മോഡലിന്റെ deployment name |
| `AZURE_TENANT_ID` (ഐച്ഛികം) | token അഭ്യർത്ഥനകൾ പ്രോജക്റ്റിന്റെ ഡയറക്ടറിയിലേക്ക് നിശ്ചയിക്കാൻ ഘട്ടം 3-ലെ tenant ID നൽകുക. നിലവിലെ CLI ഡയറക്ടറി ഉപയോഗിക്കാൻ ഇത് സജ്ജീകരിക്കാതെ വിടുക. |

മിക്ക പാഠങ്ങൾക്കും ഇത്രയേ വേണ്ടൂ! notebooks സ്വയം പ്രാമാണീകരിക്കും `az login` സെഷൻ ഉപയോഗിച്ച്.

### ഘട്ടം 5: Python Dependencies ഇൻസ്റ്റാൾ ചെയ്യുക

```bash
pip install -r requirements.txt
```

നേരത്തെ സൃഷ്ടിച്ച virtual environment-നുള്ളിൽ ഇത് പ്രവർത്തിപ്പിക്കുക; തുടർന്ന് ആ പരിസ്ഥിതി notebook-ന്റെ Jupyter kernel ആയി തിരഞ്ഞെടുക്കുക.

### നിങ്ങളുടെ സജ്ജീകരണം പരിശോധിക്കുക

- [ ] പ്രവർത്തിപ്പിക്കുക `az account show` kernel-ന്റെ പരിസ്ഥിതിയിൽ. പരിശോധിക്കുക `tenantId` സബ്‌സ്‌ക്രിപ്ഷനും `id` Azure പോർട്ടലിൽ Foundry പ്രോജക്റ്റിനായി കാണിച്ചിരിക്കുന്ന ഡയറക്ടറിയും സബ്‌സ്‌ക്രിപ്ഷനുമായി താരതമ്യം ചെയ്യുക.
- [ ] പ്രവർത്തിപ്പിക്കുക `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. സമയമുദ്ര കാണുന്നുവെങ്കിൽ Entra ഒരു Foundry token നൽകിയെന്നാണ് അർത്ഥം; token തന്നെ പ്രിന്റ് ചെയ്യാതിരിക്കാനാണ് ഈ query. ഇത് **പരിശോധിക്കുന്നില്ല** പ്രോജക്റ്റ് അനുമതികൾ.
- [ ] ആ സബ്‌സ്‌ക്രിപ്ഷനിലെ Foundry വിഭവവും പ്രോജക്റ്റും തുറക്കുക. ഇതുമായി താരതമ്യം ചെയ്യുക **Overview → Project endpoint** ഇതുമായി `AZURE_AI_PROJECT_ENDPOINT` നിങ്ങളുടെ `.env`ഇൽ, അക്കൗണ്ടിന്റെ hostname-ഉം `/api/projects/<project-name>`ഉം ഉൾപ്പെടെ. അതേ പ്രോജക്റ്റിലെ deployment name പരിശോധിക്കുക. URL മാത്രം ഉപയോഗിച്ച് സബ്‌സ്‌ക്രിപ്ഷനോ tenant-ഓ തിരിച്ചറിയാനാവില്ല.
- [ ] ശേഷം `az login`, `az account set` അല്ലെങ്കിൽ `.env` മാറ്റം വരുത്തിയാൽ, Jupyter kernel പുനരാരംഭിച്ച് ആദ്യ സെല്ലിൽ നിന്ന് notebook പ്രവർത്തിപ്പിക്കുക. പ്രീഫ്ലൈറ്റ് പരിശോധനകൾ ക്രമീകരണവും token ലഭ്യമാക്കലും പരിശോധിക്കുന്നു; ആദ്യ agent പ്രവർത്തനം സേവന ആക്‌സസ് പരിശോധിക്കുന്നു. സഹായം തേടുമ്പോൾ token-കളോ മറച്ചുവയ്ക്കാത്ത അക്കൗണ്ട് വിവരങ്ങളോ പങ്കിടരുത്.

## ഐച്ഛിക സജ്ജീകരണം: Foundry IQ (Azure AI Search; പാഠങ്ങൾ 5, 16)

പാഠങ്ങൾ 5, 16 ഉപയോഗിക്കുന്നത് **മെമ്മറിയിലുള്ള knowledge base** സ്ഥിരസ്ഥിതിയായി. പാഠം 5 Search സേവനവുമായി ഒരിക്കലും ബന്ധപ്പെടുന്നില്ല. പാഠം 16, **രണ്ടും** `AZURE_SEARCH_SERVICE_ENDPOINT` ഉം `AZURE_SEARCH_API_KEY` സജ്ജമാക്കിയിട്ടുണ്ടെങ്കിൽ മാത്രമേ നിലവിലുള്ള index-ലേക്ക് മാറൂ. ഇത് index-ൽ query മാത്രമേ നടത്തൂ; അതിനാൽ ഉപയോഗിക്കുക **query key**, admin key അല്ല. കാണുക [പാഠം 16-ന്റെ മുൻവ്യവസ്ഥകൾ](../16-deploying-scalable-agents/README.md#prerequisites) index ഫീൽഡുകൾക്കായി.

താഴെയുള്ള RBAC ഘട്ടങ്ങൾ വേറിട്ട index-സൃഷ്ടിക്കൽ മാർഗ്ഗനിർദ്ദേശത്തിനും നിങ്ങളുടെ സ്വന്തം കോഡിനുമാണ് ബാധകം. പാഠങ്ങളിലെ notebooks-നായി ഇവ ഒഴിവാക്കുക; പാഠം 16-ൽ key ഇല്ലാതെ Search ഉപയോഗിക്കാൻ ഇവ സഹായിക്കില്ല.

1. **role-based access പ്രവർത്തനക്ഷമമാക്കുക** നിങ്ങളുടെ search service-ൽ:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **ആവശ്യമായ റോളുകൾ സ്വയം അസൈൻ ചെയ്യുക** (സൃഷ്ടിക്കാൻ/index-കൾ ലോഡ് ചെയ്യാനും query ചെയ്യാനും):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **എൻഡ്‌പോയിന്റ് ചേർക്കുക** നിങ്ങളുടെ `.env` ഫയലിലേക്ക്:

| വേരിയബിൾ | എവിടെ കണ്ടെത്താം |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → നിങ്ങളുടെ **Azure AI Search** വിഭവം → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | ഐച്ഛികമായ പാഠം 16 സംയോജനത്തിനായി: Azure portal → നിങ്ങളുടെ search service → **Settings** → **Keys** → **Manage query keys** |

> **എന്തുകൊണ്ട് key ഇല്ലാതെ?** Admin key-കൾ നിങ്ങളുടെ search service-ലേക്ക് പൂർണ്ണ എഴുത്ത് ആക്‌സസ് നൽകുന്നു; അവ ചോർന്നേക്കാം `.env` ഫയലുകൾ വഴി. RBAC ഉപയോഗിക്കുമ്പോൾ നിങ്ങളുടെ `az login` ഐഡന്റിറ്റിയാണ് പകരം ഉപയോഗിക്കുന്നത് — കോഴ്‌സിലെ notebooks ഉപയോഗിക്കുന്ന അതേ key ഇല്ലാത്ത Entra ID രീതി (വഴി `AzureCliCredential` / `DefaultAzureCredential`). കാണുക [റോളുകൾ ഉപയോഗിച്ച് Azure AI Search-ലേക്ക് കണക്റ്റ് ചെയ്യുക](https://learn.microsoft.com/azure/search/search-security-rbac).

കാണുക [Azure AI Search സജ്ജീകരണ മാർഗ്ഗനിർദ്ദേശം](./AzureSearch.md) Python, .NET എന്നിവയിലെ പൂർണ്ണമായ index-സൃഷ്ടിക്കൽ സാമ്പിളുകൾക്കായി.

## Azure OpenAI-യെ നേരിട്ട് വിളിക്കുന്ന Notebooks-നുള്ള അധിക സജ്ജീകരണം

Lesson 2-ലെ Azure OpenAI വകഭേദവും Lesson 6-ലെ system-message നോട്ട്ബുക്കും നേരിട്ട് വിളിക്കുന്നു **Azure OpenAI** Foundry പ്രോജക്റ്റ് വഴിയല്ലാതെ. അവ ഉപയോഗിക്കുന്ന സാമ്പിളുകൾക്കായി മാത്രമേ താഴെപ്പറയുന്ന വേരിയബിളുകൾ സജ്ജമാക്കേണ്ടതുള്ളൂ; ഇവ `*-python-agent-framework.ipynb`.

| വേരിയബിൾ | എവിടെ നിന്ന് കണ്ടെത്താം |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → നിങ്ങളുടെ **Azure OpenAI** റിസോഴ്‌സ് → **Keys and Endpoint** → Endpoint (ഉദാ. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | നിങ്ങൾ വിന്യസിച്ച മോഡലിന്റെ പേര് (ഉദാ. `gpt-5-mini`) ഇതിനെ പിന്തുണയ്ക്കുന്ന |
| `AZURE_OPENAI_API_KEY` | ഐച്ഛികം — key-based auth ഉപയോഗിക്കുന്നുവെങ്കിൽ മാത്രം; `az login` / Entra ID |

> Responses API സ്ഥിരമായ `/openai/v1/` endpoint ഉപയോഗിക്കുന്നതിനാൽ, `api-version` ആവശ്യമില്ല. ഇതുപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക: `az login` keyless Entra ID authentication ഉപയോഗിക്കാൻ.

## മറ്റൊരു പ്രൊവൈഡർ: MiniMax (OpenAI-യുമായി പൊരുത്തപ്പെടുന്നത്)

[MiniMax](https://platform.minimaxi.com/) വലിയ കോൺടെക്സ്റ്റ് ശേഷിയുള്ള മോഡലുകൾ നൽകുന്നു (204K ടോക്കണുകൾ വരെ) OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന API വഴി. Microsoft Agent Framework-ന്റെ `OpenAIChatClient` ഏതെങ്കിലും OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന endpoint-ൽ പ്രവർത്തിക്കുന്നതിനാൽ, ഉപയോഗിക്കുന്ന പാഠങ്ങൾക്കായി MiniMax-നെ നേരിട്ട് പകരമായി ഉപയോഗിക്കാം `OpenAIChatClient`.

ഈ വേരിയബിളുകൾ നിങ്ങളുടെ `.env` ഫയലിൽ ചേർക്കുക:

| വേരിയബിൾ | എവിടെ നിന്ന് കണ്ടെത്താം |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | ഉപയോഗിക്കുക `https://api.minimax.io/v1` (സ്ഥിര മൂല്യം) |
| `MINIMAX_MODEL_ID` | ഉപയോഗിക്കേണ്ട മോഡലിന്റെ പേര് (ഉദാ., `MiniMax-M3`) |

**ഉദാഹരണ മോഡലുകൾ**: `MiniMax-M3` (ശുപാർശ ചെയ്യുന്നത്), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (വേഗത്തിലുള്ള പ്രതികരണങ്ങൾ). മോഡലുകളുടെ പേരുകളും ലഭ്യതയും കാലക്രമേണ മാറാം; ഒരു പ്രത്യേക മോഡൽ ഉപയോഗിക്കാനുള്ള അനുമതി നിങ്ങളുടെ അക്കൗണ്ടിനെ ആശ്രയിച്ചിരിക്കാം.

ഉപയോഗിക്കുന്ന കോഡ് സാമ്പിളുകൾ `OpenAIChatClient` (ഉദാ., Lesson 14-ലെ ഹോട്ടൽ ബുക്കിങ് പ്രവൃത്തി ക്രമം) ഇത് സജ്ജമാക്കിയിരിക്കുമ്പോൾ നിങ്ങളുടെ MiniMax കോൺഫിഗറേഷൻ സ്വയം കണ്ടെത്തി ഉപയോഗിക്കും `MINIMAX_API_KEY` സജ്ജീകരിച്ചിരിക്കുമ്പോൾ.

## മറ്റൊരു പ്രൊവൈഡർ: Novita AI (OpenAI-യുമായി പൊരുത്തപ്പെടുന്നത്)

[Novita AI](https://novita.ai/llm-api) ഓപ്പൺ സോഴ്‌സ്, അത്യാധുനിക LLM-കൾക്കായി OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന API നൽകുന്നു (DeepSeek, Llama, Qwen എന്നിവയും മറ്റും). Microsoft Agent Framework-ന്റെ `OpenAIChatClient` ഏതെങ്കിലും OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന endpoint-ൽ പ്രവർത്തിക്കുന്നതിനാൽ, Azure OpenAI-ക്കോ OpenAI-ക്കോ പകരമായി Novita AI ഉപയോഗിക്കാം.

ഈ വേരിയബിളുകൾ നിങ്ങളുടെ `.env` ഫയലിൽ ചേർക്കുക:

| വേരിയബിൾ | എവിടെ നിന്ന് കണ്ടെത്താം |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | ഉപയോഗിക്കുക `https://api.novita.ai/openai/v1` (സ്ഥിര മൂല്യം) |
| `NOVITA_MODEL_ID` | ഉപയോഗിക്കേണ്ട മോഡലിന്റെ പേര് (ഉദാ., `moonshotai/kimi-k3`) |

**ഉദാഹരണ മോഡലുകൾ**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI മറ്റ് നിരവധി ഓപ്പൺ സോഴ്‌സ് മോഡൽ കുടുംബങ്ങളും ഹോസ്റ്റ് ചെയ്യുന്നു (Llama, Qwen, GLM എന്നിവയും മറ്റും) — നിലവിലെ ലഭ്യമായ മോഡലുകളുടെയും അവയുടെ മോഡൽ ID-കളുടെയും പട്ടികയ്ക്ക് [Novita AI മോഡൽ ലൈബ്രറി](https://novita.ai/llm-api) പരിശോധിക്കുക.

നിലവിലെ സാമ്പിളുകൾ സ്വയം ഉപയോഗിക്കുന്നില്ല `NOVITA_*` വേരിയബിളുകൾ. Novita AI ഉപയോഗിക്കാൻ, നിങ്ങൾ പ്രവർത്തിപ്പിക്കുന്ന സാമ്പിളിലെ `OpenAIChatClient` നിർമിക്കുമ്പോൾ ഈ മൂല്യങ്ങൾ വ്യക്തമായി നൽകുക.

## മറ്റൊരു പ്രൊവൈഡർ: Foundry Local (ഉപകരണത്തിൽ തന്നെ മോഡലുകൾ പ്രവർത്തിപ്പിക്കുക)

[Foundry Local](https://foundrylocal.ai) ഭാഷാ മോഡലുകൾ ഡൗൺലോഡ് ചെയ്യുകയും കൈകാര്യം ചെയ്യുകയും സേവനമാക്കുകയും ചെയ്യുന്ന ലളിതമായ റൺടൈമാണ് **പൂർണ്ണമായും നിങ്ങളുടെ സ്വന്തം കമ്പ്യൂട്ടറിൽ** OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന API വഴി — ക്ലൗഡ് ആവശ്യമില്ല.

Microsoft Agent Framework-ന്റെ `OpenAIChatClient` ഏതെങ്കിലും OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന endpoint-ൽ പ്രവർത്തിക്കുന്നതിനാൽ, Azure OpenAI-ക്ക് പകരമായി Foundry Local പ്രാദേശികമായി ഉപയോഗിക്കാം.

**1. Foundry Local ഇൻസ്റ്റാൾ ചെയ്യുക**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ഒരു മോഡൽ ഡൗൺലോഡ് ചെയ്ത് പ്രവർത്തിപ്പിക്കുക** (ഇതോടെ പ്രാദേശിക സേവനവും ആരംഭിക്കും):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK ഇൻസ്റ്റാൾ ചെയ്യുക** മോഡൽ ലോഡ് ചെയ്യാനും പ്രാദേശിക endpoint ആരംഭിക്കാനും ഉപയോഗിക്കുന്നത്:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework-നെ നിങ്ങളുടെ പ്രാദേശിക മോഡലിലേക്ക് ചൂണ്ടിക്കാണിക്കുക:**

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

> **കുറിപ്പ്:** Foundry Local OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന **Chat Completions** endpoint നൽകുന്നു. പ്രാദേശിക വികസനത്തിനും ഓഫ്‌ലൈൻ സാഹചര്യങ്ങൾക്കും ഇത് ഉപയോഗിക്കുക. പൂർണ്ണമായ **Responses API** സവിശേഷതകൾക്ക് (സ്ഥിതിവിവരമുള്ള സംഭാഷണങ്ങൾ മുതലായവ), Azure OpenAI അല്ലെങ്കിൽ Microsoft Foundry പ്രോജക്റ്റ് ഉപയോഗിക്കുക.

## Lesson 8-നുള്ള അധിക സജ്ജീകരണം (Bing Grounding പ്രവൃത്തി ക്രമം)

Lesson 8-ലെ നിബന്ധനാപരമായ പ്രവൃത്തി ക്രമ സാമ്പിൾ ഉപയോഗിക്കുന്നത് **Bing Search ഉപയോഗിച്ചുള്ള Grounding**. ഇതിന് നിങ്ങളുടെ Foundry പ്രോജക്റ്റുമായി ബന്ധിപ്പിച്ചിട്ടുള്ള, പണം നൽകേണ്ട പ്രത്യേക Bing റിസോഴ്‌സും ഈ ടൂളിനെ പിന്തുണയ്ക്കുന്ന ഒരു മോഡൽ വിന്യാസവും ആവശ്യമാണ്. റിസോഴ്‌സ് സജ്ജമാക്കി ബന്ധിപ്പിക്കാൻ പ്രോജക്റ്റ് അഡ്മിനിസ്ട്രേറ്ററോട് ആവശ്യപ്പെടുക; ദിവസേന നോട്ട്ബുക്ക് ഉപയോഗിക്കുന്നവർക്ക് നിലവിലുള്ള പ്രോജക്റ്റ് കണക്ഷൻ ഉപയോഗിക്കാനുള്ള അനുമതി മാത്രം മതി. നിലവിലെ സജ്ജീകരണ ഘട്ടങ്ങൾക്കായി കാണുക [Bing Search ടൂളുകളുള്ള grounding ഏജന്റുകൾ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) .

നിങ്ങൾ സാമ്പിൾ പ്രവർത്തിപ്പിക്കാനുദ്ദേശിക്കുന്നുവെങ്കിൽ ഈ വേരിയബിൾ സജ്ജമാക്കുക `.env` ൽ:

| വേരിയബിൾ | എവിടെ നിന്ന് കണ്ടെത്താം |
|----------|-----------------|
| `BING_CONNECTION_ID` | നിങ്ങളുടെ Foundry പ്രോജക്റ്റിൽ തുറക്കുക **Connections**, Bing Search കണക്ഷൻ തിരഞ്ഞെടുക്കുക, തുടർന്ന് അതിന്റെ പൂർണ്ണമായ പ്രോജക്റ്റ് കണക്ഷൻ ID പകർത്തുക. കാണുക [Bing Search സജ്ജീകരണ ഗൈഡ്](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## പ്രശ്നപരിഹാരം

### “ടെനന്റിനെതിരെ പ്രാമാണീകരണം പരാജയപ്പെട്ടു” അല്ലെങ്കിൽ AADSTS പിശകുകൾ

പ്രോജക്റ്റിന്റെ ഡയറക്ടറി പരിശോധിക്കുക, തുടർന്ന് പ്രവർത്തിപ്പിക്കുക `az login --tenant "<tenant-id>"` അതിന്റേത് സബ്സ്ക്രിപ്ഷൻ വീണ്ടും തിരഞ്ഞെടുക്കുക. നിങ്ങൾ സജ്ജമാക്കിയിട്ടുണ്ടെങ്കിൽ `AZURE_TENANT_ID`, അതും പൊരുത്തപ്പെടണം. ഇന്ററാക്ടീവ് MFA അല്ലെങ്കിൽ സമ്മതം നൽകാനുള്ള നിർദ്ദേശങ്ങൾ പൂർത്തിയാക്കുക. പിശക് തുടരുകയാണെങ്കിൽ, അത് കണ്ടെത്താൻ പ്രത്യേക AADSTS കോഡ് ഉപയോഗിക്കുക; പുതിയൊരു ഡയറക്ടറി സൃഷ്ടിക്കുന്നത് നിലവിലുള്ള പ്രോജക്റ്റിലേക്ക് പ്രവേശനം നൽകില്ല.

### 401 അല്ലെങ്കിൽ 403 PermissionDenied

ഒരു **401** സാധാരണയായി സേവനം ടോക്കൺ സ്വീകരിച്ചില്ല എന്നാണ് അർത്ഥം: സൈൻ-ഇൻ, ടെനന്റ്, പ്രോജക്റ്റ് endpoint, ടോക്കൺ audience എന്നിവ പരിശോധിക്കുക [നിങ്ങളുടെ സജ്ജീകരണം പരിശോധിക്കുക](#verify-your-setup). ഒരു **403** ടോക്കൺ വിജയകരമായി ലഭിച്ചശേഷം സംഭവിക്കുന്നുവെങ്കിൽ, സൈൻ ഇൻ ചെയ്ത പ്രിൻസിപ്പലിന് ആ പ്രോജക്റ്റിൽ **Foundry User** അനുമതിയില്ലെന്നാണ് സാധാരണ അർത്ഥം. വീണ്ടും ശ്രമിക്കുന്നതിന് മുമ്പ് നിലവിലുള്ള അസൈൻമെന്റ്, സ്കോപ്പ്, പ്രചരിക്കാൻ എടുക്കുന്ന സമയം എന്നിവ പരിശോധിക്കുക. Azure OpenAI മോഡലിലേക്കുള്ള നേരിട്ടുള്ള കോൾ വിജയിച്ചതുകൊണ്ട് Foundry Agent Service-ലേക്കുള്ള പ്രവേശനം ഉറപ്പാകില്ല.

### ടെർമിനൽ പ്രവർത്തിക്കുന്നു, പക്ഷേ നോട്ട്ബുക്ക് പ്രവർത്തിക്കുന്നില്ല

VS Code-ൽ ഉപയോഗിക്കുക **Select Kernel** നിങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്ത Python പരിസ്ഥിതി തിരഞ്ഞെടുക്കാൻ `requirements.txt`. ഉറപ്പില്ലെങ്കിൽ നോട്ട്ബുക്കിൽ `import sys; print(sys.executable)` പരിശോധിക്കുക. പ്രാദേശിക ടെർമിനൽ, റിമോട്ട് കേർണൽ, Codespace എന്നിവയിൽ ഓരോന്നിനും വ്യത്യസ്ത CLI സെഷനുകളുണ്ടാകാം. കേർണൽ പ്രവർത്തിക്കുന്ന ഇടത്ത് സൈൻ ഇൻ ചെയ്യുക; പഴയ ഷെൽ വേരിയബിളുകൾ `.env`നെ മറികടന്ന് സജ്ജീകരിക്കുന്നില്ലെന്ന് പരിശോധിക്കുക; തുടർന്ന് കേർണൽ പുനരാരംഭിച്ച് ആദ്യ സെല്ലിൽ നിന്ന് വീണ്ടും പ്രവർത്തിപ്പിക്കുക. VS Code Azure അക്കൗണ്ട് `az account show`ൽ നിന്ന് വ്യത്യസ്തമായിരിക്കാം; ഈ നോട്ട്ബുക്കുകൾ മനഃപൂർവം രണ്ടാമത്തേതാണ് ഉപയോഗിക്കുന്നത്.

മറ്റൊരു സാമ്പിൾ ഉപയോഗിക്കുന്നുവെങ്കിൽ `DefaultAzureCredential`, [അതിന്റെ credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLI-യെക്കാൾ മുമ്പ് പരിസ്ഥിതിയിൽ ക്രമീകരിച്ച service principal, managed identity, അല്ലെങ്കിൽ കാഷെ ചെയ്ത VS Code identity എന്നിവ തിരഞ്ഞെടുക്കാം. ഏത് identity-ക്കാണ് പ്രോജക്റ്റ് റോൾ ഉള്ളതെന്ന് പരിശോധിക്കുക. പ്രാദേശിക CLI-അധിഷ്ഠിത അഭ്യാസത്തിന്, തെറ്റായ identity-ക്ക് അനുമതി നൽകുന്നതിനുപകരം `AzureCliCredential` ഉപയോഗിക്കുക.

### Windows-ൽ സൈൻ-ഇൻ വിൻഡോ പരാജയപ്പെടുന്നു അല്ലെങ്കിൽ റിമോട്ടായി തുറക്കാനാകുന്നില്ല

Windows Web Account Manager-ൽ (WAM) പിശക് വന്നാൽ, ബ്രൗസർ സൈൻ-ഇൻ ശ്രമിക്കുക: പ്രവർത്തിപ്പിക്കുക `az config set core.enable_broker_on_windows=false`, തുടർന്ന് `az login --tenant "<tenant-id>"`. WAM പുനഃസ്ഥാപിക്കാൻ ഓപ്ഷൻ വീണ്ടും സജ്ജമാക്കുക `true` ആക്കുക. Codespaces, SSH അല്ലെങ്കിൽ ബ്രൗസറില്ലാത്ത മറ്റൊരു പരിസ്ഥിതിയിൽ, പ്രവർത്തിപ്പിക്കുക `az login --tenant "<tenant-id>" --use-device-code` **റിമോട്ട് ടെർമിനലിൽ** അതിന്റെ നിർദ്ദേശങ്ങൾ പിന്തുടരുക. കാണുക [ഇന്ററാക്ടീവ് Azure CLI സൈൻ-ഇൻ](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS-ലെ SSL സർട്ടിഫിക്കറ്റ് പരിശോധനാ പിശകുകൾ

നിങ്ങൾ macOS ഉപയോഗിക്കുകയും ഇതുപോലൊരു പിശക് നേരിടുകയും ചെയ്യുന്നുവെങ്കിൽ:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

macOS-ലെ Python-ൽ സിസ്റ്റം SSL സർട്ടിഫിക്കറ്റുകൾ സ്വയം വിശ്വസനീയമാക്കാത്തതിനാൽ ഉണ്ടാകുന്ന, അറിയപ്പെടുന്ന പ്രശ്നമാണിത്. താഴെപ്പറയുന്ന പരിഹാരങ്ങൾ ക്രമത്തിൽ ശ്രമിക്കുക:

**ഓപ്ഷൻ 1: Python-ന്റെ Install Certificates സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക (ശുപാർശ ചെയ്യുന്നത്)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ഓപ്ഷൻ 2: ഇൻസ്റ്റാൾ ചെയ്ത് ഉപയോഗിക്കുക `truststore`**

```bash
pip install truststore
```

തുടർന്ന് നെറ്റ്‌വർക്ക് കോളുകൾ നടത്തുന്നതിന് മുമ്പ് നിങ്ങളുടെ നോട്ട്ബുക്കിന്റെയോ സ്ക്രിപ്റ്റിന്റെയോ തുടക്കത്തിൽ ഇത് ചേർക്കുക:

```python
import truststore
truststore.inject_into_ssl()
```

## എവിടെയെങ്കിലും കുടുങ്ങിയോ?

ഈ സജ്ജീകരണം പ്രവർത്തിപ്പിക്കുന്നതിൽ എന്തെങ്കിലും പ്രശ്നങ്ങളുണ്ടെങ്കിൽ, ഞങ്ങളുടെ <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> ൽ ചേരുക, അല്ലെങ്കിൽ <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ഒരു issue സൃഷ്ടിക്കുക</a>.

## അടുത്ത പാഠം

ഈ കോഴ്‌സിനുള്ള കോഡ് പ്രവർത്തിപ്പിക്കാൻ ഇനി നിങ്ങൾ തയ്യാറാണ്. AI ഏജന്റുകളുടെ ലോകത്തെക്കുറിച്ച് കൂടുതൽ പഠിക്കുന്നത് ആസ്വദിക്കൂ! 

[AI ഏജന്റുകളിലേക്കും ഏജന്റ് ഉപയോഗ സാഹചര്യങ്ങളിലേക്കുമുള്ള ആമുഖം](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->