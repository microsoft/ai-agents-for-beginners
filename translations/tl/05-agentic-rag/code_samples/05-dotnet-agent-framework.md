# 🔍 Enterprise RAG gamit ang Microsoft Foundry (.NET)

## 📋 Mga Layunin sa Pagkatuto

Gamitin ang Microsoft Agent Framework at isang naka-version na Microsoft Foundry agent upang sagutin ang tanong tungkol sa travel insurance mula sa ibinigay na `document.md`.

- I-upload ang dokumento at hintaying matapos ang pag-i-index nito sa isang vector store.
- Bigyan ang agent ng tool na File Search na nakatukoy sa store na iyon.
- Humingi ng sagot na may mga pagsipi. Subukan ang isang walang kaugnayang tanong upang makita kung susundin ng agent ang tagubilin nitong tumanggi.
- Alisin ang na-upload na file, store at bersyon ng agent pagkatapos ng pagsasanay.

## 🎯 Arkitektura ng Enterprise RAG

### Mga Pangunahing Bahagi ng Enterprise
- **Microsoft Foundry**: Pinamamahalaang enterprise AI platform na may seguridad at pagsunod sa mga regulasyon
- **Mga naka-version na agent**: Iniuugnay ng deklaratibong depinisyon ng Foundry agent ang File Search sa vector store ng kasalukuyang pagtakbo
- **Pamamahala ng Vector Store**: Pag-i-index at pagkuha ng mga dokumentong pang-enterprise
- **Pagsasama ng Pagkakakilanlan**: Pagpapatotoo gamit ang Microsoft Entra ID at kontrol sa pag-access batay sa mga tungkulin

### Mga Benepisyo ng .NET para sa Enterprise
- **Kaligtasan ng Uri**: Pagpapatunay sa oras ng pag-compile para sa mga pagpapatakbo ng RAG at istruktura ng data
- **Asynchronous na Pagganap**: Hindi nagba-block na pagproseso ng dokumento at mga pagpapatakbo ng paghahanap
- **Pamamahala ng Memorya**: Mahusay na paggamit ng mga resource para sa malalaking koleksiyon ng dokumento
- **Mga Padron ng Integrasyon**: Katutubong integrasyon sa serbisyo ng Azure gamit ang dependency injection

## 🏗️ Teknikal na Arkitektura

### Enterprise RAG Pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Mga Pangunahing .NET Component
- **Azure.AI.Projects**: Gumawa ng naka-version na agent at kunin ang mga client para sa file, vector store at Responses na saklaw ng proyekto.
- **Azure.Identity**: Gamitin ang `AzureCliCredential` pagkatapos ng `az login`.
- **Microsoft Agent Framework**: Iangkop ang Responses client na nakatali sa bersyon sa isang `AIAgent` at itanong ang tanong sa isang `AgentSession`.

## 🔧 Mga Feature at Benepisyo para sa Enterprise

Inilalarawan ng mga seksyon tungkol sa seguridad, pag-scale at deployment ang mga konsiderasyon sa pagpapalawak ng halimbawang ito, hindi ang mga kontrol na ipinatutupad ng demo.

### Seguridad at Pagsunod sa mga Regulasyon
- **Integrasyon sa Microsoft Entra ID**: Pamamahala ng pagkakakilanlan at pagpapatotoo para sa enterprise
- **Pag-access Batay sa mga Tungkulin**: Mga pahintulot na may detalyadong kontrol para sa pag-access at mga pagpapatakbo sa dokumento
- **Proteksiyon ng Data**: Pag-encrypt ng mga sensitibong dokumento habang nakaimbak at ipinapadala
- **Pag-log ng Audit**: Komprehensibong pagsubaybay sa aktibidad para sa mga kinakailangan sa pagsunod

### Pagganap at Kakayahang Mag-scale
- **Connection Pooling**: Mahusay na pamamahala ng koneksiyon sa mga serbisyo ng Azure
- **Asynchronous na Pagproseso**: Mga operasyong hindi nagba-block para sa mga sitwasyong nangangailangan ng mataas na throughput
- **Mga Estratehiya sa Caching**: Matalinong pag-cache para sa mga dokumentong madalas ma-access
- **Load Balancing**: Ipinamahaging pagproseso para sa mga deployment na malakihan

### Pamamahala at Pagsubaybay
- **Mga Pagsusuri sa Kalusugan**: Nakapaloob na pagsubaybay para sa mga bahagi ng RAG system
- **Mga Sukatan ng Pagganap**: Detalyadong analytics sa kalidad ng paghahanap at mga oras ng pagtugon
- **Pangangasiwa ng Error**: Komprehensibong pamamahala ng mga exception gamit ang mga patakaran sa muling pagsubok
- **Pamamahala ng Configuration**: Mga setting na partikular sa kapaligiran at may pagpapatunay

