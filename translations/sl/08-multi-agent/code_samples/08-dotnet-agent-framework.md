# 🤝 Sistemi potekov dela z več agenti za podjetja (.NET)

## 📋 Učni cilji

Ta zvezek prikazuje, kako z Microsoft Agent Framework v .NET in Microsoft Foundry (Responses API) zgraditi dovršene sisteme z več agenti za podjetja. Naučili se boste orkestrirati več specializiranih agentov, ki sodelujejo v strukturiranih potekih dela, ter izkoristiti funkcije .NET za podjetja za rešitve, pripravljene za produkcijsko okolje.

**Zgradili boste sisteme z več agenti za podjetja, ki omogočajo:**
- 👥 **Sodelovanje agentov**: tipsko varno usklajevanje agentov s preverjanjem med prevajanjem
- 🔄 **Orkestracija potekov dela**: deklarativna opredelitev poteka dela z asinhronimi vzorci .NET
- 🎭 **Specializacija vlog**: osebnosti agentov in področja strokovnega znanja z močno določenimi tipi
- 🏢 **Integracija v podjetniška okolja**: vzorci, pripravljeni za produkcijsko okolje, z nadzorom in obravnavo napak

## ⚙️ Predpogoji in nastavitev

Agenti v tem vzorcu se izvajajo v procesu. Za sklepanje modela kličejo projektni Responses API; v Foundryju niso registrirane različice agentov. Pripete različice paketov SDK označujejo nekatere tipe Responses in orodij kot eksperimentalne; primeri se tem opozorilom izrecno odpovejo.

**Razvojno okolje:**
- .NET 10 SDK ali novejši
- Visual Studio s podporo za .NET 10 ali VS Code z razširitvijo C#
- Projekt Microsoft Foundry z uvedbo modela, ki podpira Responses; prijavite se z `az login`

**Zahtevani paketi NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracija okolja** (spremenljivke lupine ali datoteka `.env`, ki ni sledena):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Vzorec kode

Celotna delujoča koda za to lekcijo je na voljo v priloženi datoteki C#: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Za zagon vzorca:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Ali pa uporabite .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Kaj prikazuje ta vzorec

Ta sistem poteka dela z več agenti ustvari storitev za priporočila hotelov in potovanj z dvema specializiranima agentoma:

1. **Agent FrontDesk**: Potovalni agent, ki priporoča dejavnosti in lokacije
2. **Agent Concierge**: Pregleduje priporočila in skrbi, da ponujajo pristna doživetja, ki niso turistična

Agenta sodelujeta v poteku dela, v katerem:
- Agent FrontDesk prejme začetno potovalno zahtevo
- Agent Concierge pregleda in izboljša priporočilo
- Potek dela sproti pretaka odgovore

## Ključni pojmi

### Usklajevanje agentov
Vzorec prikazuje tipsko varno usklajevanje agentov z Microsoft Agent Framework s preverjanjem med prevajanjem.

### Orkestracija potekov dela
Za povezovanje več agentov v cevovod uporablja deklarativno opredelitev poteka dela z asinhronimi vzorci .NET.

### Pretočno podajanje odgovorov
Uporablja asinhrone enumerabilne zbirke in arhitekturo, ki temelji na dogodkih, za sprotno pretočno podajanje odgovorov agentov.

### Integracija v podjetniška okolja
Prikazuje vzorce, pripravljene za produkcijsko okolje, vključno z:
- Konfiguracija spremenljivk okolja
- Varno upravljanje poverilnic
- Obravnava napak
- Asinhrona obdelava dogodkov

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->