---
name: microsoft-docs
---
# Microsoft Docs

Microsoft teknoloji ekosistemi için araştırma becerisi. learn.microsoft.com ve bunun dışında yer alan belgeleri kapsar (VS Code, GitHub, Aspire, Agent Framework depoları).

---

## Varsayılan: Microsoft Learn MCP

Şunlar için bu araçları kullanın **learn.microsoft.com'daki her şey** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows ve daha fazlası. Microsoft belgeleriyle ilgili sorguların büyük çoğunluğu için birincil araçtır.

| Araç | Amaç |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com'da arama yapın — kavramlar, kılavuzlar, öğreticiler, yapılandırma |
| `microsoft_code_sample_search` | Learn belgelerindeki çalışan kod parçacıklarını bulun. Şunu iletin `language` (`python`, `csharp`, vb.) en iyi sonuçlar için |
| `microsoft_docs_fetch` | Belirli bir URL'nin tam sayfa içeriğini alın (arama alıntıları yeterli olmadığında) |

Şunu kullanın `microsoft_docs_fetch` arama yaptıktan sonra tam öğreticilere, tüm yapılandırma seçeneklerine ihtiyaç duyduğunuzda veya arama alıntıları kesildiğinde.

---

## İstisnalar: Diğer Araçları Ne Zaman Kullanmalı

Aşağıdaki kategoriler **dışında yer alır** learn.microsoft.com. Bunun yerine belirtilen aracı kullanın.

### Aspire — Aspire MCP Server'ı kullanın (tercih edilen) veya Context7

Aspire belgeleri şurada yer alır: **aspire.dev**, Learn'de değil. En iyi araç, Aspire CLI sürümünüze bağlıdır:

**CLI 13.2+** (önerilen) — Aspire MCP sunucusu yerleşik belge arama araçları içerir:

| MCP Aracı | Açıklama |
|----------|-------------|
| `list_docs` | aspire.dev'deki tüm kullanılabilir belgeleri listeler |
| `search_docs` | aspire.dev içeriğinde ağırlıklı sözcüksel arama yapar |
| `get_doc` | slug'a göre belirli bir belgeyi getirir |

Bunlar Aspire CLI 13.2 ile birlikte gelir ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Güncellemek için: `aspire update --self --channel daily`.

**CLI 13.1** — MCP sunucusu entegrasyon araması sağlar (`list_integrations`, `get_integration_docs`) ancak **belge araması sağlamaz** Context7'ye başvurun:

| Kitaplık Kimliği | Kullanım amacı |
|---|---|
| `/microsoft/aspire.dev` | Birincil — kılavuzlar, entegrasyonlar, CLI başvurusu, dağıtım |
| `/microsoft/aspire` | Çalışma zamanı kaynak kodu — API iç işleyişi, uygulama ayrıntıları |
| `/communitytoolkit/aspire` | Topluluk entegrasyonları — Go, Java, Node.js, Ollama |

### VS Code — Context7'yi kullanın

VS Code belgeleri şurada yer alır: **code.visualstudio.com**, Learn'de değil.

| Kitaplık Kimliği | Kullanım amacı |
|---|---|
| `/websites/code_visualstudio` | Kullanıcı belgeleri — ayarlar, özellikler, hata ayıklama, uzak geliştirme |
| `/websites/code_visualstudio_api` | Uzantı API'si — webview'ler, TreeView'lar, komutlar, katkı noktaları |

### GitHub — Context7'yi kullanın

GitHub belgeleri şurada yer alır: **docs.github.com** ve **cli.github.com**.

| Kitaplık Kimliği | Kullanım amacı |
|---|---|
| `/websites/github_en` | Actions, API, depolar, güvenlik, yönetim, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) komutlar ve bayraklar |

### Agent Framework — Learn MCP + Context7'yi kullanın

Agent Framework öğreticileri learn.microsoft.com'dadır (kullanın `microsoft_docs_search`), ancak **GitHub deposu** API düzeyinde, genellikle yayımlanmış belgelerden daha güncel olan ayrıntılara sahiptir — özellikle DevUI REST API başvurusu, CLI seçenekleri ve .NET entegrasyonu konusunda.

| Kitaplık Kimliği | Kullanım amacı |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Öğreticiler — DevUI kılavuzları, izleme, iş akışı düzenleme |
| `/microsoft/agent-framework` | API ayrıntıları — DevUI REST uç noktaları, CLI bayrakları, kimlik doğrulama, .NET `AddDevUI`/`MapDevUI` |

**DevUI ipucu:** Nasıl yapılır kılavuzları için Learn web sitesi kaynağını, ardından API düzeyindeki ayrıntılar için depo kaynağını sorgulayın (uç nokta şemaları, proxy yapılandırması, kimlik doğrulama belirteçleri).

---

## Context7 Kurulumu

Herhangi bir Context7 sorgusu için önce kitaplık kimliğini çözümleyin (oturum başına bir kez):

1. Çağrı yapın `mcp_context7_resolve-library-id` teknoloji adıyla
2. Çağrı yapın `mcp_context7_query-docs` döndürülen kitaplık kimliği ve belirli bir sorguyla

---

## Etkili Sorgular Yazma

Belirgin olun — sürümü, amacı ve dili ekleyin:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Bağlamı ekleyin:
- **Sürüm** ilgili olduğunda (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Görev amacı** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Dil** çok dilli belgeler için (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->