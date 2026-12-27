+++
title = "Güncelleme ve yapılandırma"
description = "Host güncelleme kurallarını, istem önbelleği yerleşimini, isteğe bağlı yüklemeyi ve paylaşılan yapılandırma davranışını anlayın."
+++

## Güncelleme

OmAgents'ın OpenCode eklentisi OpenCode'un eklenti güncelleme kurallarını izler.

- Yükleyici, eklentiyi çıplak paket adıyla (`@omagents/omagents`) kaydeder. Çıplak ad, OpenCode'un yüklediği sürümde kalır ve kendini asla güncellemez; `npx @omagents/omagents` komutunu yeniden çalıştırmak yalnızca yapılandırmayı (`websearch` varsayılanı dahil) tazeler, yüklenmiş eklentiyi güncellemez.
- Güncellemeleri istediğiniz zaman elle kontrol edip yükleyin:

  ```bash
  opencode plugin check                      # kullanılabilir güncellemeleri raporla
  opencode plugin update @omagents/omagents  # yayınlanan en son sürümü yükle
  ```

- Otomatik güncelleme için — başlangıçta ve her 24 saatte bir kontrol, yerinde yeniden yükleme, yeni sürüm yüklenemezse önceki sürümün çalışmaya devam etmesi — `opencode.json` içinde bir sürümü takip edin:

  ```json
  { "plugins": ["@omagents/omagents@latest"] }
  ```

  `@omagents/omagents@^0.17` gibi bir sürüm aralığı yalnızca aralık içindeki sürümlere geçer. Girdiyi düzenledikten sonra OpenCode'u yeniden başlatın.

- Codex, DSH ve Pi, kendi yükleyicilerini yeniden çalıştırarak güncellenir: `npx @omagents/omagents-codex` kopyalanan Search Proxy'yi ve sağlayıcı/kimlik bilgisi anlık görüntüsünü tazeler, `dsh plugin --profile web add @omagents/omagents-dsh` DSH paket satırını tazeler ve `npx @omagents/omagents-pi` ise `~/.pi/agent/settings.json` içindeki Pi paket girdisini tazeler.

## İstem Önbelleği Uyumluluğu

Önbellekleme, ortamın AI katmanı ve model rotası tarafından sağlanır; OmAgents yalnızca kendi tur başına içeriğinin konumunu denetler. Bu tablo bu yerleşimi kaydeder, ölçülmüş tasarrufu değil.

| Ortam        | Token önbelleği optimizasyonu | Tur başına OmAgents içeriği                         | Yerleşim                                                         |
| :----------- | :---------------------------- | :-------------------------------------------------- | :--------------------------------------------------------------- |
| **OpenCode** | ✅                            | Job Board metin part'ı                              | Son user mesajının başı; önceki geçmiş bayt düzeyinde aynı kalır |
| **DSH**      | ✅                            | runtime-context anlık görüntüsü (sabit not + Board) | Kendi son user mesajı; yalnızca içerik değiştiğinde işlenir      |
| **Pi**       | ✅                            | Job Board notu                                      | Son user turu içinde veya bir tool sonucundan sonra eklenir      |
| **Codex**    | —                             | Yok                                                 | Kurulum sırasında üretilen statik skills ve MCP yapılandırması   |

✅, OmAgents'in tur başına içeriğinin önbelleğe alınmış geçmiş önekini geçersiz kılmadığını gösterir; önbellek isabet oranı, token veya maliyet tasarrufu garantisi değildir.

## İsteğe Bağlı Yükleme

OpenCode, DSH ve Pi; kompakt rehberli yönlendirme ile güncel Board/durum rehberliğini korurken büyük katalogları kalıcı istemde tutmaz. Codex ise kurulum sırasında üretilen statik beceri ve MCP yapılandırmasını kullanır; istek başına OmAgents yönlendirme sözleşmesi veya Job Board içermez.

- **Beceriler:** her ortam aynı 31 beceriyi alır. DSH yerel beceri sağlayıcıları, Pi ise `resources_discover` aracılığıyla yerel tembel kataloğunu kaydeder; ikisi de önce her becerinin adını, açıklamasını ve mutlak yolunu sunar, işlenmiş `SKILL.md` gövdesini yalnızca model seçtiğinde yükler. `using-superpowers` iş akışının tamamı kalıcı değildir. Aynı adlı bir beceri daha yüksek öncelikli bir kullanıcı düzeyi beceri dizininde veya güvenilen bir projenin proje düzeyi dizininde zaten varsa Pi, OmAgents kopyasını materialize etmez; böylece beceriyi çakışma uyarısı olmadan korur.
- **MCP araçları:** yerleşik sunucular her ortamın yerel MCP desteğiyle kaydedilir. DSH büyük katalogları (`agentmemory`, `github`) `on-demand` olarak işaretler; bu nedenle şemaları `mcp__<server>__load_tools` çağrılana kadar hiçbir ajanın araç listesinde yer almaz. Küçük ve araştırma açısından kritik sunucular eager kalır. Pi aynı kataloğu `mcp__<server>__<tool>` olarak sunar ve sunucu düzeyinde `exposure` bildirir (iki büyük katalog `deferred`, diğerleri `direct`).
- **Python:** yalnızca `jinja2` otomatiktir, ancak hazırlama zamanı ortama göre değişir. OpenCode V2, kalıcı tabanı plugin setup sırasında engellemeden hazırlamaya başlar; V1 ise tabanı `session.created` sırasında hazırlar; DSH, seçilen beceri gövdesi taban yorumlayıcısına başvurana kadar bekler; Pi, `session_start` sırasında ilk oturumu engellemeden başlatır. Codex, üretilen SessionStart hazırlama kancasını kullanır. Proje katmanları yalnızca proje istediğinde oluşturulur.
- **Yönlendirme sözleşmesi:** OpenCode, DSH ve Pi her sağlayıcı isteğinde kompakt bir Superpowers ve OmAgents sözleşmesi ekler. Tam beceri gövdelerini yerleştirmeden veya zorunlu bir iş akışı dayatmadan doğru araç ve beceriye rehberlik eder; yerel araçların doğrudan kullanımı varsayılandır. Pi'nin upstream Superpowers ile birlikte çalışmasında OmAgents, upstream'in yol vermesi için kararlı upstream işaretini taşır; upstream önce çalıştıysa eski tam bootstrap'i kaldırıp kompakt sözleşmeyi ekler. Böylece yalnızca işaret bulunduğunda OmAgents'i atlamak yerine yinelenen rehberlik değiştirilip birleştirilir.
- **Paralel delegasyon:** Core politikası dosyaları mekanik olarak bölmek yerine yararlı ve hazır bağımsız problem alanlarını ölçeklendirir, gereksiz keşiften kaçınır, aynı biçimli küçük düzenlemeleri toplu işler ve eksiksiz owner brief ile risk temelli doğrulama ister. Pi alt görevleri çağıranın modelini ve thinking level değerini devralır; sonraki çalışma aynı lane'in kalıcı oturumunda yeni bir attempt olarak yapılır; boştayken sürdürülür, etkinken kuyruğa alınır ve join işlemleri bağımlılık veya sentez eşiğinde gerçekleşir.
- **Pi Job Board:** `subagent` gerçek bir `pi` alt süreci başlatır ve hemen bir Job Board kimliği döndürür. Terminal sonuçlar bir kez `injected` olarak eklenir; Pi'de acknowledgement sınırı yoktur, bu nedenle OmAgents asla `acknowledged` iddiasında bulunmaz.
