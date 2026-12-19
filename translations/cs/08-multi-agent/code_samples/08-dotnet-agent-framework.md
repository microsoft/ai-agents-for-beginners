# 🤝 Podnikové systémy pracovních postupů s více agenty (.NET)

## 📋 Cíle výuky

Tento notebook ukazuje, jak pomocí Microsoft Agent Frameworku v .NET a Microsoft Foundry (Responses API)vytvářet propracované podnikové systémy s více agenty. Naučíte se koordinovat několik specializovaných agentů, kteří spolupracují prostřednictvím strukturovaných pracovních postupů, a využívat podnikové funkce .NET k vytváření řešení připravených pro produkční nasazení.

**Podnikové funkce systémů s více agenty, které vytvoříte:**
- 👥 **Spolupráce agentů**: Koordinace agentů s kontrolou typů a ověřováním při kompilaci
- 🔄 **Orchestrace pracovních postupů**: Deklarativní definice pracovních postupů s asynchronními vzory .NET
- 🎭 **Specializace rolí**: Silně typované osobnosti agentů a oblasti odbornosti
- 🏢 **Podniková integrace**: Vzory připravené pro produkční nasazení s monitorováním a ošetřením chyb

## ⚙️ Požadavky a nastavení

Agenti v této ukázce běží v rámci procesu. Pro odvozování modelu volají Responses API projektu; nejde o registrované verze agentů ve Foundry. Některé typy Responses a nástrojů jsou v připnutých balíčcích SDK označené jako experimentální; ukázky tyto diagnostické zprávy výslovně potlačují.

**Vývojové prostředí:**
- Sada SDK .NET 10 nebo novější
- Visual Studio s podporou .NET 10 nebo VS Code s C# rozšířením
- Projekt Microsoft Foundry s nasazeným modelem podporujícím Responses; přihlaste se pomocí `az login`

**Požadované balíčky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurace prostředí** (proměnných prostředí shellu nebo nesledovaného `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ukázka kódu

Úplný funkční kód této lekce je k dispozici v doprovodném souboru C# soubor: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Spuštění ukázky:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní příkazového řádku .NET:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Co tato ukázka předvádí

Tento pracovní postup s více agenty vytváří službu s doporučeními pro cestování a hotely, která využívá dva specializované agenty:

1. **Agent FrontDesk**: Cestovní agent, který doporučuje aktivity a místa
2. **Agent Concierge**: Kontroluje doporučení, aby zajistil autentické zážitky bez turistických pastí

Agenti spolupracují v pracovním postupu, ve kterém:
- Agent FrontDesk obdrží počáteční požadavek na cestu
- Agent Concierge zkontroluje a upraví doporučení
- Pracovní postup streamuje odpovědi v reálném čase

## Klíčové koncepty

### Koordinace agentů
Ukázka předvádí koordinaci agentů s kontrolou typů pomocí Microsoft Agent Frameworku a ověřováním při kompilaci.

### Orchestrace pracovních postupů
K propojení více agentů v rámci jednoho řetězce používá deklarativní definici pracovního postupu a asynchronní vzory .NET.

### Streamování odpovědí
Implementuje streamování odpovědí agentů v reálném čase pomocí asynchronních enumerovatelných kolekcí a architektury řízené událostmi.

### Podniková integrace
Ukazuje vzory připravené pro produkční nasazení, včetně:
- Konfigurace proměnných prostředí
- Bezpečné správy přihlašovacích údajů
- Ošetření chyb
- Asynchronního zpracování událostí

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->