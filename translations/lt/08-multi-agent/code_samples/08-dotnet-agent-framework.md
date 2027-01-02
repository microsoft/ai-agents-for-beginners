# 🤝 Įmonių kelių agentų darbo eigos sistemos (.NET)

## 📋 Mokymosi tikslai

Šiame užrašų knygelės faile demonstruojama, kaip naudojant „Microsoft Agent Framework“ sistemoje .NET ir „Microsoft Foundry“ kurti sudėtingas įmonėms skirtas kelių agentų sistemas (Responses API). Išmoksite koordinuoti kelis specializuotus agentus, kurie dirba kartu pagal struktūruotas darbo eigas, ir pasitelkti įmonėms skirtas .NET galimybes gamybai parengtiems sprendimams kurti.

**Įmonėms skirtos kelių agentų galimybės, kurias sukursite:**
- 👥 **Agentų bendradarbiavimas**: Saugių tipų agentų koordinavimas su kompiliavimo metu atliekama validacija
- 🔄 **Darbo eigos orkestravimas**: Deklaratyvus darbo eigos apibrėžimas naudojant .NET asinchroninius šablonus
- 🎭 **Vaidmenų specializacija**: Griežtai tipizuoti agentų charakteriai ir kompetencijos sritys
- 🏢 **Integracija įmonės sistemose**: Gamybai parengti šablonai su stebėsena ir klaidų apdorojimu

## ⚙️ Būtinosios sąlygos ir sąranka

Šiame pavyzdyje agentai veikia tame pačiame procese. Modelio išvadoms jie iškviečia projekto Responses API; tai nėra „Foundry“ užregistruotos agentų versijos. Fiksuotų versijų SDK paketai kai kuriuos „Responses“ ir įrankių tipus žymi kaip eksperimentinius; pavyzdžiuose šie diagnostiniai pranešimai aiškiai leidžiami.

**Kūrimo aplinka:**
- .NET 10 SDK arba naujesnė versija
- „Visual Studio“ su .NET 10 palaikymu arba VS Code su C# plėtiniu
- „Microsoft Foundry“ projektas su „Responses“ palaikančio modelio diegimu; prisijunkite naudodami `az login`

**Būtini „NuGet“ paketai:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Aplinkos konfigūracija** (aplinkos kintamieji arba nesekamas `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodo pavyzdys

Visas veikiantis šios pamokos kodas pateiktas pridedamame C# failas: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Norėdami paleisti pavyzdį:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Arba naudodami .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Ką demonstruoja šis pavyzdys

Ši kelių agentų darbo eigos sistema sukuria viešbučių kelionių rekomendacijų paslaugą su dviem specializuotais agentais:

1. **„FrontDesk“ agentas**: Kelionių agentas, teikiantis rekomendacijas dėl veiklos ir vietų
2. **„Concierge“ agentas**: Peržiūri rekomendacijas, kad užtikrintų autentiškas, turistų nelankomas patirtis

Agentai dirba kartu pagal darbo eigą, kurioje:
- „FrontDesk“ agentas gauna pradinę kelionės užklausą
- „Concierge“ agentas peržiūri ir patobulina rekomendaciją
- Darbo eiga perduoda atsakymus srautu realiuoju laiku

## Pagrindinės sąvokos

### Agentų koordinavimas
Pavyzdyje demonstruojamas saugių tipų agentų koordinavimas naudojant „Microsoft Agent Framework“ ir kompiliavimo metu atliekamą validaciją.

### Darbo eigos orkestravimas
Keliems agentams sujungti į grandinę naudojamas deklaratyvus darbo eigos apibrėžimas su .NET asinchroniniais šablonais.

### Srautinis atsakymų perdavimas
Įgyvendinamas agentų atsakymų perdavimas srautu realiuoju laiku, naudojant asinchroninius enumeratorius ir įvykiais pagrįstą architektūrą.

### Integracija įmonės sistemose
Pateikiami gamybai parengti šablonai, įskaitant:
- Aplinkos kintamųjų konfigūravimas
- Saugus kredencialų valdymas
- Klaidų apdorojimas
- Asinchroninis įvykių apdorojimas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->