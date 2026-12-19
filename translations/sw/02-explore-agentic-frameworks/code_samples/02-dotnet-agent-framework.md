# 🔍 Kuchunguza Microsoft Agent Framework - Wakala Msingi (.NET)

## 📋 Malengo ya Kujifunza

Mfano huu unachunguza dhana za msingi za Microsoft Agent Framework kupitia utekelezaji wa wakala msingi katika .NET. Utajifunza mifumo ya msingi ya kiwakala na kuelewa jinsi mawakala wenye akili hufanya kazi ndani kwa kutumia C# na mfumo ikolojia wa .NET.

### Utajifunza Nini

- 🏗️ **Muundo wa Wakala**: Kuelewa muundo msingi wa mawakala wa AI katika .NET
- 🛠️ **Ujumuishaji wa Zana**: Jinsi mawakala hutumia vitendaji vya nje kupanua uwezo wao  
- 💬 **Mtiririko wa Mazungumzo**: Kusimamia mazungumzo ya zamu nyingi na muktadha kwa kutumia usimamizi wa vipindi
- 🔧 **Miundo ya Usanidi**: Mbinu bora za kusanidi na kusimamia mawakala katika .NET

## 🎯 Dhana Muhimu Zinazoshughulikiwa

### Kanuni za Mfumo wa Kiwakala

- **Uhuru wa Kutenda**: Jinsi mawakala hufanya maamuzi huru kwa kutumia dhahania za AI za .NET
- **Mwitikio**: Kujibu mabadiliko ya mazingira na maingizo ya mtumiaji
- **Uchukuaji Hatua**: Kuchukua hatua kwa kuzingatia malengo na muktadha
- **Uwezo wa Kijamii**: Kuwasiliana kwa lugha ya kawaida kupitia vipindi vya wakala

### Vipengele vya Kiufundi

- **AIAgent**: Uratibu mkuu wa wakala na usimamizi wa mazungumzo (.NET)
- **Vitendaji vya Zana**: Kupanua uwezo wa wakala kwa kutumia C# mbinu na sifa
- **Ujumuishaji wa Microsoft Foundry**: Kutumia miundo ya lugha kupitia Responses API ya Microsoft Foundry
- **Usanidi Salama**: Usimamizi wa sehemu ya mwisho unaotegemea mazingira

## 🔧 Rundo la Teknolojia

### Teknolojia Kuu

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) ujumuishaji
- Miundo ya mteja wa Azure.AI.Projects
- Usanidi unaotegemea mazingira kutoka kwenye mazingira ya mchakato

### Uwezo wa Wakala

- Uelewa na uzalishaji wa lugha ya kawaida
- Uuitaji wa vitendaji na matumizi ya zana kwa kutumia C# sifa
- Majibu yanayozingatia muktadha kupitia vipindi vya mazungumzo
- Muundo unaoweza kupanuliwa kwa kutumia miundo ya uwekaji wa utegemezi

## 📚 Ulinganisho wa Mifumo

Mfano huu unaonyesha mbinu ya Microsoft Agent Framework ikilinganishwa na mifumo mingine ya kiwakala:

| Kipengele | Microsoft Agent Framework | Mifumo Mingine |
|---------|-------------------------|------------------|
| **Ujumuishaji** | Mfumo ekolojia asilia wa Microsoft | Uoanifu wa aina mbalimbali |
| **Urahisi** | API safi na rahisi kueleweka | Mara nyingi usanidi wake ni changamano |
| **Uwezo wa Kupanuliwa** | Ujumuishaji rahisi wa zana | Hutegemea mfumo husika |
| **Tayari kwa Matumizi ya Biashara** | Imeundwa kwa ajili ya matumizi ya uzalishaji | Hutofautiana kulingana na mfumo |

## 🚀 Anza

Mawakala katika sampuli hii huendeshwa ndani ya mchakato. Hutumia Responses API ya mradi kufanya makisio ya modeli; si matoleo ya mawakala yaliyosajiliwa katika Foundry. Vifurushi vya SDK vilivyobandikwa huashiria baadhi ya aina za Responses na zana kuwa za majaribio; mifano hii hujijumuisha wazi kwenye uchunguzi huo.

### Mahitaji ya Awali

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo jipya zaidi
- Usajili wa [Azure](https://azure.microsoft.com/free/) wenye mradi wa Microsoft Foundry na uwekaji wa modeli unaotumia Responses
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ingia ukitumia `az login`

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

### Sampuli ya Msimbo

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

1. **Muundo wa Wakala**: Microsoft Agent Framework hutoa mbinu safi na salama kwa aina za data ya kujenga mawakala wa AI katika .NET
2. **Ujumuishaji wa Zana**: Vitendaji vilivyopambwa kwa kutumia `[Description]` sifa huwa zana zinazopatikana kwa wakala
3. **Muktadha wa Mazungumzo**: Usimamizi wa vipindi huwezesha mazungumzo ya zamu nyingi yenye ufahamu kamili wa muktadha
4. **Usimamizi wa Usanidi**: Vigezo vya mazingira na ushughulikiaji salama wa vitambulisho hufuata mbinu bora za .NET
5. **Microsoft Foundry Responses API**: Wakala hutumia Microsoft Foundry Responses API kupitia Azure.AI.Projects SDK

## 🔗 Nyenzo Zaidi

- [Nyaraka za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->