# 🔍 Podnikové RAG s Microsoft Foundry (.NET)

## 📋 Cíle vzdělávání

Pomocí Microsoft Agent Framework a verzovaného agenta Microsoft Foundry zodpovězte otázku týkající se cestovního pojištění z dodaného `document.md`.

- Nahrajte dokument a počkejte, až se dokončí jeho indexování ve vektorovém úložišti.
- Poskytněte agentovi nástroj File Search s přístupem omezeným na toto úložiště.
- Požádejte o odpověď s citacemi. Zkuste nesouvisející otázku a ověřte, zda agent dodržuje pokyn odmítnout odpověď.
- Po dokončení cvičení odstraňte nahraný soubor, úložiště i verzi agenta.

## 🎯 Architektura podnikového RAG

### Základní podnikové komponenty
- **Microsoft Foundry**: Spravovaná podniková platforma AI se zabezpečením a dodržováním předpisů
- **Verzovaní agenti**: Deklarativní definice agenta Foundry propojuje File Search s vektorovým úložištěm vytvořeným pro toto spuštění
- **Správa vektorových úložišť**: Podnikové indexování a načítání dokumentů
- **Integrace identit**: Ověřování Microsoft Entra ID a řízení přístupu na základě rolí

### Výhody .NET pro podniky
- **Typová bezpečnost**: Ověřování operací RAG a datových struktur při kompilaci
- **Asynchronní výkon**: Neblokující zpracování dokumentů a operace vyhledávání
- **Správa paměti**: Efektivní využití prostředků pro rozsáhlé kolekce dokumentů
- **Vzory integrace**: Nativní integrace služeb Azure s vkládáním závislostí

## 🏗️ Technická architektura

### Podnikový kanál RAG
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Základní komponenty .NET
- **Azure.AI.Projects**: Vytvoření verzovaného agenta a získání klientů souborů, vektorových úložišť a Responses vázaných na projekt.
- **Azure.Identity**: Použijte `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Přizpůsobte klienta Responses vázaného na verzi typu `AIAgent` a položte otázku v rámci `AgentSession`.

## 🔧 Podnikové funkce a výhody

Části věnované zabezpečení, škálování a nasazení popisují aspekty rozšíření tohoto příkladu, nikoli opatření implementovaná ukázkovou aplikací.

### Zabezpečení a dodržování předpisů
- **Integrace Microsoft Entra ID**: Podniková správa identit a ověřování
- **Přístup na základě rolí**: Podrobná oprávnění pro přístup k dokumentům a operacím
- **Ochrana dat**: Šifrování citlivých dokumentů v klidu i při přenosu
- **Protokolování auditu**: Komplexní sledování aktivit pro splnění požadavků na dodržování předpisů

### Výkon a škálovatelnost
- **Sdružování připojení**: Efektivní správa připojení ke službám Azure
- **Asynchronní zpracování**: Neblokující operace pro scénáře s vysokou propustností
- **Strategie ukládání do mezipaměti**: Inteligentní ukládání často používaných dokumentů do mezipaměti
- **Vyrovnávání zátěže**: Distribuované zpracování pro rozsáhlá nasazení

### Správa a monitorování
- **Kontroly stavu**: Vestavěné monitorování komponent systému RAG
- **Metriky výkonu**: Podrobné analýzy kvality vyhledávání a dob odezvy
- **Zpracování chyb**: Komplexní správa výjimek se zásadami opakování
- **Správa konfigurace**: Nastavení specifická pro prostředí s ověřováním

## ⚙️ Požadavky a nastavení

Spusťte z `05-agentic-rag/code_samples`, aby se správně vyřešilo `document.md`. Pro notebook použijte jádro C# (.NET Interactive). Připnuté balíčky SDK označují některé typy Responses a nástrojů jako experimentální; příklady tato diagnostická hlášení výslovně potlačují.

**Vývojové prostředí:**
- .NET 10 SDK nebo novější
- Visual Studio s podporou .NET 10 nebo VS Code s rozšířením C#
- Předplatné Azure s přístupem k Microsoft Foundry

**Požadované balíčky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Prostředí a oprávnění:** Přihlaste se pomocí `az login`. Vaše identita potřebuje v projektu roli **Foundry User**, aby mohla vytvářet verzi agenta a používat File Search. Podle pokynů v části [Nastavení kurzu](../../00-course-setup/README.md) ověřte přístup k projektu. Nastavte tyto proměnné prostředí shellu nebo je uložte do nesledovaného souboru `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Nasazení musí podporovat Responses a File Search. Aplikace nahraje pouze dodaný soubor `document.md`, počká na dokončení indexování a poté odešle dotaz verzi, kterou vytvořila. V `finally` se pokusí odstranit tuto verzi, vektorové úložiště i nahraný soubor. Pokud dojde k přerušení běhu, zkontrolujte, zda v projektu nezůstaly nepotřebné prostředky.

## 📊 Vzory podnikového RAG

### Vzory správy dokumentů
- **Hromadné nahrávání**: Efektivní zpracování rozsáhlých kolekcí dokumentů
- **Přírůstkové aktualizace**: Přidávání a úpravy dokumentů v reálném čase
- **Správa verzí**: Verzování dokumentů a sledování změn
- **Správa metadat**: Rozsáhlé atributy a taxonomie dokumentů

