+++
title = "OmAgents"
description = "OmAgents, dört agent host'unu 31 beceri, MCP, arka plan işleri ve Deep Research ile genişletir; Steward, kendi kendine barındırılan çoklu depo bakım agent'ı olarak Uygulanmış MVP · Yayımlanmamış durumundadır."
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "OMAGENTS PROJELERİ · AÇIK AGENT ALTYAPISI"
title = "Agent'ları prompt'un ötesine taşıyın."
subtitle = "Agent'larınıza yetenek, depolarınıza ivme."
description = "OmAgents, agent host'unuza kalıcı skills, MCP, arka plan işleri, araştırma ve kod zekası ekler. Steward, açıkça izin verilen depoların bakımı için uygulanmış, yayımlanmamış bir MVP agent'ıdır."
primary_text = "OmAgents'ı kur"
primary_url = "/topics/tr-install/"
secondary_text = "Steward'ı keşfet"
secondary_url = "/topics/tr-steward/"
tablist_label = "Ürün seçin"

[extra.projects]
title = "İki proje. Ortak bir mühendislik yönü."
description = "Kullandığınız agent'ı genişletin veya depolarınız için uygulanan bakım çalışma zamanını değerlendirin."

[extra.omagents]
name = "OmAgents"
status = "Kullanılabilir"
kicker = "01 / YETENEK KATMANI"
title = "Dört yerel agent host'u. Tek uyumlu yetenek araç seti."
description = "OmAgents; OpenCode, Codex, DeepSeek Harness ve Pi'nin yerel araçlarını, subagent'larını veya arayüzlerini değiştirmeden genişleten MIT lisanslı bir araç setidir. Uyumlu tek Core; 31 beceri, MCP çözümleme, Deep Research, Python araçları ve paylaşılan LSP'yi dört host'ta tutarlı tutar; Job Board durumu ve kurtarma anlamı host'a göre değişir. Yalnızca kullandığınız host'un paketini kurun; @omagents/core bağımlılık olarak otomatik gelir."
hosts = ["OpenCode", "Codex", "DeepSeek Harness", "Pi"]
capabilities = ["31 beceri", "MCP", "Host'a özgü işler", "Deep Research", "Paylaşılan LSP"]
quickstart_eyebrow = "Hızlı başlangıç"
quickstart_kind = "Kurulum"
quickstart_title = "Host'unuz için OmAgents kurun"
quickstart_note = "Host'unuza uygun paketi seçin. Tüm kurulum programları host konum argümanı almaz; @omagents/core bir bağımlılık olarak otomatik kurulur."
quickstart_command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
quickstart_endpoint_note = "Node.js ^24.22.3 || >=26.13.1 (DSH) · Python tabanlı beceriler için PATH'te Python 3.11+"
quickstart_link_text = "Kurulum kılavuzu"
quickstart_link_url = "/topics/tr-install/"
docs_link_text = "Belgeler"
docs_link_url = "/topics/tr/"
install_link_text = "OmAgents'ı kur"
install_link_url = "/topics/tr-install/"
hosts_link_text = "Host'lar ve destek matrisi"
hosts_link_url = "/topics/tr-hosts/"
releases_link_text = "Sürümler"
releases_link_url = "https://github.com/omagents/omagents/releases"
repository_link_text = "OmAgents GitHub'da"
repository_link_url = "https://github.com/omagents/omagents"
version = "0.31.0"

