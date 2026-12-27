+++
title = "Derin Araştırma ve döngü mühendisliği"
description = "Run kapsamlı kuyruklar, uyarlanabilir araştırma modları, lease güvenli dispatch, kanıt denetimleri, güvenilen araştırma araçları ve Jinja2 raporları."
+++

## Döngü Mühendisliği ve Derin Araştırma

Küçük ve sınırları belirli görevler doğrudan yürütülür. Deep Research, run kapsamlı kuyruklar kullanır; kod bakımı değişiklik modları ise yalnızca doğrulanmış plan gerçekten büyük bir campaign için `plan.campaign.required` ayarını yaptığında kalıcı batch oluşturur. Kuyruk durumu `.omagents/loops/<skill>/tasks.json` içinde bağlam temizlendikten sonra da korunur. `init` yalnızca yeni kuyruk oluşturur ve mevcut kuyruğun üzerine yazmayı reddeder; `ensure --plan`, devamı kesin plan baytlarına bağlarken mevcut sonuçları sıfırlamaz. `maxAttempts` tükendiğinde kullanıcı incelemesi ve artırım yapılana kadar yeni seçim durur; `maxTasks` ise yalnızca sonradan eklenen satırları sınırlar ve her iki sınırda da tamamlanmış kanıtlar korunur. `next` satırı yalnızca okur ve claim etmez, bu nedenle güvenilir değişiklik batch'leri proje kökü bazında seri yürütülür.

Yapılandırılmış hatalar `transient`, `permanent`, `interrupted` ve `cancelled` olarak ayrılır; yalnızca yeni bir hipotez veya kanıt içeren transient hatalar yeniden kuyruğa girer ve yinelenen hata key'i ilerleme göstermeyen denemeleri erken engeller. Eski metin hataları da toplam üç başarısızlık sonrasında blocked olur. `complete --evidence`; kesin plan kimliği, eşleşen sonuç baytları ve aynı işlemde doğrulanmış kanıt gerektirir. `status --json`, `noPending`, `allRowsCompleted` ve `allRowsVerified` durumlarını ayırır: boş kuyruk, blocked satırlar veya `next = null` başarı değildir; başarılı bir kanıt campaign'i için `allRowsVerified: true` gerekir. Paylaşılan kod bakımı araçları tipli findings kayıtlarını doğrular, bildirilen kontrolleri tam argv ile çalıştırır, günlükleri ve hash değerlerini korur ve sonuçları fail-closed olarak işler. Yalnızca lint kanıtı, davranışın korunduğunu kanıtlamaz.

Derin Araştırma (Deep Research), `--workspace <dir>` parametresini yalnızca genel çıktılar için kullanır. Planlar, ham bulgular, kontrol noktaları, türetilmiş yapıtlar, kaynakça bilgileri ve çalıştırmaya özel kuyruklar `.omagents/deep-research/<run-id>/` altında tutulur. Yeni çalıştırmalar bu dahili durumu içerecek bir çalışma alanını reddeder; eski çalışma alanları otomatik taşıma olmadan okunabilir ve devam ettirilebilir kalır. Jinja2 şablonları `packages/core/skills/deep-research/templates/` içinde yer alır; kök dizinde bir `templates/` klasörü yoktur.

### Uyarlanabilir Research Modları ve Kanıt

`--mode auto`, açık `quick`/`brief`/`simple`/`fact[-\s]?check` istekleri için `quick`, açık `deep dive`/`exhaustive`/`comprehensive`/`multi[-\s]round`/`full research` istekleri için `deep` modunu seçer; diğer durumlarda `standard` kullanılır. Açıkça belirtilen mod her zaman önceliklidir. Tüm modların doğrulanan katı bütçeleri vardır:

| Bütçe                                | `quick` | `standard` |  `deep` |
| :----------------------------------- | ------: | ---------: | ------: |
| Items / başlangıç task'ları          |   1 / 1 |      6 / 6 | 24 / 24 |
| Task başına sources                  |       2 |          4 |       8 |
| Eşzamanlı children                   |       1 |          3 |       6 |
| Task başına search / fetch çağrıları |   3 / 2 |      8 / 6 | 16 / 12 |
| Kanıt assignment'ı başına saniye     |     300 |      1.800 |   7.200 |
| Varsayılan gap rounds                |       0 |          1 |       3 |

Landscape discovery ve geçerli yıl arama rehberliği yalnızca sorgu discovery veya güncellik gerektirdiğinde çalışır; quick discovery'yi asla otomatik başlatmaz. `--discover` discovery'yi zorlar, `--skip-pre-research` ise bastırır. Kararlı tarihsel veya mimari sorulara otomatik yıl filtresi eklenmez.

Dispatch lease; task, attempt, dispatch ve yerel job kimliğini korur. Böylece devam ettirme mevcut lease'i döndürür ve yinelenen işi yeniden dispatch etmez. Yalnızca gözlemlenen yetkili `failed`, `interrupted` veya `cancelled` sonucu, yeni bir dispatch ID ve artırılmış attempt ile açıkça requeue edilebilir; `completed` ve `no_evidence` başarısız iş olarak requeue edilemez.

Bir task yalnızca kaynakla desteklenen kullanılabilir kanıtla veya attempted queries, bir neden ve bütçe içinde doğrulanmış search/fetch/elapsed `usage` içeren açık bir `no_evidence` sonucuyla tamamlanır. Deterministik audit, synthesis öncesinde kanıtı denetler; son doğrulama ise synthesis sonrasında citations, zorunlu sections, chart blocks ve checkpoint/run kimliğini denetler. Anlamsal çelişkileri, kaynak bağımsızlığını ve ek gap'leri dize karşılaştırması değil, üst model değerlendirir.

### Güvenilen Research dispatch

Pi ayrıca güvenilen research yolunu yerel araçlar olarak sunar: `research_create_run` geçerli proje kökü içinde tam bir run kimliği kaydeder, `research_seal_run` kurallı plan baytlarını mühürler, `research_dispatch` anahtarlı bir arka plan alt sürecinde tek bir değişmez action başlatır ve `research_status` iş başlatmadan kayıt ile attempt durumunu okur. Completion export, güvenilen alımdan önce findings ve kanıtı yeniden doğrular ve deterministik bir artifact kimliğiyle türlendirilmiş sonuç kaydeder; yinelenen dispatch özgün attempt'i yeniden kullanır ve yalnızca yetkili terminal sonuç yeni bir generation açar. OpenCode ve DSH, `research_dispatch` aracını yalnızca açık bir `unsupported` yeteneği olarak sunar; çünkü model tarafından çağrılan subagent yüzeyleri kalıcı başlatma öncesi bariyeri kanıtlayamaz. Yukarıdaki normal deep-research akışı değişmez.

Güvenilen kayıtlı okumalar, kanıt ve mühürlenmiş plan baytlarını descriptor-göreli ata okumalarıyla sabitlediğinde yalnızca Linux'ta çalışır: JavaScript okuyucusu Linux `/proc/self/fd` gerektirir ve Python kayıtlı okumaları ata sabitlemesi mümkün olmadığında (Windows dahil) kapalı başarısız olur. Bu nedenle macOS ve Windows'ta güvenilen kayıtlı yol `unsupported` döndürür; kayıt/status mevcut durumu bildirebilir, ancak sabitlenmiş okuma gerektiren completion alımı kullanılamaz. Kayıtlı olmayan eski deep-research tek FD geri dönüşünü korur ve değişmez.
