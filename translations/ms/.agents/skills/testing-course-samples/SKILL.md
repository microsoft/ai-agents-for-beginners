---
name: testing-course-samples
description: Gunakan apabila diminta untuk mengesahkan, menguji, menjalankan ujian
  asap atau menjalankan buku nota dan sampel kod kursus dengan konfigurasi Microsoft
  Foundry / Azure OpenAI yang aktif. Merangkumi persediaan persekitaran (.env, az
  login, pakej), pelaksana scripts/validate-notebooks.ps1, tafsiran keputusan PASS/FAIL
  dan pelajaran yang memerlukan sumber tambahan (Azure AI Search, GitHub MCP, Foundry
  Local, Playwright).
---
# Menguji Sampel Kursus

Sahkan bahawa buku nota pelajaran dan sampel kod berjalan terhadap persekitaran aktif
Microsoft Foundry / Azure OpenAI. Repositori menyediakan runner di
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) yang
melaksanakan setiap buku nota Python tanpa paparan dan mencetak matriks/PASS/FAIL.

## Bila hendak digunakan
- "Sahkan semua buku nota / sampel dengan langganan Azure saya."
- "Uji kursus dengan pantas selepas menaik taraf pakej atau menukar model."
- "Pelajaran yang mana masih lulus / atau gagal secara langsung?"

Jangan **gunakan** ini untuk GitHub Action AI Smoke Test (yang mengesahkan *ejen*
yang dihoskan dan digunakan — lihat [`tests/README.md`](../../../tests/README.md)). Kemahiran ini
menjalankan buku nota secara setempat.

## Prasyarat (semak dahulu)
Sebelum memulakan Python atau memasang kebergantungan, semak runner dan
kandungan setiap buku nota yang ingin anda laksanakan. Gunakan `-List` untuk melihat pratonton pilihan
tanpa memulakan Python. Jangan laksanakan cabang PR yang belum disemak atau klon yang diusik
dalam persekitaran yang mengandungi kelayakan.

1. **Python 3.12+** dengan kebergantungan kursus: `python -m pip install -r requirements.txt`
   serta executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` di akar repo** (salin daripada [`.env.example`](../../../../../.env.example)) dengan sekurang-kurangnya:
   - `AZURE_AI_PROJECT_ENDPOINT` — titik akhir projek Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — deployment yang tidak ditamatkan penggunaannya (cth. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) dan `AZURE_OPENAI_DEPLOYMENT`
     untuk pelajaran yang memanggil Azure OpenAI secara langsung (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** selesai — sampel membuat pengesahan menggunakan `AzureCliCredential` (Entra ID, tanpa kunci).
4. Sahkan bahawa deployment model wujud:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Menjalankan pengesahan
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
Pelaksanaan gagal secara tertutup tanpa `-TrustSelectedNotebooks` dan pilihan
(`-Filter`, `-Only`, atau `-All`). `-All` tidak boleh digabungkan dengan penapis pilihan.
Penapis ialah pemilih kemudahan, bukan sempadan keselamatan; kad bebas yang luas boleh
merangkumi buku nota yang baru ditambahkan. Semak kandungan yang dipilih, bukan nama fail sahaja.

Pengesahan kepercayaan **bukan kotak pasir,**, semakan tandatangan atau jaminan bahawa
buku nota itu selamat. Kod buku nota berjalan dengan keistimewaan pengguna anda dan boleh mengakses
fail yang boleh dibaca (termasuk `.env`)pemboleh ubah persekitaran yang diwarisi, sumber rangkaian
dan kelayakan Azure yang tersedia. Buku nota yang dijejaki atau pepohon Git yang bersih
tidak membuktikan kepercayaan. Runner yang diubah suai secara berniat jahat boleh memintas kawalannya sendiri.
Gunakan runner yang dipercayai dan pengasingan yang dikuatkuasakan secara berasingan, tanpa kelayakan atau
lekapan sensitif jika anda perlu memeriksa atau melaksanakan kod yang benar-benar tidak dipercayai.

Skrip ini menulis salinan yang telah dilaksanakan, log bagi setiap buku nota dan `results.json` kepada
`$env:TEMP\aiab-nbval` serta keluar dengan bilangan kegagalan.

Kegagalan sementara (had kadar HTTP 429 bagi langganan kongsi, gangguan token
`AzureCliCredential` sekali-sekala atau tamat masa) akan dicuba semula secara automatik
(`-Retries`, lalai 2, dengan `-RetryDelaySeconds` jeda beransur, lalai 20). Jika sesuatu
deployment model kerap mengalami ralat 429, semak kuota GlobalStandard
TPM (`az cognitiveservices usage list -l <region>`) — meningkatkan kapasiti satu
deployment tidak membantu apabila kuota *langganan* telah habis digunakan.

## Mentafsir hasil
- `PASS` — buku nota berjalan dari mula hingga akhir tanpa ralat sel.
- `FAIL` — baris `*Error` / `*Exception` pertama dipaparkan; buka fail sepadan
  `log_*.txt` dalam direktori output untuk jejak tindanan penuh.
- Kegagalan satu buku nota dihadkan `-Timeout` (bagi setiap sel), jadi sel
  human-in-the-loop yang tersekat akan dipaparkan sebagai `StdinNotImplementedError` dan bukannya terus tersekat.

## Pelajaran yang memerlukan sumber tambahan (dijangka gagal tanpanya)
| Pelajaran | Keperluan tambahan |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, kunci) — mempunyai laluan sandaran dalam memori |
| 11 MCP / GitHub | pelayan GitHub MCP + PAT |
| 13 memory (cognee) | `cognee` dikonfigurasikan dengan penyedia model |
| 15 browser-use | pelayar Playwright dipasang (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | runtime Foundry Local + model Qwen yang dimuat turun (pada peranti, tanpa awan) |
| `*-dotnet-*` buku nota | kernel .NET Interactive (dikecualikan secara lalai; gunakan `-IncludeDotnet`) |

## Melaporkan hasil
Ringkaskan sebagai jadual PASS/FAIL yang dikumpulkan mengikut pelajaran. Asingkan regresi sebenar
(kod/pepijat konfigurasi yang perlu dibaiki) daripada kekurangan persekitaran (Search tiada/Foundry Local/PAT),
dan nyatakan `log_*.txt` yang gagal bagi setiap kegagalan sebenar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->