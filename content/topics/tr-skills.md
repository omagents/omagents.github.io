+++
title = "Beceriler ve yönlendirme"
description = "Paylaşılan 31 beceri kataloğu, dilden bağımsız açıklamalar, host'a özel işleme ve kompakt rehberli yönlendirme."
+++

## Dilden Bağımsız Beceri Yönlendirmesi

31 becerinin tamamı her ortamda aynı dilden bağımsız yetenek sınırlarını paylaşır; locale sonekli beceri belgeleri veya dile özgü katalog variantları yoktur. Core, discovery ve rendering öncesinde tek bir effective-description overlay uygularken upstream Superpowers gövdelerini ve resource'larını korur; katkıcılar `node_modules/superpowers` dosyasını asla düzenlemez. Her effective description, bildirilen `Use`/`Trigger` dilbilgisine uymalı ve en fazla 320 JavaScript UTF-16 code units olmalıdır.

[Yönlendirme ve kanıt kılavuzu](https://github.com/omagents/omagents/blob/main/docs/skill-routing.md); yapısal Office düzenlemelerini (`officecli`) açık Python iş akışlarından veya desteklenmeyen değerlendirmeden (`agents-python-tools`), salt okunur audit'i refactoring/deletion/cleanup işlemlerinden, gereksinim keşfini planning/execution aşamalarından, review istemeyi alınmış feedback'ten, release gate'leri completion check'lerden ve kod debugging'i Superpowers session diagnosis'ten ayırır.

Statik corpus doğrulaması bildirimleri denetler, model davranışının kanıtı değildir ve tek başına nedensel yönlendirme iyileşmesi kanıtlamaz; live observation için fresh session, gerçek skill-load event'leri ve active path/hash kanıtı gerekir (kanıt standardı ve olay kaydı için yukarıdaki yönlendirme ve kanıt kılavuzuna bakın). Pi shadow warning yalnızca Core kopyasının inactive olduğunu belirtir; öncelikli user kopyasının missing veya stale olduğu anlamına gelmez ve user skill değişikliğine izin vermez.

## Yerleşik Beceriler ve Tanılama

16 OmAgents becerisi şunlardır:

`deep-research`, `privilege-escalation`, `agents-python-tools`, `markitdown-converter`, `officecli`, `playwright-web-scraping`, `init-deep`, `remove-ai-slops`, `remove-deadcode`, `github-triage`, `tech-debt-audit`, `ast-grep`, `work-with-pr`, `pre-publish-review`, `hyperplan` ve `refactor`.

Tanılamada deterministik bağımsız doctor/health CLI'leri kullanılır: OpenCode için `omagents-doctor`, Codex için `omagents-codex-doctor`, DSH için `omagents-dsh-doctor` ve Pi için `omagents-pi-doctor`. Varsayılan olarak salt okunur ve çevrimdışıdırlar; `--json` yapılandırılmış sağlık çıktısı üretir, DSH ayrıca dışa aktarılmış yerel sağlık için `--runtime-health <path>` kabul eder. Her raporun `health` eşlemesi `ready`/`degraded`/`unknown` durumlarını kullanır ve tanılamalar yalnızca sınırlı `code`/`reason`/`remediation` alanlarını taşır. Kanıtlanmamış capability'ler `unknown` kalır; health/doctor metninden fiziksel yollar, URI'ler ve kimlik bilgisi değerleri çıkarılır. Pi aynı eşlemeyi `parallel_status` ile sunar, DSH de bunu `parallel_status` ve `/ps` içinde sunar. Model tarafından çağrılabilen bir tanılama becerisi gerekmez. Yerel arka plan yürütme, `/ps`, `parallel_status`, `cancel_task`, paylaşılan `lsp` aracı ve MCP üzerinden codegraph, özel bir yönlendirme becerisi olmadan doğrudan kullanılabilir.

Superpowers, 15 ek süreç becerisi sunar. Core; kontrol akışının farklılaştığı yerlerde ortama özel tam geçersiz kılmalar kullanarak paylaşılan becerileri `opencode-v1`, `opencode-v2`, `codex`, `dsh` ve `pi` için işler. Superpowers becerileri için her `docs/superpowers` dokümantasyon kökü, sonraki tüm dizinler korunarak `docs` olarak işlenir (örneğin `docs/specs/` ve `docs/plans/`). İşlenen her Superpowers becerisine bir dokümantasyon yolu notu da eklenir: düzleştirme öncesi eski dizin ağacı salt okunur geçmiş sayılır ve yeni belgeler her zaman düzleştirilmiş `docs/` yollarına yazılır. Mevcut belgeler asla otomatik olarak yeni yapıya geçirilmez, taşınmaz veya silinmez. OpenCode V2, DSH ve Pi, `background` argümanı olmadan yerel `subagent` semantiğini kullanır.

Yerleşik MCP sunucu kataloğu (`agentmemory`, `codegraph`, `context7`, `websearch`, `keenable`, `youdotcom` ve `github`/`grep_app`), Search Proxy yük devretmesi ve isteğe bağlı sağlayıcı anahtarları için [MCP sunucuları ve arama](/topics/tr-mcp/) kılavuzuna bakın. Kullanıcı tanımlı MCP yapılandırması, yerleşik kayıtlara göre öncelik alır.
