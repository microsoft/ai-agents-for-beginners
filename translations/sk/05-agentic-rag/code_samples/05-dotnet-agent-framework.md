# 🔍 Podnikové RAG s Microsoft Foundry (.NET)

## 📋 Ciele vzdelávania

Použite Microsoft Agent Framework a verzovaného agenta Microsoft Foundry na zodpovedanie otázky o cestovnom poistení z dodaného `document.md`.

- Nahrajte dokument a počkajte, kým sa dokončí jeho indexovanie vo vektorovom úložisku.
- Poskytnite agentovi nástroj File Search s rozsahom obmedzeným na toto úložisko.
- Požiadajte o odpoveď s citáciami. Skúste položiť nesúvisiacu otázku a zistite, či agent dodrží pokyn odmietnuť odpoveď.
- Po cvičení odstráňte nahraný súbor, úložisko a verziu agenta.

## 🎯 Architektúra podnikového RAG

### Základné podnikové komponenty
- **Microsoft Foundry**: Spravovaná podniková platforma AI so zabezpečením a súladom s predpismi
- **Verzovaní agenti**: Deklaratívna definícia agenta Foundry prepája File Search s vektorovým úložiskom tohto spustenia
- **Správa vektorových úložísk**: Indexovanie a vyhľadávanie dokumentov na podnikovej úrovni
- **Integrácia identít**: Overovanie Microsoft Entra ID a riadenie prístupu na základe rolí

### Podnikové výhody .NET
- **Typová bezpečnosť**: Overovanie operácií RAG a dátových štruktúr v čase kompilácie
- **Asynchrónny výkon**: Nezablokované spracovanie dokumentov a operácie vyhľadávania
- **Správa pamäte**: Efektívne využívanie zdrojov pri veľkých kolekciách dokumentov
- **Vzory integrácie**: Natívna integrácia so službami Azure prostredníctvom vkladania závislostí

## 🏗️ Technická architektúra

### RAG kanál na podnikovej úrovni
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Základné komponenty .NET
- **Azure.AI.Projects**: Vytvorte verzovaného agenta a získajte klientov pre súbory, vektorové úložisko a Responses v rozsahu projektu.
- **Azure.Identity**: Použite `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Prispôsobte klienta Responses viazaného na verziu na `AIAgent` a položte otázku v `AgentSession`.

## 🔧 Podnikové funkcie a výhody

Časti o zabezpečení, škálovaní a nasadení opisujú aspekty rozšírenia tejto ukážky, nie ovládacie prvky implementované v deme.

### Zabezpečenie a súlad s predpismi
- **Integrácia Microsoft Entra ID**: Správa podnikových identít a overovanie
- **Prístup na základe rolí**: Podrobné povolenia na prístup k dokumentom a operáciám
- **Ochrana údajov**: Šifrovanie citlivých dokumentov v pokoji aj pri prenose
- **Zaznamenávanie auditov**: Komplexné sledovanie aktivít na splnenie požiadaviek na súlad s predpismi

### Výkon a škálovateľnosť
- **Združovanie pripojení**: Efektívna správa pripojení k službám Azure
- **Asynchrónne spracovanie**: Nezablokované operácie pre scenáre s vysokou priepustnosťou
- **Stratégie ukladania do vyrovnávacej pamäte**: Inteligentné ukladanie často používaných dokumentov do vyrovnávacej pamäte
- **Vyrovnávanie zaťaženia**: Distribuované spracovanie pri rozsiahlych nasadeniach

### Správa a monitorovanie
- **Kontroly stavu**: Vstavané monitorovanie komponentov systému RAG
- **Metriky výkonu**: Podrobná analytika kvality vyhľadávania a času odozvy
- **Spracovanie chýb**: Komplexná správa výnimiek so zásadami opakovania
- **Správa konfigurácie**: Nastavenia špecifické pre prostredie s overovaním

## ⚙️ Požiadavky a nastavenie

Spúšťajte z `05-agentic-rag/code_samples` aby sa `document.md` vyriešil. Použite jadro C# (.NET Interactive) pre notebook. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; príklady výslovne povoľujú diagnostiku týchto typov.

**Vývojové prostredie:**
- .NET 10 SDK alebo novší
- Visual Studio s podporou .NET 10 alebo VS Code s rozšírením C# #
- Predplatné Azure s prístupom k Microsoft Foundry

**Požadované balíky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Prostredie a povolenia:** Prihláste sa pomocou `az login`. Vaša identita potrebuje rolu **Foundry User** v projekte, aby mohla vytvoriť verziu agenta a používať File Search. Podľa pokynov v [Nastavenie kurzu](../../00-course-setup/README.md) overte prístup k projektu. Nastavte tieto premenné prostredia v prostredí shell alebo ich vložte do súboru, ktorý nie je sledovaný systémom správy verzií `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Nasadenie musí podporovať Responses a File Search. Aplikácia nahrá iba dodaný `document.md`, počká na indexovanie a potom odošle dotaz verzii, ktorú vytvorila. Pokúsi sa odstrániť túto verziu, vektorové úložisko a nahraný súbor v `finally`. Ak sa spustenie preruší, skontrolujte, či v projekte nezostali zvyšné položky.