### Vzory vyhledávání a načítání
- **Hybridní vyhledávání**: Kombinace sémantického vyhledávání a vyhledávání podle klíčových slov pro optimální výsledky
- **Fasetové vyhledávání**: Vícerozměrné filtrování a kategorizace
- **Ladění relevance**: Vlastní algoritmy bodování pro potřeby konkrétní oblasti
- **Řazení výsledků**: Pokročilé řazení s integrací obchodní logiky

### Vzory zabezpečení
- **Zabezpečení na úrovni dokumentů**: Podrobné řízení přístupu pro každý dokument
- **Klasifikace dat**: Automatické označování a ochrana citlivých údajů
- **Auditní záznamy**: Komplexní protokolování všech operací RAG
- **Ochrana soukromí**: Možnosti detekce a redakce osobních údajů

## 🔒 Funkce podnikového zabezpečení

### Ověřování a autorizace
`AIProjectClient` používá vaši identitu Azure CLI. O tom, kdo může vytvářet agenty nebo číst nahrané soubory, rozhodují přiřazení rolí v projektu, nikoli pokyny v promptu.

### Ochrana dat
- **Šifrování**: Šifrování dokumentů a indexů vyhledávání od začátku do konce
- **Řízení přístupu**: Integrace s Microsoft Entra ID pro oprávnění uživatelů a skupin
- **Umístění dat**: Řízení geografického umístění dat pro účely dodržování předpisů
- **Zálohování a obnova**: Možnosti automatického zálohování a obnovy po havárii

## 📈 Optimalizace výkonu

### Vzory asynchronního zpracování
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Správa paměti
- **Streamové zpracování**: Zpracování rozsáhlých dokumentů bez problémů s pamětí
- **Sdružování prostředků**: Efektivní opakované využívání nákladných prostředků
- **Uvolňování paměti**: Optimalizované vzory přidělování paměti
- **Správa připojení**: Správný životní cyklus připojení ke službám Azure

### Strategie ukládání do mezipaměti
- **Ukládání dotazů do mezipaměti**: Ukládání často prováděných vyhledávání do mezipaměti
- **Ukládání dokumentů do mezipaměti**: Ukládání často používaných dokumentů do paměťové mezipaměti
- **Ukládání indexů do mezipaměti**: Optimalizované ukládání vektorových indexů do mezipaměti
- **Ukládání výsledků do mezipaměti**: Inteligentní ukládání vygenerovaných odpovědí do mezipaměti

## 📊 Podnikové případy použití

### Správa znalostí
- **Firemní wiki**: Inteligentní vyhledávání ve znalostních databázích společnosti
- **Zásady a postupy**: Automatizované pokyny k dodržování předpisů a pracovním postupům
- **Školicí materiály**: Inteligentní podpora vzdělávání a rozvoje
- **Výzkumné databáze**: Systémy pro analýzu akademických a výzkumných prací

### Zákaznická podpora
- **Databáze znalostí podpory**: Automatizované odpovědi zákaznického servisu
- **Dokumentace produktů**: Inteligentní načítání informací o produktech
- **Průvodci řešením problémů**: Kontextová pomoc při řešení problémů
- **Systémy FAQ**: Dynamické vytváření častých dotazů z kolekcí dokumentů

### Dodržování předpisů
- **Analýza právních dokumentů**: Inteligentní analýza smluv a právních dokumentů
- **Monitorování souladu**: Automatizovaná kontrola dodržování předpisů
- **Hodnocení rizik**: Analýza rizik a tvorba zpráv na základě dokumentů
- **Podpora auditů**: Inteligentní vyhledávání dokumentů pro audity

## 🚀 Produkční nasazení

### Monitorování a observabilita
- **Application Insights**: Podrobná telemetrie a monitorování výkonu
- **Vlastní metriky**: Sledování a upozorňování na klíčové ukazatele výkonnosti specifické pro podnikání
- **Distribuované trasování**: Sledování požadavků napříč službami od začátku do konce
- **Řídicí panely stavu**: Vizualizace stavu a výkonu systému v reálném čase

### Škálovatelnost a spolehlivost
- **Automatické škálování**: Automatické škálování na základě zátěže a výkonnostních metrik
- **Vysoká dostupnost**: Nasazení ve více oblastech s možností převzetí služeb při selhání
- **Testování zátěže**: Ověřování výkonu při podnikové zátěži
- **Obnova po havárii**: Automatizované postupy zálohování a obnovy

Jste připraveni vytvářet podnikové systémy RAG, které zvládnou citlivé dokumenty ve velkém měřítku? Navrhněme inteligentní znalostní systémy pro podniky! 🏢📖✨

## Implementace kódu

[Verze pro notebook](./05-dotnet-agent-framework.ipynb) · [Aplikace založená na souborech](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Příklad spustíte takto:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Nebo použijte přímo `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kód ukazuje:

1. **Instalace balíčků**: Instalaci požadovaných balíčků NuGet pro Azure AI Agents
2. **Konfigurace prostředí**: Načtení nastavení koncového bodu Microsoft Foundry a modelu
3. **Nahrání dokumentu**: Nahrání dokumentu ke zpracování RAG
4. **Vytvoření vektorového úložiště**: Vytvoření vektorového úložiště pro sémantické vyhledávání
5. **Konfigurace agenta**: Nastavení agenta AI s možnostmi vyhledávání v souborech
6. **Provedení dotazu**: Spouštění dotazů nad nahraným dokumentem

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->