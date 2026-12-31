+++
title = "Steward"
description = "GitHub, Gitea ve GitLab için kendi kendine barındırılan çoklu depo bakım ajanı; sandbox'lı Pi worker'ları, Draft değişiklik istekleri ve fail-closed yayın doğrulaması."
+++

## Genel bakış

[Steward](https://github.com/omagents/steward), tek makinede kendi kendine barındırılan GitHub / Gitea / GitLab çoklu depo bakım ajanıdır. Sağlayıcı URL'lerini, türlerini, token'ları ve açık depo izin listesini yapılandırın; Steward issue uygulamasını, issue yanıtı / triage (`steward:reply`), sınırlı platform CI onarımını, Ready for review geçişini, güvenilir PR/MR incelemesini, güvenlik güncellemelerini, dönemsel janitor temizliğini ve incelenmiş retro önerilerini ele alır.

**Proje durumu:** Uygulanmış MVP · Yayımlandı. MVP çalışma zamanı, CLI ve çevrimdışı testler uygulandı; yayımlandı (v0.3.1) ve pilot tamamlanmadı. Üretim draft-pr yazmaları için real-Podman, adversarial kabul ve openstor go/no-go listesi gerekir. Üretim draft-pr yazmaları için real-Podman, adversarial kabul ve openstor go/no-go listesi gerekir. Ayrıntı olarak, MVP çalışma zamanı bu depoda uygulanmıştır ve her push'ta CI ile doğrulanır: Python 3.12 ve 3.13 üzerinde PostgreSQL ile birim/sözleşme testleri, dağıtım imajıyla gerçek bir rootless-podman sandbox testi, tek kullanımlık Gitea 1.22.6 ve GitLab CE 17.5.2 üzerinde gerçek sağlayıcı E2E'si ve kind tabanlı bir Helm chart E2E'si. Dağıtım yalnızca Helm chart veya docker compose aracılığıyla desteklenir (systemd unit yoktur; `pip install` bir geliştirici iş akışıdır). Üretim `draft-pr` yazmaları için kalan iki kapı, adversarial kabul test paketi ve `docs/runbooks/pilot-openstor.md` içindeki pilot go/no-go kontrol listesidir. En son yayımlanan sürüm `v0.3.1`'dır (ilk sürüm `v0.1.0`); `:latest` sürümleri izler ve `:canary` `main` dalını izler.

## Güvenlik modeli

- **Platform CI dışarıda kalır.** Steward depo CI'sını entegre etmez veya çalıştırmaz. Yalnızca `steward/` dallarını push eder, Draft değişiklik istekleri açar ve sağlayıcı API'leri üzerinden check/pipeline sonuçları ve mevcut hata log'larını okur. MVP'de Gitea hata log'ları alınamaz; ilgili onarımlar tahmin yerine insan incelemesi için durur.
- **Güvenilmeyen worker, güvenilir Publisher.** Pi worker'ları `--network=none` Podman sandbox'ında çalışır; SCM token'ı, daemon sırları veya gerçek model anahtarları yoktur. Daemon tarafındaki egress proxy üst kaynak kimlik bilgilerini tutar ve kısa ömürlü, role sınırlı proxy token'ları verir.
- **Fail-closed yayın doğrulaması.** Her push, ready geçişi, review, reply ve label değişikliği güncel yetkilendirme, head, diff, sanitizasyon ve quick-action/chat-ops doğrulamasından geçer. Belirsizlik otomasyonu durdurur, tahmin etmez.
- **Yalnızca Draft, birleştirme insanda.** Steward asla approve veya merge etmez. Retro belleği insan onayına kadar beklemede kalır; retro değişiklikleri prompts/docs önerileri ve bekleyen bellek ile sınırlıdır.

## Çalışma modeli

Steward varsayılan olarak yalnızca API kullanan `observe` modundadır; sağlayıcı, Git, label, comment veya review yazması yapmaz. Depoyu gözlemleyip platform CI, dal/etiket koruması ve sağlayıcı kimlik bilgilerini doğruladıktan sonra `draft-pr` moduna geçin. Üretim `draft-pr` yazmaları dağıtım konteyner imajını, iç içe rootless Podman'ı ve digest ile sabitlenmiş worker imajını gerektirir; `process` sandbox modu yalnızca birim testleri ve tüm depoları observe olan kurulumlar içindir.

Bu sayfa dağıtım eğitimidir; sırasıyla kurulum, yapılandırma, doğrulama, işletme, yükseltme ve geri alma, sorun giderme bölümlerini içerir. [Dağıtım kılavuzu](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) aynı adımları tam token izinleri ve platform CI ön koşullarıyla ele alır; [katılım kontrol listesi](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md) her depo için sağlayıcı token'larını, label'ları, required checks'i, insan onayı gerektiren dağıtım job'larını ve CI izin gereksinimlerini kapsar.

## Kurulum

Steward, güvenilir daemon (Python 3.12 + steward + rootless Podman + Git, uid 10001) ve güvenilmeyen worker (Node + Pi + Git + `socat` + egress forwarder; imajın varsayılan entrypoint'i) rollerini birlikte üstlenen **tek bir konteyner imajı** `ghcr.io/omagents/steward` olarak dağıtılır. Daemon kendi konteynerinde çalışır ve worker'ları **daemon konteyneri içinde iç içe rootless Podman** ile başlatır (tasarım belirtimi seçenek B). Dağıtım yalnızca Helm chart veya docker compose ile yapılır; systemd unit yoktur ve `pip install` bir geliştirici iş akışıdır, dağıtım yöntemi değildir.

### Ön koşullar

- Pod'ları/konteynerleri **ayrıcalıklı modda (privileged)** ve kullanıcı ad alanlarıyla çalıştırabilen bir Kubernetes kümesi (Helm) veya Docker ana makinesi (compose). İç içe rootless Podman her worker için yeni bir procfs/sysfs bağlar; çekirdek buna yalnızca daemon konteynerinin kendi `/proc` ve `/sys` dizinleri tamamen görünürken izin verir. Konteyner çalışma zamanlarının `/proc` altına varsayılan olarak bağladığı maskelenmiş/salt okunur yollar bunu engeller (`operation not permitted`). Bu nedenle chart ve compose dosyası daemon konteynerini `privileged: true` olarak çalıştırır; ancak daemon **süreci** yine de ayrıcalıksız uid/gid 10001 olarak çalışır.
- Daemon'dan `ghcr.io` kayıt defterine ağ erişimi. `/var/lib/steward` birimi önceden doldurulmamışsa, worker imajını ilk kullanımda iç içe konteyner depolamasına çekmek için gereklidir.
- `/var/lib/steward` için kalıcı bir birim (durum veritabanı, ticket'lar, bellek, worker depolaması). Chart varsayılan olarak 10Gi PVC oluşturur; compose `steward-data` adlı birimi kullanır.
- Sağlayıcı token'ları ve bir model API anahtarı; secret olarak sağlanır (`steward.yaml` içinde `env:NAME` referansları).

### İmaj ve etiketler

`ghcr.io/omagents/steward`: `:canary` `main` dalını izler ve her push'ta yayımlanır (en son sürüm `v0.3.1` yayımlandı). Bir sürüm (git etiketi `v*`) `:<version>` ve `:latest` imajlarını ve `ghcr.io/omagents/charts/steward:<version>` chart'ını yayımlar; chart yalnızca sürümde oluşturulur. Üretimde `agent.image` (worker imajı; daemon ile aynı artefakt) digest ile sabitlenir: `ghcr.io/omagents/steward@sha256:...`. Daemon da aynı imajı kullanır (chart'ta `image.tag`, compose'ta `image:`).

### Tek satır kurulum

[`deploy/install.sh`](https://github.com/omagents/steward/blob/main/deploy/install.sh), Steward'ı varsayılan olarak `observe` modunda başlatır; bu mod yalnızca sağlayıcıdan okur ve depoya asla yazmaz. `steward.yaml` ve `docker-compose.yaml` dosyalarını işler, secret'ları yazdırmadan `.env` dosyasını `0600` modunda yazar, yapılandırmayı doğrular, imajı çeker, `steward db migrate` çalıştırır, daemon'u `up -d` ile başlatır, `steward doctor` çalıştırır ve yeniden çalıştırmak güvenlidir.

```bash
STEWARD_REPO_URL=... STEWARD_REPO_TOKEN=... STEWARD_MODEL_API_KEY=... curl -fsSL https://raw.githubusercontent.com/omagents/steward/main/deploy/install.sh | bash
```

Her şey ortam değişkenlerinden gelir; hiçbir şey sorulmaz ve hiçbir secret yazdırılmaz. Yazmaları etkinleştirmek için gerekli değişkenlere ek olarak `STEWARD_MODE=draft-pr STEWARD_REQUIRED_CHECKS=<check names>` (geçmesi gereken platform CI kontrol adları) ile yeniden çalıştırın ve pilot go/no-go listesini tamamlayın. Aşağıdaki Helm ve docker compose seçenekleri manuel yollar olarak kalır.

| Değişken | Gerekli | Varsayılan | Amaç |
| --- | --- | --- | --- |
| `STEWARD_REPO_URL` | evet | — | Bir veya daha fazla depo URL'si (boşlukla ayrılmış); her biri bir `repos[]` girdisi olur |
| `STEWARD_REPO_TOKEN` | evet | — | Sağlayıcı API token'ı; `.env` dosyasına yazılır ve `env:STEWARD_REPO_TOKEN` olarak başvurulur |
| `STEWARD_MODEL_API_KEY` | evet | — | Model upstream anahtarı; `.env` dosyasına yazılır ve `env:STEWARD_MODEL_API_KEY` olarak başvurulur |
| `STEWARD_REQUIRED_CHECKS` | `draft-pr` ile gerekli | — | Geçmesi gereken, boşlukla ayrılmış platform CI kontrol adları |
| `STEWARD_MODE` | hayır | `observe` | `observe` veya `draft-pr` |
| `STEWARD_PROVIDER` | hayır | `github` | `github`, `gitea` veya `gitlab` |
| `STEWARD_PROVIDER_URL` | hayır | sağlayıcı türünün genel örneği (ör. `https://github.com`) | Sağlayıcı temel URL'si; Gitea için varsayılan yalnızca `https://gitea.example.com` yer tutucusudur, bu yüzden açıkça ayarlayın |
| `STEWARD_IMAGE` | hayır | `ghcr.io/omagents/steward:canary` | Hem daemon hem worker'ları için kullanılan dağıtım imajı |
| `STEWARD_INSTALL_DIR` | hayır | `./steward` | `steward.yaml`, `docker-compose.yaml` ve `.env` dosyalarının oluşturulduğu dizin |
| `STEWARD_NO_START` | hayır | ayarlı değil | `1` dosyaları işler ve hiçbir docker komutu çalıştırmadan çıkar |
| `STEWARD_MODEL_UPSTREAM_URL` | hayır | `https://api.openai.com` | `egress_proxy.model_upstream_url` |
| `STEWARD_API_PROTOCOL` | hayır | `openai-responses` | `agent.api_protocol` |
| `STEWARD_MODEL` | hayır | `gpt-5.4` | `agent.model` |
| `STEWARD_AGENT_PROVIDER` | hayır | `openai` | `agent.provider` |
| `STEWARD_LOG_LEVEL` | hayır | `info` | `server.log_level` |

### Helm ile kurulum

Chart yalnızca sürümde bir OCI artefaktı olarak yayımlanır (`ghcr.io/omagents/charts/steward:<version>`). Daemon yapılandırmasını, yapılandırmanın başvurduğu secret'ları ve kalıcı birimi sağlayan bir `values.yaml` ile kurun:

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl get pods -l app.kubernetes.io/name=steward
kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml
```

Asgari `values.yaml` (varsayılanlar [`charts/steward/values.yaml`](https://github.com/omagents/steward/blob/main/charts/steward/values.yaml) içinde):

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

Chart'ın dağıttıkları:

- `config` değerini olduğu gibi `steward.yaml` olarak tutan ve `/etc/steward/steward.yaml` altına salt okunur bağlayan bir `ConfigMap`; `secrets` bir `Secret` olarak işlenir (veya `existingSecret` ile mevcut bir Secret yeniden kullanılır) ve konteyner ortamına enjekte edilir — `config` içindeki `env:NAME` referansları bunları çözer.
- `/var/lib/steward` altına bağlanan bir `PersistentVolumeClaim` (`persistence`, varsayılan 10Gi, `ReadWriteOnce`).
- Tam olarak tek replikaya sahip bir `Deployment` (`Recreate`; daemon durumu üzerinde tek yazıcı kilidi tutar) ve her başlatmada `steward db migrate --config /etc/steward/steward.yaml` komutunu çalıştıran bir `db-migrate` initContainer'ı; böylece daemon ve `doctor` her zaman geçirilmiş bir şema bulur.
- Konteyner komutu `steward run --config /etc/steward/steward.yaml` (imajın varsayılan entrypoint'i worker rolüdür) ve `automountServiceAccountToken: false`.

### docker compose ile kurulum

[`deploy/compose/docker-compose.yaml`](https://github.com/omagents/steward/blob/main/deploy/compose/docker-compose.yaml) eksiksiz compose modelidir: aynı imaj, `command: steward run --config /etc/steward/steward.yaml`, `STEWARD_CONFIG=/etc/steward/steward.yaml`, `steward.yaml` içindeki `env:NAME` referanslarının işaret ettiği secret'ları tutan isteğe bağlı bir `.env` dosyası, `/etc/steward/steward.yaml` olarak salt okunur bağlanan `./steward.yaml`, `/var/lib/steward` altındaki `steward-data` adlı birim, `shm_size: 256m` ve `privileged: true`.

```bash
mkdir -p ~/steward && cd ~/steward
curl -fsSLO https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
# Üretimde imaj digest'ini sabitleyin: docker-compose.yaml içindeki `image:` değerini düzenleyin.
# ./steward.yaml (aşağıdaki "Yapılandırma" bölümüne bakın) ve env:NAME ile başvurulan secret'ları içeren .env dosyasını oluşturun:
#   STEWARD_GITHUB_TOKEN=...
#   STEWARD_MODEL_API_KEY=...
docker compose up -d
docker compose exec steward steward db migrate --config /etc/steward/steward.yaml
docker compose exec steward steward doctor --config /etc/steward/steward.yaml
```

Compose'ta initContainer yoktur; bu nedenle `doctor` öncesinde `steward db migrate` komutunu bir kez kendiniz çalıştırın. Çalışan daemon o anda yazma kilidini tutuyorsa komut bir kilit hatası bildirir; yalnızca yeniden deneyin.

### Güvenlik bağlamı gereksinimleri

Daemon konteyneri `privileged: true` (chart'ta `securityProfile: privileged`, compose'ta `privileged: true`) ile, `allowPrivilegeEscalation: true` ve `SYS_ADMIN` yeteneğiyle çalışır. Bunun nedeni daemon değil, iç içe çalışma zamanıdır: rootless Podman her worker için yeni bir procfs ve sysfs bağlamalı ve `/proc/sys` altındaki `ping_group_range` değerini yazmalıdır; daemon konteynerinin kendi `/proc` dizininde maskelenmiş veya salt okunur alt bağlar olduğunda (containerd ve Docker varsayılanı) çekirdek bu bağları reddeder ve bu durum `operation not permitted` olarak görünür (kind üzerinde hem `crun` hem `runc` ile gözlemlendi). Chart'ın `securityProfile: restricted` seçeneği yalnızca maskelenmiş/salt okunur `/proc` yolları olmayan çalışma zamanları içindir.

Yalıtılmış kalanlar:

- Daemon **süreci** asla root olarak çalışmaz: pod güvenlik bağlamı `runAsNonRoot: true` ve uid/gid 10001'dir (`fsGroup` 10001); imajdaki `steward` kullanıcısı durum biriminin sahibidir.
- Worker konteynerleri daemon'un hiçbir ayrıcalığını miras almaz: iç içe rootless Podman üzerinden `--network=none` ile çalışır; ayrı bir kullanıcı ad alanı, SCM token'ı yok, daemon sırrı yok, gerçek model anahtarı yoktur. Yalnızca görev çalışma alanı ve egress Unix soketi bağlanır ve her model çağrısı kısa ömürlü bir proxy token'ı taşır.
- Daemon pod'u bir hizmet hesabı token'ı bağlamaz (`automountServiceAccountToken: false`); dal push eden veya sağlayıcı yazma API'lerini çağıran yalnızca güvenilir, daemon tarafındaki Publisher'dır.

## Yapılandırma

Daemon yapılandırması tek bir `steward.yaml` dosyasıdır (`version: 1`; [`config/steward.example.yaml`](https://github.com/omagents/steward/blob/main/config/steward.example.yaml) dosyasına bakın). Chart'ta `config` değeridir (ConfigMap olarak işlenir); compose'ta `./steward.yaml` dosyasıdır. Konteyner içindeki durum yolları kalıcı birimde bulunmalıdır (`/var/lib/steward/...`), bir ev dizini altında olamaz.

Secret'lar satır içine gömülmez, referansla verilir: `env:NAME` bir konteyner ortam değişkenini okur (Helm `secrets`/`existingSecret`, compose `.env`), `file:/path` konteyner içindeki bir dosyayı okur, düz metin değer yalnızca bir uyarıyla kabul edilir. Loopback olmayan sağlayıcı ve üst kaynak URL'leri HTTPS kullanmalı ve kimlik bilgisi içermemelidir.

```yaml
version: 1

server:
  name: steward
  state_dir: /var/lib/steward/state   # ticket'lar, bellek, SQLite veritabanı, worker depolaması, yazıcı kilidi
  poll_interval_seconds: 60
  log_level: info

storage:
  backend: sqlite                      # sqlite (varsayılan) veya postgres
  sqlite_path: /var/lib/steward/state/state.db
  # postgres_dsn: env:STEWARD_DATABASE_URL   # backend postgres olduğunda zorunlu

providers:                             # github | gitea | gitlab
  - name: github
    type: github
    url: https://github.com
    auth_type: token                   # token (tüm sağlayıcılar) veya github_app (yalnızca GitHub)
    token: env:STEWARD_GITHUB_TOKEN
    # auth_type: github_app
    # app_id: 123456
    # installation_id: 789012
    # private_key: file:/etc/steward/github-app.pem
  - name: gitea
    type: gitea
    url: https://gitea.example.com
    token: env:STEWARD_GITEA_TOKEN
    wip_prefixes: ["WIP: ", "[WIP] "]  # sunucu tarafındaki WORK_IN_PROGRESS_PREFIXES ile eşleşmelidir
  - name: gitlab
    type: gitlab
    url: https://gitlab.example.com
    token: env:STEWARD_GITLAB_TOKEN

agent:
  runtime: pi-rpc
  sandbox: podman                      # her draft-pr deposu için zorunlu; process yalnızca observe/test içindir
  image: ghcr.io/omagents/steward@sha256:<digest>   # dağıtım imajının kendisi; digest'i sabitleyin
  container_uid: 10001
  container_gid: 10001
  container_socket_path: /var/lib/steward/state/run/egress.sock   # worker'ların egress proxy'ye ulaştığı soket
  provider: openai                     # üst kaynak/kimlik doğrulama sağlayıcısı
  api_protocol: openai-responses       # openai-completions | openai-responses | anthropic-messages
  model: gpt-5.4
  model_proxy_url: http://127.0.0.1:18765   # konteyner içi forwarder; yalnızca origin, /v1 eki yok
  proxy_token_ttl_seconds: 3600        # worker'lar yalnızca kısa ömürlü bir proxy token'ı tutar
  max_patch_bytes: 2097152
  max_worker_output_bytes: 8388608
  timeout_seconds: 3600

egress_proxy:
  socket_path: /var/lib/steward/state/run/egress.sock   # daemon tarafından durum dizininin yanında oluşturulur
  model_upstream_url: https://api.openai.com             # yalnızca origin
  model_upstream_token: env:STEWARD_MODEL_API_KEY
  model_auth_header: Authorization      # Authorization veya x-api-key
  max_requests_per_task: 100
  max_total_tokens_per_task: 500000
  max_response_bytes_per_task: 16777216
  model_allowed_methods_paths:
    - [POST, /v1/chat/completions]
    - [POST, /v1/responses]
    - [POST, /v1/messages]
  osv_upstream_url: https://api.osv.dev
  osv_proxy_prefix: /osv
  osv_allowed_methods_paths:
    - [POST, /v1/query]
    - [POST, /v1/querybatch]
    - [GET, /v1/vulns/*]
  allowed_routes: [model, osv]          # yalnızca çıkarım ve OSV

retro:
  enabled: false                        # true olduğunda target_repo yapılandırılmış bir deponun anahtarı olmalıdır
  target_repo: ""
  interval_days: 7

repos:
  - url: https://github.com/openstor/openstor   # ana makine adı belirtilen sağlayıcıyla eşleşmelidir
    provider: github
    language: go
    mode: observe                       # observe | draft-pr; observe ile başlayın
    required_checks: [test]             # draft-pr boş olmayan required_checks gerektirir (veya allow_empty_required_checks: true)
    approval_gated_checks: []           # insan onaylı dağıtım/secret job'ları; required_checks ile çakışmamalı
    non_blocking_checks: []             # bilgilendirici kontroller; required_checks ile çakışmamalı
    review: false                       # varsayılan kapalı; yalnızca steward/ dalları ve allowed_authors, fork'lar asla
    review_draft: false
    allowed_authors: []                 # ör. [duanhongyi]
    security:                           # OSV güvenlik güncellemeleri
      ecosystem: none                   # go | python | node | helm | docker | none
      feeds: [osv]
      interval_hours: 168
    janitor: false                      # dönemsel küçük refaktörler
    janitor_interval_hours: 168
    protected_paths: []
```

Yükleyicinin (`src/steward/config.py`) zorladığı temel kurallar: `version` `1` olmalıdır; `providers[].type` `github`, `gitea`, `gitlab` değerlerinden biridir; `auth_type` her sağlayıcıda `token`, `github_app` yalnızca GitHub'dır (bu durumda `app_id`, `installation_id` ve `private_key` gerekir); `repos[].provider` yapılandırılmış bir sağlayıcıyı adlandırmalı ve depo ana makine adı onunla eşleşmelidir; `mode` `observe` veya `draft-pr`dir ve `draft-pr`, `allow_empty_required_checks: true` olmadan `agent.sandbox: podman` ile boş olmayan bir `required_checks` gerektirir; `agent.sandbox` `podman` veya `process`tır; `agent.api_protocol` yukarıdaki üç değerden biridir; `egress_proxy.socket_path`, `model_upstream_url` ve `model_upstream_token` zorunludur; `storage.backend` `sqlite` veya `postgres`tir (ikincisi `postgres_dsn` gerektirir); `retro.enabled`, `retro.target_repo` değerinin yapılandırılmış bir depo anahtarı olmasını gerektirir; her düzeydeki bilinmeyen anahtarlar reddedilir. `@sha256:` digest'i olmayan bir `agent.image` ve düz metin secret'lar bir uyarıyla yüklenir.

Başlatmadan önce doğrulayın:

```bash
steward validate-config --config /etc/steward/steward.yaml
```

Tüm uyarıları yazdırır, ardından `configuration valid: <n> provider(s), <m> repositor(y/ies)` yazar; bir hata durumunda ilk `config error` ile çıkış kodu 1'de sona erer.

## Doğrulama

`steward db migrate` komutundan sonra `steward doctor` komutunu daemon konteyneri içinde çalıştırın — Helm ile `kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml`, compose ile `docker compose exec steward steward doctor --config /etc/steward/steward.yaml`. Yalnızca her kontrol geçtiğinde çıkış kodu 0 verir ve her kontrol için bir satır yazdırır:

- **Şema geçiş durumu** — `database schema version <n> is current` veya `database schema is not migrated ...; run `steward db migrate`` (kontrolün kendisi asla DDL çalıştırmaz).
- **Sağlayıcı kimlik doğrulaması** — her sağlayıcı token'ı platformla doğrulanır (`provider <name>: authenticated as <login>`); GitHub App kimlik doğrulaması kurulumun bot hesabını (`{slug}[bot]`) çözer.
- **Depo sondaları** — her `repos[]` girdisi sağlayıcı API'si üzerinden sonda edilir: depo meta verileri, check/status/log okuma yeteneği (GitHub: `check-runs`, commit durumları, Actions çalıştırmaları; özel depolarda `check-runs` için 403 kontrolü başarısız kılar), GitHub'da varsayılan Actions iş akışı izinleri ve GitLab'da korumalı etiketler. API'nin doğrulayamadığı her şey uyarı olarak işaretlenir.
- **Sabitlenmiş worker imajındaki Pi CLI yalıtım bayrakları** — iç içe rootless çalışma zamanı üzerinden `podman run --rm --network=none <agent.image> pi --help` çalıştırılır (bu, worker imajını ilk kullanımda çeker) ve çıktı zorunlu bayrakları (`--mode`, `--no-session`, `--no-context-files`, `--no-extensions`, `--no-skills`, `--tools`) içermelidir.
- **Model proxy duman testi** — `egress_proxy.socket_path` yanında kendi soketinde geçici bir egress proxy başlatılır, bir proxy token'ı verilir ve iptal edilir, ardından soket kaldırılır; `doctor` gerçek model anahtarını asla üst kaynağa göndermez.
- **Retro notu** — `retro.enabled` ayarlandığında, hedef deponun required_checks'inin Draft değişiklik isteklerinde çalışması gerektiği hatırlatması.

Yalnızca observe olan ve `agent.sandbox: process` kullanan bir yapılandırma Podman/Pi kontrollerini atlar.

## İşletme

Daemon `steward run --config /etc/steward/steward.yaml` komutudur (chart ve compose ikisi de bunu başlatır); `steward run --once` tek bir yoklama turu çalıştırır ve bir JSON özeti yazdırır. Aşağıdaki komutların tümü `--config <path>` alır (`STEWARD_CONFIG` ile de sağlanabilir) ve `kubectl exec` veya `docker compose exec` aracılığıyla konteyner içinde çalıştırılır.

```bash
steward ticket list --config /etc/steward/steward.yaml        # iş anahtarı, tür, durum, deneme, sıfırlama nesli
steward scan --once --kind issue --config /etc/steward/steward.yaml   # salt okunur: aday işleri listeler, sağlayıcıya yazmaz
```

- `steward ticket list` her ticket'ın durumunu (`needs_human`, `superseded`, `waiting_ci` vb.), deneme ve sıfırlama neslini ve bağımlılık incelemesi ticket'larının kararını gösterir.
- `steward scan [--once] [--kind issue|reply|ci-fix|ready|review|dep-review|janitor|security|retro]` yapılandırılmış sağlayıcıları okur ve aday iş öğelerinin JSON listesi ile hataları yazdırır; platforma veya ticket deposuna hiçbir şey yazmaz.
- Durdurulan iş açık bir operatör sıfırlaması gerektirir: `steward ticket reset --work-key <key> --config ...` (canlı dal başı son yayımlanan baştan farklıysa `--adopt-head <sha>` ekleyin; kapanmış ancak birleştirilmemiş bir değişiklik isteğinden sonra yeniden uygulamak için `--reopen-closed-cr` ekleyin) ve insan tarafından yapılan bir push'u kaydetmek için `steward ticket adopt-head --repo <repo_key> --cr <n> --sha <sha> --config ...`. [Dağıtım kılavuzu](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) kesin kuralları belgeler (önce `steward:needs-human`/`steward:skip` kaldırılmalıdır, etkin ticket'lar sıfırlanamaz, birleştirilmiş değişiklik istekleri asla yeniden açılmaz).
- Retro belleği veridir, otorite değil: `steward memory list --pending`, `steward memory approve --id <id>`, `steward memory reject --id <id>`, `steward memory search <query>`, `steward memory export --dir <dir>`; yalnızca onaylanmış girdiler promptlara enjekte edilir. `steward retro --once` bir retro döngüsü çalıştırır. [Retro kılavuzu](https://github.com/omagents/steward/blob/main/docs/runbooks/retro-and-evolution.md) inceleme akışını kapsar.
- `steward run --once`, `steward retro --once` ve `steward db migrate` daemon'un tek yazıcı kilidini (`state_dir` içindeki `steward.lock`) alır. Daemon bir döngünün ortasındayken bunları çalıştırmayın: önce Deployment'ı sıfıra ölçeklendirin (`kubectl scale deployment/steward --replicas=0`) veya `docker compose stop steward` çalıştırın, ardından daemon'u geri getirin.

Neyin nerede bulunduğu:

- Daemon çıktısı konteynerin stdout/stderr'ine gider: `kubectl logs -f deploy/steward` veya `docker compose logs -f steward`. Ayrı bir daemon günlük dosyası yoktur.
- Kalıcı olması gereken her şey `/var/lib/steward` birimindedir: `server.state_dir` (SQLite veritabanı, ticket'lar, bellek, yazıcı kilidi, egress soketi ve depo başına worker çalışma alanları ile görev yapıtları), worker imajlarının iç içe konteyner depolaması; PostgreSQL kullanıldığında yalnızca durum veritabanı `storage.postgres_dsn` adresine taşınır.
- Yeni depolara `mode: observe` ile başlayın, günlüklerde `steward scan --once` ve tam bir yoklama döngüsünü doğrulayın, ardından [pilot kılavuzunda](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md) anlatıldığı gibi `draft-pr` moduna geçin.

## Yükseltme ve geri alma

- **Helm.** Chart sürümünü sabitleyin ve bilinçli olarak yükseltin: `helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <new-v> -f values.yaml` (`image.tag` ve `agent.image` digest'ini de güncelleyin). `db-migrate` initContainer'ı her başlatmada çalışır. `helm history steward` ve `helm rollback steward <revision>` ile geri alın; durumu kaybetmeden durdurmak için `kubectl scale deployment/steward --replicas=0` (PVC korunur).
- **docker compose.** `image:` değerini yeni, digest ile sabitlenmiş sürüme değiştirin ve `docker compose up -d` çalıştırın, ardından `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml` çalıştırın. Önceki imaj digest'ini geri yükleyip `docker compose up -d` komutunu yeniden çalıştırarak geri alın; `docker compose stop steward` daemon'u durdurur ve `steward-data` birimini korur.
- **Worker imajı.** `agent.image`, yeni veya önceki digest'i gösterecek şekilde değiştirilip daemon yeniden başlatılarak bağımsız olarak yükseltilir ve geri alınır; daemon ilk kullanımda onu iç içe depolamaya çeker.
- **Acil durdurma.** Tüm depoları `mode: observe` yapın ve yeniden başlatın ya da depoyu `repos` listesinden çıkarın; bir issue veya değişiklik isteğine `steward:skip` veya `steward:needs-human` etiketini ekleyerek o işi durdurun. Bir token'ı döndürmek, chart'ın `secrets`/`existingSecret` değerini veya compose'un `.env` dosyasını güncelleyip yeniden başlatmak demektir.

## Sorun giderme

- **İç içe Podman, `/proc` veya `/sys` bağlanırken `operation not permitted` hatası veriyor.** Daemon konteyneri, iç içe çalışma zamanı için yeterince ayrıcalıklı değil: çekirdek, rootless Podman'ın yeni bir procfs/sysfs bağlamasına yalnızca daemon konteynerinin kendi `/proc` ve `/sys` dizinleri tamamen görünürken izin verir. Chart'ın `securityProfile: privileged` ayarını (`privileged: true`, `allowPrivilegeEscalation: true`, `SYS_ADMIN`) ve compose dosyasının `privileged: true` ayarını koruyun; `securityProfile: restricted` yalnızca maskelenmiş/salt okunur `/proc` yolları olmayan bir çalışma zamanında alternatiftir. Bu durumda `doctor`, Pi CLI kontrolünde fail closed davranır.
- **Worker imajı çekilemiyor (`doctor` `could not run 'pi --help' inside the pinned image` bildiriyor veya iç içe çekme reddediliyor).** Daemon'un `ghcr.io` adresine erişimi olmalı ve `ghcr.io/omagents/steward` paketi çeken taraf için okunabilir olmalıdır: özel bir paket anonim olarak çekilemez. Paketi herkese açık yapın (veya imajı `/var/lib/steward` birimine önceden yerleştirin) ve daemon pod'unun kendi imajı için chart'ta `image.pullSecrets` yapılandırın. `kubectl exec deploy/steward -c steward -- podman pull <agent.image>` ile doğrulayın.
- **GitLab'ın `/-/readiness` veya `/-/health` uç noktası başka bir ana makineden 403 döndürüyor.** GitLab, readiness/health uç noktalarını varsayılan olarak `127.0.0.0/8` ile kısıtlar; başka bir adresten yapılan bir yoklama `gitlab.rb` içindeki `gitlab_rails['monitoring_whitelist']` ile izin verilmelidir. Bu, kendi GitLab izlemenizi etkiler; Steward'ın API çağrılarını (token ile `/api/v4` kullanan) etkilemez.
- **`doctor` veya `scan` komutu `database schema is not migrated ... run `steward db migrate`` yazdırıyor.** Şema geridedir: chart'ta `db-migrate` initContainer'ı her başlatmada geçişleri uygular (`kubectl logs <pod> -c db-migrate` komutuna bakın); compose'ta `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml` çalıştırın ve daemon bir döngünün ortasındayken kilit hatası verirse yeniden deneyin. `doctor` ve `scan` asla kendi başlarına geçiş yapmaz.
- **Push'tan hemen sonra GitLab değişiklik isteğinin diff'leri veya pipeline'ları eksik.** GitLab, MR diff'lerini ve head pipeline ilişkilendirmesini eş zamanlı olmayan şekilde (Sidekiq) hesaplar: diff uç noktası kısa süreliğine 500 döndürebilir veya hiç girdi vermeyebilir ve `head_pipeline` kısa süreliğine ayarlanmamış olabilir. Sınırlı bir bekleme ve yeniden deneme normaldir; Steward, daraltılmış veya çok büyük bir diff için tahmin etmek yerine fail closed davranır.
- **`steward run --once`, `steward retro --once` veya `steward db migrate` komutu `lock error` veriyor.** Tek yazıcı kilidini başka bir süreç tutuyor. Daemon'u durdurun (`kubectl scale deployment/steward --replicas=0` veya `docker compose stop steward`), komutu çalıştırın, ardından daemon'u geri getirin.
- **Başlangıçta `config error`.** Yükleyici bilinmeyen anahtarları, loopback olmayan HTTPS olmayan URL'leri, URL'lere gömülü kimlik bilgilerini, değişkeni ayarlanmamış `env:NAME` referanslarını ve `agent.sandbox: podman` olmayan veya `required_checks` olmayan `draft-pr` depolarını reddeder. Kesin mesaj için `steward validate-config --config /etc/steward/steward.yaml` komutunu çalıştırın.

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

## Durum raporu hedefi

Steward, özel bir durum deposunda operatöre yönelik bir durum issue'sunu güncel tutabilir. Raporlama tek yönlüdür: Steward bir genel bakış issue'sunu yeniden yazar ve insan gerektiren her öğe için bir izleme issue'su açar; yorumları veya komutları asla geri okumaz.

```yaml
status_reports:
  drycc-status:
    provider: github                # provider name, as in repos[]
    repo: https://github.com/drycc/steward-status
    issue_title: Steward status     # default
    min_interval_seconds: 300       # minimum seconds between overview rewrites
    # webhook:                      # optional chat sink; absent = disabled
    #   url: env:STEWARD_STATUS_WEBHOOK_URL   # secret reference; https for non-loopback hosts, no redirects
    #   format: slack               # slack (default) | json
    #   events: [overview, track_open, track_close]   # default: all three

repos:
  - url: https://github.com/drycc/steward-status
    provider: github
    mode: draft-pr                  # status repository; not scanned, runs no workers
  - url: https://github.com/drycc/builder
    provider: github
    mode: observe
    status_report: drycc-status     # report this repository under this alias
```

- `status_reports` takma adları sağlayıcı **adı** ile anahtarlanır (`dependency_bots` sağlayıcı türüyle anahtarlanır). Her takma ad en az bir depo tarafından referans edilmelidir; hiçbir deponun referans etmediği takma ad yükleme sırasında reddedilir.
- Durum deposu izin listesinde yer alan bir `draft-pr` deposu olmalıdır. Worker güvenlik gereksinimlerinden (`required_checks`, `agent.sandbox: podman`) muaftır ve bakım ayarlarını (`review`, `janitor`, `security.ecosystem`, `dependency_review`) taşıyamaz.
- Hedef kitle politikası: durum deposunun okunabilirliği, rapor gönderen her deponun okunabilirliğinden daha geniş olamaz. Raporlar depo adlarını, ticket türlerini ve durumlarını, bağlantıları ve temizlenmiş başlık ve nedenleri içerir; asla gizli bilgi içermez.
- Davranış: genel bakış yalnızca raporlanabilir durum değiştiğinde ve `min_interval_seconds` başına en fazla bir kez yeniden yazılır. İzleme issue'sunun başlığı `[needs human] ...` şeklindedir; öğe artık insan gerektirmediğinde kapanır ve bir insan kapattıktan sonra yeniden açılmaz. `steward status [--alias <name>] [--json]` raporu salt okunur olarak gösterir; `steward doctor` her takma adı genel bakış issue durumuyla listeler.
- İsteğe bağlı sohbet webhook'u: `status_reports.<alias>.webhook`, her durum değişikliğinde (`overview`, `track_open`, `track_close`) Slack uyumlu (varsayılan `format: slack`) veya genel JSON uç noktasına tek bir mesaj gönderir. Olaylar en fazla bir kez iletilir ve bir insanın kapattığı issue için gönderilmez; yük yalnızca depo anahtarlarını, sayıları, bağlantıları ve kapanış nedenlerini içerir — issue başlıkları veya ticket nedenleri asla. URL bir gizli değer sayılır (`env:`/`file:` önerilir; loopback dışı HTTPS, yönlendirme izlenmez, 10 sn zaman aşımı) ve yalnızca daemon onu çağırır. Aynı hedef kitle politikası sohbet kanalı için de geçerlidir.

## Belgeler ve depo

- [Steward deposu](https://github.com/omagents/steward)
- [README ve en küçük yapılandırma](https://github.com/omagents/steward/blob/main/README.tr.md)
- [Tasarım belirtimi](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [Uygulama planı](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [Dağıtım kılavuzu](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) ve [depo katılım kontrol listesi](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [openstor pilot go/no-go kontrol listesi](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md) ve [sağlayıcı canlı E2E kılavuzu](https://github.com/omagents/steward/blob/main/docs/runbooks/provider-e2e.md)
- [Katkı rehberi](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) ve [güvenlik politikası](https://github.com/omagents/steward/blob/main/SECURITY.md)
