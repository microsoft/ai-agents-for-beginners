# 🛠️ Matumizi ya Kina ya Zana kwa Microsoft Foundry (Responses API) (.NET)

## 📋 Malengo ya Kujifunza

Daftari hili linaonyesha mifumo ya ujumuishaji wa zana ya kiwango cha biashara kwa kutumia Microsoft Agent Framework katika .NET pamoja na Microsoft Foundry (Responses API). Utajifunza kuunda mawakala wa hali ya juu wenye zana nyingi maalum, kwa kutumia C#yenye uandishi wenye aina thabiti na vipengele vya kiwango cha biashara vya .NET.

### Uwezo wa Kina wa Zana Utakaoujifunza

- 🔧 **Usanifu wa Zana Nyingi**: Kuunda mawakala wenye uwezo maalum mbalimbali
- 🎯 **Utekelezaji wa Zana wenye Aina Thabiti**: Kutumia C#uthibitishaji wa wakati wa uundaji
- 📊 **Mifumo ya Zana za Biashara**: Muundo wa zana ulio tayari kwa uzalishaji na ushughulikiaji wa hitilafu
- 🔗 **Muunganiko wa Zana**: Kuunganisha zana kwa ajili ya mtiririko changamano wa kazi za biashara

## 🎯 Manufaa ya Usanifu wa Zana za .NET

### Vipengele vya Zana za Biashara

- **Uthibitishaji wa Wakati wa Uundaji**: Uandishi wenye aina thabiti huhakikisha usahihi wa vigezo vya zana
- **Uingizaji wa Vitegemezi**: Ujumuishaji wa kontena la IoC kwa usimamizi wa zana
- **Mifumo ya/Async/Await**: Utekelezaji wa zana usiozuia shughuli nyingine pamoja na usimamizi ufaao wa rasilimali
- **Uwekaji wa Kumbukumbu Ulio na Muundo**: Ujumuishaji wa kumbukumbu uliojengewa ndani kwa ufuatiliaji wa utekelezaji wa zana

### Mifumo Iliyo Tayari kwa Uzalishaji

- **Ushughulikiaji wa Vighairi**: Usimamizi wa kina wa hitilafu kwa vighairi vyenye aina maalum
- **Usimamizi wa Rasilimali**: Mifumo sahihi ya uachiliaji na usimamizi wa kumbukumbu
- **Ufuatiliaji wa Utendaji**: Vipimo na vihesabio vya utendaji vilivyojengewa ndani
- **Usimamizi wa Usanidi**: Usanidi wenye aina thabiti na uthibitishaji

## 🔧 Usanifu wa Kiufundi

### Vipengele Vikuu vya Zana za .NET

- **Microsoft.Extensions.AI**: Tabaka la pamoja la ufupishaji wa zana
- **Microsoft.Agents.AI**: Uratibu wa zana wa kiwango cha biashara
- **Microsoft Foundry (Responses API)**: Mteja wa API wa utendaji wa juu wenye muunganiko wa miunganisho

### Mtiririko wa Utekelezaji wa Zana

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Aina na Mifumo ya Zana

### 1. **Zana za Uchakataji wa Data**

- **Uthibitishaji wa Ingizo**: Uandishi wenye aina thabiti kwa kutumia maelezo ya data
- **Uendeshaji wa Ubadilishaji**: Ubadilishaji na uumbizaji wa data wenye aina thabiti
- **Mantiki ya Biashara**: Zana za ukokotoaji na uchanganuzi mahususi kwa kikoa
- **Uumbizaji wa Matokeo**: Uzalishaji wa majibu yenye muundo

### 2. **Zana za Ujumuishaji** 

- **Viunganishi vya API**: Ujumuishaji wa huduma za REST kwa kutumia HttpClient
- **Zana za Hifadhidata**: Ujumuishaji wa Entity Framework kwa ufikiaji wa data
- **Uendeshaji wa Faili**: Uendeshaji salama wa mfumo wa faili pamoja na uthibitishaji
- **Huduma za Nje**: Mifumo ya ujumuishaji wa huduma za wahusika wengine

### 3. **Zana za Matumizi ya Jumla**

- **Uchakataji wa Maandishi**: Vifaa vya kubadilisha na kupanga mifuatano ya herufi
- **Uendeshaji wa/Tarehe na Saa**: ukokotoaji wa tarehe unaozingatia utamaduni/na saa
- **Zana za Hisabati**: Ukokotoaji sahihi na uendeshaji wa takwimu
- **Zana za Uthibitishaji**: Uthibitishaji wa kanuni za biashara na uhakiki wa data

Uko tayari kuunda mawakala wa kiwango cha biashara wenye uwezo mkubwa wa zana zenye aina thabiti katika .NET? Tusanifu suluhisho za kitaalamu! 🏢⚡

## 🚀 Kuanza

Mawakala katika mfano huu huendeshwa ndani ya mchakato. Huita Responses API ya mradi kwa ajili ya uelekezaji wa modeli; hawajasajiliwa kama matoleo ya mawakala katika Foundry. Vifurushi vya SDK vilivyobainishwa huweka baadhi ya aina za Responses na zana katika hali ya majaribio; mifano hii hujumuisha idhini ya uchunguzi huo waziwazi.

### Mahitaji ya Awali

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo jipya zaidi
- Usajili wa [Azure](https://azure.microsoft.com/free/) wenye mradi wa Microsoft Foundry na uwekaji wa modeli inayoweza kutumia Responses
- Azure CLI [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ingia kwa kutumia `az login`

### Vigeu vya Mazingira Vinavyohitajika

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Msimbo wa Mfano

Ili kuendesha mfano wa msimbo,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Au ukitumia dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Tazama [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) kwa msimbo kamili.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->