## ⚙️ Mga Kinakailangan at Setup

Patakbuhin mula sa `05-agentic-rag/code_samples` upang maresolba ang `document.md`. Gumamit ng C# (.NET Interactive) kernel para sa notebook. Minamarkahan ng mga naka-pin na SDK package bilang experimental ang ilang uri ng Responses at tool; hayagang pinapahintulutan ng mga halimbawa ang mga diagnostic na iyon.

**Kapaligiran sa Pag-develop:**
- .NET 10 SDK o mas bago
- Visual Studio na sumusuporta sa .NET 10 o VS Code na may C# extension
- Azure subscription na may access sa Microsoft Foundry

**Mga Kinakailangang NuGet Package:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Kapaligiran at mga pahintulot:** Mag-sign in gamit ang `az login`. Kailangang may tungkuling **Foundry User** ang iyong pagkakakilanlan sa proyekto upang makagawa ng bersyon ng agent at magamit ang File Search. Sundin ang [Pag-setup ng Kurso](../../00-course-setup/README.md) upang tiyakin ang access sa proyekto. Itakda ang mga shell variable na ito o ilagay ang mga ito sa isang hindi sinusubaybayang `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Kailangang suportahan ng deployment ang Responses at File Search. Ang app ay nag-a-upload lamang ng ibinigay na `document.md`, naghihintay na matapos ang pag-i-index, at saka nagtatanong sa bersyong ginawa nito. Sinusubukan nitong tanggalin ang bersyong iyon, ang vector store at ang na-upload na file sa `finally`. Kung maputol ang pagpapatakbo, tingnan kung may mga naiwan sa proyekto.

## 📊 Mga Padron ng Enterprise RAG

### Mga Padron sa Pamamahala ng Dokumento
- **Maramihang Pag-upload**: Mahusay na pagproseso ng malalaking koleksiyon ng dokumento
- **Mga Paunti-unting Update**: Pagdaragdag at pagbabago ng mga dokumento nang real-time
- **Kontrol sa Bersyon**: Pagbe-bersyon ng dokumento at pagsubaybay sa mga pagbabago
- **Pamamahala ng Metadata**: Mayamang mga katangian at taksonomiya ng dokumento

### Mga Padron sa Paghahanap at Pagkuha
- **Hybrid na Paghahanap**: Pagsasama ng semantikong paghahanap at paghahanap ng keyword para sa pinakamainam na resulta
- **Faceted na Paghahanap**: Pag-filter at pagkakategorya sa maraming dimensiyon
- **Pag-aayos ng Kaugnayan**: Mga custom na algorithm sa pagmamarka para sa mga pangangailangang partikular sa domain
- **Pagraranggo ng Resulta**: Advanced na pagraranggo na isinama sa lohika ng negosyo

### Mga Padron sa Seguridad
- **Seguridad sa Antas ng Dokumento**: Detalyadong kontrol sa pag-access para sa bawat dokumento
- **Pag-uuri ng Data**: Awtomatikong paglalagay ng label at proteksiyon batay sa pagiging sensitibo
- **Mga Tala ng Audit**: Komprehensibong pag-log ng lahat ng pagpapatakbo ng RAG
- **Proteksiyon sa Privacy**: Mga kakayahan sa pagtukoy at pagtatago ng PII

## 🔒 Mga Feature sa Seguridad para sa Enterprise

### Pagpapatotoo at Pagpapahintulot
`AIProjectClient` ay gumagamit ng iyong pagkakakilanlan sa Azure CLI. Ang mga pagtatalaga ng tungkulin sa proyekto, hindi ang mga tagubilin sa prompt, ang kumokontrol kung sino ang maaaring gumawa ng mga agent o magbasa ng mga na-upload na file.

### Proteksiyon ng Data
- **Pag-encrypt**: End-to-end na pag-encrypt para sa mga dokumento at index ng paghahanap
- **Mga Kontrol sa Pag-access**: Integrasyon sa Microsoft Entra ID para sa mga pahintulot ng user at grupo
- **Lokasyon ng Data**: Mga kontrol sa heograpikong lokasyon ng data para sa pagsunod sa mga regulasyon
- **Backup at Pagbawi**: Mga kakayahan sa awtomatikong pag-backup at pagbawi mula sa sakuna

## 📈 Pag-optimize ng Pagganap

### Mga Padron sa Asynchronous na Pagproseso
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Pamamahala ng Memorya
- **Pagproseso sa Streaming**: Pangasiwaan ang malalaking dokumento nang walang problema sa memorya
- **Resource Pooling**: Mahusay na muling paggamit ng mga resource na magastos
- **Garbage Collection**: Mga padron sa paglalaan ng memoryang na-optimize
- **Pamamahala ng Koneksiyon**: Wastong siklo ng buhay ng koneksiyon sa serbisyo ng Azure

### Mga Estratehiya sa Caching
- **Pag-cache ng Query**: I-cache ang mga paghahanap na madalas isagawa
- **Pag-cache ng Dokumento**: Pag-cache sa memorya para sa mga dokumentong madalas gamitin
- **Pag-cache ng Index**: Na-optimize na pag-cache ng vector index
- **Pag-cache ng Resulta**: Matalinong pag-cache ng mga nabuong tugon

## 📊 Mga Gamit ng Enterprise

### Pamamahala ng Kaalaman
- **Corporate Wiki**: Matalinong paghahanap sa mga base ng kaalaman ng kumpanya
- **Mga Patakaran at Pamamaraan**: Awtomatikong gabay sa pagsunod at mga pamamaraan
- **Mga Materyal sa Pagsasanay**: Matalinong tulong sa pagkatuto at pag-unlad
- **Mga Database ng Pananaliksik**: Mga sistema para sa pagsusuri ng mga akademiko at pananaliksik na papel

### Suporta sa Customer
- **Base ng Kaalaman para sa Suporta**: Mga awtomatikong tugon sa serbisyo sa customer
- **Dokumentasyon ng Produkto**: Matalinong pagkuha ng impormasyon tungkol sa produkto
- **Mga Gabay sa Pag-troubleshoot**: Kontekstuwal na tulong sa paglutas ng problema
- **Mga FAQ System**: Dinamikong pagbuo ng FAQ mula sa mga koleksiyon ng dokumento

### Pagsunod sa mga Regulasyon
- **Pagsusuri ng Legal na Dokumento**: Katalinuhan para sa mga kontrata at legal na dokumento
- **Pagsubaybay sa Pagsunod**: Awtomatikong pagsusuri sa pagsunod sa mga regulasyon
- **Pagtatasa ng Panganib**: Pagsusuri at pag-uulat ng panganib batay sa dokumento
- **Suporta sa Audit**: Matalinong pagtuklas ng dokumento para sa mga audit

## 🚀 Deployment sa Produksyon

### Pagsubaybay at Observability
- **Application Insights**: Detalyadong telemetry at pagsubaybay sa pagganap
- **Mga Custom na Sukatan**: Pagsubaybay at pag-aalerto sa mga KPI na partikular sa negosyo
- **Ipinamahaging Pagsubaybay**: Pagsubaybay sa mga kahilingan mula simula hanggang katapusan sa iba’t ibang serbisyo
- **Mga Health Dashboard**: Pagpapakita ng kalusugan at pagganap ng system nang real-time

### Kakayahang Mag-scale at Pagiging Maaasahan
- **Awtomatikong Pag-scale**: Awtomatikong pag-scale batay sa load at mga sukatan ng pagganap
- **Mataas na Availability**: Deployment sa maraming rehiyon na may mga kakayahan sa failover
- **Pagsubok ng Load**: Pagpapatunay ng pagganap sa ilalim ng mga kondisyon ng load para sa enterprise
- **Pagbawi mula sa Sakuna**: Mga awtomatikong pamamaraan sa pag-backup at pagbawi

Handa ka na bang bumuo ng mga RAG system na pang-enterprise at kayang humawak ng mga sensitibong dokumento sa malaking saklaw? Magdisenyo tayo ng mga matatalinong sistema ng kaalaman para sa enterprise! 🏢📖✨

## Pagpapatupad ng Code

[Edisyon ng Notebook](./05-dotnet-agent-framework.ipynb) · [App na batay sa mga file](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Upang patakbuhin ang halimbawa:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

O gamitin nang direkta ang `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Ipinakikita ng code ang:

1. **Pag-install ng Package**: Pag-install ng mga kinakailangang NuGet package para sa Azure AI Agents
2. **Pag-configure ng Kapaligiran**: Pag-load ng endpoint at mga setting ng modelo ng Microsoft Foundry
3. **Pag-upload ng Dokumento**: Pag-upload ng dokumento para sa pagproseso ng RAG
4. **Paglikha ng Vector Store**: Paglikha ng vector store para sa semantikong paghahanap
5. **Pag-configure ng Agent**: Pag-set up ng AI agent na may mga kakayahan sa paghahanap ng file
6. **Pagpapatakbo ng Query**: Pagpapatakbo ng mga query sa na-upload na dokumento

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->