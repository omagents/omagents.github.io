+++
title = "Güvenlik ve güven sınırları"
description = "Bildirim politikası, host güven sınırları, kapsamlı yetkilendirme, kapalı başarısız güvenilen okumalar ve platform, alt süreç ortamı ve kimlik bilgisi kuralları."
+++

## Desteklenen sürümler ve bildirim

Desteklenen sürüm hatları ve açıklama süreci [SECURITY.md](https://github.com/omagents/omagents/blob/main/SECURITY.md) içinde tutulur. Bir güvenlik açığı için herkese açık GitHub issue açmayın. GitHub Security Advisories veya [security@omagents.dev](mailto:security@omagents.dev) üzerinden açıklama, yeniden üretim adımları, etkilenen sürümler, etki ve önerilen düzeltme ile özel olarak bildirin.

## Güven sınırları ve yetkilendirme

OmAgents, host'un yerel araçlarını genişletir ve yetkiyi host oturumuna bağlar. Board durumu profil genelinde bir yazıcıya değil host sürecine veya parent Session'a kapsamlanır. Her `read_artifact` çağrısı job kapsamını yeniden denetler, bayt ofsetlerinden en fazla 64 KiB döndürür ve eksik ile kapsam dışı kimlikleri aynı not-found sonucuna eşler. Türetilmiş sonuçlar içerik hash'i taşır ve eski sonuç özeti türetilmiş sonuç alanlarını asla üzerine yazmaz.

Kullanıcı tanımlı MCP yapılandırması ve daha yüksek öncelikli kullanıcı veya güvenilen proje becerileri yerleşik kayıtlara göre önceliklidir. Proje LSP yapılandırması ve komutları kanıtlanmış proje güveni ve onaylı komut gerektirir. Bir yazma eylemi yalnızca tam önizlemeye bağlı host tarafından verilmiş grant ve host tarafından kanıtlanmış secure mutation capability ile uygulanır; varsayılan Pi ve DSH host'ları bu yeteneği sağlamaz, bu nedenle düzenlemeler yalnızca önizleme olarak kalır. Codex LSP, host her stdio bağlantısının tek oturuma hizmet ettiğini kanıtlayana kadar fail-closed kalır.

## Platform ve kimlik bilgisi kuralları

Kanıtı descriptor-göreli ata okumalarıyla sabitleyen güvenilen [Derin Araştırma](/topics/tr-deep-research/) okumaları ile [LSP](/topics/tr-lsp/) güvenli belge okuma veya değişikliği yalnızca Linux'ta (`/proc/self/fd`) çalışır. macOS ve Windows'ta bu işlemler yol adı denetimine geri dönmek yerine `unsupported` döndürür. Alt süreç ortamları yükleyici ve yorumlayıcı enjeksiyon değişkenlerini reddeden bir izin listesinden oluşturulur. Codex, sağlayıcı ve kimlik bilgisi yapılandırmasını kurulum anında sabitler ve platform destekliyorsa sır içeren eklenti dosyalarını özel POSIX modlarıyla (dizinler `0700`, dosyalar `0600`) saklar.

Güvenlik sorunlarını özel olarak bildirin ve sorumlu açıklama sürecini izleyin. Bir testi veya denetim bulgusunu temizlemek için fail-closed sözleşmesini asla zayıflatmayın.
