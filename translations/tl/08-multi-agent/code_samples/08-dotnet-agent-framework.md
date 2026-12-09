# 🤝 Mga Enterprise Multi-Agent Workflow System (.NET)

## 📋 Mga Layunin sa Pagkatuto

Ipinapakita ng notebook na ito kung paano bumuo ng mga sopistikadong multi-agent system na pang-enterprise gamit ang Microsoft Agent Framework sa .NET at Microsoft Foundry (Responses API). Matututuhan mong i-orchestrate ang maraming espesyalisadong agent na nagtutulungan sa pamamagitan ng mga nakaayos na workflow, gamit ang mga enterprise feature ng .NET para sa mga solusyong handa nang gamitin sa produksyon.

**Mga Kakayahan ng Enterprise Multi-Agent na Bubuuin Mo:**
- 👥 **Pagtutulungan ng mga Agent**: Koordinasyon ng mga agent na may type safety at compile-time validation
- 🔄 **Orkestrasyon ng Workflow**: Deklaratibong depinisyon ng workflow gamit ang mga async pattern ng .NET
- 🎭 **Espesyalisasyon ng mga Tungkulin**: Mga personalidad at larangan ng kadalubhasaan ng mga agent na may mahigpit na pagtukoy ng uri
- 🏢 **Integrasyon sa Enterprise**: Mga pattern na handa nang gamitin sa produksyon, may monitoring at paghawak ng error

## ⚙️ Mga Kinakailangan at Pag-setup

Tumatakbo sa loob ng proseso ang mga agent sa sample na ito. Tinatawag nila ang Responses API ng proyekto para sa inference ng modelo; hindi sila mga nakarehistrong bersyon ng agent sa Foundry. Minamarkahan ng mga naka-pin na SDK package ang ilang Responses at tool type bilang experimental; tahasang pinipili ng mga halimbawa na payagan ang mga diagnostic na iyon.

**Kapaligiran sa Pag-develop:**
- .NET 10 SDK o mas mataas
- Visual Studio na may suporta sa .NET 10 o VS Code na may C# extension
- Proyektong Microsoft Foundry na may deployment ng modelong sumusuporta sa Responses; mag-sign in gamit ang `az login`

**Mga Kinakailangang NuGet Package:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konpigurasyon ng kapaligiran** (mga variable ng shell o isang hindi sinusubaybayang `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Halimbawa ng Code

Makikita ang kumpletong gumaganang code para sa araling ito sa kasamang C# file: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Para patakbuhin ang sample:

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

## Ipinapakita ng Sample na Ito

Lumilikha ang multi-agent workflow system na ito ng serbisyo sa rekomendasyon ng paglalakbay sa hotel na may dalawang espesyalisadong agent:

1. **FrontDesk Agent**: Isang travel agent na nagbibigay ng mga rekomendasyon para sa mga aktibidad at lokasyon
2. **Concierge Agent**: Sinusuri ang mga rekomendasyon upang matiyak na tunay at hindi pangturista ang mga karanasan

Nagtutulungan ang mga agent sa isang workflow kung saan:
- Tinatanggap ng FrontDesk agent ang paunang kahilingan sa paglalakbay
- Sinusuri at pinipino ng Concierge agent ang rekomendasyon
- Nag-i-stream ng mga tugon ang workflow nang real-time

## Mahahalagang Konsepto

### Koordinasyon ng mga Agent
Ipinapakita ng sample ang koordinasyon ng mga agent na may type safety gamit ang Microsoft Agent Framework at compile-time validation.

### Orkestrasyon ng Workflow
Gumagamit ito ng deklaratibong depinisyon ng workflow at mga async pattern ng .NET upang ikonekta ang maraming agent sa isang pipeline.

### Mga Streaming na Tugon
Ipinatutupad nito ang real-time na streaming ng mga tugon ng agent gamit ang mga async enumerable at arkitekturang pinapatakbo ng mga event.

### Integrasyon sa Enterprise
Ipinapakita nito ang mga pattern na handa nang gamitin sa produksyon, kabilang ang:
- Konpigurasyon ng mga variable ng kapaligiran
- Ligtas na pamamahala ng mga kredensyal
- Paghawak ng error
- Asynchronous na pagproseso ng event

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->