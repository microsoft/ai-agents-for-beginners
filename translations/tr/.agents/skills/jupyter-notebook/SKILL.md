---
name: jupyter-notebook
---
# Jupyter Notebook Becerisi

İki temel kullanım amacı için temiz ve yeniden üretilebilir Jupyter not defterleri oluşturun:

- Deneyler ve keşif amaçlı analiz
- Eğitim ve öğretim amaçlı adım adım anlatımlar

Tutarlı bir yapı ve daha az JSON hatası için birlikte sunulan şablonları ve yardımcı betiği tercih edin.

## Ne zaman kullanılır?
- Sıfırdan yeni bir `.ipynb` not defteri oluşturun.
- Dağınık notları veya betikleri yapılandırılmış bir not defterine dönüştürün.
- Mevcut bir not defterini daha yeniden üretilebilir ve kolay taranabilir olacak şekilde yeniden düzenleyin.
- Başkalarının okuyacağı veya yeniden çalıştıracağı deneyler ya da öğreticiler oluşturun.

## Karar ağacı
- İstek keşif, analiz veya hipotez odaklıysa şunu seçin: `experiment`.
- İstek öğretici, adım adım ilerleyen veya belirli bir kitleye yönelikse şunu seçin: `tutorial`.
- Mevcut bir not defterini düzenliyorsanız bunu yeniden düzenleme olarak ele alın: amacı koruyup yapıyı iyileştirin.

## Beceri yolu (bir kez ayarlanır)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Kullanıcı kapsamındaki beceriler şu konuma yüklenir: `$CODEX_HOME/skills` (varsayılan: `~/.codex/skills`).

## İş akışı
1. Amacı netleştirin.
Not defteri türünü belirleyin: `experiment` veya `tutorial`.
Hedefi, hedef kitleyi ve "tamamlandı" sayılmanın ne anlama geldiğini belirleyin.

2. Şablondan başlangıç yapısını oluşturun.
Ham not defteri JSON'unu elle yazmaktan kaçınmak için yardımcı betiği kullanın.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. Not defterini küçük, çalıştırılabilir adımlarla doldurun.
Her kod hücresini tek bir adıma odaklayın.
Amacı ve beklenen sonucu açıklayan kısa Markdown hücreleri ekleyin.
Kısa bir özet yeterliyken büyük ve gürültülü çıktılardan kaçının.

4. Uygun kalıbı izleyin.
Deneyler için şunu izleyin: `references/experiment-patterns.md`.
Öğreticiler için şunu izleyin: `references/tutorial-patterns.md`.

5. Mevcut not defterleriyle çalışırken güvenli biçimde düzenleyin.
Not defterinin yapısını koruyun; yukarıdan aşağıya anlatımı iyileştirmediği sürece hücreleri yeniden sıralamayın.
Tümünü baştan yazmak yerine hedefli düzenlemeleri tercih edin.
Ham JSON'u düzenlemeniz gerekiyorsa önce şunu inceleyin: `references/notebook-structure.md` önce.

6. Sonucu doğrulayın.
Ortam izin veriyorsa not defterini baştan sona çalıştırın.
Çalıştırmak mümkün değilse bunu açıkça belirtin ve yerel olarak nasıl doğrulanacağını açıklayın.
Son kontrolde şuradaki listeyi kullanın: `references/quality-checklist.md`.

## Şablonlar ve yardımcı betik
- Şablonlar şurada bulunur: `assets/experiment-template.ipynb` ve `assets/tutorial-template.ipynb`.
- Yardımcı betik bir şablon yükler, başlık hücresini günceller ve bir not defteri yazar.

Betik yolu:
- `$JUPYTER_NOTEBOOK_CLI` (varsayılan kurulum: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Geçici dosya ve çıktı kuralları
- Şunu kullanın: `tmp/jupyter-notebook/` ara dosyalar için; işiniz bitince silin.
- Son dosyaları şuraya yazın: `output/jupyter-notebook/` bu depoda çalışırken.
- Kararlı ve açıklayıcı dosya adları kullanın (örneğin, `ablation-temperature.ipynb`).

## Bağımlılıklar (yalnızca gerektiğinde yükleyin)
Tercih edin: `uv` bağımlılık yönetimi için.

Not defterlerini yerel olarak çalıştırmak için isteğe bağlı Python paketleri:

```bash
uv pip install jupyterlab ipykernel
```

Birlikte sunulan başlangıç yapısı betiği yalnızca Python standart kitaplığını kullanır ve ek bağımlılık gerektirmez.

## Ortam
Gerekli ortam değişkeni yok.

## Başvuru haritası
- `references/experiment-patterns.md`: deney yapısı ve sezgisel yöntemler.
- `references/tutorial-patterns.md`: öğretici yapısı ve öğretim akışı.
- `references/notebook-structure.md`: not defteri JSON biçimi ve güvenli düzenleme kuralları.
- `references/quality-checklist.md`: son doğrulama kontrol listesi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->