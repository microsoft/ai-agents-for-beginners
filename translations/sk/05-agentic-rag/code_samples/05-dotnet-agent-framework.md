# 🔍 Podnikové RAG s Microsoft Foundry (.NET)

## 📋 Ciele vzdelávania

Použite Microsoft Agent Framework a verzovaného agenta Microsoft Foundry na zodpovedanie otázky o cestovnom poistení na základe dodaného `document.md`.

- Nahrajte dokument a počkajte, kým sa dokončí jeho indexovanie vo vektorovom úložisku.
- Priraďte agentovi nástroj File Search s rozsahom obmedzeným na toto úložisko.
- Požiadajte o odpoveď s citáciami. Skúste nesúvisiacu otázku a zistite, či agent dodrží pokyn odmietnuť odpoveď.
- Po cvičení odstráňte nahratý súbor, úložisko a verziu agenta.

## 🎯 Architektúra podnikového RAG

### Kľúčové podnikové komponenty
- **Microsoft Foundry**: Spravovaná podniková platforma AI so zabezpečením a dodržiavaním predpisov
- **Verzovaní agenti**: Deklaratívna definícia agenta Foundry viaže nástroj File Search na vektorové úložisko vytvorené počas tohto spustenia
- **Správa vektorových úložísk**: Indexovanie a vyhľadávanie dokumentov na podnikovej úrovni
- **Integrácia identít**: Overovanie pomocou Microsoft Entra ID a riadenie prístupu na základe rolí

### Výhody .NET pre podniky
- **Typová bezpečnosť**: Validácia operácií RAG a dátových štruktúr počas kompilácie
- **Asynchrónny výkon**: Ne blokujúce spracovanie dokumentov a operácie vyhľadávania
- **Správa pamäte**: Efektívne využívanie zdrojov pri rozsiahlych kolekciách dokumentov
- **Vzory integrácie**: Natívna integrácia služieb Azure s vkladaním závislostí

## 🏗️ Technická architektúra

### Podnikový proces RAG
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Kľúčové komponenty .NET
- **Azure.AI.Projects**: Vytvorte verziovaného agenta a získajte klientov pre súbory, vektorové úložisko a Responses s rozsahom platnosti pre projekt.
- **Azure.Identity**: Použite `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Prispôsobte klienta Responses viazaného na verziu na `AIAgent` a položte otázku v rámci `AgentSession`.

## 🔧 Podnikové funkcie a výhody

Časti o zabezpečení, škálovaní a nasadzovaní opisujú aspekty rozšírenia tejto ukážky, nie opatrenia implementované v deme.

### Zabezpečenie a dodržiavanie predpisov
- **Integrácia Microsoft Entra ID**: Správa podnikových identít a overovanie
- **Riadenie prístupu na základe rolí**: Podrobné oprávnenia na prístup k dokumentom a operáciám
- **Ochrana údajov**: Šifrovanie citlivých dokumentov v pokoji aj počas prenosu
- **Zaznamenávanie auditov**: Komplexné sledovanie aktivít na účely dodržiavania požiadaviek

### Výkon a škálovateľnosť
- **Združovanie pripojení**: Efektívna správa pripojení k službám Azure
- **Asynchrónne spracovanie**: Neblokujúce operácie pre scenáre s vysokou priepustnosťou
- **Stratégie ukladania do vyrovnávacej pamäte**: Inteligentné ukladanie často používaných dokumentov do vyrovnávacej pamäte
- **Vyvažovanie záťaže**: Distribuované spracovanie pri rozsiahlych nasadeniach

### Správa a monitorovanie
- **Kontroly stavu**: Zabudované monitorovanie komponentov systému RAG
- **Metriky výkonu**: Podrobná analýza kvality vyhľadávania a času odozvy
- **Spracovanie chýb**: Komplexná správa výnimiek so zásadami opakovania
- **Správa konfigurácie**: Nastavenia špecifické pre prostredie s validáciou

## ⚙️ Predpoklady a nastavenie

Spustite z `05-agentic-rag/code_samples`, aby sa správne rozlíšilo `document.md`. Pre notebook použite jadro C# (.NET Interactive). Verzie balíkov SDK s pevne určenými číslami verzií označujú niektoré typy Responses a nástrojov ako experimentálne; príklady tieto diagnostické hlásenia výslovne povoľujú.

**Vývojové prostredie:**
- .NET 10 SDK alebo novšie
- Visual Studio s podporou .NET 10 alebo VS Code s rozšírením C#
- Predplatné Azure s prístupom k Microsoft Foundry

**Požadované balíky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Prostredie a oprávnenia:** Prihláste sa pomocou `az login`. Vaša identita potrebuje v projekte rolu **Foundry User**, aby mohla vytvoriť verziu agenta a používať File Search. Podľa pokynov v časti [Nastavenie kurzu](../../00-course-setup/README.md) overte prístup k projektu. Nastavte tieto premenné shellu alebo ich uložte do nesledovaného súboru `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Nasadenie musí podporovať Responses a File Search. Aplikácia nahrá iba dodaný súbor `document.md`, počká na dokončenie indexovania a potom odošle dotaz verzii, ktorú vytvorila. Pokúsi sa odstrániť túto verziu, vektorové úložisko a nahratý súbor v `finally`. Ak sa spustenie preruší, skontrolujte, či v projekte nezostali nepotrebné položky.

