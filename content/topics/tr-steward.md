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

Steward varsayılan olarak yalnızca API kullanan `observe` modundadır; sağlayıcı, Git, label, comment veya review yazması yapmaz. Depoyu gözlemleyip platform CI, dal/etiket koruması ve sağlayıcı kimlik bilgilerini doğruladıktan sonra `draft-pr` moduna geçin. Üretim `draft-pr` yazmaları Linux, Podman ve sabitlenmiş özetli worker imajı gerektirir; `process` sandbox modu yalnızca birim testleri ve tüm depoları observe olan kurulumlar içindir.

Dağıtım kılavuzu systemd servisini, yapılandırmayı, `doctor` kontrollerini, PostgreSQL seçeneğini ve geri almayı kapsar. Katılım kontrol listesi sağlayıcı token'larını, label'ları, required checks'i, insan onayı gerektiren dağıtım job'larını ve CI izin gereksinimlerini kapsar.

## Belgeler ve depo

- [Steward deposu](https://github.com/omagents/steward)
- [README ve en küçük yapılandırma](https://github.com/omagents/steward/blob/main/README.tr.md)
- [Tasarım belirtimi](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [Uygulama planı](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [Dağıtım kılavuzu](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) ve [depo katılım kontrol listesi](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [Katkı rehberi](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) ve [güvenlik politikası](https://github.com/omagents/steward/blob/main/SECURITY.md)
