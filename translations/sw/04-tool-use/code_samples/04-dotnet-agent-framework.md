# 🛠️ Matumizi ya Kina ya Zana kwa Microsoft Foundry (Responses API) (.NET)

## 📋 Malengo ya Kujifunza

Daftari hili linaonyesha mifumo ya ujumuishaji wa zana ya kiwango cha biashara kwa kutumia Microsoft Agent Framework katika .NET pamoja na Microsoft Foundry (Responses API). Utajifunza kujenga mawakala wa kisasa wenye zana nyingi maalum, kwa kutumia uchapaji thabiti wa C# na vipengele vya biashara vya .NET.

### Uwezo wa Kina wa Zana Utakaoujifunza

- 🔧 **Muundo wa Zana Nyingi**: Kujenga mawakala wenye uwezo mbalimbali maalum
- 🎯 **Utekelezaji wa Zana Ulio Salama kwa Aina**: Kutumia uthibitishaji wa C# wakati wa kutunga
- 📊 **Miundo ya Zana za Biashara**: Usanifu wa zana ulio tayari kwa uzalishaji na ushughulikiaji wa hitilafu
- 🔗 **Uunganishaji wa Zana**: Kuchanganya zana kwa ajili ya mtiririko changamano wa kazi za biashara

## 🎯 Manufaa ya Usanifu wa Zana wa .NET

### Vipengele vya Zana za Biashara

- **Uthibitishaji Wakati wa Kutunga**: Uchapaji thabiti huhakikisha usahihi wa vigezo vya zana
- **Uingizaji wa Vitegemezi**: Ujumuishaji wa kontena la IoC kwa usimamizi wa zana
- **Miundo ya Async/Await**: Utekelezaji wa zana usiozuia shughuli nyingine pamoja na usimamizi sahihi wa rasilimali
- **Uwekaji Rekodi kwa Muundo**: Ujumuishaji wa uwekaji rekodi uliojengewa ndani kwa ufuatiliaji wa utekelezaji wa zana

### Miundo Iliyo Tayari kwa Uzalishaji

- **Ushughulikiaji wa Vighairi**: Usimamizi wa kina wa hitilafu kwa kutumia vighairi vyenye aina maalum
- **Usimamizi wa Rasilimali**: Miundo sahihi ya uondoaji na usimamizi wa kumbukumbu
- **Ufuatiliaji wa Utendaji**: Vipimo na vihesabu vya utendaji vilivyojengewa ndani
- **Usimamizi wa Usanidi**: Usanidi ulio salama kwa aina pamoja na uthibitishaji

## 🔧 Usanifu wa Kiufundi

### Vipengele Vikuu vya Zana za .NET

- **Microsoft.Extensions.AI**: Tabaka lililounganishwa la ufupishaji wa zana
- **Microsoft.Agents.AI**: Uratibu wa zana wa kiwango cha biashara
- **Microsoft Foundry (Responses API)**: Mteja wa API wa utendaji wa juu wenye mkusanyiko wa miunganisho

### Msururu wa Utekelezaji wa Zana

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

## 🛠️ Aina na Miundo ya Zana

### 1. **Zana za Uchakataji wa Data**

- **Uthibitishaji wa Ingizo**: Uchapaji thabiti unaotumia vidokezo vya data
- **Shughuli za Ubadilishaji**: Ugeuzaji na uumbizaji wa data ulio salama kwa aina
- **Mantiki ya Biashara**: Zana za ukokotoaji na uchanganuzi mahususi kwa kikoa
- **Uumbizaji wa Matokeo**: Uzalishaji wa majibu yaliyopangwa

### 2. **Zana za Ujumuishaji** 

- **Viunganishi vya API**: Ujumuishaji wa huduma za RESTful kwa kutumia HttpClient
- **Zana za Hifadhidata**: Ujumuishaji wa Entity Framework kwa ufikiaji wa data
- **Shughuli za Faili**: Shughuli salama za mfumo wa faili zenye uthibitishaji
- **Huduma za Nje**: Miundo ya ujumuishaji wa huduma za wahusika wengine

### 3. **Zana za Matumizi ya Jumla**

- **Uchakataji wa Maandishi**: Vifaa vya kubadilisha na kuumbiza mifuatano ya herufi
- **Shughuli za Tarehe/Saa**: Ukokotoaji wa tarehe/saa unaozingatia utamaduni wa eneo
- **Zana za Hisabati**: Ukokotoaji wa usahihi wa juu na shughuli za takwimu
- **Zana za Uthibitishaji**: Uthibitishaji wa kanuni za biashara na uhakiki wa data

Uko tayari kujenga mawakala wa kiwango cha biashara wenye uwezo wa zana wenye nguvu na salama kwa aina katika .NET? Hebu tubuni suluhu za kitaalamu! 🏢⚡

## 🚀 Kuanza

Mawakala katika sampuli hii huendeshwa ndani ya mchakato. Huitisha Responses API ya mradi kwa ajili ya ufasiri wa modeli; hawajasajiliwa kama matoleo ya mawakala katika Foundry. Baadhi ya aina za Responses na zana zimewekwa alama ya majaribio katika vifurushi vya SDK vilivyobandikwa; mifano imechagua wazi kujumuisha uchunguzi huo.

### Mahitaji ya Awali

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo la juu zaidi
- [Usajili wa Azure](https://azure.microsoft.com/free/) wenye mradi wa Microsoft Foundry na uwekaji wa modeli inayotumia Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ingia ukitumia `az login`

### Vigezo vya Mazingira Vinavyohitajika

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

### Msimbo wa Sampuli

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