# 🔍 RAG ya Biashara kwa kutumia Microsoft Foundry (.NET)

## 📋 Malengo ya Kujifunza

Tumia Microsoft Agent Framework na wakala wa Microsoft Foundry wenye toleo maalum kujibu swali kuhusu bima ya safari kutoka kwenye `document.md`.

- Pakia hati na usubiri imalize kuorodheshwa kwenye hifadhi ya vekta.
- Mpe wakala zana ya File Search inayohusishwa na hifadhi hiyo pekee.
- Omba jibu lenye marejeo. Jaribu kuuliza swali lisilohusiana ili kuona kama wakala atafuata maagizo yake ya kukataa.
- Ondoa faili iliyopakiwa, hifadhi na toleo la wakala baada ya zoezi.

## 🎯 Usanifu wa RAG ya Biashara

### Vipengele Vikuu vya Biashara
- **Microsoft Foundry**: Jukwaa la AI la biashara linalosimamiwa, lenye usalama na uzingatiaji wa kanuni
- **Mawakala wenye matoleo**: Ufafanuzi wa wakala wa Foundry unaotegemea tamko huunganisha File Search na hifadhi ya vekta ya utekelezaji huu
- **Usimamizi wa Hifadhi za Vekta**: Uorodheshaji na urejeshaji wa hati wa kiwango cha biashara
- **Muunganisho wa Utambulisho**: Uthibitishaji wa Microsoft Entra ID na udhibiti wa ufikiaji unaotegemea majukumu

### Faida za .NET kwa Biashara
- **Usalama wa Aina za Data**: Uthibitishaji wakati wa ujenzi wa programu kwa shughuli za RAG na miundo ya data
- **Utendaji wa Asinkroni**: Uchakataji wa hati na shughuli za utafutaji zisizozuia michakato mingine
- **Usimamizi wa Kumbukumbu**: Matumizi bora ya rasilimali kwa makusanyo makubwa ya hati
- **Miundo ya Muunganisho**: Muunganisho asilia wa huduma za Azure kwa kutumia uwekaji wa utegemezi

## 🏗️ Usanifu wa Kiufundi

### Mchakato wa RAG wa Biashara
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Vipengele Vikuu vya .NET
- **Azure.AI.Projects**: Unda wakala mwenye toleo maalum na upate wateja wa faili, hifadhi ya vekta na Responses wanaohusishwa na mradi.
- **Azure.Identity**: Tumia `AzureCliCredential` baada ya `az login`.
- **Microsoft Agent Framework**: Badilisha mteja wa Responses unaohusishwa na toleo kuwa `AIAgent` na uulize swali katika `AgentSession`.

## 🔧 Vipengele na Faida za Biashara

Sehemu kuhusu usalama, upanuzi na uwekaji zinaeleza mambo ya kuzingatia unapopanua mfano huu; si vidhibiti vilivyotekelezwa na onyesho hili.

### Usalama na Uzingatiaji wa Kanuni
- **Muunganisho wa Microsoft Entra ID**: Usimamizi wa utambulisho na uthibitishaji wa biashara
- **Ufikiaji Unaotegemea Majukumu**: Ruhusa za kina za ufikiaji wa hati na shughuli
- **Ulinzi wa Data**: Usimbaji fiche wa hati nyeti wakati wa kuhifadhiwa na zinaposafirishwa
- **Uwekaji wa Kumbukumbu za Ukaguzi**: Ufuatiliaji wa kina wa shughuli kwa ajili ya mahitaji ya uzingatiaji

### Utendaji na Upanuzi
- **Uunganishaji wa Miunganisho**: Usimamizi bora wa miunganisho ya huduma za Azure
- **Uchakataji wa Asinkroni**: Shughuli zisizozuia michakato mingine kwa hali zinazohitaji uchakataji wa kasi ya juu
- **Mikakati ya Kuhifadhi Data kwa Muda**: Uhifadhi mahiri wa hati zinazofikiwa mara kwa mara
- **Usawazishaji wa Mzigo**: Uchakataji unaosambazwa kwa uwekaji wa kiwango kikubwa

### Usimamizi na Ufuatiliaji
- **Ukaguzi wa Afya**: Ufuatiliaji uliojengewa ndani wa vipengele vya mfumo wa RAG
- **Vipimo vya Utendaji**: Uchanganuzi wa kina wa ubora wa utafutaji na muda wa majibu
- **Udhibiti wa Makosa**: Usimamizi wa kina wa vighairi pamoja na sera za kujaribu tena
- **Usimamizi wa Usanidi**: Mipangilio mahususi kwa mazingira pamoja na uthibitishaji

## ⚙️ Mahitaji ya Awali na Usanidi

