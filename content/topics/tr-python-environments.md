+++
title = "Python ortamları"
description = "Kalıcı OmAgents base ortamı, isteğe bağlı proje overlay'leri, yorumlayıcı kayması onarımı ve otomatik ile isteğe bağlı paketler."
+++

## Python Ortamları

Kalıcı ajan tabanında yalnızca `jinja2` otomatik olarak hazırlanır. MarkItDown ve Playwright gibi isteğe bağlı Python araçları, ilgili beceriler ihtiyaç duyduğunda **isteğe bağlı olarak** kurulur; otomatik kurulumun parçası değildir. Proje bağımlılıkları isteğe bağlı bir katman (overlay) kullanır ve hiçbir zaman mevcut bir projenin `.venv` ortamını değiştirmeyi gerektirmez.

Ortam seçimi, platformlar arası yollar ve CLI talimatları için `agents-python-tools` becerisini kullanın. Proje komutları [`omagents/omagents`](https://github.com/omagents/omagents) deposundaki `packages/core/hooks/project-venv.js` tarafından uygulanır. Ne taban ne de proje ortamı otomatik olarak silinir.

Taban ortamı, sürüm yöneticisi sarmalayıcısı yerine somut yorumlayıcıdan oluşturulur; böylece bir nix/Homebrew yükseltmesi mevcut bir ortamı sessizce başka bir Python'a yönlendiremez. Bu zaten olmuşsa, Python kullanan bir sonraki istek yorumlayıcı bağlantısını `pyvenv.cfg` temelinde yerinde onarır; onaramıyorsa yalnızca `No module named pip` demek yerine tam yeniden oluşturma komutunu döndürür. `omagents-pi-doctor` aynı sapmayı bildirir. Pi açılışta da sessizdir: bozulmuş bir durum (bellekteki Job Board, başarısız bir skill veya MCP sunucusu, Python hazırlığı) yalnızca `omagents` alt bilgi (footer) etiketi ve `/ps` içinde görünür, TUI üzerine satır yazmaz.
