# 🔍 Enterprise RAG gamit ang Microsoft Foundry (.NET)

## 📋 Mga Layunin sa Pagkatuto

Gamitin ang Microsoft Agent Framework at isang naka-bersiyong Microsoft Foundry agent upang sagutin ang tanong tungkol sa travel insurance mula sa ibinigay na `document.md`.

- I-upload ang dokumento at hintaying matapos itong ma-index sa isang vector store.
- Bigyan ang agent ng tool na File Search na nakatakda sa store na iyon.
- Humingi ng sagot na may mga sanggunian. Subukan ang isang walang kaugnayang tanong upang makita kung susundin ng agent ang tagubilin nitong tumanggi.
- Alisin ang na-upload na file, store, at bersiyon ng agent pagkatapos ng pagsasanay.

## 🎯 Arkitektura ng Enterprise RAG

### Mga Pangunahing Enterprise Component
- **Microsoft Foundry**: Pinamamahalaang enterprise AI platform na may seguridad at pagsunod sa mga pamantayan
- **Mga agent na may bersiyon**: Iniuugnay ng deklaratibong depinisyon ng Foundry agent ang File Search sa vector store na ginagamit ng run na ito
- **Pamamahala ng Vector Store**: Pag-index at pagkuha ng dokumento na pang-enterprise
- **Pagsasama ng Pagkakakilanlan**: Pagpapatotoo gamit ang Microsoft Entra ID at kontrol sa access na batay sa mga tungkulin

### Mga Benepisyo ng .NET para sa Enterprise
- **Kaligtasan ng Uri**: Pagpapatunay sa oras ng pag-compile para sa mga operasyon ng RAG at istruktura ng data
- **Asynchronous na Pagganap**: Hindi humaharang na pagproseso ng dokumento at mga operasyon sa paghahanap
- **Pamamahala ng Memorya**: Mahusay na paggamit ng mga resource para sa malalaking koleksiyon ng dokumento
- **Mga Pattern ng Integrasyon**: Katutubong integrasyon sa mga serbisyo ng Azure gamit ang dependency injection

## 🏗️ Teknikal na Arkitektura

### Pipeline ng Enterprise RAG
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Mga Pangunahing .NET Component
- **Azure.AI.Projects**: Gumawa ng agent na may bersiyon at kumuha ng mga client para sa file, vector store, at Responses na nakatukoy sa proyekto.
- **Azure.Identity**: Gamitin ang `AzureCliCredential` pagkatapos ng `az login`.
- **Microsoft Agent Framework**: Iangkop ang Responses client na nakatali sa bersiyon bilang isang `AIAgent` at itanong ang tanong sa isang `AgentSession`.

## 🔧 Mga Feature at Benepisyo ng Enterprise

Inilalarawan sa mga seksiyon tungkol sa seguridad, pag-scale, at pag-deploy ang mga konsiderasyon sa pagpapalawak ng halimbawang ito, hindi ang mga kontrol na ipinatutupad ng demo.

### Seguridad at Pagsunod sa mga Pamantayan
- **Integrasyon sa Microsoft Entra ID**: Pamamahala at pagpapatotoo ng pagkakakilanlan para sa enterprise
- **Access na Batay sa mga Tungkulin**: Detalyadong pahintulot para sa pag-access at mga operasyon sa dokumento
- **Proteksiyon ng Data**: Pag-encrypt ng mga sensitibong dokumento habang nakaimbak at inililipat
- **Pag-log ng Audit**: Komprehensibong pagsubaybay sa aktibidad para sa mga kinakailangan sa pagsunod

### Pagganap at Kakayahang Mag-scale
- **Pagpo-pool ng Koneksiyon**: Mahusay na pamamahala ng mga koneksiyon sa serbisyo ng Azure
- **Asynchronous na Pagproseso**: Hindi humaharang na mga operasyon para sa mga sitwasyong nangangailangan ng mataas na throughput
- **Mga Estratehiya sa Caching**: Matalinong pag-cache para sa mga dokumentong madalas ma-access
- **Pagbabalanse ng Load**: Ibinahaging pagproseso para sa mga deployment na malakihan

