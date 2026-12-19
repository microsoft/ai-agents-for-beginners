---
name: testing-course-samples
---
# Menguji Sampel Kursus

Validasi bahwa notebook pelajaran dan sampel kode berjalan dengan
Microsoft Foundry / Azure OpenAI. Repo menyediakan runner di
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) yang
menjalankan setiap notebook Python tanpa antarmuka dan mencetak matriks LULUS/GAGAL.

## Kapan digunakan
- "Validasi semua notebook / sampel terhadap langganan Azure saya."
- "Uji cepat kursus setelah meningkatkan paket atau mengubah model."
- "Pelajaran mana yang masih berhasil / gagal secara langsung?"

Jangan **gunakan** ini untuk GitHub Action AI Smoke Test (yang memvalidasi *yang telah diterapkan*
agen yang dihosting — lihat [`tests/README.md`](../../../tests/README.md)). Skill ini
menjalankan notebook secara lokal.

## Prasyarat (periksa terlebih dahulu)
Sebelum memulai Python atau memasang dependensi, tinjau runner dan
isi setiap notebook yang ingin Anda jalankan. Gunakan `-List` untuk melihat pilihan
tanpa memulai Python. Jangan jalankan cabang PR yang belum ditinjau atau klon yang telah dimodifikasi
di lingkungan yang memiliki kredensial.

1. **Python 3.12+** dengan dependensi kursus: `python -m pip install -r requirements.txt`
   serta executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` di root repo** (salin dari [`.env.example`](../../../../../.env.example)) dengan setidaknya:
   - `AZURE_AI_PROJECT_ENDPOINT` — endpoint proyek Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — deployment yang belum usang (misalnya `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) dan `AZURE_OPENAI_DEPLOYMENT`
     — untuk pelajaran yang memanggil Azure OpenAI secara langsung (Pelajaran 06, 02-azure-openai, serah terima 14/human-loop).
3. **`az login`** selesai — sampel melakukan autentikasi dengan `AzureCliCredential` (Entra ID, tanpa kunci).
4. Verifikasi bahwa deployment model tersedia:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Menjalankan validasi
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
Eksekusi akan langsung gagal tanpa `-TrustSelectedNotebooks` dan pilihan
(`-Filter`, `-Only`, atau `-All`). `-All` tidak dapat digabungkan dengan filter pilihan.
Filter adalah pemilih praktis, bukan batas keamanan; wildcard yang luas dapat
menyertakan notebook yang baru ditambahkan. Tinjau isi yang dipilih, bukan hanya nama file.

Pernyataan pengakuan kepercayaan ini **bukan sandbox**, pemeriksaan tanda tangan, atau jaminan bahwa
kode notebook berjalan dengan hak istimewa pengguna Anda dan dapat mengakses
file yang dapat dibaca (termasuk `.env`), variabel lingkungan yang diwariskan, sumber daya jaringan,
dan kredensial Azure yang tersedia. Notebook yang terlacak atau pohon Git yang bersih
tidak membuktikan kepercayaan. Runner yang dimodifikasi secara berbahaya dapat menghapus pengamannya sendiri.
Gunakan runner tepercaya dan isolasi yang diberlakukan secara terpisah, tanpa kredensial atau
mount sensitif jika Anda perlu memeriksa atau menjalankan kode yang benar-benar tidak tepercaya.

Skrip menulis salinan yang telah dieksekusi, log per notebook, dan `results.json` ke
`$env:TEMP\aiab-nbval` serta keluar dengan jumlah kegagalan sebagai kode keluar.

Kegagalan sementara (batas laju HTTP 429 pada langganan bersama, sesekali terjadi
`AzureCliCredential` gangguan token, atau waktu habis) akan dicoba ulang secara otomatis
(`-Retries`, nilai bawaan 2, dengan `-RetryDelaySeconds` jeda bertambah, nilai bawaan 20). Jika suatu
deployment model sering mengalami 429, periksa GlobalStandard pada langganan
kuota TPM (`az cognitiveservices usage list -l <region>`) — menaikkan kapasitas satu
deployment tidak membantu jika *kuota* langganan telah habis.

## Menafsirkan hasil
- `PASS` — notebook berjalan dari awal hingga akhir tanpa kesalahan sel.
- `FAIL` — baris pertama `*Error` / `*Exception` ditampilkan; buka yang cocok
  `log_*.txt` di direktori keluaran untuk melihat traceback lengkap.
- Kegagalan satu notebook dibatasi oleh `-Timeout` (per sel), sehingga sel
  human-in-the-loop yang macet akan muncul sebagai `StdinNotImplementedError` alih-alih terus berjalan tanpa henti.

## Pelajaran yang memerlukan sumber daya tambahan (diperkirakan gagal tanpa sumber daya tersebut)
| Pelajaran | Persyaratan tambahan |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, kunci) — memiliki jalur fallback dalam memori |
| 11 MCP / GitHub | server GitHub MCP + PAT |
| 13 memory (cognee) | `cognee` dikonfigurasi dengan penyedia model |
| 15 browser-use | browser Playwright terpasang (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | runtime Foundry Local + model Qwen yang diunduh (di perangkat, tanpa cloud) |
| `*-dotnet-*` notebook | kernel .NET Interactive (dikecualikan secara bawaan; gunakan `-IncludeDotnet`) |

## Melaporkan hasil
Rangkum dalam tabel LULUS/GAGAL yang dikelompokkan berdasarkan pelajaran. Pisahkan regresi yang sebenarnya
(kode/bug konfigurasi yang perlu diperbaiki) dari kekurangan lingkungan (Search yang tidak tersedia/Foundry Local/PAT),
dan cantumkan yang gagal `log_*.txt` untuk setiap kegagalan yang sebenarnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->