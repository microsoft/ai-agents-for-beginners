# 🤝 Sistemi potekov dela za večagentne poslovne rešitve (.NET)

## 📋 Cilji učenja

Ta zvezek prikazuje, kako z ogrodjem Microsoft Agent Framework v .NET in Microsoft Foundry (Responses API)zgraditi napredne večagentne sisteme za poslovno rabo. Naučili se boste usklajevati več specializiranih agentov, ki sodelujejo v strukturiranih potekih dela, pri tem pa izkoristiti poslovne funkcije .NET za pripravo rešitev, primernih za produkcijsko okolje.

**Poslovne zmogljivosti večagentnih sistemov, ki jih boste zgradili:**
- 👥 **Sodelovanje agentov**: Koordinacija agentov s preverjanjem tipov in validacijo med prevajanjem
- 🔄 **Usklajevanje poteka dela**: Deklarativna opredelitev poteka dela z asinhronimi vzorci .NET
- 🎭 **Specializacija vlog**: Močno tipizirane osebnosti agentov in področja strokovnega znanja
- 🏢 **Poslovna integracija**: Vzorci za produkcijsko okolje s spremljanjem in obravnavo napak

## ⚙️ Predpogoji in nastavitev

Agenti v tem vzorcu se izvajajo znotraj procesa. Za sklepanje modela kličejo Responses API projekta; v Foundryju niso registrirane različice agentov. Nekateri tipi Responses in orodij v zaklenjenih paketih SDK so označeni kot eksperimentalni; v primerih so ta opozorila izrecno dovoljena.

**Razvojno okolje:**
- .NET 10 SDK ali novejši
- Visual Studio s podporo za .NET 10 ali VS Code s C# razširitev
- projekt Microsoft Foundry z uvedbo modela, ki podpira Responses; prijavite se z `az login`

**Zahtevani paketi NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracija okolja** (spremenljivkami lupine ali nesledeno datoteko `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Primer kode

Celotna delujoča koda za to lekcijo je na voljo v priloženi datoteki C# datoteka: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

Ta večagentni sistem poteka dela ustvari storitev za priporočila za hotelska potovanja z dvema specializiranima agentoma:

1. **Agent FrontDesk**: Potovalni agent, ki priporoča dejavnosti in lokacije
2. **Agent Concierge**: Pregleda priporočila in zagotavlja, da gre za pristna doživetja, ki niso namenjena turistom

Agenta sodelujeta v poteku dela, v katerem:
- Agent FrontDesk prejme začetno zahtevo za potovanje
- Agent Concierge pregleda in izboljša priporočilo
- Potek dela sproti prenaša odgovore

## Ključni koncepti

### Koordinacija agentov
Vzorec prikazuje koordinacijo agentov s preverjanjem tipov in validacijo med prevajanjem z ogrodjem Microsoft Agent Framework.

### Usklajevanje poteka dela
Za povezovanje več agentov v cevovodu uporablja deklarativno opredelitev poteka dela z asinhronimi vzorci .NET.

### Pretakanje odgovorov
Uvede sprotno pretakanje odgovorov agentov z asinhronimi enumeratorji in arhitekturo, ki jo vodijo dogodki.

### Poslovna integracija
Prikazuje vzorce za produkcijsko okolje, med drugim:
- Konfiguracija s spremenljivkami okolja
- Varno upravljanje poverilnic
- Obravnava napak
- Asinhrona obdelava dogodkov

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->