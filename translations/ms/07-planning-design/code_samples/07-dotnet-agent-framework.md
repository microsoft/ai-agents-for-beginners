# 🎯 Perancangan & Corak Reka Bentuk dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Objektif Pembelajaran

Buku nota ini menunjukkan corak perancangan dan reka bentuk gred perusahaan untuk membina ejen pintar menggunakan Microsoft Agent Framework dalam .NET dengan Microsoft Foundry (Responses API). Anda akan mempelajari cara mencipta ejen yang boleh menguraikan masalah kompleks, merancang penyelesaian berbilang langkah dan melaksanakan aliran kerja canggih dengan ciri perusahaan .NET.

## ⚙️ Prasyarat & Persediaan

Ejen dalam sampel ini berjalan dalam proses. Ejen memanggil Responses API projek untuk inferens model; ejen tersebut bukan versi ejen berdaftar dalam Foundry. Pakej SDK yang versinya ditetapkan menandakan beberapa jenis Responses dan alat sebagai percubaan; contoh-contoh ini memilih untuk menerima diagnostik tersebut secara jelas.

**Persekitaran Pembangunan:**
- .NET 10 SDK atau lebih tinggi
- Visual Studio dengan sokongan .NET 10 atau VS Code dengan sambungan C#
- Langganan Azure dengan projek Microsoft Foundry dan penggunaan model yang menyokong Responses
- Azure CLI — log masuk dengan `az login`

**Kebergantungan yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurasi Persekitaran (fail .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Menjalankan Kod

Pelajaran ini merangkumi pelaksanaan Aplikasi Fail Tunggal .NET. Untuk menjalankannya:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Atau gunakan perintah dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Pelaksanaan Kod

Pelaksanaan lengkap tersedia dalam `07-dotnet-agent-framework.cs`, yang menunjukkan:

- Memuatkan konfigurasi persekitaran dengan DotNetEnv
- Mengkonfigurasi klien Microsoft Foundry dan mencipta ejen AI menggunakan `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Mentakrifkan model data berstruktur (Plan dan TravelPlan) dengan pensirian JSON
- Mencipta ejen AI dengan output berstruktur menggunakan skema JSON
- Melaksanakan permintaan perancangan dengan respons selamat jenis

## Konsep Utama

### Perancangan Berstruktur dengan Model Selamat Jenis

Ejen menggunakan kelas C# untuk mentakrifkan struktur output perancangan:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### Skema JSON untuk Output Berstruktur

Ejen dikonfigurasikan untuk mengembalikan respons yang sepadan dengan skema TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Arahan Ejen Perancangan

Perancang menerima arahan penghalaannya melalui `ChatOptions.Instructions` dan menggunakannya untuk menetapkan subtugas kepada ejen yang disenaraikan di bawah.

- FlightBooking: Untuk menempah penerbangan dan memberikan maklumat penerbangan
- HotelBooking: Untuk menempah hotel dan memberikan maklumat hotel
- CarRental: Untuk menempah kereta dan memberikan maklumat penyewaan kereta
- ActivitiesBooking: Untuk menempah aktiviti dan memberikan maklumat aktiviti
- DestinationInfo: Untuk memberikan maklumat tentang destinasi
- DefaultAgent: Untuk mengendalikan permintaan umum

## Output yang Dijangkakan

Apabila anda menjalankan ejen dengan permintaan perancangan perjalanan, ejen akan menganalisis permintaan tersebut dan menjana pelan berstruktur dengan tugasan yang sesuai kepada ejen khusus, diformatkan sebagai JSON yang mematuhi skema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->