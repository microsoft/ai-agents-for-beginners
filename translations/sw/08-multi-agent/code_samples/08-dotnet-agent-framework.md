# 🤝 Mifumo ya Mtiririko wa Kazi ya Mawakala Wengi ya Kiwango cha Biashara (.NET)

## 📋 Malengo ya Kujifunza

Daftari hili linaonyesha jinsi ya kuunda mifumo ya kisasa ya mawakala wengi ya kiwango cha biashara kwa kutumia Microsoft Agent Framework katika .NET pamoja na Microsoft Foundry (Responses API). Utajifunza kupanga kazi za mawakala wengi waliobobea wanaoshirikiana kupitia mitiririko ya kazi iliyopangwa, huku ukitumia vipengele vya .NET vya biashara kwa suluhisho zilizo tayari kwa matumizi ya uzalishaji.

**Uwezo wa Mawakala Wengi wa Kiwango cha Biashara Utakaounda:**
- 👥 **Ushirikiano wa Mawakala**: Uratibu wa mawakala wenye usalama wa aina na uthibitishaji wakati wa uundaji
- 🔄 **Upangaji wa Mitiririko ya Kazi**: Ufafanuzi wa mtiririko wa kazi kwa tamko kwa kutumia mifumo ya async ya .NET
- 🎭 **Utaalamu wa Majukumu**: Haiba za mawakala zenye aina thabiti na nyanja za utaalamu
- 🏢 **Muunganisho wa Biashara**: Miundo iliyo tayari kwa matumizi ya uzalishaji yenye ufuatiliaji na ushughulikiaji wa hitilafu

## ⚙️ Mahitaji ya Awali na Usanidi

Mawakala katika sampuli hii huendeshwa ndani ya mchakato. Hupiga API ya Responses ya mradi ili kupata makisio ya modeli; si matoleo ya mawakala yaliyosajiliwa katika Foundry. Vifurushi vya SDK vilivyobandikwa huweka baadhi ya aina za Responses na zana katika hali ya majaribio; mifano hii hujijumuisha waziwazi katika uchunguzi huo.

**Mazingira ya Uendelezaji:**
- .NET 10 SDK au toleo la juu zaidi
- Visual Studio yenye usaidizi wa .NET 10 au VS Code yenye kiendelezi cha C#
- Mradi wa Microsoft Foundry wenye uwekaji wa modeli unaoweza kutumia Responses; ingia ukitumia `az login`

**Vifurushi vya NuGet Vinavyohitajika:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Usanidi wa mazingira** (vigezo vya shell au `.env` ambayo haifuatiliwi):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Sampuli ya Msimbo

Msimbo kamili unaofanya kazi wa somo hili unapatikana katika faili ya C# inayoambatana nalo: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Kuendesha sampuli:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Au kwa kutumia .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Sampuli Hii Inaonyesha Nini

Mfumo huu wa mtiririko wa kazi wa mawakala wengi huunda huduma ya mapendekezo ya safari za hoteli yenye mawakala wawili waliobobea:

1. **FrontDesk Agent**: Wakala wa usafiri anayetoa mapendekezo ya shughuli na maeneo
2. **Concierge Agent**: Hukagua mapendekezo ili kuhakikisha yanatoa uzoefu halisi usio wa kitalii

Mawakala hushirikiana katika mtiririko wa kazi ambapo:
- Wakala wa FrontDesk hupokea ombi la awali la usafiri
- Wakala wa Concierge hukagua na kuboresha pendekezo
- Mtiririko wa kazi hutiririsha majibu kwa wakati halisi

## Dhana Muhimu

### Uratibu wa Mawakala
Sampuli hii inaonyesha uratibu wa mawakala wenye usalama wa aina kwa kutumia Microsoft Agent Framework pamoja na uthibitishaji wakati wa uundaji.

### Upangaji wa Mitiririko ya Kazi
Hutumia ufafanuzi wa mtiririko wa kazi kwa tamko pamoja na mifumo ya async ya .NET kuunganisha mawakala wengi katika mfululizo wa hatua.

### Utiririshaji wa Majibu
Hutekeleza utiririshaji wa majibu ya mawakala kwa wakati halisi kwa kutumia enumerables za async na usanifu unaoendeshwa na matukio.

### Muunganisho wa Biashara
Huonyesha miundo iliyo tayari kwa matumizi ya uzalishaji ikijumuisha:
- Usanidi wa vigezo vya mazingira
- Usimamizi salama wa vitambulisho
- Ushughulikiaji wa hitilafu
- Uchakataji wa matukio usio wa kusawazisha

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->