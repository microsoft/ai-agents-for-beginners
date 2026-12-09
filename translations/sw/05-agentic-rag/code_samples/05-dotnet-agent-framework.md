# 🔍 RAG ya Biashara na Microsoft Foundry (.NET)

## 📋 Malengo ya Kujifunza

Tumia Microsoft Agent Framework na wakala wa Microsoft Foundry wenye toleo ili kujibu swali kuhusu bima ya usafiri kutoka kwa `document.md` iliyotolewa.

- Pakia hati na usubiri imalize kuorodheshwa katika hifadhi ya vekta.
- Mpe wakala zana ya Utafutaji wa Faili iliyowekewa upeo wa hifadhi hiyo.
- Omba jibu lenye marejeo. Jaribu swali lisilohusiana ili kuona kama wakala anafuata maagizo yake ya kukataa.
- Ondoa faili iliyopakiwa, hifadhi na toleo la wakala baada ya zoezi.

## 🎯 Usanifu wa RAG ya Biashara

### Vipengele Vikuu vya Biashara
- **Microsoft Foundry**: Jukwaa la AI la biashara linalosimamiwa, lenye usalama na uzingatiaji wa kanuni
- **Mawakala wenye matoleo**: Ufafanuzi wa wakala wa Foundry unaotangaza usanidi huunganisha Utafutaji wa Faili na hifadhi ya vekta ya uendeshaji huu
- **Usimamizi wa Hifadhi ya Vekta**: Uorodheshaji na urejeshaji wa hati wa kiwango cha biashara
- **Ujumuishaji wa Utambulisho**: Uthibitishaji wa Microsoft Entra ID na udhibiti wa ufikiaji unaotegemea majukumu

### Manufaa ya Biashara ya .NET
- **Usalama wa Aina**: Uthibitishaji wakati wa kukusanya msimbo kwa shughuli za RAG na miundo ya data
- **Utendaji wa Asinkroni**: Uchakataji wa hati na shughuli za utafutaji zisizozuia utekelezaji
- **Usimamizi wa Kumbukumbu**: Matumizi bora ya rasilimali kwa makusanyo makubwa ya hati
- **Miundo ya Ujumuishaji**: Ujumuishaji asilia wa huduma za Azure kwa kutumia uingizaji wa vitegemezi

## 🏗️ Usanifu wa Kiufundi

### Mchakato wa RAG ya Biashara
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Vipengele Vikuu vya .NET
- **Azure.AI.Projects**: Unda wakala wenye toleo na upate wateja wa faili, hifadhi ya vekta na Responses waliofungamanishwa na mradi.
- **Azure.Identity**: Tumia `AzureCliCredential` baada ya `az login`.
- **Microsoft Agent Framework**: Rekebisha mteja wa Responses aliyefungamanishwa na toleo ili awe `AIAgent` na uulize swali katika `AgentSession`.

## 🔧 Vipengele na Manufaa ya Biashara

Sehemu kuhusu usalama, upanuzi na utumiaji zinaeleza mambo ya kuzingatia unapopanua sampuli hii, si vidhibiti vilivyotekelezwa na onyesho.

### Usalama na Uzingatiaji wa Kanuni
- **Ujumuishaji wa Microsoft Entra ID**: Usimamizi wa utambulisho na uthibitishaji wa biashara
- **Ufikiaji Unaotegemea Majukumu**: Ruhusa za kina za ufikiaji na shughuli za hati
- **Ulinzi wa Data**: Usimbaji fiche wa hati nyeti zinapohifadhiwa na zinaposafirishwa
- **Uwekaji wa Kumbukumbu za Ukaguzi**: Ufuatiliaji wa kina wa shughuli kwa mahitaji ya uzingatiaji wa kanuni

### Utendaji na Upanuzi
- **Kukusanya Miunganisho**: Usimamizi bora wa miunganisho ya huduma za Azure
- **Uchakataji Asinkroni**: Shughuli zisizozuia utekelezaji kwa hali zenye upitishaji wa juu
- **Mikakati ya Kuhifadhi Data kwa Muda**: Uhifadhi mahiri wa hati zinazofikiwa mara kwa mara
- **Usawazishaji wa Mzigo**: Uchakataji uliosambazwa kwa matumizi makubwa

### Usimamizi na Ufuatiliaji
- **Ukaguzi wa Hali**: Ufuatiliaji uliojengewa ndani wa vipengele vya mfumo wa RAG
- **Vipimo vya Utendaji**: Uchanganuzi wa kina wa ubora wa utafutaji na muda wa majibu
- **Ushughulikiaji wa Hitilafu**: Usimamizi wa kina wa vighairi wenye sera za kujaribu tena
- **Usimamizi wa Usanidi**: Mipangilio mahususi kwa mazingira yenye uthibitishaji

