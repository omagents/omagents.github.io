+++
title = "Loop Engineering"
description = "Paylaşılan Loop Engineering altyapısı: büyük kampanyalar için kalıcı kuyruklar, bütçeler, yeniden denemeler, yapılandırılmış hatalar, kanıta bağlı tamamlama ve fail-closed doğrulama."
+++

Loop Engineering, 31 katalog becerisinden biri değil paylaşılan altyapıdır. `packages/core/skills/_shared/scripts/loop_engine.py` içindeki paylaşılan motor [Derin Araştırma](/topics/tr-deep-research/) ve isteğe bağlı büyük kampanya planlarına kalıcı kuyruklar, yeniden denemeler, bütçeler ve doğrulama sağlar; küçük veya sınırlı görevler doğrudan yürütülür.

## Kuyruklar ve kampanyalar

Küçük ve sınırları belirli görevler doğrudan yürütülür. Deep Research, run kapsamlı kuyruklar kullanır; kod bakımı değişiklik modları ise yalnızca doğrulanmış plan gerçekten büyük bir campaign için `plan.campaign.required` ayarını yaptığında kalıcı batch oluşturur. Kuyruk durumu `.omagents/loops/<skill>/tasks.json` içinde bağlam temizlendikten sonra da korunur. `init` yalnızca yeni kuyruk oluşturur ve mevcut kuyruğun üzerine yazmayı reddeder; `ensure --plan`, devamı kesin plan baytlarına bağlarken mevcut sonuçları sıfırlamaz. `maxAttempts` tükendiğinde kullanıcı incelemesi ve artırım yapılana kadar yeni seçim durur; `maxTasks` ise yalnızca sonradan eklenen satırları sınırlar ve her iki sınırda da tamamlanmış kanıtlar korunur. `next` satırı yalnızca okur ve claim etmez, bu nedenle güvenilir değişiklik batch'leri proje kökü bazında seri yürütülür.

Yapılandırılmış hatalar `transient`, `permanent`, `interrupted` ve `cancelled` olarak ayrılır; yalnızca yeni bir hipotez veya kanıt içeren transient hatalar yeniden kuyruğa girer ve yinelenen hata key'i ilerleme göstermeyen denemeleri erken engeller. Eski metin hataları da toplam üç başarısızlık sonrasında blocked olur. `complete --evidence`; kesin plan kimliği, eşleşen sonuç baytları ve aynı işlemde doğrulanmış kanıt gerektirir. `status --json`, `noPending`, `allRowsCompleted` ve `allRowsVerified` durumlarını ayırır: boş kuyruk, blocked satırlar veya `next = null` başarı değildir; başarılı bir kanıt campaign'i için `allRowsVerified: true` gerekir. Paylaşılan kod bakımı araçları tipli findings kayıtlarını doğrular, bildirilen kontrolleri tam argv ile çalıştırır, günlükleri ve hash değerlerini korur ve sonuçları fail-closed olarak işler. Yalnızca lint kanıtı, davranışın korunduğunu kanıtlamaz.

Paylaşılan motor, Deep Research'ün run kapsamlı kuyruklarını ve `refactor`, `remove-ai-slops`, `remove-deadcode` için isteğe bağlı büyük kampanya kuyruklarını destekler. `tech-debt-audit` salt okunur kalır, `github-triage` ayrıca onaylanmış bir değişiklik manifestini kalıcılaştırabilir ve `hyperplan`, `pre-publish-review` ile `init-deep` yeniden deneme kuyruklarını oluşturmaz.
