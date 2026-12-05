# 🎯 Pola Perencanaan & Desain dengan Azure OpenAI (Responses API) (.NET)

## 📋 Tujuan Pembelajaran

Notebook ini menunjukkan pola perencanaan dan desain tingkat perusahaan untuk membangun agen cerdas menggunakan Microsoft Agent Framework di .NET dengan Azure OpenAI (Responses API). Anda akan belajar membuat agen yang dapat menguraikan masalah kompleks, merencanakan solusi multi-langkah, dan mengeksekusi alur kerja canggih dengan fitur enterprise .NET.

## ⚙️ Prasyarat & Pengaturan

**Lingkungan Pengembangan:**
- .NET 9.0 SDK atau versi lebih tinggi
- Visual Studio 2022 atau VS Code dengan ekstensi C#
- Langganan Azure dengan resource Azure OpenAI dan deployment model
- Azure CLI — masuk dengan `az login`

**Dependensi yang Dibutuhkan:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Konfigurasi Lingkungan (.env file):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Menjalankan Kode

Pelajaran ini menyertakan implementasi Aplikasi File Tunggal .NET. Untuk menjalankannya:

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

Implementasi lengkap tersedia di `07-dotnet-agent-framework.cs`, yang menunjukkan:

- Memuat konfigurasi lingkungan dengan DotNetEnv
- Mengonfigurasi client Azure OpenAI dan membuat agen AI menggunakan `GetChatClient().AsAIAgent()`
- Mendefinisikan model data terstruktur (Plan dan TravelPlan) dengan serialisasi JSON
- Membuat agen AI dengan output terstruktur menggunakan skema JSON
- Menjalankan permintaan perencanaan dengan respons type-safe

## Konsep Kunci

### Perencanaan Terstruktur dengan Model Type-Safe

Agen menggunakan kelas C# untuk mendefinisikan struktur output perencanaan:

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

### Skema JSON untuk Output Terstruktur

Agen dikonfigurasi untuk mengembalikan respons yang sesuai dengan skema TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Instruksi Agen Perencana

Perencana menerima instruksi routing melalui `ChatOptions.Instructions` dan menggunakannya untuk menetapkan subtugas ke agen-agen yang tercantum di bawah.

- FlightBooking: Untuk pemesanan penerbangan dan menyediakan informasi penerbangan
- HotelBooking: Untuk pemesanan hotel dan menyediakan informasi hotel
- CarRental: Untuk pemesanan mobil dan menyediakan informasi penyewaan mobil
- ActivitiesBooking: Untuk pemesanan aktivitas dan menyediakan informasi aktivitas
- DestinationInfo: Untuk menyediakan informasi tentang tujuan wisata
- DefaultAgent: Untuk menangani permintaan umum

## Output yang Diharapkan

Saat Anda menjalankan agen dengan permintaan perencanaan perjalanan, agen akan menganalisis permintaan tersebut dan menghasilkan rencana terstruktur dengan penugasan tugas yang sesuai ke agen khusus, diformat sebagai JSON yang sesuai dengan skema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->