## ⚙️ Mahitaji ya Awali na Usanidi

Endesha kutoka `05-agentic-rag/code_samples` ili `document.md` iweze kutatuliwa. Tumia kernel ya C# (.NET Interactive) kwa daftari. Vifurushi vya SDK vilivyofungwa kwenye matoleo maalum huweka aina fulani za Responses na zana kuwa za majaribio; mifano imechagua waziwazi kujumuisha uchunguzi huo.

**Mazingira ya Uendelezaji:**
- .NET 10 SDK au toleo jipya zaidi
- Visual Studio yenye usaidizi wa .NET 10 au VS Code yenye kiendelezi cha C#
- Usajili wa Azure wenye ufikiaji wa Microsoft Foundry

**Vifurushi vya NuGet Vinavyohitajika:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Mazingira na ruhusa:** Ingia kwa kutumia `az login`. Utambulisho wako unahitaji jukumu la **Foundry User** kwenye mradi ili kuunda toleo la wakala na kutumia Utafutaji wa Faili. Fuata [Usanidi wa Kozi](../../00-course-setup/README.md) ili kuthibitisha ufikiaji wa mradi. Weka vigeu hivi vya ganda au viweke katika `.env` ambayo haifuatiliwi:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Utumiaji lazima uunge mkono Responses na Utafutaji wa Faili. Programu hupakia tu `document.md` iliyotolewa, husubiri uorodheshaji, kisha huuliza toleo ililoliumba. Inajaribu kufuta toleo hilo, hifadhi ya vekta na faili iliyopakiwa katika `finally`. Ikiwa uendeshaji utakatizwa, kagua mradi kuona kama kuna mabaki.

## 📊 Miundo ya RAG ya Biashara

### Miundo ya Usimamizi wa Hati
- **Upakiaji wa Wingi**: Uchakataji bora wa makusanyo makubwa ya hati
- **Masasisho ya Hatua kwa Hatua**: Uongezaji na urekebishaji wa hati kwa wakati halisi
- **Udhibiti wa Matoleo**: Uwekaji wa matoleo ya hati na ufuatiliaji wa mabadiliko
- **Usimamizi wa Metadata**: Sifa za kina za hati na mfumo wa uainishaji

### Miundo ya Utafutaji na Urejeshaji
- **Utafutaji Mseto**: Kuchanganya utafutaji wa kisemantiki na wa maneno muhimu ili kupata matokeo bora
- **Utafutaji wa Vipengele**: Uchujaji na uainishaji wa pande nyingi
- **Urekebishaji wa Umuhimu**: Algoriti maalum za ukadiriaji kwa mahitaji mahususi ya eneo
- **Upangaji wa Matokeo**: Upangaji wa kina unaojumuisha mantiki ya biashara

### Miundo ya Usalama
- **Usalama wa Kiwango cha Hati**: Udhibiti wa ufikiaji wa kina kwa kila hati
- **Uainishaji wa Data**: Uwekaji wa lebo za usikivu na ulinzi kiotomatiki
- **Rekodi za Ukaguzi**: Uwekaji wa kumbukumbu wa kina wa shughuli zote za RAG
- **Ulinzi wa Faragha**: Uwezo wa kugundua na kuficha taarifa binafsi zinazomtambulisha mtu (PII)

## 🔒 Vipengele vya Usalama wa Biashara

### Uthibitishaji na Uidhinishaji
`AIProjectClient` hutumia utambulisho wako wa Azure CLI. Majukumu yaliyokabidhiwa kwenye mradi, si maagizo katika kidokezo, ndiyo hudhibiti nani anayeweza kuunda mawakala au kusoma faili zilizopakiwa.

### Ulinzi wa Data
- **Usimbaji Fiche**: Usimbaji fiche wa mwisho hadi mwisho kwa hati na faharasa za utafutaji
- **Vidhibiti vya Ufikiaji**: Ujumuishaji na Microsoft Entra ID kwa ruhusa za watumiaji na vikundi
- **Makazi ya Data**: Vidhibiti vya eneo la kijiografia la data kwa uzingatiaji wa kanuni
- **Hifadhi Nakala na Urejeshaji**: Uwezo wa kuhifadhi nakala kiotomatiki na kurejesha mfumo baada ya janga

## 📈 Uboreshaji wa Utendaji

### Miundo ya Uchakataji Asinkroni
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Usimamizi wa Kumbukumbu
- **Uchakataji wa Mtiririko**: Shughulikia hati kubwa bila matatizo ya kumbukumbu
- **Kukusanya Rasilimali**: Matumizi tena bora ya rasilimali zinazogharimu sana
- **Ukusanyaji wa Taka**: Miundo iliyoboreshwa ya ugawaji wa kumbukumbu
- **Usimamizi wa Miunganisho**: Mzunguko sahihi wa maisha ya miunganisho ya huduma za Azure

