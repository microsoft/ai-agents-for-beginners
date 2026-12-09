# 🎨 Mifumo ya Usanifu wa Kiajenti kwa kutumia Microsoft Foundry (Responses API) (.NET)

## 📋 Malengo ya Kujifunza

Mfano huu unaonyesha mifumo ya usanifu ya kiwango cha biashara ya kuunda maajenti mahiri kwa kutumia Microsoft Agent Framework katika .NET, pamoja na muunganisho wa Microsoft Foundry (Responses API). Utajifunza mifumo ya kitaalamu na mbinu za usanifu zinazofanya maajenti kuwa tayari kwa uzalishaji, rahisi kudumisha na zinazoweza kupanuliwa.

### Mifumo ya Usanifu wa Kibiashara

- 🏭 **Muundo wa Kiwanda**: Uundaji sanifu wa maajenti kwa kutumia uingizaji wa vitegemezi
- 🔧 **Muundo wa Mjenzi**: Usanidi na uwekaji wa maajenti kwa kutumia API fasaha
- 🧵 **Miundo Salama kwa Nyuzi**: Usimamizi wa mazungumzo ya wakati mmoja
- 📋 **Muundo wa Hifadhi**: Usimamizi uliopangwa wa zana na uwezo

## 🎯 Faida za Usanifu Mahususi kwa .NET

### Vipengele vya Kibiashara

- **Uchapaji Thabiti**: Uthibitishaji wakati wa ujenzi na usaidizi wa IntelliSense
- **Uingizaji wa Vitegemezi**: Muunganisho wa kontena ya DI iliyojengewa ndani
- **Usimamizi wa Usanidi**: Miundo ya IConfiguration na Options
- **Async/Await**: Usaidizi wa kiwango cha kwanza kwa upangaji programu wa asinkroni

### Miundo Tayari kwa Uzalishaji

- **Muunganisho wa Uwekaji Kumbukumbu**: Usaidizi wa ILogger na uwekaji kumbukumbu wenye muundo
- **Ukaguzi wa Hali**: Ufuatiliaji na uchunguzi uliojengewa ndani
- **Uthibitishaji wa Usanidi**: Uchapaji thabiti kwa kutumia vidokezo vya data
- **Utunzaji wa Hitilafu**: Usimamizi wenye muundo wa vighairi

## 🔧 Usanifu wa Kiufundi

### Vipengele Vikuu vya .NET

- **Microsoft.Extensions.AI**: Miingiliano ya huduma za AI iliyounganishwa
- **Microsoft.Agents.AI**: Mfumo wa uratibu wa maajenti wa kibiashara
- **Microsoft Foundry (Responses API)**: Miundo ya mteja wa API yenye utendaji wa juu
- **Mfumo wa Usanidi**: Muunganisho wa appsettings.json na mazingira

### Utekelezaji wa Miundo ya Usanifu

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Miundo ya Kibiashara Inayoonyeshwa

### 1. **Miundo ya Uundaji**

- **Kiwanda cha Maajenti**: Uundaji wa maajenti uliowekwa kati wenye usanidi thabiti
- **Muundo wa Mjenzi**: API fasaha ya usanidi changamano wa maajenti
- **Muundo wa Kitu Kimoja**: Rasilimali zinazoshirikiwa na usimamizi wa usanidi
- **Uingizaji wa Vitegemezi**: Muunganisho hafifu na uwezo wa kufanyiwa majaribio

### 2. **Miundo ya Kitabia**

- **Muundo wa Mkakati**: Mikakati ya utekelezaji wa zana inayoweza kubadilishana
- **Muundo wa Amri**: Operesheni za maajenti zilizofungamanishwa na uwezo wa kutendua/kutenda tena
- **Muundo wa Mwangalizi**: Usimamizi wa mzunguko wa maisha wa maajenti unaoendeshwa na matukio
- **Mbinu ya Kiolezo**: Mitiririko sanifu ya utekelezaji wa maajenti

### 3. **Miundo ya Kimuundo**

- **Muundo wa Adapta**: Tabaka la muunganisho wa Microsoft Foundry (Responses API)
- **Muundo wa Kirembeshi**: Uboreshaji wa uwezo wa maajenti
- **Muundo wa Kiolesura Rahisi**: Miingiliano iliyorahisishwa ya mawasiliano na maajenti
- **Muundo wa Wakala**: Upakiaji wa kuchelewa na uhifadhi wa akiba kwa ajili ya utendaji

