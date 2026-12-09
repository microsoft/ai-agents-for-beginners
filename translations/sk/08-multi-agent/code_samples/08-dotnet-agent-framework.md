# 🤝 Podnikové systémy pracovných postupov s viacerými agentmi (.NET)

## 📋 Ciele vzdelávania

Tento poznámkový blok ukazuje, ako vytvárať sofistikované podnikové systémy s viacerými agentmi pomocou Microsoft Agent Framework v .NET a Microsoft Foundry (Responses API). Naučíte sa orchestráciu viacerých špecializovaných agentov, ktorí spolupracujú prostredníctvom štruktúrovaných pracovných postupov, a využijete podnikové funkcie .NET na tvorbu riešení pripravených na produkčné nasadenie.

**Podnikové možnosti systémov s viacerými agentmi, ktoré vytvoríte:**
- 👥 **Spolupráca agentov**: Typovo bezpečná koordinácia agentov s validáciou počas kompilácie
- 🔄 **Orchestrácia pracovných postupov**: Deklaratívna definícia pracovných postupov s asynchrónnymi vzormi .NET
- 🎭 **Špecializácia rolí**: Osobnosti a oblasti odbornosti agentov so silnými typmi
- 🏢 **Podniková integrácia**: Vzory pripravené na produkčné nasadenie s monitorovaním a spracovaním chýb

## ⚙️ Požiadavky a nastavenie

Agenti v tejto ukážke bežia v rámci procesu. Na odvodzovanie modelu volajú projektové rozhranie Responses API; nejde o registrované verzie agentov vo Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; ukážky sa na tieto diagnostické upozornenia výslovne prihlasujú.

**Vývojové prostredie:**
- .NET 10 SDK alebo novší
- Visual Studio s podporou .NET 10 alebo VS Code s rozšírením C#
- Projekt Microsoft Foundry s nasadeným modelom podporujúcim Responses; prihláste sa pomocou `az login`

**Požadované balíky NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurácia prostredia** (premenné prostredia shellu alebo nesledovaný súbor `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ukážka kódu

Kompletný funkčný kód tejto lekcie je k dispozícii v sprievodnom súbore C#: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Spustenie ukážky:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Alebo pomocou .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Čo táto ukážka demonštruje

Tento systém pracovných postupov s viacerými agentmi vytvára službu na odporúčanie hotelových cestovných zážitkov s dvoma špecializovanými agentmi:

1. **Agent FrontDesk**: Cestovný agent, ktorý odporúča aktivity a miesta
2. **Agent Concierge**: Kontroluje odporúčania a dbá na to, aby ponúkali autentické zážitky bez turistických pascí

Agenti spolupracujú v pracovnom postupe, v ktorom:
- Agent FrontDesk prijme úvodnú požiadavku na cestu
- Agent Concierge skontroluje a vylepší odporúčanie
- Pracovný postup priebežne streamuje odpovede v reálnom čase

## Kľúčové koncepty

### Koordinácia agentov
Ukážka demonštruje typovo bezpečnú koordináciu agentov pomocou Microsoft Agent Framework s validáciou počas kompilácie.

### Orchestrácia pracovných postupov
Na prepájanie viacerých agentov v rámci procesu používa deklaratívnu definíciu pracovných postupov s asynchrónnymi vzormi .NET.

### Streamovanie odpovedí
Implementuje streamovanie odpovedí agentov v reálnom čase pomocou asynchrónnych enumerovateľných kolekcií a architektúry riadenej udalosťami.

### Podniková integrácia
Ukazuje vzory pripravené na produkčné nasadenie vrátane:
- Konfigurácie pomocou premenných prostredia
- Bezpečnej správy prihlasovacích údajov
- Spracovania chýb
- Asynchrónneho spracovania udalostí

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->