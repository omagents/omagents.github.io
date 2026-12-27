+++
title = "Kod zekası ve LSP"
description = "Tanılama, gezinme, hover, semboller, önizleme öncelikli düzenlemeler ve yalnızca Linux'ta güvenli değişiklik sunan paylaşılan LSP motoru."
+++

## Kod zekası ve LSP

Paylaşılan tek Core LSP motoru tüm host'ları destekler: OpenCode, DSH ve Pi'de yerel `lsp` aracı, Codex'te `mcp__lsp__lsp`. `diagnostics`, `definition`, `type_definition`, `implementation`, `references`, `hover`, `symbols`, `status`, `capabilities` ve `reload` yanında önizleme öncelikli düzenleme eylemleri `format`, `rename`, `rename_file`, `code_actions` ve kalıcı `recovery` incelemesini sağlar. İstekler asla bir principal, root veya grant taşımaz; yetki host oturumundan gelir.

Sunucular `~/.omagents/lsp.json` (kullanıcı) veya `<project>/.omagents/lsp.json` (yalnızca güvenilen proje, onaylı komutla) üzerinden gelir. Doğrulanmış TypeScript 6.0.x ve 7.1.x düzenleri otomatik algılanır. Dil sunucusu her zaman kullanıcı tarafından kurulur, asla indirilmez; sunucu çözemeyen çalışma alanında ne araç ne de süreç oluşur. Okumalar çalışma alanı içinde yetkilendirilir ve kapatma sırasında yeniden hash'lenir; böylece bayat yanıt uydurulmak yerine stale olarak raporlanır.

Her yazma eylemi apply token'lı bir önizleme döndürür. Uygulamak ayrıca tam bu önizlemeye bağlı host tarafından verilmiş bir grant ve host tarafından kanıtlanmış secure mutation capability gerektirir. İkisi de yoksa apply, rollback ve recovery çalışma alanına dokunmadan `unsupported` döndürür ve yol tabanlı geri dönüş yoktur.

Kayıt, `status` ve `capabilities` sunucunun çözündüğü her yerde kullanılabilir. Çalışma alanı belgelerini okuması veya yeniden hash'lemesi gereken eylemler — gezinme, hover, semboller, tanılama doğrulaması, reload senkronizasyonu ve tüm düzenleme önizleme ya da uygulamaları — descriptor-göreli güvenli okumalar gerektirir; JavaScript motoru bunu yalnızca Linux'ta (`/proc/self/fd`) sağlar. macOS ve Windows'ta bu eylemler yol adı kontrolüne geri dönmek yerine `unsupported` döndürür. Düzenlemeleri uygulamak ayrıca yalnızca Linux'ta bulunan secure mutation ilkelini ve bant dışı bir grant gerektirir. Codex aynı motora eklenti önbelleğine kopyalanmış bir stdio MCP sunucusuyla erişir ve aracı yalnızca host bir stdio bağlantısının oturum rolü ve kurallı çalışma alanı kökü olan tam bir oturuma hizmet ettiğini açıkça kanıtladığında sunar. Varsayılan kurulum programı böyle bir kanıt sağlamaz; bu nedenle Codex host sağlayana kadar fail-closed kalır.
