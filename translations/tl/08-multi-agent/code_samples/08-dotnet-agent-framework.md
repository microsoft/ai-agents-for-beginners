# 🤝 Mga Enterprise Multi-Agent Workflow System (.NET)

## 📋 Mga Layunin sa Pag-aaral

Ipinapakita ng notebook na ito kung paano bumuo ng mga sopistikadong multi-agent system na pang-enterprise gamit ang Microsoft Agent Framework sa .NET at Microsoft Foundry (Responses API). Matututuhan mong isaayos ang maraming espesyalisadong agent na nagtutulungan sa pamamagitan ng mga structured workflow, gamit ang mga enterprise feature ng .NET para sa mga solusyong handa na sa produksyon.

**Mga Kakayahan ng Enterprise Multi-Agent na Buuin Mo:**
- 👥 **Pagtutulungan ng mga Agent**: Koordinasyon ng mga agent na may type safety at pagpapatunay sa compile time
- 🔄 **Orkestrasyon ng Workflow**: Deklaratibong pagtukoy ng workflow gamit ang mga async pattern ng .NET
- 🎭 **Espesyalisasyon ng mga Tungkulin**: Mga personalidad at larangan ng kadalubhasaan ng mga agent na may mahigpit na pagtukoy ng uri
- 🏢 **Integrasyon sa Enterprise**: Mga pattern na handa na sa produksyon, na may pagsubaybay at pangangasiwa ng error

## ⚙️ Mga Kinakailangan at Pag-setup

Tumatakbo sa iisang proseso ang mga agent sa halimbawang ito. Tinatawag nila ang Responses API ng proyekto para sa inference ng modelo; hindi sila mga bersyon ng agent na nakarehistro sa Foundry. Itinatakda ng mga naka-pin na SDK package bilang eksperimental ang ilang uri ng Responses at tool; tahasang pinapahintulutan ng mga halimbawa ang mga diagnostic na iyon.

**Kapaligiran ng Pag-develop:**
- .NET 10 SDK o mas bago
- Visual Studio na sumusuporta sa .NET 10 o VS Code na may C# extension
- Proyekto sa Microsoft Foundry na may deployment ng modelong sumusuporta sa Responses; mag-sign in gamit ang `az login`

**Mga Kinakailangang NuGet Package:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Pag-configure ng kapaligiran** (mga variable ng shell o isang hindi sinusubaybayang `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Halimbawa ng Code

Makikita ang kumpletong gumaganang code para sa araling ito sa kasamang C# file: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Para patakbuhin ang halimbawa:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

O gamit ang .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Ipinapakita ng Halimbawang Ito

Gumagawa ang multi-agent workflow system na ito ng serbisyo ng mga rekomendasyon sa paglalakbay at hotel gamit ang dalawang espesyalisadong agent:

1. **FrontDesk Agent**: Isang travel agent na nagbibigay ng mga rekomendasyon para sa mga aktibidad at lokasyon
2. **Concierge Agent**: Sinusuri ang mga rekomendasyon upang matiyak na tunay ang mga karanasan at hindi pangturista

Nagtutulungan ang mga agent sa isang workflow kung saan:
- Tinatanggap ng FrontDesk agent ang paunang kahilingan sa paglalakbay
- Sinusuri at pinagbubuti ng Concierge agent ang rekomendasyon
- Nagpapadala ang workflow ng mga tugon nang real-time

## Mahahalagang Konsepto

### Koordinasyon ng mga Agent
Ipinapakita ng halimbawa ang koordinasyon ng mga agent na may type safety gamit ang Microsoft Agent Framework, na may pagpapatunay sa compile time.

### Orkestrasyon ng Workflow
Gumagamit ito ng deklaratibong pagtukoy ng workflow at mga async pattern ng .NET upang pag-ugnayin ang maraming agent sa isang pipeline.

### Pag-stream ng mga Tugon
Ipinatutupad nito ang real-time na pag-stream ng mga tugon ng agent gamit ang mga async enumerable at arkitekturang nakabatay sa mga event.

### Integrasyon sa Enterprise
Nagpapakita ito ng mga pattern na handa na sa produksyon, kabilang ang:
- Pag-configure ng mga variable ng kapaligiran
- Ligtas na pamamahala ng mga kredensyal
- Pangangasiwa ng error
- Asynchronous na pagproseso ng mga event

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->