[extra.steward]
name = "Steward"
status = "Uygulanmış MVP · Yayımlanmamış"
badges = ["Uygulanmış MVP · Yayımlanmamış", "Kendi kendine barındırılan", "Podman sandbox", "GitHub / Gitea / GitLab", "Draft PR/MR", "İnsan incelemesi"]
kicker = "02 / BAKIM KATMANI"
title = "Sandbox ve insan onayıyla depoları sürekli ileri taşıyın."
description = "Steward, GitHub, Gitea ve GitLab için uygulanmış, yayımlanmamış bir MVP'ye sahip, kendi kendine barındırılan tek makineli bakım agent'ıdır. Sandbox'lı Pi worker'ları ve güvenilir Publisher; Issue çalışmaları, Draft PR/MR, incelemeler, sınırlı CI yanıtları ve opt-in bağımlılık incelemeleri sunar. observe moduyla başlayın; üretim draft-pr için real-Podman, adversarial kabul ve openstor pilot gerekir. Depo CI'sı, approve, merge veya varsayılan dala doğrudan push yapmaz."
status_note = "MVP çalışma zamanı, CLI ve çevrimdışı testler uygulandı; ancak yayımlanmadı ve pilot tamamlanmadı. Üretim draft-pr yazmaları için real-Podman, adversarial kabul ve openstor go/no-go listesi gerekir."
quickstart_eyebrow = "TESLİM İMAJI · DOCKER COMPOSE"
quickstart_status = "Pilot tamamlanmadı"
quickstart_title = "Steward'ı docker compose ile çalıştırın"
quickstart_note = "Tek bir imaj daemon'u ve korumalı alan (sandbox) worker'larını çalıştırır. steward.yaml hazırlayın (config/steward.example.yaml ile başlayın) ve yapılandırmada env:NAME olarak başvurulan gizli değerleri içeren bir .env dosyası ekleyin, ardından doctor ile doğrulayın."
quickstart_command = '''# 1. Get the delivery image and the compose file
docker pull ghcr.io/omagents/steward:canary
curl -fsSL -o docker-compose.yaml \
  https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
curl -fsSL -o steward.yaml \
  https://raw.githubusercontent.com/omagents/steward/main/config/steward.example.yaml

# 2. In steward.yaml set agent.image to the image you pulled and fill in
#    providers/repos; secrets referenced as env:NAME go into .env
printf 'STEWARD_GITHUB_TOKEN=<your-token>
STEWARD_MODEL_API_KEY=<your-model-key>
' > .env

# 3. Migrate once, then start (compose has no init step; the Helm chart does)
docker compose -f docker-compose.yaml run --rm steward steward db migrate --config /etc/steward/steward.yaml
docker compose -f docker-compose.yaml up -d

# 4. Verify
docker compose -f docker-compose.yaml exec steward steward doctor --config /etc/steward/steward.yaml'''
quickstart_endpoint_note = "Uygulanan MVP · yayınlanmadı · pilot öncesi. Daemon konteyneri iç içe rootless Podman için ayrıcalıklı çalışır; worker'lar ağ yalıtımında kalır. Helm chart için öğreticiye bakın."
quickstart_link_text = "Steward kurulum öğreticisi"
quickstart_link_url = "/topics/tr-steward/"
providers = ["GitHub", "Gitea", "GitLab"]
workflow_summary = ["Sandbox'lı Pi worker'ları", "Güvenilir Publisher", "Draft PR/MR", "İnsan incelemesi"]
overview_link_text = "Steward genel bakışını oku"
overview_link_url = "/topics/tr-steward/"
design_link_text = "Tasarım belirtimi"
design_link_url = "https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md"
plan_link_text = "Uygulama planı"
plan_link_url = "https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md"
runbooks_link_text = "Runbook'lar"
runbooks_link_url = "https://github.com/omagents/steward/tree/main/docs/runbooks"
repository_link_text = "Steward GitHub'da"
repository_link_url = "https://github.com/omagents/steward"

