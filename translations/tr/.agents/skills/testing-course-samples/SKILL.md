---
name: testing-course-samples
---
# Kurs Örneklerini Test Etme

Ders not defterlerinin ve kod örneklerinin canlı bir
Microsoft Foundry / Azure OpenAI kurulumuna karşı çalıştığını doğrulayın. Depoda şu konumda bir çalıştırıcı bulunur:
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ve bu
her Python not defterini arayüzsüz biçimde çalıştırır ve bir PASS/FAIL matrisi yazdırır.

## Ne zaman kullanılır
- "Tüm not defterlerini / örneklerini Azure aboneliğimde doğrula."
- "Paketleri yükselttikten veya modelleri değiştirdikten sonra kursu hızlıca test et."
- "Hangi dersler canlı ortamda hâlâ başarılı oluyor, / hangileri başarısız?"

Bunu **kullanmayın** AI Smoke Test GitHub Action için; bu eylem (dağıtılmış *barındırılan*
aracıları doğrular — bkz. [`tests/README.md`](../../../tests/README.md)). Bu beceri
not defterlerini yerel olarak çalıştırır.

## Önkoşullar (önce kontrol edin)
Python'ı başlatmadan veya bağımlılıkları yüklemeden önce çalıştırıcıyı ve
çalıştırmayı planladığınız her not defterinin içeriğini inceleyin. Seçimi önizlemek için `-List` şunu kullanın
Python'ı başlatmadan. İncelenmemiş PR dallarını veya değiştirilmiş klonları
kimlik bilgileri içeren bir ortamda çalıştırmayın.

1. **Python 3.12+** kurs bağımlılıklarıyla: `python -m pip install -r requirements.txt`
   ve çalıştırıcıyla: `python -m pip install nbconvert ipykernel`.
2. **`.env` depo kök dizininde** (şuradan kopyalayın [`.env.example`](../../../../../.env.example)) en az şunlarla:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry proje uç noktası
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — kullanımdan kaldırılmamış bir dağıtım (ör. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) ve `AZURE_OPENAI_DEPLOYMENT`
     doğrudan Azure OpenAI'yi çağıran dersler için (Ders 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** tamamlandı — örnekler şu yöntemle kimlik doğrular: `AzureCliCredential` (Entra ID, anahtarsız).
4. Model dağıtımının mevcut olduğunu doğrulayın:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Doğrulamayı çalıştırma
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
şu öğe `-TrustSelectedNotebooks` ve bir seçim olmadan çalıştırma güvenli biçimde başarısız olur
(`-Filter`, `-Only`ya da `-All`). `-All` seçim filtreleriyle birleştirilemez.
Filtreler kolaylık sağlayan seçicilerdir, güvenlik sınırları değildir; geniş joker karakterler
yeni eklenen not defterlerini içerebilir. Yalnızca dosya adlarını değil, seçilen içeriği inceleyin.

Güven onayı **bir yalıtım ortamı değildir**, imza denetimi veya
bir not defterinin güvenli olduğuna dair garanti. Not defteri kodu kullanıcı ayrıcalıklarınızla çalışır ve şunlara erişebilir:
okunabilir dosyalar (dahil olmak üzere `.env`)devralınan ortam değişkenleri, ağ
kaynakları ve kullanılabilir Azure kimlik bilgileri. İzlenen bir not defteri ya da temiz bir Git ağacı
güveni kanıtlamaz. Kötü amaçlı olarak değiştirilmiş bir çalıştırıcı kendi güvenlik denetimini kaldırabilir.
gerçekten güvenilmeyen kodu incelemeniz veya çalıştırmanız gerekiyorsa kimlik bilgileri ya da
hassas bağlamalar olmadan, güvenilir bir çalıştırıcı ve ayrıca zorunlu kılınan yalıtım kullanın.

Betik, çalıştırılmış kopyaları, not defteri başına günlükleri ve `results.json` şuraya yazar
`$env:TEMP\aiab-nbval` ve hata sayısıyla çıkar.

Geçici hatalar (paylaşılan abonelikte HTTP 429 hız sınırı, ara sıra görülen bir
`AzureCliCredential` belirteç sorunu veya zaman aşımı) otomatik olarak yeniden denenir
(`-Retries`varsayılan 2 kez; şu süreyle `-RetryDelaySeconds` üstel bekleme, varsayılan 20). Eğer bir
model dağıtımı sık sık 429 hatası veriyorsa aboneliğin GlobalStandard
TPM kotasını (`az cognitiveservices usage list -l <region>`) — tek bir
dağıtımın kapasitesini artırmak, aboneliğin *kota* süresi dolmuşsa yardımcı olmaz.

## Sonuçları yorumlama
- `PASS` — not defteri baştan sona hücre hatası olmadan çalıştı.
- `FAIL` — ilk `*Error` / `*Exception` satır gösterilir; tam yığın izlemesi için çıktı dizinindeki eşleşen
  `log_*.txt` dosyasını açın.
- Tek bir not defterinin hatası, hücre başına `-Timeout` (sınırıyla)sınırlanır; böylece takılan bir
  human-in-the-loop hücresi takılmak yerine `StdinNotImplementedError` olarak görünür.

## Ek kaynak gerektiren dersler (bu kaynaklar olmadan başarısız olması beklenenler)
| Ders | Ek gereksinim |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`anahtarıyla) — bellek içi yedek yol bulunur |
| 11 MCP / GitHub | GitHub MCP sunucusu + PAT |
| 13 memory (cognee) | `cognee` bir model sağlayıcısıyla yapılandırılmış |
| 15 browser-use | Playwright tarayıcıları yüklenmiş (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local çalışma zamanı + indirilmiş bir Qwen modeli (cihaz üzerinde, bulut yok) |
| `*-dotnet-*` not defterleri | .NET Interactive kernel (varsayılan olarak hariç tutulur; şunu kullanın: `-IncludeDotnet`) |

## Raporlama
PASS/derse göre gruplanmış bir FAIL tablosu olarak özetleyin. Gerçek regresyonları ayrı tutun
(kod/düzeltilmesi gereken yapılandırma hatalarından) ortam eksikliklerinden (Search eksikliği/Foundry Local/PAT),
ve başarısız olan `log_*.txt` her gerçek hata için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->