## 📊 Vzory podnikového RAG

### Vzory správy dokumentov
- **Hromadné nahrávanie**: Efektívne spracovanie rozsiahlych kolekcií dokumentov
- **Priebežné aktualizácie**: Pridávanie a úprava dokumentov v reálnom čase
- **Správa verzií**: Verzovanie dokumentov a sledovanie zmien
- **Správa metadát**: Rozsiahle atribúty dokumentov a taxonómia

### Vzory vyhľadávania a získavania údajov
- **Hybridné vyhľadávanie**: Kombinácia sémantického vyhľadávania a vyhľadávania podľa kľúčových slov pre optimálne výsledky
- **Fasetové vyhľadávanie**: Viacrozmerné filtrovanie a kategorizácia
- **Ladenie relevancie**: Vlastné algoritmy hodnotenia pre potreby konkrétnej domény
- **Zoraďovanie výsledkov**: Pokročilé zoraďovanie s integráciou podnikovej logiky

### Vzory zabezpečenia
- **Zabezpečenie na úrovni dokumentov**: Podrobné riadenie prístupu pre každý dokument
- **Klasifikácia údajov**: Automatické označovanie citlivosti a ochrana
- **Auditné záznamy**: Komplexné zaznamenávanie všetkých operácií RAG
- **Ochrana súkromia**: Možnosti detekcie a redakcie osobných údajov

## 🔒 Funkcie podnikového zabezpečenia

### Overovanie a autorizácia
`AIProjectClient` používa vašu identitu Azure CLI. O tom, kto môže vytvárať agentov alebo čítať nahraté súbory, rozhodujú priradené roly v projekte, nie pokyny v prompte.

### Ochrana údajov
- **Šifrovanie**: End-to-end šifrovanie dokumentov a indexov vyhľadávania
- **Riadenie prístupu**: Integrácia s Microsoft Entra ID na správu oprávnení používateľov a skupín
- **Umiestnenie údajov**: Riadenie geografického umiestnenia údajov na účely dodržiavania predpisov
- **Zálohovanie a obnova**: Možnosti automatického zálohovania a obnovy po havárii

## 📈 Optimalizácia výkonu

### Vzory asynchrónneho spracovania
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Správa pamäte
- **Spracovanie streamovaním**: Spracúvajte rozsiahle dokumenty bez problémov s pamäťou
- **Združovanie zdrojov**: Efektívne opätovné používanie nákladných zdrojov
- **Zber odpadu**: Optimalizované vzory prideľovania pamäte
- **Správa pripojení**: Správna správa životného cyklu pripojení k službám Azure