[extra.release]
title = "Projelerden son gelişmeler"
heading = "İki güçlü proje, ortak mühendislik yönü."
description = "OmAgents kullanılabilir. Steward, uygulanmış ve yayımlanmamış bir MVP'dir; pilot tamamlanmamıştır."
link_text = "Sürümleri gör"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "omagents"
eyebrow = "OMAGENTS · KULLANILABİLİR"
title = "OmAgents 0.31.0"
description = "0.31.0 RC; Deep Research plan brief'leri, tek adımlı evidence tamamlama yardımcısı ve Pi canlı araç şeridi ekler; 31 beceri, MCP, host'a özgü işler ve paylaşılan LSP sunar."
link_text = "OmAgents sürümleri"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
id = "steward"
eyebrow = "STEWARD · UYGULANMIŞ MVP"
title = "Uygulanmış, yayımlanmamış MVP çalışma zamanı"
description = "CLI, provider adaptörleri, sandbox'lı Pi worker'ları, güvenilir Publisher, depolama ve bakım akışları uygulandı; pilot tamamlanmadı ve üretim hazırlığı doğrulanmadı."
link_text = "Uygulama durumunu oku"
link_url = "https://github.com/omagents/steward#status"

[[extra.release_cards]]
eyebrow = "ORTAK YÖN"
title = "Yerel araçlar, incelenebilir durum, insan yetkisi."
description = "Deterministik guardrail'ler ve gerçek iş akışları üzerine kurulu bağımsız iki kod tabanı; ikinci bir agent loop değil."
link_text = "İki projeyi görüntüle"
link_url = "https://github.com/omagents"

[extra.capabilities_intro]
eyebrow = "OMAGENTS · KULLANILABİLİR"
title = "Gerçek agent işi için altyapı"
description = "OmAgents metodoloji katmanına karışmaz ve her host'a aynı deterministik yapı taşlarını verir."

[[extra.capabilities]]
eyebrow = "Beceriler"
title = "31 dilden bağımsız beceri"
description = "31 becerilik katalog dört host'ta aynıdır; OpenCode, DSH ve Pi kompakt yönlendirme ve isteğe bağlı gövde yükleme sunarken Codex kurulum sırasında yapılandırma üretir."
highlights = ["16 OmAgents + 15 Superpowers", "Dilden bağımsız yönlendirme"]
icon = "skills"
link_text = "Beceri kılavuzunu oku"
link_url = "/topics/tr-skills/"

[[extra.capabilities]]
eyebrow = "Host'lar"
title = "OpenCode, Codex, DSH ve Pi"
description = "Her paket hedef host'a uyum sağlar: çift V1/V2 OpenCode girişi, Codex kurulum programı, tipli DSH Host ve Web Client, gerçek Pi uzantısı."
highlights = ["Yerel arayüzler korunur", "Hizalanmış tek Core"]
icon = "hosts"
link_text = "Host'ları karşılaştır"
link_url = "/topics/tr-hosts/"

[[extra.capabilities]]
eyebrow = "Paralel yürütme"
title = "İnceleyebileceğiniz arka plan işleri"
description = "OpenCode, DSH ve Pi; kapsamlandırılmış Board, iptal kabulü, tipli sonuçlar, sınırlı artifact okuma ve işlem içi veya Session günlüğüyle kurtarma sunar; Codex yerel subagent'ları korur."
highlights = ["/ps, parallel_status, cancel_task", "Tipli sonuç + 64 KiB okuma"]
icon = "jobs"
link_text = "Job Board kılavuzu"
link_url = "/topics/tr-parallel-jobs/"

[[extra.capabilities]]
eyebrow = "Araştırma"
title = "Deep Research ve kod zekası"
description = "Sert bütçeli ve Jinja2 raporlu uyarlanabilir araştırma modları; tanılama, gezinme ve önizleme öncelikli düzenleme sunan paylaşılan LSP aracı."
highlights = ["Kanıta dayalı araştırma", "Önizleme öncelikli LSP düzenlemesi"]
icon = "research"
link_text = "Deep Research kılavuzu"
link_url = "/topics/tr-deep-research/"