## 📊 Vzory podnikového RAG

### Vzory správy dokumentov
- **Hromadné nahrávanie**: Efektívne spracovanie veľkých kolekcií dokumentov
- **Prírastkové aktualizácie**: Pridávanie a úprava dokumentov v reálnom čase
- **Riadenie verzií**: Verziovanie dokumentov a sledovanie zmien
- **Správa metadát**: Bohaté atribúty a taxonómia dokumentov

### Vzory vyhľadávania a získavania údajov
- **Hybridné vyhľadávanie**: Kombinácia sémantického vyhľadávania a vyhľadávania podľa kľúčových slov na dosiahnutie optimálnych výsledkov
- **Fazetové vyhľadávanie**: Viacrozmerné filtrovanie a kategorizácia
- **Ladenie relevancie**: Vlastné algoritmy skórovania pre potreby konkrétnej domény
- **Zoraďovanie výsledkov**: Pokročilé zoraďovanie s integráciou obchodnej logiky

### Vzory zabezpečenia
- **Zabezpečenie na úrovni dokumentov**: Podrobné riadenie prístupu pre každý dokument
- **Klasifikácia údajov**: Automatické označovanie citlivosti a ochrana
- **Auditné záznamy**: Komplexné zaznamenávanie všetkých operácií RAG
- **Ochrana súkromia**: Možnosti detekcie a redakcie osobných údajov

## 🔒 Funkcie podnikového zabezpečenia

### Overovanie a autorizácia
`AIProjectClient` používa vašu identitu Azure CLI. Oprávnenia priradené rolám projektu, nie pokyny v prompte, určujú, kto môže vytvárať agentov alebo čítať nahrané súbory.

### Ochrana údajov
- **Šifrovanie**: Komplexné šifrovanie dokumentov a indexov vyhľadávania
- **Riadenie prístupu**: Integrácia s Microsoft Entra ID na správu povolení používateľov a skupín
- **Umiestnenie údajov**: Riadenie geografického umiestnenia údajov na účely súladu s predpismi
- **Zálohovanie a obnovenie**: Možnosti automatického zálohovania a obnovy po havárii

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
- **Spracovanie streamovaním**: Spracúvajte veľké dokumenty bez problémov s pamäťou
- **Združovanie zdrojov**: Efektívne opätovné využívanie nákladných zdrojov
- **Uvoľňovanie pamäte**: Optimalizované vzory prideľovania pamäte
- **Správa pripojení**: Správny životný cyklus pripojení k službám Azure

