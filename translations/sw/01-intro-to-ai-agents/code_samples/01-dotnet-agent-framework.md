# 🌍 Wakala wa Usafiri wa AI kwa kutumia Microsoft Agent Framework (.NET)

## 📋 Muhtasari wa Hali

Mfano huu unaonyesha jinsi ya kuunda wakala mahiri wa kupanga safari kwa kutumia Microsoft Agent Framework ya .NET. Wakala anaweza kutengeneza kiotomatiki ratiba za safari za siku moja zilizobinafsishwa kwa maeneo ya kubahatisha kote ulimwenguni.

### Uwezo Muhimu:

- 🎲 **Uteuzi wa Mahali pa Kubahatisha**: Hutumia zana maalum kuchagua maeneo ya likizo
- 🗺️ **Upangaji Mahiri wa Safari**: Hutengeneza ratiba za kina za kila siku
- 🔄 **Utiririshaji wa Wakati Halisi**: Huwezesha majibu ya papo hapo na ya kutiririshwa
- 🛠️ **Muunganisho wa Zana Maalum**: Huonyesha jinsi ya kupanua uwezo wa wakala

## 🔧 Usanifu wa Kiufundi

### Teknolojia Kuu

- **Microsoft Agent Framework**: Utekelezaji wa hivi karibuni wa .NET kwa ajili ya uundaji wa mawakala wa AI
- **Microsoft Foundry (Responses API)**: Hutumia Microsoft Foundry Responses API kwa uelekezaji wa modeli
- **Azure Identity**: Kuingia kwa usalama kupitia `AzureCliCredential` (`az login`)
- **Usanidi Salama**: Usimamizi wa sehemu za mwisho unaotegemea mazingira

### Vipengele Muhimu

1. **AIAgent**: Msimamizi mkuu wa wakala anayeshughulikia mtiririko wa mazungumzo
2. **Zana Maalum**: Kitendaji cha `GetRandomDestination()` kinachopatikana kwa wakala
3. **Mteja wa Responses**: Kiolesura cha mazungumzo kinachotegemea Microsoft Foundry Responses
4. **Usaidizi wa Utiririshaji**: Uwezo wa kutengeneza majibu katika wakati halisi

### Muundo wa Muunganisho

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Jinsi ya Kuanza

Mawakala katika sampuli hii huendeshwa ndani ya mchakato. Huita Responses API ya mradi ili kuelekeza modeli; hawajasajiliwa kama matoleo ya wakala katika Foundry. Vifurushi vya SDK vilivyobandikwa huashiria baadhi ya aina za Responses na zana kuwa za majaribio; mifano huwasha ukaguzi huo wa uchunguzi kwa uwazi.

### Mahitaji ya Awali

- [SDK ya .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo la juu zaidi
- [Usajili wa Azure](https://azure.microsoft.com/free/) wenye mradi wa Microsoft Foundry na uwekaji wa modeli unaoweza kutumia Responses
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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Au kwa kutumia dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Tazama [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) kwa msimbo kamili.

## 🎓 Mambo Muhimu ya Kukumbuka

1. **Usanifu wa Wakala**: Microsoft Agent Framework hutoa njia safi na salama kwa aina za data ya kuunda mawakala wa AI katika .NET
2. **Muunganisho wa Zana**: Vitendaji vilivyowekewa sifa za `[Description]` huwa zana zinazopatikana kwa wakala
3. **Usimamizi wa Usanidi**: Vigeu vya mazingira na ushughulikiaji salama wa vitambulisho hufuata mbinu bora za .NET
4. **Microsoft Foundry Responses API**: Wakala hutumia Microsoft Foundry Responses API kupitia Azure.AI.Projects SDK

## 🔗 Nyenzo za Ziada

- [Nyaraka za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Programu za .NET za Faili Moja](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->