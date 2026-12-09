# 🎯 Pola Perencanaan & Desain dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Tujuan Pembelajaran

Notebook ini mendemonstrasikan pola perencanaan dan desain tingkat perusahaan untuk membangun agen cerdas menggunakan Microsoft Agent Framework di .NET dengan Microsoft Foundry (Responses API). Anda akan mempelajari cara membuat agen yang dapat menguraikan masalah kompleks, merencanakan solusi multi-langkah, dan menjalankan alur kerja canggih dengan fitur perusahaan .NET.

## ⚙️ Prasyarat & Penyiapan

Agen dalam sampel ini berjalan dalam proses. Agen memanggil Responses API proyek untuk inferensi model; agen ini bukan versi agen terdaftar di Foundry. Paket SDK yang dipatok menandai beberapa jenis Responses dan alat sebagai eksperimental; contoh-contohnya secara eksplisit memilih untuk menerima diagnostik tersebut.

**Lingkungan Pengembangan:**
- .NET 10 SDK atau yang lebih tinggi
- Visual Studio dengan dukungan .NET 10 atau VS Code dengan ekstensi C#
- Langganan Azure dengan proyek Microsoft Foundry dan deployment model yang mendukung Responses
- Azure CLI — masuk dengan `az login`

**Dependensi yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurasi Lingkungan (file .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Menjalankan Kode

Pelajaran ini menyertakan implementasi .NET Single File App. Untuk menjalankannya:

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

## Implementasi Kode

Implementasi lengkap tersedia di `07-dotnet-agent-framework.cs`, yang mendemonstrasikan:

- Memuat konfigurasi lingkungan dengan DotNetEnv
- Mengonfigurasi klien Microsoft Foundry dan membuat agen AI menggunakan `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Mendefinisikan model data terstruktur (Plan dan TravelPlan) dengan serialisasi JSON
- Membuat agen AI dengan keluaran terstruktur menggunakan skema JSON
- Menjalankan permintaan perencanaan dengan respons yang aman terhadap tipe

## Konsep Utama

### Perencanaan Terstruktur dengan Model Aman terhadap Tipe

Agen menggunakan kelas C# untuk menentukan struktur keluaran perencanaan:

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

### Skema JSON untuk Keluaran Terstruktur

Agen dikonfigurasi untuk mengembalikan respons yang sesuai dengan skema TravelPlan:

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

### Instruksi Agen Perencana

Perencana menerima instruksi peruteannya melalui `ChatOptions.Instructions` dan menggunakannya untuk menetapkan subtugas kepada agen-agen yang tercantum di bawah.

- FlightBooking: Untuk memesan penerbangan dan memberikan informasi penerbangan
- HotelBooking: Untuk memesan hotel dan memberikan informasi hotel
- CarRental: Untuk memesan mobil dan memberikan informasi penyewaan mobil
- ActivitiesBooking: Untuk memesan aktivitas dan memberikan informasi aktivitas
- DestinationInfo: Untuk memberikan informasi tentang destinasi
- DefaultAgent: Untuk menangani permintaan umum

## Keluaran yang Diharapkan

Saat Anda menjalankan agen dengan permintaan perencanaan perjalanan, agen akan menganalisis permintaan tersebut dan menghasilkan rencana terstruktur dengan penetapan tugas yang sesuai kepada agen khusus, yang diformat sebagai JSON sesuai dengan skema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->