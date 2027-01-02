# Github MCP Sunucusu Örneği

## Açıklama

Bu demo, Microsoft Reactor tarafından düzenlenen AI Agents Hackathon için oluşturuldu.

Bu araç, bir kullanıcının Github depolarına göre hackathon projeleri önermek için kullanılır.
Bu işlem şu şekilde gerçekleştirilir:

1. **Github Ajanı** - Depoları ve bu depolarla ilgili bilgileri almak için Github MCP Sunucusu'nu kullanır.
2. **Hackathon Ajanı** - Github Ajanı'ndan gelen verileri kullanarak kullanıcının projelerine, kullandığı dillere ve AI Agents hackathon proje kategorilerine göre yaratıcı hackathon proje fikirleri üretir.
3. **Etkinlikler Ajanı** - Hackathon ajanının önerilerine dayanarak AI Agent Hackathon serisinden ilgili etkinlikleri önerir.
## Kodu çalıştırma 

### Bağımlılıkları yükleme

Bu isteğe bağlı Chainlit kullanıcı arayüzü, Chainlit'in yerleşik MCP entegrasyonunu kullanır. Chainlit
2.12.0 sürümü şu anda gerektiriyor `mcp<2`, kursun diğer MCP örnekleri ise şunu kullanıyor
MCP SDK 2.3.0. Bu demoyu kendi sanal ortamında tutun:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Ortam Değişkenleri

Bu demo Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server ve Azure AI Search kullanır.

Bu araçları kullanmak için doğru ortam değişkenlerinin ayarlandığından emin olun:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit Sunucusunu Çalıştırma

MCP sunucusuna bağlanmak için bu demoda sohbet arayüzü olarak Chainlit kullanılır. 

Sunucuyu çalıştırmak için terminalinizde şu komutu kullanın:

```bash
chainlit run app.py -w
```

Bu komut Chainlit sunucunuzu şu adreste başlatmalı `localhost:8000` ve Azure AI Search dizininizi şu içerikle doldurmalıdır `event-descriptions.md` içerik. 

## MCP Sunucusuna Bağlanma

Github MCP Sunucusu'na bağlanmak için "Mesajınızı buraya yazın.." sohbet kutusunun altındaki "fiş" simgesini seçin:

![MCP Bağlantısı](../../../../../translated_images/tr/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Buradan, Github MCP Sunucusu'na bağlanma komutunu eklemek için "Bir MCP'ye bağlan" seçeneğine tıklayabilirsiniz:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" ifadesini kendi Kişisel Erişim Belirtecinizle değiştirin. 

Bağlandıktan sonra (1) bağlantının kurulduğunu doğrulamak için fiş simgesinin yanında görmelisiniz. Görünmüyorsa chainlit sunucusunu şu komutla yeniden başlatmayı deneyin `chainlit run app.py -w`.

## Demoyu Kullanma 

Hackathon projeleri önermek üzere ajan iş akışını başlatmak için şu türde bir mesaj yazabilirsiniz: 

"Github kullanıcısı koreyspace için hackathon projeleri öner"

Yönlendirici Ajan, isteğinizi analiz edecek ve hangi ajan kombinasyonunun (GitHub, Hackathon ve Etkinlikler) sorgunuzu yanıtlamak için en uygun olduğunu belirleyecektir. Ajanlar; GitHub deposu analizi, proje fikirleri geliştirme ve ilgili teknoloji etkinliklerine dayalı kapsamlı öneriler sunmak için birlikte çalışır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->