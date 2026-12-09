# 🔍 Kuchunguza Microsoft Agent Framework - Wakala Rahisi (.NET)

## 📋 Malengo ya Kujifunza

Mfano huu unachunguza dhana za msingi za Microsoft Agent Framework kupitia utekelezaji wa wakala rahisi katika .NET. Utajifunza mifumo msingi ya mawakala na kuelewa jinsi mawakala mahiri wanavyofanya kazi ndani kwa kutumia C# na mfumo ikolojia wa .NET.

### Utakayogundua

- 🏗️ **Usanifu wa Wakala**: Kuelewa muundo msingi wa mawakala wa AI katika .NET
- 🛠️ **Ujumuishaji wa Zana**: Jinsi mawakala wanavyotumia vitendaji vya nje kupanua uwezo  
- 💬 **Mtiririko wa Mazungumzo**: Kusimamia mazungumzo ya zamu nyingi na muktadha kwa kutumia usimamizi wa vipindi
- 🔧 **Miundo ya Usanidi**: Mbinu bora za kusanidi na kusimamia mawakala katika .NET

## 🎯 Dhana Muhimu Zinazozungumziwa

### Kanuni za Mfumo wa Mawakala

- **Kujitegemea**: Jinsi mawakala wanavyofanya maamuzi huru kwa kutumia dhahania za AI za .NET
- **Kuitikia**: Kujibu mabadiliko ya mazingira na ingizo za mtumiaji
- **Kuchukua Hatua**: Kuchukua hatua kwa kuzingatia malengo na muktadha
- **Uwezo wa Kijamii**: Kuingiliana kwa lugha ya kawaida kupitia vipindi vya wakala

### Vipengele vya Kiufundi

- **AIAgent**: Upangaji wa msingi wa wakala na usimamizi wa mazungumzo (.NET)
- **Vitendaji vya Zana**: Kupanua uwezo wa wakala kwa kutumia mbinu na sifa za C#
- **Ujumuishaji wa Microsoft Foundry**: Kutumia miundo ya lugha kupitia Responses API ya Microsoft Foundry
- **Usanidi Salama**: Usimamizi wa endpoint unaotegemea mazingira

## 🔧 Teknolojia Zinazotumika

### Teknolojia Msingi

- Microsoft Agent Framework (.NET)
- Ujumuishaji wa Microsoft Foundry (Responses API)
- Miundo ya mteja ya Azure.AI.Projects
- Usanidi unaotegemea mazingira kutoka kwenye mazingira ya mchakato

### Uwezo wa Wakala

- Kuelewa na kuzalisha lugha ya kawaida
- Kuita vitendaji na kutumia zana kwa kutumia sifa za C#
- Majibu yanayozingatia muktadha kupitia vipindi vya mazungumzo
- Usanifu unaoweza kupanuliwa kwa kutumia miundo ya uwekaji wa vitegemezi

## 📚 Ulinganisho wa Mifumo

Mfano huu unaonyesha mbinu ya Microsoft Agent Framework ikilinganishwa na mifumo mingine ya mawakala:

| Kipengele | Microsoft Agent Framework | Mifumo Mingine |
|---------|-------------------------|------------------|
| **Ujumuishaji** | Mfumo ikolojia asilia wa Microsoft | Utangamano wa aina mbalimbali |
| **Urahisi** | API safi na rahisi kuelewa | Mara nyingi usanidi mgumu |
| **Uwezo wa Kupanuka** | Ujumuishaji rahisi wa zana | Hutegemea mfumo |
| **Tayari kwa Biashara** | Imeundwa kwa ajili ya uzalishaji | Hutofautiana kulingana na mfumo |

## 🚀 Kuanza

Mawakala katika sampuli hii huendeshwa ndani ya mchakato. Huitisha Responses API ya mradi ili kufanya makisio ya modeli; si matoleo ya mawakala yaliyosajiliwa katika Foundry. Vifurushi vya SDK vilivyobainishwa vinaashiria baadhi ya aina za Responses na zana kuwa za majaribio; mifano hujumuisha ruhusa kwa uchunguzi huo waziwazi.

### Mahitaji ya Awali

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo jipya zaidi
- [Usajili wa Azure](https://azure.microsoft.com/free/) wenye mradi wa Microsoft Foundry na utumaji wa modeli inayotumia Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ingia kwa kutumia `az login`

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

### Msimbo wa Mfano

Ili kuendesha mfano wa msimbo,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Au kwa kutumia dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Tazama [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) kwa msimbo kamili.

## 🎓 Mambo Muhimu ya Kukumbuka

1. **Usanifu wa Wakala**: Microsoft Agent Framework hutoa mbinu safi na salama kwa aina za data ya kuunda mawakala wa AI katika .NET
2. **Ujumuishaji wa Zana**: Vitendaji vilivyopambwa kwa sifa za `[Description]` huwa zana zinazopatikana kwa wakala
3. **Muktadha wa Mazungumzo**: Usimamizi wa vipindi huwezesha mazungumzo ya zamu nyingi yanayozingatia muktadha kikamilifu
4. **Usimamizi wa Usanidi**: Vigezo vya mazingira na utunzaji salama wa kitambulisho hufuata mbinu bora za .NET
5. **Microsoft Foundry Responses API**: Wakala hutumia Microsoft Foundry Responses API kupitia SDK ya Azure.AI.Projects

## 🔗 Nyenzo za Ziada

- [Nyaraka za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Programu za Faili Moja za .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->