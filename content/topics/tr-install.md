+++
title = "Kurulum"
description = "OpenCode, Codex, DeepSeek Harness veya Pi paketini seçin, host kurulum programıyla kurun ve çalışma zamanı gereksinimlerini doğrulayın."
+++

## Host kurulum programları

Kullandığınız ortam (host) için uygun paketi seçin. Kurulum aracı konumsal bir ortam argümanı almaz.

```bash
# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi
```

Kurulumdan sonra ortamı yeniden başlatın. `@omagents/core` bağımlılık olarak otomatik kurulur; **ayrı bir eklenti olarak kurmayın**. Mevcut sürüm adayı beş paketin tamamını **0.31.0** sürümünde hizalar.

## Çalışma zamanı gereksinimleri

Python tabanlı beceriler için PATH üzerinde Python 3.11+ bulunmalıdır (bkz. [Python ortamları](/topics/tr-python-environments/)). DSH, Node.js `^24.22.3 || >=26.13.1` ve DSH `>=0.4.0-rc.1 <0.4.1-0` gerektirir. Pi için Pi `>=1.10.0 <2` gerekir. Profil başına Board Service veya ayrı bir Board çalışma zamanı yoktur: OpenCode ve DSH süreç içi Board kullanır, Pi her parent Session olayını ana süreçte yazar.

Entegrasyon yüzeylerini [Host'lar ve destek matrisi](/topics/tr-hosts/) sayfasında karşılaştırın ve host'a özel yükseltme kurallarını [Güncelleme ve yapılandırma](/topics/tr-updating/) kılavuzunda inceleyin.