### Pamamahala at Pagsubaybay
- **Mga Pagsusuri sa Kalusugan**: Built-in na pagsubaybay para sa mga bahagi ng sistema ng RAG
- **Mga Sukatan ng Pagganap**: Detalyadong analytics tungkol sa kalidad ng paghahanap at oras ng pagtugon
- **Pangangasiwa ng Error**: Komprehensibong pamamahala ng exception gamit ang mga patakaran sa muling pagsubok
- **Pamamahala ng Configuration**: Mga setting na naaayon sa kapaligiran at may pagpapatunay

## ⚙️ Mga Kinakailangan at Pag-setup

Patakbuhin mula sa `05-agentic-rag/code_samples` upang maresolba ang `document.md` ay maresolba. Gumamit ng C# (.NET Interactive) kernel para sa notebook. Itinuturing na eksperimental ng mga naka-pin na SDK package ang ilang uri ng Responses at tool; tahasang pinapahintulutan ng mga halimbawa ang mga diagnostic na iyon.

**Kapaligiran ng Pag-develop:**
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

**Kapaligiran at mga pahintulot:** Mag-sign in gamit ang `az login`. Kailangan ng iyong pagkakakilanlan ang tungkuling **Foundry User** sa proyekto upang makagawa ng bersiyon ng agent at magamit ang File Search. Sundin ang [Pag-setup ng Kurso](../../00-course-setup/README.md) upang matiyak ang access sa proyekto. Itakda ang mga variable ng shell na ito o ilagay ang mga ito sa isang hindi sinusubaybayang `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Dapat suportahan ng deployment ang Responses at File Search. Ang ibinigay na `document.md`lang ang ina-upload ng app, hinihintay nitong makumpleto ang pag-index, at saka itinatanong sa bersiyong ginawa nito. Sinusubukan nitong tanggalin ang bersiyong iyon, ang vector store, at ang na-upload na file sa `finally`. Kung maputol ang isang run, tingnan kung may naiwan sa proyekto.

## 📊 Mga Pattern ng Enterprise RAG

### Mga Pattern sa Pamamahala ng Dokumento
- **Pangmaramihang Pag-upload**: Mahusay na pagproseso ng malalaking koleksiyon ng dokumento
- **Mga Paunti-unting Update**: Pagdaragdag at pagbabago ng mga dokumento nang real-time
- **Kontrol sa Bersiyon**: Pagbbersiyon ng dokumento at pagsubaybay sa mga pagbabago
- **Pamamahala ng Metadata**: Mayamang katangian at taxonomy ng dokumento

### Mga Pattern ng Paghahanap at Pagkuha
- **Hybrid na Paghahanap**: Pagsasama ng semantiko at paghahanap sa keyword para sa pinakamainam na resulta
- **Faceted na Paghahanap**: Pag-filter at pagkakategorya sa maraming dimensiyon
- **Pag-aayos ng Kaugnayan**: Mga custom na algorithm sa pagmamarka para sa mga pangangailangang partikular sa domain
- **Pagraranggo ng Resulta**: Abansadong pagraranggo na isinama sa lohika ng negosyo

### Mga Pattern ng Seguridad
- **Seguridad sa Antas ng Dokumento**: Detalyadong kontrol sa access para sa bawat dokumento
- **Pag-uuri ng Data**: Awtomatikong paglalagay ng label at proteksiyon batay sa pagiging sensitibo
- **Mga Tala ng Audit**: Komprehensibong pag-log ng lahat ng operasyon ng RAG
- **Proteksiyon sa Privacy**: Mga kakayahan sa pagtukoy at pagtatago ng PII

## 🔒 Mga Feature ng Seguridad para sa Enterprise

### Pagpapatotoo at Awtorisasyon
`AIProjectClient` ginagamit ang iyong pagkakakilanlan sa Azure CLI. Mga pagtatalaga ng tungkulin sa proyekto, hindi mga tagubilin sa prompt, ang kumokontrol kung sino ang maaaring gumawa ng mga agent o magbasa ng mga na-upload na file.

### Proteksiyon ng Data
- **Pag-encrypt**: End-to-end na pag-encrypt para sa mga dokumento at indeks ng paghahanap
- **Mga Kontrol sa Access**: Integrasyon sa Microsoft Entra ID para sa mga pahintulot ng user at grupo
- **Lokasyon ng Data**: Mga kontrol sa heograpikong lokasyon ng data para sa pagsunod sa mga pamantayan
- **Pag-backup at Pagbawi**: Mga kakayahan sa awtomatikong pag-backup at pagbawi mula sa sakuna

## 📈 Pag-optimize ng Pagganap

### Mga Pattern ng Asynchronous na Pagproseso
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Pamamahala ng Memorya
- **Pagproseso sa Pamamagitan ng Streaming**: Pangasiwaan ang malalaking dokumento nang walang problema sa memorya
- **Pagpo-pool ng Resource**: Mahusay na muling paggamit ng mga resource na magastos kunin
- **Garbage Collection**: Mga pattern ng paglalaan ng memoryang na-optimize
- **Pamamahala ng Koneksiyon**: Wastong pamamahala sa lifecycle ng koneksiyon sa serbisyo ng Azure

### Mga Estratehiya sa Caching
- **Pag-cache ng Query**: I-cache ang mga paghahanap na madalas isagawa
- **Pag-cache ng Dokumento**: Pag-cache sa memorya para sa mga dokumentong madalas gamitin
- **Pag-cache ng Index**: Na-optimize na pag-cache ng vector index
- **Pag-cache ng Resulta**: Matalinong pag-cache ng mga nabuong tugon

## 📊 Mga Gamit sa Enterprise

### Pamamahala ng Kaalaman
- **Corporate Wiki**: Matalinong paghahanap sa mga knowledge base ng kumpanya
- **Mga Patakaran at Pamamaraan**: Awtomatikong gabay sa pagsunod sa mga pamantayan at pamamaraan
- **Mga Materyal sa Pagsasanay**: Matalinong tulong sa pagkatuto at pag-unlad
- **Mga Database ng Pananaliksik**: Mga sistema para sa pagsusuri ng akademiko at pananaliksik na mga papel

### Suporta sa Customer
- **Knowledge Base ng Suporta**: Mga awtomatikong tugon sa serbisyo sa customer
- **Dokumentasyon ng Produkto**: Matalinong pagkuha ng impormasyon tungkol sa produkto
- **Mga Gabay sa Pag-troubleshoot**: Tulong sa paglutas ng problema batay sa konteksto
- **Mga Sistema ng FAQ**: Dinamikong pagbuo ng FAQ mula sa mga koleksiyon ng dokumento

### Pagsunod sa mga Regulasyon
- **Pagsusuri ng Legal na Dokumento**: Matalinong pagsusuri ng mga kontrata at legal na dokumento
- **Pagsubaybay sa Pagsunod**: Awtomatikong pagsusuri ng pagsunod sa mga regulasyon
- **Pagtatasa ng Panganib**: Pagsusuri at pag-uulat ng panganib batay sa dokumento
- **Suporta sa Audit**: Matalinong pagtuklas ng dokumento para sa mga audit

## 🚀 Pag-deploy sa Production

### Pagsubaybay at Pagmamasid
- **Application Insights**: Detalyadong telemetry at pagsubaybay sa pagganap
- **Mga Custom na Sukatan**: Pagsubaybay at pag-aalerto batay sa mga KPI na partikular sa negosyo
- **Ibinahaging Pagsubaybay**: Pagsubaybay sa mga kahilingan mula simula hanggang dulo sa iba't ibang serbisyo
- **Mga Dashboard ng Kalusugan**: Pagpapakita sa kalusugan at pagganap ng sistema nang real-time

### Kakayahang Mag-scale at Maaasahan
- **Awtomatikong Pag-scale**: Awtomatikong pag-scale batay sa load at mga sukatan ng pagganap
- **Mataas na Availability**: Deployment sa maraming rehiyon na may mga kakayahan sa failover
- **Pagsubok sa Load**: Pagpapatunay ng pagganap sa ilalim ng mga kondisyon ng load para sa enterprise
- **Pagbawi mula sa Sakuna**: Mga awtomatikong pamamaraan ng pag-backup at pagbawi

Handa ka na bang bumuo ng mga sistemang RAG na pang-enterprise at kayang humawak ng mga sensitibong dokumento sa malakihang saklaw? Magdisenyo tayo ng mga matatalinong sistema ng kaalaman para sa enterprise! 🏢📖✨

## Pagpapatupad ng Code

[Edisyon para sa Notebook](./05-dotnet-agent-framework.ipynb) · [App na nakabatay sa file](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Para patakbuhin ang halimbawa:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

O gamitin ang `dotnet run` nang direkta:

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