# GitHub MCP Sunucusu Örneği

## Açıklama

Bu demo, Microsoft Reactor tarafından düzenlenen AI Agents Hackathon için oluşturuldu.

Bu araçlar, kullanıcının GitHub depolarına göre hackathon projeleri önermek için kullanılır.
Bu işlem şu şekilde gerçekleştirilir:

1. **GitHub Agent** - Depoları ve bu depolarla ilgili bilgileri almak için GitHub MCP Sunucusunu kullanır.
2. **Hackathon Agent** - GitHub Agent'tan aldığı verileri kullanarak projelere, kullanıcının kullandığı dillere ve AI Agents hackathon'unun proje kategorilerine dayalı yaratıcı hackathon proje fikirleri üretir.
3. **Events Agent** - Hackathon Agent'ın önerisine dayanarak etkinlik agent'ı, AI Agent Hackathon serisinden ilgili etkinlikleri önerir.
## Kodu çalıştırma 

### Bağımlılıkları yükleme

Bu isteğe bağlı Chainlit arayüzü, Chainlit'in yerleşik MCP entegrasyonunu kullanır. Chainlit
2.12.0 şu anda `mcp<2` gerektirirken kurstaki diğer MCP örnekleri
MCP SDK 2.3.0 kullanır. Bu demoyu ayrı bir sanal ortamda tutun:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Ortam Değişkenleri

Bu demo, Microsoft Agent Framework, Azure OpenAI Service, GitHub MCP Sunucusu ve Azure AI Search kullanır.

Bu araçları kullanmak için uygun ortam değişkenlerini ayarladığınızdan emin olun:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit Sunucusunu Çalıştırma

MCP sunucusuna bağlanmak için bu demo, sohbet arayüzü olarak Chainlit kullanır. 

Sunucuyu çalıştırmak için terminalinizde aşağıdaki komutu kullanın:

```bash
chainlit run app.py -w
```

Bu işlem, Chainlit sunucunuzu `localhost:8000` adresinde başlatmalı ve Azure AI Search dizininizi `event-descriptions.md` içeriğiyle doldurmalıdır. 

## MCP Sunucusuna Bağlanma

GitHub MCP Sunucusuna bağlanmak için sohbet kutusunun altındaki "fiş" simgesini seçin:

![MCP Bağlantısı](../../../../../translated_images/tr/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Buradan, GitHub MCP Sunucusuna bağlanma komutunu eklemek için "Bir MCP'ye bağlan"a tıklayabilirsiniz:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" metnini gerçek Kişisel Erişim Belirtecinizle değiştirin. 

Bağlandıktan sonra, bağlantının kurulduğunu doğrulamak için fiş simgesinin yanında (1) görmeniz gerekir. Görmüyorsanız, Chainlit sunucusunu `chainlit run app.py -w` ile yeniden başlatmayı deneyin.

## Demoyu Kullanma 

Hackathon projeleri öneren agent iş akışını başlatmak için şöyle bir mesaj yazabilirsiniz: 

"GitHub kullanıcısı koreyspace için hackathon projeleri öner"

Router Agent isteğinizi analiz eder ve sorgunuzu yanıtlamak için hangi agent bileşiminin (GitHub, Hackathon ve Events) en uygun olduğunu belirler. Agent'lar, GitHub deposu analizi, proje fikirleri geliştirme ve ilgili teknoloji etkinliklerine dayalı kapsamlı öneriler sunmak için birlikte çalışır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->