Endesha kutoka `05-agentic-rag/code_samples` ili `document.md` itatuliwe. Tumia kerneli ya C# (.NET Interactive) kwa daftari la mazoezi. Vifurushi vya SDK vilivyobandikwa kwenye matoleo maalum huashiria baadhi ya aina za Responses na zana kuwa za majaribio; mifano inaruhusu wazi utambuzi huo.

**Mazingira ya Uendelezaji:**
- .NET 10 SDK au toleo la juu zaidi
- Visual Studio yenye usaidizi wa .NET 10 au VS Code yenye kiendelezi cha C# kiendelezi
- Usajili wa Azure wenye ufikiaji wa Microsoft Foundry

**Vifurushi vya NuGet Vinavyohitajika:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Mazingira na ruhusa:** Ingia ukitumia `az login`. Utambulisho wako unahitaji jukumu la **Foundry User** kwenye mradi ili kuunda toleo la wakala na kutumia File Search. Fuata [Usanidi wa Kozi](../../00-course-setup/README.md) ili kuthibitisha ufikiaji wa mradi. Weka vigezo hivi vya shell au viweke kwenye faili ambayo haifuatiliwi na mfumo wa udhibiti wa matoleo `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Usambazaji lazima uunge mkono Responses na File Search. Programu hupakia tu faili iliyotolewa `document.md`, husubiri hadi uorodheshaji ukamilike, kisha hutuma swali kwa toleo ililounda. Inajaribu kufuta toleo hilo, hifadhi ya vekta na faili iliyopakiwa katika `finally`. Ikiwa utekelezaji utakatizwa, kagua mradi kuona kama kuna vitu vilivyosalia.

## 📊 Miundo ya RAG ya Biashara

### Miundo ya Usimamizi wa Hati
- **Upakiaji wa Kundi**: Uchakataji bora wa makusanyo makubwa ya hati
- **Masasisho ya Ziada**: Uongezaji na urekebishaji wa hati kwa wakati halisi
- **Udhibiti wa Matoleo**: Uwekaji wa matoleo ya hati na ufuatiliaji wa mabadiliko
- **Usimamizi wa Metadata**: Sifa nyingi za hati na mfumo wa uainishaji

### Miundo ya Utafutaji na Urejeshaji
- **Utafutaji Mseto**: Kuunganisha utafutaji wa kisemantiki na wa maneno muhimu ili kupata matokeo bora
- **Utafutaji wa Vichujio**: Uchujaji na uainishaji wa vipimo vingi
- **Urekebishaji wa Uhusiano**: Algoriti maalum za ukadiriaji kwa mahitaji mahususi ya kikoa
- **Upangaji wa Matokeo**: Upangaji wa hali ya juu unaounganishwa na mantiki ya biashara

### Miundo ya Usalama
- **Usalama katika Kiwango cha Hati**: Udhibiti wa kina wa ufikiaji kwa kila hati
- **Uainishaji wa Data**: Uwekaji lebo na ulinzi wa kiotomatiki wa kiwango cha usiri
- **Mifuatano ya Ukaguzi**: Uwekaji wa kumbukumbu wa kina wa shughuli zote za RAG
- **Ulinzi wa Faragha**: Uwezo wa kutambua na kuficha taarifa zinazomtambulisha mtu binafsi (PII)

## 🔒 Vipengele vya Usalama wa Biashara

### Uthibitishaji na Uidhinishaji
`AIProjectClient` hutumia utambulisho wako wa Azure CLI. Ugawaji wa majukumu ya mradi, wala si maagizo yaliyo kwenye kidokezo, ndio unaodhibiti nani anaweza kuunda mawakala au kusoma faili zilizopakiwa.

### Ulinzi wa Data
- **Usimbaji Fiche**: Usimbaji fiche wa hati na faharasa za utafutaji kuanzia mwanzo hadi mwisho
- **Vidhibiti vya Ufikiaji**: Muunganisho na Microsoft Entra ID kwa ruhusa za watumiaji na vikundi
- **Mahali Data Inapohifadhiwa**: Vidhibiti vya eneo la kijiografia la data kwa ajili ya uzingatiaji
- **Hifadhi Nakala na Urejeshaji**: Uwezo wa kiotomatiki wa kuhifadhi nakala na kurejesha baada ya janga

## 📈 Uboreshaji wa Utendaji

### Miundo ya Uchakataji wa Asinkroni
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Usimamizi wa Kumbukumbu
- **Uchakataji wa Mtiririko**: Shughulikia hati kubwa bila matatizo ya kumbukumbu
- **Uunganishaji wa Rasilimali**: Matumizi tena bora ya rasilimali zinazotumia gharama kubwa
- **Ukusanyaji wa Taka za Kumbukumbu**: Miundo bora ya ugawaji wa kumbukumbu
- **Usimamizi wa Miunganisho**: Mzunguko sahihi wa maisha wa miunganisho ya huduma za Azure

### Mikakati ya Kuhifadhi Data kwa Muda
- **Uhifadhi wa Maswali**: Hifadhi kwa muda utafutaji unaotekelezwa mara kwa mara
- **Uhifadhi wa Hati**: Uhifadhi wa hati zinazotumika sana kwenye kumbukumbu ya muda
- **Uhifadhi wa Faharasa**: Uhifadhi bora wa faharasa za vekta
- **Uhifadhi wa Matokeo**: Uhifadhi mahiri wa majibu yaliyoundwa

## 📊 Matumizi ya Biashara

### Usimamizi wa Maarifa
- **Wiki ya Kampuni**: Utafutaji mahiri katika hazina za maarifa za kampuni
- **Sera na Taratibu**: Mwongozo wa kiotomatiki kuhusu uzingatiaji na taratibu
- **Nyenzo za Mafunzo**: Usaidizi mahiri wa kujifunza na kujiendeleza
- **Hifadhidata za Utafiti**: Mifumo ya kuchanganua makala za kitaaluma na za utafiti

### Usaidizi kwa Wateja
- **Hazina ya Maarifa ya Usaidizi**: Majibu ya huduma kwa wateja ya kiotomatiki
- **Nyaraka za Bidhaa**: Urejeshaji mahiri wa taarifa za bidhaa
- **Miongozo ya Utatuzi wa Matatizo**: Usaidizi wa kutatua matatizo kulingana na muktadha
- **Mifumo ya Maswali Yanayoulizwa Mara kwa Mara**: Uundaji wa maswali yanayoulizwa mara kwa mara kutoka kwenye makusanyo ya hati

### Uzingatiaji wa Kanuni
- **Uchanganuzi wa Hati za Kisheria**: Uchambuzi mahiri wa mikataba na hati za kisheria
- **Ufuatiliaji wa Uzingatiaji**: Ukaguzi wa kiotomatiki wa uzingatiaji wa kanuni
- **Tathmini ya Hatari**: Uchanganuzi na utoaji wa ripoti za hatari kwa kutumia hati
- **Usaidizi wa Ukaguzi**: Ugunduzi mahiri wa hati kwa ajili ya ukaguzi

## 🚀 Uwekaji wa Mfumo wa Uzalishaji

### Ufuatiliaji na Uangalizi
- **Application Insights**: Data za kina za ufuatiliaji na ufuatiliaji wa utendaji
- **Vipimo Maalum**: Ufuatiliaji na utoaji wa arifa za viashiria muhimu vya utendaji (KPI) mahususi za biashara
- **Ufuatiliaji wa Mifumo Iliyosambazwa**: Ufuatiliaji wa ombi kuanzia mwanzo hadi mwisho katika huduma mbalimbali
- **Dashibodi za Afya**: Taswira ya wakati halisi ya afya na utendaji wa mfumo

### Upanuzi na Uaminifu
- **Upanuzi wa Kiotomatiki**: Upanuzi wa kiotomatiki kulingana na mzigo na vipimo vya utendaji
- **Upatikanaji wa Juu**: Uwekaji katika maeneo mengi pamoja na uwezo wa kuhamia eneo jingine hitilafu inapotokea
- **Majaribio ya Mzigo**: Uthibitishaji wa utendaji katika hali za mzigo wa biashara
- **Urejeshaji Baada ya Janga**: Taratibu za kiotomatiki za kuhifadhi nakala na kurejesha

Uko tayari kuunda mifumo ya RAG ya kiwango cha biashara inayoweza kushughulikia hati nyeti kwa kiwango kikubwa? Hebu tubuni mifumo mahiri ya maarifa kwa ajili ya biashara! 🏢📖✨

## Utekelezaji wa Msimbo

[Toleo la daftari la mazoezi](./05-dotnet-agent-framework.ipynb) · [Programu inayotegemea faili](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Ili kuendesha mfano:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Au tumia `dotnet run` moja kwa moja:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Msimbo unaonyesha:

1. **Usakinishaji wa Vifurushi**: Kusakinisha vifurushi vya NuGet vinavyohitajika kwa Azure AI Agents
2. **Usanidi wa Mazingira**: Kupakia mipangilio ya mwisho wa Microsoft Foundry na modeli
3. **Upakiaji wa Hati**: Kupakia hati kwa ajili ya uchakataji wa RAG
4. **Uundaji wa Hifadhi ya Vekta**: Kuunda hifadhi ya vekta kwa ajili ya utafutaji wa kisemantiki
5. **Usanidi wa Wakala**: Kusanidi wakala wa AI mwenye uwezo wa kutafuta faili
6. **Utekelezaji wa Maswali**: Kuendesha maswali dhidi ya hati iliyopakiwa

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->