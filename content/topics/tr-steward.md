+++
title = "Steward"
description = "GitHub, Gitea ve GitLab için kendi kendine barındırılan çoklu depo bakım ajanı; sandbox'lı Pi worker'ları, Draft değişiklik istekleri ve fail-closed yayın doğrulaması."
+++

## Genel bakış

[Steward](https://github.com/omagents/steward), tek makinede kendi kendine barındırılan GitHub / Gitea / GitLab çoklu depo bakım ajanıdır. Sağlayıcı URL'lerini, türlerini, token'ları ve açık depo izin listesini yapılandırın; Steward issue uygulaması, issue yanıtı / triage (`steward:reply`), sınırlı platform CI onarımı, Ready for review geçişi, güvenilir PR/MR incelemesi, güvenlik güncellemeleri, dönemsel janitor temizliği ve incelenmiş retro önerilerini ele alır.

**Proje durumu:** Uygulanmış MVP · Yayımlanmamış. MVP çalışma zamanı, CLI ve çevrimdışı testler uygulandı; ancak yayımlanmadı ve pilot tamamlanmadı. Üretim draft-pr yazmaları için real-Podman, adversarial kabul ve openstor go/no-go listesi gerekir.

## Güvenlik modeli

- **Platform CI dışarıda kalır.** Steward depo CI'sını entegre etmez veya çalıştırmaz. Yalnızca `steward/` dallarını push eder, Draft değişiklik istekleri açar ve sağlayıcı API'leri üzerinden check/pipeline sonuçları ve mevcut hata log'larını okur. MVP'de Gitea hata log'ları alınamaz; ilgili onarımlar tahmin yerine insan incelemesi için durur.
- **Güvenilmeyen worker, güvenilir Publisher.** Pi worker'ları `--network=none` Podman sandbox'ında çalışır; SCM token'ı, daemon sırları veya gerçek model anahtarları yoktur. Daemon tarafındaki egress proxy üst kaynak kimlik bilgilerini tutar ve kısa ömürlü, role sınırlı proxy token'ları verir.
- **Fail-closed yayın doğrulaması.** Her push, ready geçişi, review, reply ve label değişikliği güncel yetkilendirme, head, diff, sanitizasyon ve quick-action/chat-ops doğrulamasından geçer. Belirsizlik otomasyonu durdurur, tahmin etmez.
- **Yalnızca Draft, birleştirme insanda.** Steward asla approve veya merge etmez. Retro belleği insan onayına kadar beklemede kalır; retro değişiklikleri prompts/docs önerileri ve bekleyen bellek ile sınırlıdır.

## Çalışma modeli

Steward varsayılan olarak yalnızca API kullanan `observe` modundadır; sağlayıcı, Git, label, comment veya review yazması yapmaz. Depoyu gözlemleyip platform CI, dal/etiket koruması ve sağlayıcı kimlik bilgilerini doğruladıktan sonra `draft-pr` moduna geçin. Üretim `draft-pr` yazmaları dağıtım konteyner imajını, iç içe rootless Podman'ı ve digest ile sabitlenmiş worker imajını gerektirir; `process` sandbox modu yalnızca birim testleri ve tüm depoları observe olan kurulumlar içindir.

Dağıtım kılavuzu Helm chart ve docker compose dağıtımını, yapılandırmayı, `doctor` kontrollerini, PostgreSQL seçeneğini ve geri almayı kapsar. Katılım kontrol listesi sağlayıcı token'larını, label'ları, required checks'i, insan onayı gerektiren dağıtım job'larını ve CI izin gereksinimlerini kapsar.

## Dağıtım

Steward, güvenilir daemon (Python 3.12 + steward + rootless Podman + Git, uid 10001) ve güvenilmeyen worker (Node + Pi + Git + `socat` + egress forwarder; imajın varsayılan entrypoint'i) rollerini birlikte üstlenen **tek bir konteyner imajı** `ghcr.io/omagents/steward` olarak dağıtılır. Daemon kendi konteynerinde çalışır ve worker'ları **daemon konteyneri içinde iç içe rootless Podman** ile başlatır (tasarım belirtimi seçenek B). Dağıtım yalnızca Helm chart veya docker compose ile yapılır; systemd unit yoktur ve `pip install` bir geliştirici iş akışıdır, dağıtım yöntemi değildir.

**İmaj etiketleri:** `main` dalına her push `ghcr.io/omagents/steward:canary` imajını yayımlar. Bir sürüm (git etiketi `v*`) `ghcr.io/omagents/steward:<version>` ve `:latest` imajlarını ve `ghcr.io/omagents/charts/steward:<version>` chart'ını yayımlar. Chart yalnızca sürümde oluşturulur. Üretimde `agent.image` (worker imajı; daemon ile aynı artefakt) digest ile sabitlenir: `ghcr.io/omagents/steward@sha256:...`.

### Helm chart

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl logs -f deploy/steward
```

Asgari `values.yaml` (varsayılanlar `charts/steward/values.yaml` içinde):

```yaml
image:
  repository: ghcr.io/omagents/steward
  tag: <v>                       # release version; :canary tracks main
config: |                        # rendered verbatim into a ConfigMap at /etc/steward/steward.yaml
  version: 1
  server:
    state_dir: /var/lib/steward/state
  storage:
    backend: sqlite
    sqlite_path: /var/lib/steward/state/state.db
  providers: []
  agent:
    sandbox: podman
    image: ghcr.io/omagents/steward@sha256:<digest>   # same image as the daemon; pinned by digest
  repos: []
secrets:                         # referenced from config as env:NAME (or use existingSecret)
  STEWARD_MODEL_API_KEY: ...
persistence:
  enabled: true
  size: 10Gi
```

### docker compose

```bash
docker compose -f deploy/compose/docker-compose.yaml up -d
```

Compose dosyası `./steward.yaml` dosyasını `/etc/steward/steward.yaml` olarak salt okunur bağlar, secret'ları `.env` dosyasından okur (`env:NAME` referansları için) ve durumu `steward-data` biriminde `/var/lib/steward` altında tutar. Üretimde imajı digest ile sabitleyin.

### Güvenlik bağlamı (seçenek B)

İç içe rootless Podman, `/proc` tamamen görünürken iç içe konteynerler çalıştırabilmek için daemon konteynerinin `privileged: true` ile çalışmasını gerektirir. Daemon süreci uid/gid 10001 olarak kalır; worker konteynerleri ayrı kullanıcı ad alanlarında `--network=none` ve SCM/daemon kimlik bilgileri olmadan çalışır. Chart ve Compose bu privileged varsayılanı kullanır; bu paketleme, üretim kabulü ve openstor pilot kapılarını ortadan kaldırmaz.

## Bağımlılık güncellemesi uyumluluk incelemesi

Steward, Dependabot veya Renovate gibi bot hesaplarının açtığı bağımlılık yükseltme değişiklik isteklerini inceleyebilir. Bu özellik isteğe bağlıdır ve varsayılan olarak kapalıdır. Bir depo için etkinleştirildiğinde Steward, yazarı yapılandırılmış bot listesinde olan, açık ve birleştirilmemiş, fork olmayan değişiklik isteklerini seçer ve yalnızca bağımlılık manifest'leri ile lockfile'ları değiştiren istekler için kanıta dayalı bir `compatible` / `incompatible` / `unverifiable` kararı verir. Kanıt belirleyicidir: daemon'ın yürüttüğü hizalama grupları ile engines / peer bağımlılığı kısıt denetimleri ve manifest ile lockfile diff'i. Sürüm notları kanıt olarak kullanılmaz.

Yapılandırma anahtarları:

- `dependency_bots` —— bot yazar listeleri; en üst düzeyde bir kez tanımlanır ve depolar tarafından ada göre referans verilir. Bot oturum adları platforma göre farklılık gösterdiğinden her takma ad sağlayıcı **türüne** (`github`, `gitea`, `gitlab`) göre anahtarlanır. Bir deponun sağlayıcı türü için liste içermeyen bir takma ad yükleme sırasında hataya yol açar; hiçbir deponun referans vermediği bir takma ad geçersiz yapılandırma olarak reddedilir.
- `dependency_review.enabled` —— varsayılan `false`. Etkinleştirmek aynı depoda `review: true` gerektirir.
- `dependency_review.authors` —— `dependency_bots` içindeki bir takma ad veya tek depolu kurulumlar için boş olmayan bir bot oturum adı satır içi listesi.
- `dependency_review.post_comment` —— varsayılan `false`: karar yalnızca yerel ticket'ta saklanır. `true` olduğunda tek bir inceleme yorumu olarak gönderilir.
- `dependency_review.groups` —— hizalama ve kısıt kuralları. Her grubun `name` (depo içinde benzersiz), `packages` (tam paket tanımlayıcıları, glob yok), `require_aligned: true` (her paket değişen manifest'lerde tek bir sürüme çözülmelidir) alanları ve isteğe bağlı olarak bir engine anahtarını aynı gruptaki bir pakete eşleyen `engines` eşlemesi bulunur.
- `dependency_review.max_manifest_paths` (varsayılan `20`) ve `dependency_review.max_manifest_bytes` (varsayılan `1048576`) —— değişen manifest yolu sayısı bu sayıyı aşarsa sınıflandırmayı reddeder; bir manifest bu bayt sayısını aşarsa okumayı reddeder.

Karar tavsiye niteliğindedir ve bir değişiklik isteğini asla onaylamaz veya birleştirmez. Steward hiçbir zaman lockfile yazmaz; lockfile'lar değişiklik isteği içinde gelir. Bot listesi `allowed_authors` listesinden ayrıdır; `allowed_authors` rastgele diff'lerin normal incelemesini yetkilendirir, bu nedenle bot hesaplarını `allowed_authors` listesine eklemeyin. Bağımlılık incelemesi hiçbir zaman label eklemez veya kaldırmaz; fork'lar ve bot olmayan yazarlar bu yol üzerinden asla incelenmez.

## Belgeler ve depo

- [Steward deposu](https://github.com/omagents/steward)
- [README ve en küçük yapılandırma](https://github.com/omagents/steward/blob/main/README.tr.md)
- [Tasarım belirtimi](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [Uygulama planı](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [Dağıtım kılavuzu](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) ve [depo katılım kontrol listesi](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [Katkı rehberi](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) ve [güvenlik politikası](https://github.com/omagents/steward/blob/main/SECURITY.md)
