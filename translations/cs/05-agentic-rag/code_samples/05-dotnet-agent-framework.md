# 🔍 Podnikové RAG s Microsoft Foundry (.NET)

## 📋 Cíle výuky

Pomocí Microsoft Agent Framework a verzovaného agenta Microsoft Foundry odpovězte na otázku týkající se cestovního pojištění na základě dodaného `document.md`.

- Nahrajte dokument a počkejte, až se dokončí jeho indexování ve vektorovém úložišti.
- Poskytněte agentovi nástroj File Search omezený na toto úložiště.
- Požádejte o odpověď s citacemi. Zkuste položit nesouvisející otázku a ověřte, zda se agent řídí pokynem odmítnout odpověď.
- Po cvičení odstraňte nahraný soubor, úložiště i verzi agenta.

## 🎯 Architektura podnikového RAG

### Základní podnikové komponenty
- **Microsoft Foundry**: Spravovaná podniková platforma AI se zabezpečením a dodržováním předpisů
- **Verzovaní agenti**: Deklarativní definice agenta Foundry propojuje File Search s vektorovým úložištěm tohoto běhu
- **Správa vektorových úložišť**: Indexování a vyhledávání dokumentů na podnikové úrovni
- **Integrace identit**: Ověřování Microsoft Entra ID a řízení přístupu na základě rolí

### Výhody .NET pro podniky
- **Typová bezpečnost**: Ověřování operací RAG a datových struktur při kompilaci
- **Asynchronní výkon**: Nezablokované zpracování dokumentů a vyhledávání
- **Správa paměti**: Efektivní využití prostředků pro rozsáhlé kolekce dokumentů
- **Vzory integrace**: Nativní integrace služeb Azure prostřednictvím vkládání závislostí

## 🏗️ Technická architektura

### Podnikový proces RAG
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Základní komponenty .NET
- **Azure.AI.Projects**: Vytvoří verzovaného agenta a získá klienty pro soubory, vektorová úložiště a Responses omezené na projekt.
- **Azure.Identity**: Použijte `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Přizpůsobte klienta Responses vázaného na verzi na `AIAgent` a položte otázku v rámci `AgentSession`.

## 🔧 Podnikové funkce a výhody

Části věnované zabezpečení, škálování a nasazení popisují aspekty rozšíření tohoto příkladu, nikoli ovládací prvky implementované ukázkou.

### Zabezpečení a dodržování předpisů
- **Integrace Microsoft Entra ID**: Správa podnikových identit a ověřování
- **Přístup na základě rolí**: Podrobná oprávnění pro přístup k dokumentům a operace
- **Ochrana dat**: Šifrování citlivých dokumentů při uložení i při přenosu
- **Protokolování auditu**: Komplexní sledování aktivit pro potřeby dodržování předpisů

### Výkon a škálovatelnost
- **Sdružování připojení**: Efektivní správa připojení ke službám Azure
- **Asynchronní zpracování**: Nezablokované operace pro scénáře s vysokou propustností
- **Strategie ukládání do mezipaměti**: Inteligentní ukládání často používaných dokumentů do mezipaměti
- **Vyrovnávání zátěže**: Distribuované zpracování pro rozsáhlá nasazení

### Správa a monitorování
- **Kontroly stavu**: Integrované monitorování komponent systému RAG
- **Metriky výkonu**: Podrobné analýzy kvality vyhledávání a doby odezvy
- **Zpracování chyb**: Komplexní správa výjimek s opakováním pokusů
- **Správa konfigurace**: Nastavení pro různá prostředí s ověřováním

## ⚙️ Požadavky a nastavení

Spusťte z `05-agentic-rag/code_samples` aby se vyřešila cesta. Použijte kernel `document.md` vyřeší. Použijte kernel C# (.NET Interactive) pro notebook. U připnutých balíčků SDK jsou některé typy Responses a nástrojů označeny jako experimentální; příklady výslovně povolují tato upozornění.

**Vývojové prostředí:**
- .NET 10 SDK nebo novější
- Visual Studio s podporou .NET 10 nebo VS Code s C# rozšířením
- Předplatné Azure s přístupem k Microsoft Foundry

**Požadované balíčky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Prostředí a oprávnění:** Přihlaste se pomocí `az login`. Vaše identita musí mít v projektu přiřazenou roli **Foundry User** aby mohla vytvořit verzi agenta a používat File Search. Podle pokynů v části [Nastavení kurzu](../../00-course-setup/README.md) ověřte přístup k projektu. Nastavte tyto proměnné prostředí shellu nebo je vložte do nesledovaného `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Nasazení musí podporovat Responses a File Search. Aplikace nahraje pouze dodaný `document.md`, počká na indexování a potom odešle dotaz agentovi, kterého vytvořila. Pokusí se odstranit tuto verzi, vektorové úložiště a nahraný soubor v `finally`. Pokud se běh přeruší, zkontrolujte, zda v projektu nezůstaly nepotřebné prostředky.

## 📊 Vzory podnikového RAG

### Vzory správy dokumentů
- **Hromadné nahrávání**: Efektivní zpracování rozsáhlých kolekcí dokumentů
- **Přírůstkové aktualizace**: Přidávání a úpravy dokumentů v reálném čase
- **Správa verzí**: Verzování dokumentů a sledování změn
- **Správa metadat**: Rozsáhlé atributy dokumentů a taxonomie