### Stratégie ukladania do vyrovnávacej pamäte
- **Ukladanie dotazov do vyrovnávacej pamäte**: Ukladajte často vykonávané vyhľadávania do vyrovnávacej pamäte
- **Ukladanie dokumentov do vyrovnávacej pamäte**: Ukladanie často používaných dokumentov do pamäte
- **Ukladanie indexov do vyrovnávacej pamäte**: Optimalizované ukladanie vektorových indexov do vyrovnávacej pamäte
- **Ukladanie výsledkov do vyrovnávacej pamäte**: Inteligentné ukladanie generovaných odpovedí do vyrovnávacej pamäte

## 📊 Prípady použitia podnikového RAG

### Správa znalostí
- **Firemná wiki**: Inteligentné vyhľadávanie v znalostných databázach spoločnosti
- **Zásady a postupy**: Automatizované usmernenia týkajúce sa dodržiavania predpisov a postupov
- **Školiace materiály**: Inteligentná podpora vzdelávania a rozvoja
- **Výskumné databázy**: Systémy na analýzu akademických a výskumných prác

### Podpora zákazníkov
- **Znalostná databáza podpory**: Automatizované odpovede zákazníckeho servisu
- **Produktová dokumentácia**: Inteligentné vyhľadávanie informácií o produktoch
- **Návody na riešenie problémov**: Kontextová pomoc pri riešení problémov
- **Systémy FAQ**: Dynamické generovanie častých otázok z kolekcií dokumentov

### Dodržiavanie regulačných predpisov
- **Analýza právnych dokumentov**: Inteligentná analýza zmlúv a právnych dokumentov
- **Monitorovanie súladu**: Automatizovaná kontrola dodržiavania regulačných predpisov
- **Hodnotenie rizík**: Analýza rizík na základe dokumentov a tvorba správ
- **Podpora auditov**: Inteligentné vyhľadávanie dokumentov na účely auditov

## 🚀 Produkčné nasadenie

### Monitorovanie a pozorovateľnosť
- **Application Insights**: Podrobné telemetrické údaje a monitorovanie výkonu
- **Vlastné metriky**: Sledovanie a upozorňovanie na kľúčové ukazovatele výkonnosti špecifické pre podnik
- **Distribuované trasovanie**: Sledovanie požiadaviek naprieč službami od začiatku do konca
- **Informačné panely stavu**: Vizualizácia stavu systému a výkonu v reálnom čase

### Škálovateľnosť a spoľahlivosť
- **Automatické škálovanie**: Automatické škálovanie na základe záťaže a metrík výkonu
- **Vysoká dostupnosť**: Nasadenie vo viacerých oblastiach s možnosťou prepnutia pri zlyhaní
- **Testovanie záťaže**: Overenie výkonu pri podnikovom zaťažení
- **Obnova po havárii**: Automatizované postupy zálohovania a obnovy

Ste pripravení vytvárať podnikové systémy RAG, ktoré dokážu vo veľkom rozsahu pracovať s citlivými dokumentmi? Navrhnime inteligentné systémy znalostí pre podniky! 🏢📖✨

## Implementácia kódu

[Verzia pre notebook](./05-dotnet-agent-framework.ipynb) · [Aplikácia založená na súboroch](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Príklad spustíte takto:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Alebo použite priamo `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kód demonštruje:

1. **Inštalácia balíkov**: Inštaláciu požadovaných balíkov NuGet pre Azure AI Agents
2. **Konfigurácia prostredia**: Načítanie koncového bodu Microsoft Foundry a nastavení modelu
3. **Nahratie dokumentu**: Nahratie dokumentu na spracovanie pomocou RAG
4. **Vytvorenie vektorového úložiska**: Vytvorenie vektorového úložiska na sémantické vyhľadávanie
5. **Konfigurácia agenta**: Nastavenie agenta AI s možnosťou vyhľadávania v súboroch
6. **Vykonanie dotazov**: Spúšťanie dotazov nad nahratým dokumentom

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->