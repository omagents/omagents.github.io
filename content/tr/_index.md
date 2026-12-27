+++
title = "OmAgents"
description = "OmAgents; OpenCode, Codex, DeepSeek Harness ve Pi'yi 31 beceri, MCP entegrasyonları, kalıcı arka plan işleri, Loop Engineering, uyarlanabilir Derin Araştırma ve paylaşılan LSP ile genişletir."
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "Açık kaynak çoklu host agent araç seti"
subtitle = "OpenCode, Codex, DeepSeek Harness ve Pi için 31 beceri, MCP, kalıcı arka plan işleri ve Derin Araştırma"
description = "OmAgents, MIT lisanslı bir araç setidir; dört agent host'unu yerel araçlarını, subagent'larını veya arayüzlerini değiştirmeden genişletir. Paylaşılan Core paketi becerileri, MCP çözümlemesini, Job Board durumunu, araştırmayı ve Python araçlarını her host'ta tutarlı tutar."
primary_button_text = "Kur"
primary_button_url = "/topics/tr-install/"
secondary_button_text = "Host'lar ve destek matrisi"
secondary_button_url = "/topics/tr-hosts/"
tertiary_button_text = "Belgeleri gör"
tertiary_button_url = "/topics/tr/"
badges = [
  "MIT",
  "31 beceri",
  "4 yerel host",
  "Kalıcı Job Board",
  "MCP + Search Proxy",
  "Derin Araştırma",
  "Paylaşılan LSP",
]

[extra.quickstart]
eyebrow = "Hızlı başlangıç"
title = "Host'unuz için OmAgents kurun"
note = "Host'unuza uygun paketi seçin. Tüm kurulum programları host konum argümanı almaz; @omagents/core bir bağımlılık olarak otomatik kurulur."
command = '''# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi'''
endpoint_note = "Node.js ^24.22.3 || >=26.13.1 (DSH) · Python tabanlı beceriler için PATH'te Python 3.11+"
link_text = "Kurulum kılavuzu"
link_url = "/topics/tr-install/"

[extra.release]
title = "Son sürüm"
heading = "OmAgents'te yenilikler"
description = "Beş paket tek sürümde hizalanır ve birlikte yayımlanır. Host izolasyonu, tipli Job Board sonuçları, paylaşılan LSP ve uyarlanabilir Derin Araştırma güncel kılavuzlarda belgelenmiştir."
link_text = "Sürümleri gör"
link_url = "https://github.com/omagents/omagents/releases"

[[extra.release_cards]]
eyebrow = "Beceriler ve MCP"
title = "31 beceri ve paylaşılan MCP kataloğu"
description = "16 OmAgents becerisi ve 15 sabitlenmiş Superpowers becerisi, yerel kataloglarda isteğe bağlı yükleme, yerleşik Search Proxy ile yerel ve uzak MCP sunucuları."
link_text = "Beceriler ve yönlendirme"
link_url = "/topics/tr-skills/"

[[extra.release_cards]]
eyebrow = "Arka plan işleri"
title = "Yerel yaşam döngüleri üzerinde kalıcı Job Board"
description = "OpenCode, DSH ve Pi yerel subagent'ları korurken kapsamlı artifact'lar, dürüst iptal, tipli sonuçlar ve yeniden başlatma uzlaştırması ekler."
link_text = "Arka plan işleri ve Job Board"
link_url = "/topics/tr-parallel-jobs/"

[[extra.release_cards]]
eyebrow = "Araştırma ve zeka"
title = "Uyarlanabilir Derin Araştırma ve paylaşılan LSP"
description = "Sınırlı araştırma modları, lease güvenli dispatch, deterministik kanıt denetimi ve önizleme öncelikli düzenlemeye sahip paylaşılan LSP motoru (güvenli değişiklik yalnızca Linux)."
link_text = "Derin Araştırma"
link_url = "/topics/tr-deep-research/"

[extra.capabilities_intro]
eyebrow = "Yetenekler"
title = "Gerçek agent işi için altyapı"
description = "OmAgents metodoloji katmanına karışmaz ve her host'a aynı deterministik yapı taşlarını verir."

[[extra.capabilities]]
eyebrow = "Beceriler"
title = "31 dilden bağımsız beceri"
description = "OmAgents ve Superpowers becerileri dört host'un tamamında (OpenCode 1.x ve 2.x dahil) tek kataloğu paylaşır; kompakt rehberli yönlendirme ve isteğe bağlı gövde yükleme sunar."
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
description = "Yerel subagent'lar kapsamlı Job Board'a akar; iptal kabulü, tipli çoklu görev sonuçları, sınırlı artifact okuma ve yeniden başlatma kurtarma sağlar."
highlights = ["/ps, parallel_status, cancel_task", "Tipli sonuç + 64 KiB okuma"]
icon = "jobs"
link_text = "Job Board kılavuzu"
link_url = "/topics/tr-parallel-jobs/"

[[extra.capabilities]]
eyebrow = "Araştırma"
title = "Derin Araştırma ve kod zekası"
description = "Sert bütçeli ve Jinja2 raporlu uyarlanabilir araştırma modları; tanılama, gezinme ve önizleme öncelikli düzenleme sunan paylaşılan LSP aracı."
highlights = ["Kanıta dayalı araştırma", "Önizleme öncelikli LSP düzenlemesi"]
icon = "research"
link_text = "Derin Araştırma kılavuzu"
link_url = "/topics/tr-deep-research/"

