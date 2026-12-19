# MCP Sunucusu Entegrasyon Kılavuzu

## Ön Koşullar
- Node.js yüklü olmalı (14 veya üzeri sürüm)
- npm paket yöneticisi
- Gerekli bağımlılıkların yüklü olduğu bir Python ortamı

## Kurulum Adımları

1. **MCP Sunucusu Paketini Yükleyin**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **MCP Sunucusunu Başlatın**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Sunucu başlamalı ve bir bağlantı URL'si göstermelidir.

3. **Bağlantıyı Doğrulayın**
   - Fiş simgesini bulun (🔌) Chainlit arayüzünüzde
   - Bir sayı (1) başarılı bağlantıyı belirtmek için fiş simgesinin yanında görünmelidir
   - Konsolda şu mesaj görünmelidir: "GitHub plugin setup completed successfully" (ve ek durum satırları)

## Sorun Giderme

### Yaygın Sorunlar

1. **Bağlantı Noktası Çakışması**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Çözüm: Bağlantı noktasını şu komutla değiştirin:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Kimlik Doğrulama Sorunları**
   - GitHub kimlik bilgilerinin doğru şekilde yapılandırıldığından emin olun
   - .env dosyasının gerekli belirteçleri içerdiğini kontrol edin
   - GitHub API erişimini doğrulayın

3. **Bağlantı Başarısız**
   - Sunucunun beklenen bağlantı noktasında çalıştığını doğrulayın
   - Güvenlik duvarı ayarlarını kontrol edin
   - Python ortamında gerekli paketlerin bulunduğunu doğrulayın

## Bağlantı Doğrulaması

MCP sunucunuz şu koşullarda doğru şekilde bağlanmış demektir:
1. Konsolda "GitHub plugin setup completed successfully" mesajı görünür
2. Bağlantı günlüklerinde "✓ MCP Connection Status: Active" görünür
3. GitHub komutları sohbet arayüzünde çalışır

## Ortam Değişkenleri

.env dosyanızda bulunması gerekenler:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Bağlantıyı Test Etme

Sohbette şu test mesajını gönderin:
```
Show me the repositories for username: [GitHub Username]
```
Başarılı bir yanıt, depo bilgilerini gösterir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->