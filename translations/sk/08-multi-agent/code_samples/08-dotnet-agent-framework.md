# 🤝 Podnikové systémy pracovných postupov s viacerými agentmi (.NET)

## 📋 Ciele učenia

Tento zápisník ukazuje, ako vytvárať sofistikované podnikové systémy s viacerými agentmi pomocou Microsoft Agent Framework v .NET a Microsoft Foundry (Responses API). Naučíte sa koordinovať viacerých špecializovaných agentov, ktorí spolupracujú v rámci štruktúrovaných pracovných postupov, a využívať podnikové funkcie .NET na vytváranie riešení pripravených na produkčné nasadenie.

**Podnikové možnosti práce s viacerými agentmi, ktoré vytvoríte:**
- 👥 **Spolupráca agentov**: Koordinácia agentov s bezpečnosťou typov a kontrolou pri kompilácii
- 🔄 **Orchestrace pracovných postupov**: Deklaratívna definícia pracovných postupov s asynchrónnymi vzormi .NET
- 🎭 **Špecializácia rolí**: Silne typované osobnosti agentov a oblasti odbornosti
- 🏢 **Podniková integrácia**: Vzory pripravené na produkčné nasadenie s monitorovaním a spracovaním chýb

## ⚙️ Predpoklady a nastavenie

Agenti v tejto ukážke bežia v rámci procesu. Pri odvodzovaní modelu volajú Responses API projektu; nejde o verzie agentov zaregistrované vo Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; ukážky výslovne povoľujú príslušné diagnostické hlásenia.

**Vývojové prostredie:**
- .NET 10 SDK alebo novší
- Visual Studio s podporou .NET 10 alebo VS Code s C# rozšírením
- Projekt Microsoft Foundry s nasadeným modelom podporujúcim Responses; prihláste sa pomocou `az login`

**Požadované balíky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurácia prostredia** (premenných shellu alebo nesledovaného `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ukážka kódu

Kompletný funkčný kód tejto lekcie je k dispozícii v sprievodnom súbore C# súbor: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Ak chcete spustiť ukážku:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Alebo pomocou rozhrania .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Čo táto ukážka demonštruje

Tento pracovný postup s viacerými agentmi vytvára službu odporúčaní na cestovanie a pobyt v hoteli s dvoma špecializovanými agentmi:

1. **Agent FrontDesk**: Cestovný agent, ktorý poskytuje odporúčania aktivít a miest
2. **Agent Concierge**: Kontroluje odporúčania, aby zaistil autentické zážitky bez turistických pascí

Agenti spolupracujú v pracovnom postupe, v ktorom:
- Agent FrontDesk prijíma úvodnú požiadavku na cestovanie
- Agent Concierge kontroluje a vylepšuje odporúčanie
- Pracovný postup streamuje odpovede v reálnom čase

## Kľúčové pojmy

### Koordinácia agentov
Ukážka demonštruje koordináciu agentov s bezpečnosťou typov pomocou Microsoft Agent Framework a kontroly pri kompilácii.

### Orchestrace pracovných postupov
Využíva deklaratívnu definíciu pracovných postupov s asynchrónnymi vzormi .NET na prepojenie viacerých agentov do jedného kanála.

### Streamovanie odpovedí
Implementuje streamovanie odpovedí agentov v reálnom čase pomocou asynchrónnych enumerovateľných kolekcií a architektúry riadenej udalosťami.

### Podniková integrácia
Ukazuje vzory pripravené na produkčné nasadenie vrátane:
- Konfigurácia premenných prostredia
- Zabezpečená správa poverení
- Spracovanie chýb
- Asynchrónne spracovanie udalostí

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->