## 📚 Kanuni za Usanifu wa .NET

### Kanuni za SOLID

- **Wajibu Mmoja**: Kila kipengele kina kusudi moja lililo wazi
- **Fungua/Funga**: Inaweza kupanuliwa bila kuhitaji marekebisho
- **Ubadilishaji wa Liskov**: Utekelezaji wa zana unaotegemea kiolesura
- **Utenganishaji wa Miingiliano**: Miingiliano iliyolenga na yenye mshikamano
- **Ugeuzaji wa Vitegemezi**: Tegemea dhahania, si vitu halisi

### Usanifu Safi

- **Tabaka la Eneo la Tatizo**: Dhahania kuu za maajenti na zana
- **Tabaka la Programu**: Uratibu wa maajenti na mitiririko ya kazi
- **Tabaka la Miundombinu**: Muunganisho wa Microsoft Foundry (Responses API) na huduma za nje
- **Tabaka la Uwasilishaji**: Mwingiliano wa mtumiaji na uumbizaji wa majibu

## 🔒 Mambo ya Kuzingatia ya Kibiashara

### Usalama

- **Usimamizi wa Vitambulisho**: Ushughulikiaji salama wa funguo za API kwa kutumia IConfiguration
- **Uthibitishaji wa Ingizo**: Uchapaji thabiti na uthibitishaji wa vidokezo vya data
- **Usafishaji wa Matokeo**: Uchakataji na uchujaji salama wa majibu
- **Uwekaji Kumbukumbu wa Ukaguzi**: Ufuatiliaji wa kina wa operesheni

### Utendaji

- **Miundo ya Asinkroni**: Operesheni za I/O zisizozuia
- **Kuweka Muunganisho kwenye Bwawa**: Usimamizi bora wa mteja wa HTTP
- **Uhifadhi wa Akiba**: Uhifadhi wa majibu kwenye akiba ili kuboresha utendaji
- **Usimamizi wa Rasilimali**: Miundo inayofaa ya utupaji na usafishaji

### Uwezo wa Kupanuka

- **Usalama wa Nyuzi**: Usaidizi wa utekelezaji wa maajenti kwa wakati mmoja
- **Kuweka Rasilimali kwenye Bwawa**: Utumiaji bora wa rasilimali
- **Usimamizi wa Mzigo**: Uwekaji wa vikomo vya kasi na ushughulikiaji wa shinikizo la nyuma
- **Ufuatiliaji**: Vipimo vya utendaji na ukaguzi wa hali

## 🚀 Utekelezaji wa Uzalishaji

- **Usimamizi wa Usanidi**: Mipangilio mahususi kwa mazingira
- **Mkakati wa Uwekaji Kumbukumbu**: Uwekaji kumbukumbu wenye muundo na vitambulisho vya uhusiano
- **Utunzaji wa Hitilafu**: Utunzaji wa kimataifa wa vighairi pamoja na urejeshaji unaofaa
- **Ufuatiliaji**: Maarifa ya programu na vihesabu vya utendaji
- **Majaribio**: Miundo ya majaribio ya vipande, majaribio ya muunganisho na majaribio ya mzigo

Uko tayari kuunda maajenti mahiri wa kiwango cha biashara kwa kutumia .NET? Hebu tubuni usanifu imara! 🏢✨

## 🚀 Anza

Maajenti katika sampuli hii huendeshwa ndani ya mchakato. Huitisha Responses API ya mradi ili kufanya makisio ya modeli; si matoleo ya maajenti yaliyosajiliwa katika Foundry. Vifurushi vya SDK vilivyobandikwa vinaashiria baadhi ya aina za Responses na zana kuwa za majaribio; mifano hii hujijumuisha waziwazi kwenye uchunguzi huo.

### Mahitaji ya Awali

- [SDK ya .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo la juu zaidi
- [Usajili wa Azure](https://azure.microsoft.com/free/) wenye mradi wa Microsoft Foundry na uwekaji wa modeli inayoweza kutumia Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ingia kwa kutumia `az login`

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Au kwa kutumia dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Tazama [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) kwa msimbo kamili.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->