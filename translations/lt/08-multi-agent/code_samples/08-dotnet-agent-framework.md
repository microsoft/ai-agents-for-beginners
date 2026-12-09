# 🤝 Įmonių kelių agentų darbo eigos sistemos (.NET)

## 📋 Mokymosi tikslai

Šiame užrašų sąsiuvinyje parodoma, kaip naudojant „Microsoft Agent Framework“ .NET aplinkoje ir „Microsoft Foundry“ („Responses API“) kurti sudėtingas, įmonėms skirtas kelių agentų sistemas. Sužinosite, kaip koordinuoti kelių specializuotų agentų, bendradarbiaujančių vykdant struktūrizuotas darbo eigas, veiklą ir pasitelkti įmonėms skirtas .NET galimybes gamybai parengtiems sprendimams kurti.

**Kursite šias kelių agentų sistemas įmonėms:**
- 👥 **Agentų bendradarbiavimas**: Tipų sauga pagrįstas agentų koordinavimas su patikra kompiliavimo metu
- 🔄 **Darbo eigos orkestravimas**: Deklaratyvus darbo eigos apibrėžimas naudojant .NET asinchroninius šablonus
- 🎭 **Vaidmenų specializacija**: Stipriai tipizuoti agentų vaidmenys ir kompetencijų sritys
- 🏢 **Integracija įmonių sistemose**: Gamybai paruošti šablonai su stebėjimu ir klaidų apdorojimu

## ⚙️ Būtinosios sąlygos ir sąranka

Šiame pavyzdyje agentai veikia tame pačiame procese. Modelio išvadoms jie iškviečia projekto „Responses API“; tai nėra „Foundry“ užregistruotos agentų versijos. Prisegtose SDK paketų versijose kai kurie „Responses“ ir įrankių tipai pažymėti kaip eksperimentiniai; pavyzdžiuose šie diagnostikos pranešimai aiškiai leidžiami.

**Kūrimo aplinka:**
- .NET 10 SDK arba naujesnė versija
- „Visual Studio“ su .NET 10 palaikymu arba „VS Code“ su C# plėtiniu
- „Microsoft Foundry“ projektas su „Responses“ palaikančiu modelio diegimu; prisijunkite naudodami `az login`

**Būtini „NuGet“ paketai:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Aplinkos konfigūracija** (apvalkalo kintamieji arba į versijų kontrolę neįtrauktas `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodo pavyzdys

Visas veikiantis šios pamokos kodas pateiktas pridedamame C# faile: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Kaip paleisti pavyzdį:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Arba naudojant .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Ką parodo šis pavyzdys

Ši kelių agentų darbo eigos sistema sukuria viešbučių kelionių rekomendacijų paslaugą, kurioje naudojami du specializuoti agentai:

1. **FrontDesk agentas**: kelionių agentas, teikiantis veiklų ir vietovių rekomendacijas
2. **Concierge agentas**: peržiūri rekomendacijas ir užtikrina, kad patirtys būtų autentiškos, o ne turistinės

Agentai bendradarbiauja darbo eigoje, kurioje:
- „FrontDesk“ agentas gauna pradinę kelionės užklausą
- „Concierge“ agentas peržiūri ir patikslina rekomendaciją
- Darbo eiga realiuoju laiku perduoda atsakymus srautu

## Pagrindinės sąvokos

### Agentų koordinavimas
Pavyzdyje parodomas tipų sauga pagrįstas agentų koordinavimas naudojant „Microsoft Agent Framework“ ir patikrą kompiliavimo metu.

### Darbo eigos orkestravimas
Naudojamas deklaratyvus darbo eigos apibrėžimas su .NET asinchroniniais šablonais, siekiant sujungti kelis agentus į grandinę.

### Srautiniai atsakymai
Įgyvendinamas agentų atsakymų perdavimas srautu realiuoju laiku, naudojant asinchroninius enumeratorius ir įvykiais pagrįstą architektūrą.

### Integracija įmonių sistemose
Parodomi gamybai paruošti šablonai, įskaitant:
- Aplinkos kintamųjų konfigūravimą
- Saugų kredencialų valdymą
- Klaidų apdorojimą
- Asinchroninį įvykių apdorojimą

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->