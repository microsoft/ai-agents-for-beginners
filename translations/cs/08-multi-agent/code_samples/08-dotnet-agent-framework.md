# 🤝 Podnikové systémy pracovních postupů s více agenty (.NET)

## 📋 Cíle výuky

Tento zápisník ukazuje, jak pomocí Microsoft Agent Framework v .NET a Microsoft Foundry (Responses API) vytvářet pokročilé podnikové systémy s více agenty. Naučíte se orchestraci několika specializovaných agentů, kteří spolupracují prostřednictvím strukturovaných pracovních postupů a využívají podnikové funkce .NET k vytváření řešení připravených pro produkční nasazení.

**Podnikové možnosti systému s více agenty, které vytvoříte:**
- 👥 **Spolupráce agentů**: Typově bezpečná koordinace agentů s ověřováním při kompilaci
- 🔄 **Orchestrace pracovních postupů**: Deklarativní definice pracovních postupů využívající asynchronní vzory .NET
- 🎭 **Specializace rolí**: Silně typované osobnosti agentů a oblasti odbornosti
- 🏢 **Podniková integrace**: Vzory připravené pro produkční nasazení s monitorováním a zpracováním chyb

## ⚙️ Požadavky a nastavení

Agenti v této ukázce běží v procesu. Pro odvozování modelu volají projektové rozhraní Responses API; nejde o registrované verze agentů ve Foundry. Některé typy Responses a nástrojů jsou v připnutých balíčcích SDK označené jako experimentální; příklady pro tato upozornění výslovně povolují potlačení diagnostiky.

**Vývojové prostředí:**
- .NET 10 SDK nebo novější
- Visual Studio s podporou .NET 10 nebo VS Code s rozšířením C#
- Projekt Microsoft Foundry s nasazeným modelem podporujícím Responses; přihlaste se pomocí `az login`

**Požadované balíčky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurace prostředí** (proměnné prostředí shellu nebo nesledovaný soubor `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ukázka kódu

Úplný funkční kód této lekce je k dispozici v přiloženém souboru C#: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Spuštění ukázky:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Co tato ukázka předvádí

Tento systém pracovních postupů s více agenty vytváří službu pro doporučování hotelů a cest, která využívá dva specializované agenty:

1. **Agent FrontDesk**: Cestovní agent, který doporučuje aktivity a místa
2. **Agent Concierge**: Kontroluje doporučení a ověřuje, že nabízejí autentické zážitky bez turistických pastí

Agenti spolupracují v pracovním postupu, kde:
- Agent FrontDesk obdrží úvodní požadavek na cestu
- Agent Concierge zkontroluje a upřesní doporučení
- Pracovní postup streamuje odpovědi v reálném čase

## Klíčové koncepty

### Koordinace agentů
Ukázka předvádí typově bezpečnou koordinaci agentů pomocí Microsoft Agent Framework s ověřováním při kompilaci.

### Orchestrace pracovních postupů
Pomocí deklarativní definice pracovního postupu a asynchronních vzorů .NET propojuje několik agentů v rámci jedné pipeline.

### Streamování odpovědí
Implementuje streamování odpovědí agentů v reálném čase pomocí asynchronních enumerovatelných kolekcí a architektury řízené událostmi.

### Podniková integrace
Předvádí vzory připravené pro produkční nasazení, včetně:
- Konfigurace pomocí proměnných prostředí
- Bezpečná správa přihlašovacích údajů
- Zpracování chyb
- Asynchronní zpracování událostí

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->