### Stratégie ukladania do vyrovnávacej pamäte
- **Ukladanie dotazov do vyrovnávacej pamäte**: Ukladajte často vykonávané vyhľadávania do vyrovnávacej pamäte
- **Ukladanie dokumentov do vyrovnávacej pamäte**: Ukladanie často používaných dokumentov do vyrovnávacej pamäte v pamäti
- **Ukladanie indexov do vyrovnávacej pamäte**: Optimalizované ukladanie vektorových indexov do vyrovnávacej pamäte
- **Ukladanie výsledkov do vyrovnávacej pamäte**: Inteligentné ukladanie vygenerovaných odpovedí do vyrovnávacej pamäte

## 📊 Prípady použitia v podnikoch

### Správa znalostí
- **Firemná wiki**: Inteligentné vyhľadávanie v znalostných databázach spoločnosti
- **Zásady a postupy**: Automatizované usmernenia týkajúce sa súladu s predpismi a postupov
- **Školiace materiály**: Inteligentná podpora vzdelávania a rozvoja
- **Výskumné databázy**: Systémy na analýzu akademických a výskumných článkov

### Zákaznícka podpora
- **Znalostná databáza podpory**: Automatizované odpovede zákazníckeho servisu
- **Dokumentácia produktov**: Inteligentné vyhľadávanie informácií o produktoch
- **Príručky na riešenie problémov**: Kontextová pomoc pri riešení problémov
- **Systémy často kladených otázok**: Dynamické generovanie často kladených otázok z kolekcií dokumentov

### Súlad s regulačnými požiadavkami
- **Analýza právnych dokumentov**: Inteligencia na analýzu zmlúv a právnych dokumentov
- **Monitorovanie súladu**: Automatizovaná kontrola súladu s regulačnými požiadavkami
- **Posudzovanie rizík**: Analýza rizík a tvorba správ na základe dokumentov
- **Podpora auditov**: Inteligentné vyhľadávanie dokumentov na účely auditov

## 🚀 Produkčné nasadenie

### Monitorovanie a pozorovateľnosť
- **Application Insights**: Podrobná telemetria a monitorovanie výkonu
- **Vlastné metriky**: Sledovanie a upozorňovanie na kľúčové ukazovatele výkonnosti špecifické pre podnikanie
- **Distribuované trasovanie**: Sledovanie požiadaviek medzi službami od začiatku do konca
- **Prehľady stavu**: Vizualizácia stavu a výkonu systému v reálnom čase

### Škálovateľnosť a spoľahlivosť
- **Automatické škálovanie**: Automatické škálovanie na základe metrík zaťaženia a výkonu
- **Vysoká dostupnosť**: Nasadenie vo viacerých oblastiach s možnosťou prepnutia pri zlyhaní
- **Testovanie záťaže**: Overovanie výkonu pri podnikovej záťaži
- **Obnova po havárii**: Automatizované postupy zálohovania a obnovy

Ste pripravení vytvárať podnikové systémy RAG, ktoré dokážu vo veľkom rozsahu spracúvať citlivé dokumenty? Navrhnime inteligentné znalostné systémy pre podniky! 🏢📖✨

## Implementácia kódu

[Verzia pre notebook](./05-dotnet-agent-framework.ipynb) · [Aplikácia založená na súboroch](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Spustenie príkladu:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Alebo použite `dotnet run` priamo:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kód demonštruje:

1. **Inštalácia balíkov**: Inštalácia požadovaných balíkov NuGet pre Azure AI Agents
2. **Konfigurácia prostredia**: Načítanie nastavení koncového bodu a modelu Microsoft Foundry
3. **Nahratie dokumentu**: Nahratie dokumentu na spracovanie RAG
4. **Vytvorenie vektorového úložiska**: Vytvorenie vektorového úložiska na sémantické vyhľadávanie
5. **Konfigurácia agenta**: Nastavenie agenta AI s možnosťami vyhľadávania v súboroch
6. **Vykonanie dotazu**: Spúšťanie dotazov nad nahraným dokumentom

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->