[extra.maintenance]
eyebrow = "STEWARD · UYGULANMIŞ MVP"
title = "Frenleri yerleşik bir bakım döngüsü."
description = "Uygulanan çalışma zamanı, worker'ları güvenilmez tutar, CI'ı git platformunda bırakır ve yayını fail-closed yapar. Otomasyon değişiklik hazırlayıp ready for review yapabilir; approve veya merge yapamaz. Üretim rollout için adversarial kabul ve openstor pilot gerekir."
workflow_label = "Uygulanmış iş akışı"

[[extra.steward_steps]]
title = "Yetkilendir"
description = "Doğrulanmış bir depo yazarı veya maintainer, yapılandırılmış label'ı uygular. Çalışma zamanı, işlem öncesinde yetkiyi ve içerik kaynağını yeniden denetler."

[[extra.steward_steps]]
title = "Sandbox'ta çalış"
description = "Bir Pi RPC worker'ı; SCM token'ları, daemon sırları veya gerçek model kimlik bilgileri olmadan sınırlı bir patch hazırlar."

[[extra.steward_steps]]
title = "Doğrula ve Draft yayınla"
description = "Daemon tarafındaki Publisher yeni bir doğrulama yapar ve Draft değişiklik isteğini oluşturur veya günceller."

[[extra.steward_steps]]
title = "Platform CI'ını gözlemle"
description = "Yerel platform CI'ı dışarıda çalışır. Çalışma zamanı, sonuçları ve mevcut log'ları okur ve yalnızca aynı dalda sınırlı onarım denemelerine izin verir."

[[extra.steward_steps]]
title = "İnsan incelemesi ve birleştirme"
description = "Yeni yeşil kontroller ve ready validator, değişikliği incelemeye hazır duruma getirebilir. Onay ve birleştirme insan eylemleridir."

[[extra.steward_safeguards]]
title = "Güvenilmez worker, güvenilir Publisher"
description = "Worker'lar güvenilmez patch'ler hazırlar; yalnızca daemon tarafındaki Publisher, yeni doğrulama sonrasında push yapabilir veya yazma API'lerini çağırabilir."

[[extra.steward_safeguards]]
title = "Platform CI'ı dışarıda kalır"
description = "GitHub Actions, GitLab CI ve Gitea Actions, depo CI'ını çalıştırır. Steward, CI'ı entegre etmez veya çalıştırmaz."

[[extra.steward_safeguards]]
title = "Fail-closed yayın"
description = "Belirsizlik, bayat head, geçersiz diff, eksik log veya kullanılamayan tarayıcı durumunda otomasyon tahmin etmek yerine durur."

[[extra.steward_safeguards]]
title = "Yalnızca Draft, insan birleştirir"
description = "Steward asla onaylamaz veya birleştirmez. Değişiklik istekleri, kontroller ve ready validator geçene kadar Draft kalır."

[extra.shared_intro]
eyebrow = "PAYLAŞILAN MÜHENDİSLİK İLKELERİ"
title = "Farklı sınırlar. Aynı disiplin."
description = "Bağımsız iki kod tabanı; yerel iş akışları, incelenebilir durum ve deterministik guardrail'ler üzerine kuruludur."

[[extra.shared_principles]]
title = "Önemli yerlerde yerel"
description = "OmAgents, host araçlarını ve arayüzlerini korur; Steward, Pi ile git platformunun yerel değişiklik isteği ve CI yüzeylerini kullanır."

[[extra.shared_principles]]
title = "İnceleyebileceğiniz durum"
description = "OmAgents kapsamlandırılmış iş durumu sunar ve kalıcılık anlamı host'a göre değişir; Steward work-key'li ticket'lar, idempotency ve kurtarma kullanır."

[[extra.shared_principles]]
title = "Deterministik guardrail'ler"
description = "Kod; bütçeleri, doğrulamayı ve durum geçişlerini yönetir. Belirsiz veya yetkisiz Steward yayını tahmin etmek yerine durur."