### Mikakati ya Kuhifadhi Data kwa Muda
- **Kuhifadhi Maswali kwa Muda**: Hifadhi utafutaji unaotekelezwa mara kwa mara
- **Kuhifadhi Hati kwa Muda**: Kuhifadhi hati zinazotumika sana kwenye kumbukumbu
- **Kuhifadhi Faharasa kwa Muda**: Uhifadhi ulioboreshwa wa faharasa ya vekta
- **Kuhifadhi Matokeo kwa Muda**: Uhifadhi mahiri wa majibu yaliyotolewa

## 📊 Matumizi ya RAG ya Biashara

### Usimamizi wa Maarifa
- **Wiki ya Kampuni**: Utafutaji mahiri katika hazina za maarifa za kampuni
- **Sera na Taratibu**: Mwongozo wa kiotomatiki kuhusu uzingatiaji wa kanuni na taratibu
- **Nyenzo za Mafunzo**: Usaidizi mahiri wa kujifunza na kujiendeleza
- **Hifadhidata za Utafiti**: Mifumo ya uchanganuzi wa makala za kitaaluma na za utafiti

### Usaidizi kwa Wateja
- **Hazina ya Maarifa ya Usaidizi**: Majibu ya huduma kwa wateja yanayotolewa kiotomatiki
- **Nyaraka za Bidhaa**: Urejeshaji mahiri wa taarifa za bidhaa
- **Miongozo ya Utatuzi wa Matatizo**: Usaidizi wa kutatua matatizo kulingana na muktadha
- **Mifumo ya Maswali Yanayoulizwa Mara kwa Mara (FAQ)**: Uundaji wa FAQ unaobadilika kutoka kwenye makusanyo ya hati

### Uzingatiaji wa Kanuni
- **Uchambuzi wa Hati za Kisheria**: Uchanganuzi mahiri wa mikataba na hati za kisheria
- **Ufuatiliaji wa Uzingatiaji**: Ukaguzi wa kiotomatiki wa uzingatiaji wa kanuni
- **Tathmini ya Hatari**: Uchambuzi na utoaji wa ripoti za hatari kulingana na hati
- **Usaidizi wa Ukaguzi**: Ugunduzi mahiri wa hati kwa ajili ya ukaguzi

## 🚀 Utumiaji wa Mfumo katika Mazingira ya Uzalishaji

### Ufuatiliaji na Uwezo wa Kuchunguza
- **Application Insights**: Telemetria ya kina na ufuatiliaji wa utendaji
- **Vipimo Maalum**: Ufuatiliaji na tahadhari za viashiria muhimu vya utendaji (KPI) mahususi vya biashara
- **Ufuatiliaji wa Ufuatiliaji Uliosambazwa**: Ufuatiliaji wa maombi kuanzia mwanzo hadi mwisho katika huduma mbalimbali
- **Dashibodi za Hali**: Taswira ya wakati halisi ya hali na utendaji wa mfumo

### Upanuzi na Uaminifu
- **Upanuzi Otomatiki**: Upanuzi wa kiotomatiki kulingana na mzigo na vipimo vya utendaji
- **Upatikanaji wa Juu**: Utumiaji katika maeneo mengi wenye uwezo wa kuhamia mfumo mbadala hitilafu inapotokea
- **Upimaji wa Mzigo**: Uthibitishaji wa utendaji chini ya hali za mzigo wa biashara
- **Urejeshaji Baada ya Janga**: Taratibu za kiotomatiki za kuhifadhi nakala na kurejesha mfumo

Uko tayari kujenga mifumo ya RAG ya kiwango cha biashara inayoweza kushughulikia hati nyeti kwa kiwango kikubwa? Hebu tubuni mifumo mahiri ya maarifa kwa ajili ya biashara! 🏢📖✨

## Utekelezaji wa Msimbo

[Toleo la daftari](./05-dotnet-agent-framework.ipynb) · [Programu inayotegemea faili](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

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

1. **Usakinishaji wa Vifurushi**: Kusakinisha vifurushi vinavyohitajika vya NuGet kwa Azure AI Agents
2. **Usanidi wa Mazingira**: Kupakia mipangilio ya sehemu ya mwisho ya Microsoft Foundry na modeli
3. **Upakiaji wa Hati**: Kupakia hati kwa ajili ya uchakataji wa RAG
4. **Uundaji wa Hifadhi ya Vekta**: Kuunda hifadhi ya vekta kwa ajili ya utafutaji wa kisemantiki
5. **Usanidi wa Wakala**: Kusanidi wakala wa AI wenye uwezo wa kutafuta faili
6. **Utekelezaji wa Maswali**: Kuendesha maswali dhidi ya hati iliyopakiwa

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->