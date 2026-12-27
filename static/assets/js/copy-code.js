// Copy-to-clipboard buttons for code blocks in documentation and quick starts.
(function() {
    var COPY_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>';

    function labels() {
        var ds = (document.body && document.body.dataset) || {};
        return {
            copy: ds.copyLabel || 'Copy',
            copied: ds.copiedLabel || 'Copied',
            aria: ds.copyAria || 'Copy code',
            copiedStatus: ds.copiedStatus || 'Copied to clipboard',
            failed: ds.copyFailed || 'Copy failed'
        };
    }

    function enhance(pre) {
        if (pre.closest('.code-block')) return;
        var text = labels();
        var wrapper = document.createElement('div');
        wrapper.className = 'code-block';
        pre.parentNode.insertBefore(wrapper, pre);
        wrapper.appendChild(pre);

        var button = document.createElement('button');
        button.type = 'button';
        button.className = 'code-copy-button';
        button.setAttribute('aria-label', text.aria);
        button.innerHTML = COPY_ICON + '<span class="code-copy-label"></span>';
        button.querySelector('.code-copy-label').textContent = text.copy;

        var status = document.createElement('span');
        status.className = 'sr-only';
        status.setAttribute('role', 'status');
        status.setAttribute('aria-live', 'polite');

        wrapper.appendChild(button);
        wrapper.appendChild(status);
    }

    document.addEventListener('DOMContentLoaded', function() {
        document.querySelectorAll('.docs-prose pre, .home-quickstart-code pre').forEach(enhance);
    });

    document.addEventListener('click', async function(event) {
        var button = event.target.closest ? event.target.closest('.code-copy-button') : null;
        if (!button) return;
        var block = button.closest('.code-block');
        var source = block && block.querySelector('pre code, pre');
        var status = block && block.querySelector('.sr-only');
        var label = button.querySelector('.code-copy-label');
        if (!source) return;
        var text = labels();

        try {
            await navigator.clipboard.writeText(source.textContent.trim());
            button.classList.add('copied');
            if (label) label.textContent = text.copied;
            if (status) status.textContent = text.copiedStatus;
        } catch (error) {
            if (status) status.textContent = text.failed;
        }

        setTimeout(function() {
            button.classList.remove('copied');
            if (label) label.textContent = text.copy;
            if (status) status.textContent = '';
        }, 2000);
    });
})();
