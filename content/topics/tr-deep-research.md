+++
title = "Derin Araştırma"
description = "Uyarlanabilir araştırma modları, lease güvenli dispatch, kanıt denetimleri, güvenilen araştırma araçları ve Jinja2 raporları."
+++

## Çalışma alanı ve yapıtlar

Derin Araştırma (Deep Research), `--workspace <dir>` parametresini yalnızca genel çıktılar için kullanır. Planlar, ham bulgular, kontrol noktaları, türetilmiş yapıtlar, kaynakça bilgileri ve çalıştırmaya özel [Loop Engineering](/topics/tr-loop-engineering/) kuyrukları `.omagents/deep-research/<run-id>/` altında tutulur. Yeni çalıştırmalar bu dahili durumu içerecek bir çalışma alanını reddeder; eski çalışma alanları otomatik taşıma olmadan okunabilir ve devam ettirilebilir kalır. Jinja2 şablonları `packages/core/skills/deep-research/templates/` içinde yer alır; kök dizinde bir `templates/` klasörü yoktur.

## Uyarlanabilir Research Modları ve Kanıt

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
Yeni bir run, doğrulanmış tek bir plan brief JSON'unu (`query`, `template`, `mode`, `items`, `fields` ve isteğe bağlı ayarlar) `plan --brief` veya `run-all --brief` ile geçirerek plan JSON'unu tekrar tekrar oluşturmadan plan parametrelerini bir seferde belirleyebilir. Child'lar normalde yalnızca kompakt bir evidence payload'ı (`findings`, `gaps`, isteğe bağlı `outcome`) ve gerçek usage bayraklarını `evidence <task-id> --input <payload> --complete` komutuna gönderir; CLI plan'dan task kimliğini türetir, doğrular, kanonik evidence'ı yazar ve lease'i tek adımda tamamlar.


## Güvenilen Research dispatch

Pi ayrıca güvenilen research yolunu yerel araçlar olarak sunar: `research_create_run` geçerli proje kökü içinde tam bir run kimliği kaydeder, `research_seal_run` kurallı plan baytlarını mühürler, `research_dispatch` anahtarlı bir arka plan alt sürecinde tek bir değişmez action başlatır ve `research_status` iş başlatmadan kayıt ile attempt durumunu okur. Completion export, güvenilen alımdan önce findings ve kanıtı yeniden doğrular ve deterministik bir artifact kimliğiyle türlendirilmiş sonuç kaydeder; yinelenen dispatch özgün attempt'i yeniden kullanır ve yalnızca yetkili terminal sonuç yeni bir generation açar. OpenCode ve DSH, `research_dispatch` aracını yalnızca açık bir `unsupported` yeteneği olarak sunar; çünkü model tarafından çağrılan subagent yüzeyleri kalıcı başlatma öncesi bariyeri kanıtlayamaz. Yukarıdaki normal deep-research akışı değişmez.

Güvenilen kayıtlı okumalar, kanıt ve mühürlenmiş plan baytlarını descriptor-göreli ata okumalarıyla sabitlediğinde yalnızca Linux'ta çalışır: JavaScript okuyucusu Linux `/proc/self/fd` gerektirir ve Python kayıtlı okumaları ata sabitlemesi mümkün olmadığında (Windows dahil) kapalı başarısız olur. Bu nedenle macOS ve Windows'ta güvenilen kayıtlı yol `unsupported` döndürür; kayıt/status mevcut durumu bildirebilir, ancak sabitlenmiş okuma gerektiren completion alımı kullanılamaz. Kayıtlı olmayan eski deep-research tek FD geri dönüşünü korur ve değişmez.