[extra.why_intro]
eyebrow = "Neden OmAgents"
title = "İkinci bir agent loop olmadan yetenek"
description = "Varsayılan olarak yerel, önemli yerlerde deterministik ve yerleşik istemde küçük."

[[extra.why]]
title = "Varsayılan olarak yerel"
description = "Host araçları, subagent'lar ve arayüzler yönetimi elinde tutar. OmAgents durum, beceri, MCP ve koruma ekler; ikinci bir agent loop, ikinci bir router veya zorunlu metodoloji eklemez."

[[extra.why]]
title = "Önemli yerlerde deterministik"
description = "Kod; durum, bütçe, kira, doğrulama, tipli sonuç ve fail-closed kontrolleri yönetir. Model anlam, anlatı ve inceleme kalitesini değerlendirir."

[[extra.why]]
title = "İstem şişmesi olmadan yetenek"
description = "Kompakt rehberli yönlendirme ve Board/durum bağlamı küçük kalır. Tam beceriler ve büyük MCP şemaları isteğe bağlı yüklenir; tur içeriği önbelleğe alınmış geçmiş önekini geçersiz kılmaz."

[extra.hosts_runtime]
eyebrow = "Çalışma zamanı"
title = "Tek Core, dört açık host entegrasyonu"
description = "Host paketleri yalnızca hizalanmış Core paketine bağlıdır, asla başka bir host'a bağlı değildir. Zaten kullandığınız host'u seçin ve yerel iş akışını koruyun."

[[extra.hosts_runtime_cards]]
title = "OpenCode"
description = "Çift V1/V2 plugin girişi, yerel arka plan task ve subagent yakalama, /ps, Board araçları ve kendi depo çift kayıt koruması. OpenCode 1.x desteği 2027-05-01'e kadar dondurulmuştur."

[[extra.hosts_runtime_cards]]
title = "Codex"
description = "Bağımsız kurulum programı becerileri, MCP yapılandırmasını, hook'ları ve isteğe bağlı LSP sunucu kopyasını üretir. Codex yerel subagent'ları değişmeden kalır."

[[extra.hosts_runtime_cards]]
title = "DeepSeek Harness"
description = "Tipli Host ve yerel React Web Client: süreç içi Board, yetkili Remote watch akışı, isteğe bağlı MCP yükleme, gecikmeli yerel skill sağlayıcıları ve /ps."

[[extra.hosts_runtime_cards]]
title = "Pi"
description = "Gerçek pi alt süreç oturumları, parent Session başına kalıcı Board, subagent_log, wait_for_jobs birleştirme, wake-on-idle, sessiz başlangıç ve isteğe bağlı dosya geçmişi."

[extra.hosts_runtime_cta]
title = "Host'unuzun kurulum programıyla başlayın"
description = "Kesin komutlar, sürüm gereksinimleri ve güncelleme davranışı için kurulum kılavuzunu okuyun."
primary_text = "Kurulum kılavuzu"
primary_url = "/topics/tr-install/"
secondary_text = "Host destek matrisi"
secondary_url = "/topics/tr-hosts/"

[extra.documentation]
eyebrow = "Belgeler"
title = "Her host için işletim kılavuzları"
description = "Kılavuzlar kurulum, host farkları, yetenekler, araştırma, LSP, Python, güvenlik ve sürüm kontrollerini kapsar."

[[extra.documentation_cards]]
title = "Belgeler"
description = "Tüm konulara göz atın: kurulum, host'lar, beceriler, MCP, paralel işler, Loop Engineering, Derin Araştırma, LSP, Python, güvenlik ve geliştirme."
button_text = "Konuya göre belgeler"
button_url = "/topics/tr/"

[[extra.documentation_cards]]
title = "Host'lar ve kurulum"
description = "OpenCode, Codex, DeepSeek Harness veya Pi için doğru paketi seçin ve her entegrasyonun ne kurduğunu anlayın."
button_text = "Kurulum kılavuzu"
button_url = "/topics/tr-install/"

[[extra.documentation_cards]]
title = "Job Board ve MCP"
description = "Arka plan işlerini inceleyin, güvenle iptal edin, kapsamlı artifact'ları okuyun ve yerleşik MCP kataloğu ile Search Proxy yedeklemesini anlayın."
button_text = "Arka plan işleri"
button_url = "/topics/tr-parallel-jobs/"

[[extra.documentation_cards]]
title = "Güvenlik ve geliştirme"
description = "Güven sınırlarını, yalnızca Linux'ta güvenli okuma ve değişikliği ve sürümlerde kullanılan çevrimdışı doğrulama kapılarını inceleyin."
button_text = "Güvenlik kılavuzu"
button_url = "/topics/tr-security/"

[extra.cta]
title = "Host'unuzu genişletmeye hazır mısınız?"
description = "OpenCode, Codex, DeepSeek Harness veya Pi paketini kurun, ardından kılavuzları ve GitHub kaynağını inceleyin."
primary_text = "Kurulum kılavuzu"
primary_url = "/topics/tr-install/"
secondary_text = "GitHub'da görüntüle"
secondary_url = "https://github.com/omagents/omagents"
+++
