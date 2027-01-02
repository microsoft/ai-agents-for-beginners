# 🤝 Mifumo ya Mtiririko wa Kazi wa Wakala Wengi kwa Biashara (.NET)

## 📋 Malengo ya Kujifunza

Daftari hili linaonyesha jinsi ya kuunda mifumo ya hali ya juu ya mawakala wengi kwa kiwango cha biashara kwa kutumia Microsoft Agent Framework katika .NET pamoja na Microsoft Foundry (Responses API). Utajifunza kuratibu mawakala wengi waliobobea wanaofanya kazi pamoja kupitia mitiririko ya kazi iliyopangwa, ukitumia vipengele vya .NET vya biashara kwa suluhisho zilizo tayari kutumika katika uzalishaji.

**Uwezo wa Mfumo wa Mawakala Wengi wa Biashara Utakaojenga:**
- 👥 **Ushirikiano wa Mawakala**: Uratibu wa mawakala unaotumia aina salama na uthibitishaji wakati wa kukusanya msimbo
- 🔄 **Uratibu wa Mtiririko wa Kazi**: Ufafanuzi wa mtiririko wa kazi kwa njia tangazo ukitumia mifumo ya async ya .NET
- 🎭 **Utaalamu wa Majukumu**: Haiba na maeneo ya utaalamu ya mawakala yenye aina zilizobainishwa kikamilifu
- 🏢 **Muunganisho wa Biashara**: Miundo iliyo tayari kwa uzalishaji yenye ufuatiliaji na ushughulikiaji wa hitilafu

## ⚙️ Mahitaji ya Awali na Usanidi

Mawakala katika mfano huu hutumika ndani ya mchakato. Huitisha Responses API ya mradi kwa ajili ya makisio ya modeli; hawajasajiliwa kama matoleo ya mawakala katika Foundry. Vifurushi vya SDK vilivyofungwa kwenye matoleo maalum huashiria baadhi ya aina za Responses na zana kuwa za majaribio; mifano imewasha wazi uchunguzi huo.

**Mazingira ya Uendelezaji:**
- SDK ya .NET 10 au toleo jipya zaidi
- Visual Studio yenye usaidizi wa .NET 10 au VS Code yenye# kiendelezi
- Mradi wa Microsoft Foundry wenye deployment ya modeli inayotumia Responses; ingia kwa kutumia `az login`

**Vifurushi Vinavyohitajika vya NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Usanidi wa mazingira** (vigezo vya shell au faili isiyofuatiliwa `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Sampuli ya Msimbo

Msimbo kamili unaofanya kazi wa somo hili unapatikana katika faili ya C inayoambatana nayo# faili: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Ili kuendesha sampuli:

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

1. **Wakala wa FrontDesk**: Wakala wa usafiri anayetoa mapendekezo ya shughuli na maeneo
2. **Wakala wa Concierge**: Hukagua mapendekezo ili kuhakikisha yanatoa matukio halisi, yasiyo ya kitalii

Mawakala hufanya kazi pamoja katika mtiririko wa kazi ambapo:
- Wakala wa FrontDesk hupokea ombi la awali la usafiri
- Wakala wa Concierge hukagua na kuboresha pendekezo
- Mtiririko wa kazi hutiririsha majibu kwa wakati halisi

## Dhana Muhimu

### Uratibu wa Mawakala
Sampuli hii inaonyesha uratibu wa mawakala unaotumia aina salama kwa kutumia Microsoft Agent Framework, pamoja na uthibitishaji wakati wa kukusanya msimbo.

### Uratibu wa Mtiririko wa Kazi
Hutumia ufafanuzi wa mtiririko wa kazi kwa njia tangazo pamoja na mifumo ya async ya .NET ili kuunganisha mawakala wengi katika mfululizo wa hatua.

### Utiririshaji wa Majibu
Hutekeleza utiririshaji wa majibu ya mawakala kwa wakati halisi kwa kutumia enumerables za async na usanifu unaoendeshwa na matukio.

### Muunganisho wa Biashara
Huonyesha miundo iliyo tayari kwa uzalishaji, ikijumuisha:
- Usanidi wa vigezo vya mazingira
- Usimamizi salama wa vitambulisho
- Ushughulikiaji wa hitilafu
- Uchakataji wa matukio usiolandanishwa

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->