[extra.ecosystem]
eyebrow = "EKOSİSTEM"
title = "Host'unuzu ve git platformunuzu getirin."
description = "OmAgents dört agent host'unda kullanılabilir. Steward'ın uygulanmış MVP'si, depo başına açık izin listesi ve harici platform CI'ı ile üç provider API'sini hedefler."
hosts_title = "Kullanılabilir host entegrasyonları"
providers_title = "Uygulanmış provider adaptörleri · Pilot tamamlanmadı"

[[extra.hosts_runtime_cards]]
title = "OpenCode"
description = "Çift V1/V2 plugin girişi, yerel arka plan task ve subagent yakalama, /ps, Board araçları ve kendi depo çift kayıt koruması. OpenCode 1.x desteği 2027-05-01'e kadar dondurulmuştur."

[[extra.hosts_runtime_cards]]
title = "Codex"
description = "Bağımsız kurulum programı becerileri, MCP yapılandırmasını, hook'ları ve isteğe bağlı LSP sunucusu kopyasını üretir. Codex yerel subagent'ları değişmeden kalır."

[[extra.hosts_runtime_cards]]
title = "DeepSeek Harness"
description = "Tipli Host ve yerel React Web Client: süreç içi Board, yetkili Remote watch akışı, isteğe bağlı MCP yükleme, gecikmeli yerel skill sağlayıcıları ve /ps."

[[extra.hosts_runtime_cards]]
title = "Pi"
description = "Gerçek pi alt süreç oturumları, parent Session başına kalıcı Board, subagent_log, wait_for_jobs birleştirme, wake-on-idle, sessiz başlangıç ve opt-in dosya geçmişi."

[[extra.provider_cards]]
title = "GitHub"
description = "Draft PR'lar, yerel Actions kontrolleri ve log'ları, güvenilir incelemeler ve fail-closed yayın uygulandı; hedef ortam doğrulaması gerekir."

[[extra.provider_cards]]
title = "Gitea"
description = "WIP/Draft PR işleme, yerel durum kontrolleri, açık WIP önekleri ve provider'a özel doğrulama uygulandı. MVP'de hata log'ları alınamaz, bu nedenle kör onarım yapılmaz."

[[extra.provider_cards]]
title = "GitLab"
description = "Draft MR'lar, yerel pipeline'lar, quick action etkisizleştirme ve fail-closed yayın uygulandı; hedef ortam doğrulaması gerekir."

[extra.documentation]
eyebrow = "BELGELER"
title = "Sonraki katmanınızı seçin"
description = "Kullanılabilir bir host entegrasyonuyla başlayın, agent yeteneklerini keşfedin veya Steward'ın uygulanmış MVP'sini ve dağıtım sınırlarını değerlendirin."

[[extra.documentation_cards]]
title = "OmAgents Belgeleri"
description = "Kurulum, host'lar, beceriler, MCP, arka plan işleri, Deep Research, LSP, Python araçları, güvenlik ve geliştirme."
button_text = "OmAgents belgelerine göz at"
button_url = "/topics/tr/"

[[extra.documentation_cards]]
title = "Steward Belgeleri"
description = "Genel bakış, uygulama durumu, güvenlik modeli, tasarım ve uygulama planı, dağıtım ve provider E2E runbook'ları ve kaynak deposu."
button_text = "Steward'ı keşfet"
button_url = "/topics/tr-steward/"

[extra.cta]
title = "Çalıştığınız yerden başlayın."
description = "Terminalinizdeki agent'ı genişletin, depolar için uygulanan bakım MVP'sini değerlendirin veya iki projeyi GitHub'da takip edin."
primary_text = "OmAgents'ı kur"
primary_url = "/topics/tr-install/"
secondary_text = "Steward'ı keşfet"
secondary_url = "/topics/tr-steward/"
tertiary_text = "İki projeyi GitHub'da görüntüle"
tertiary_url = "https://github.com/omagents"
+++
