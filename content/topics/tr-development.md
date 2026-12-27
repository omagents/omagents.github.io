+++
title = "Geliştirme ve sürüm"
description = "Depo yapısı, derleme ve test komutları, çevrimdışı cache ve paketlenmiş kurulum kapıları, tarayıcı doğrulaması ve paket sürüm sırası."
+++

## Geliştirme

[`omagents/omagents`](https://github.com/omagents/omagents) deposu; `packages/core`, `packages/opencode`, `packages/codex`, `packages/dsh` ve `packages/pi` paketlerini içeren özel bir npm-workspaces köküdür. Depodaki `.opencode/plugins/index.js` yalnızca bir geliştirme yeniden dışa aktarımıdır; ürün kodu paketlerin içinde yer alır. Derin araştırma şablonları `packages/core/skills/deep-research/templates/` altında kalır.

```bash
# Tüm kök ve çalışma alanı testleri
npm test

# Çevrimdışı yaşam döngüsü değerlendirmesi (core, LSP navigation/recovery veya all)
npm run test:eval -- --suite all

# DSH derleme ve test
npm run build --workspace @omagents/omagents-dsh && npm test --workspace @omagents/omagents-dsh

# Çevrimdışı cache seal'i doğrula, ardından paketlenmiş yapıt ve tarayıcı akışını doğrula
npm run cache:seal:offline
npm run pack:all
npm run test:packed
npm run test:browser
```

Ağı yalnızca açık hazırlık komutları `npm run cache:seed` ve `npm run browser:install` kullanabilir. `npm run test:packed` mevcut bir çevrimdışı seal gerektirir ve bir bağımlılık veya fingerprint eksikse hemen başarısız olur; `npm run test:browser` yalnızca `OMAGENTS_PLAYWRIGHT_EXECUTABLE` veya önceden hazırlanmış sabit Chromium'u kabul eder.

Her sürüm tek bir hizalanmış sürüm numarası kullanmalı ve beş paketin tamamını şu deterministik sırayla **birlikte derlemeli, test etmeli, paketlemeli ve yayımlamalıdır**:

`@omagents/core → @omagents/omagents → @omagents/omagents-codex → @omagents/omagents-dsh → @omagents/omagents-pi`

Her ortam Core'a bağımlı olduğu için önce Core yayımlanır. Ortamların sıralı olması yalnızca deterministik günlükler ve hata yönetimi içindir; ortamlar arasında birbirine bağımlılık yoktur. Doğrulama gereksinimleri ve mevcut platform/tarayıcı onay kapsamı için [CONTRIBUTING.md](https://github.com/omagents/omagents/blob/main/CONTRIBUTING.md) dosyasına bakın.

## Kaldırma

OmAgents paketini kaldırmak veya devre dışı bırakmak için seçtiğiniz ortamın eklenti yönetimini kullanın. DSH için yalın `@omagents/omagents-dsh` Loader satırını devre dışı bırakmak hem Host'u hem de Web Client'ı devre dışı bırakır. Pi için `pi remove @omagents/omagents-pi` komutunu çalıştırın veya `~/.pi/agent/settings.json` dosyasından ilgili girdiyi silin. Core yalnızca kurulu bir ortamın bağımlılığı olarak kalır. Python ortamları otomatik olarak silinmez.

## Lisans

MIT — bkz. [LICENSE](https://github.com/omagents/omagents/blob/main/LICENSE).