### Vzory vyhledávání a získávání informací
- **Hybridní vyhledávání**: Kombinace sémantického a klíčového vyhledávání pro optimální výsledky
- **Fasetové vyhledávání**: Filtrování a kategorizace podle více dimenzí
- **Ladění relevance**: Vlastní algoritmy hodnocení pro potřeby konkrétní oblasti
- **Řazení výsledků**: Pokročilé řazení s integrací obchodní logiky

### Vzory zabezpečení
- **Zabezpečení na úrovni dokumentů**: Podrobné řízení přístupu pro jednotlivé dokumenty
- **Klasifikace dat**: Automatické označování citlivosti a ochrana
- **Auditní záznamy**: Komplexní protokolování všech operací RAG
- **Ochrana soukromí**: Možnosti detekce a odstranění osobních údajů

## 🔒 Funkce podnikového zabezpečení

### Ověřování a autorizace
`AIProjectClient` používá vaši identitu z Azure CLI. O tom, kdo může vytvářet agenty nebo číst nahrané soubory, rozhodují přiřazení rolí v projektu, nikoli pokyny v promptu.

### Ochrana dat
- **Šifrování**: Komplexní šifrování dokumentů a vyhledávacích indexů
- **Řízení přístupu**: Integrace s Microsoft Entra ID pro oprávnění uživatelů a skupin
- **Umístění dat**: Řízení geografického umístění dat pro účely dodržování předpisů
- **Zálohování a obnovení**: Možnosti automatického zálohování a zotavení po havárii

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
- **Zpracování datových proudů**: Zpracovávejte velké dokumenty bez problémů s pamětí
- **Sdružování prostředků**: Efektivní opakované využití nákladných prostředků
- **Uvolňování paměti**: Optimalizované vzory přidělování paměti
- **Správa připojení**: Správný životní cyklus připojení ke službám Azure

### Strategie ukládání do mezipaměti
- **Ukládání dotazů do mezipaměti**: Ukládejte často spouštěná vyhledávání do mezipaměti
- **Ukládání dokumentů do mezipaměti**: Ukládání často používaných dokumentů do mezipaměti v paměti
- **Ukládání indexů do mezipaměti**: Optimalizované ukládání vektorových indexů do mezipaměti
- **Ukládání výsledků do mezipaměti**: Inteligentní ukládání generovaných odpovědí do mezipaměti

## 📊 Případy použití v podnicích

### Správa znalostí
- **Firemní wiki**: Inteligentní vyhledávání v interních znalostních databázích
- **Zásady a postupy**: Automatizované pokyny pro dodržování předpisů a postupů
- **Školicí materiály**: Inteligentní podpora vzdělávání a rozvoje
- **Výzkumné databáze**: Systémy pro analýzu akademických a výzkumných prací

### Zákaznická podpora
- **Znalostní báze podpory**: Automatizované odpovědi zákaznického servisu
- **Produktová dokumentace**: Inteligentní vyhledávání informací o produktech
- **Průvodci řešením problémů**: Kontextová pomoc při řešení problémů
- **Systémy FAQ**: Dynamické generování častých dotazů z kolekcí dokumentů

### Dodržování předpisů
- **Analýza právních dokumentů**: Inteligentní analýza smluv a právních dokumentů
- **Monitorování souladu s předpisy**: Automatizovaná kontrola dodržování předpisů
- **Hodnocení rizik**: Analýza rizik a vytváření zpráv na základě dokumentů
- **Podpora auditu**: Inteligentní vyhledávání dokumentů pro audity

## 🚀 Nasazení do produkčního prostředí

### Monitorování a observabilita
- **Application Insights**: Podrobná telemetrie a monitorování výkonu
- **Vlastní metriky**: Sledování a upozorňování na klíčové ukazatele výkonnosti specifické pro podnikání
- **Distribuované trasování**: Sledování požadavků napříč službami od začátku do konce
- **Stavové panely**: Vizualizace stavu a výkonu systému v reálném čase

### Škálovatelnost a spolehlivost
- **Automatické škálování**: Automatické škálování na základě zátěže a metrik výkonu
- **Vysoká dostupnost**: Nasazení ve více oblastech s možností převzetí služeb při selhání
- **Testování zátěže**: Ověření výkonu při podnikovém zatížení
- **Zotavení po havárii**: Automatizované postupy zálohování a obnovení

Jste připraveni vytvářet systémy RAG podnikové úrovně, které zvládnou citlivé dokumenty ve velkém měřítku? Navrhněme inteligentní podnikové znalostní systémy! 🏢📖✨

## Implementace kódu

[Verze pro notebook](./05-dotnet-agent-framework.ipynb) · [Aplikace založená na souborech](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Postup spuštění příkladu:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Nebo použijte `dotnet run` přímo:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kód ukazuje:

1. **Instalace balíčků**: Instalaci požadovaných balíčků NuGet pro Azure AI Agents
2. **Konfigurace prostředí**: Načtení nastavení koncového bodu a modelu Microsoft Foundry
3. **Nahrání dokumentu**: Nahrání dokumentu ke zpracování RAG
4. **Vytvoření vektorového úložiště**: Vytvoření vektorového úložiště pro sémantické vyhledávání
5. **Konfigurace agenta**: Nastavení agenta AI s možnostmi vyhledávání v souborech
6. **Spuštění dotazu**: Spouštění dotazů nad nahraným dokumentem

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->