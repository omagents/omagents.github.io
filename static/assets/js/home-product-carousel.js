// Accessible, manually controlled product stages without timed rotation or remote content.
(function() {
    function initialize(carousel) {
        var tabs = Array.from(carousel.querySelectorAll('[role="tab"]'));
        var panels = tabs.map(function(tab) {
            return document.getElementById(tab.getAttribute('aria-controls'));
        });
        if (tabs.length < 2 || panels.some(function(panel) { return !panel; })) return;

        var activeIndex = 0;

        function activate(index, moveFocus) {
            activeIndex = (index + tabs.length) % tabs.length;
            tabs.forEach(function(tab, tabIndex) {
                var selected = tabIndex === activeIndex;
                var panel = panels[tabIndex];
                tab.setAttribute('aria-selected', selected ? 'true' : 'false');
                tab.tabIndex = selected ? 0 : -1;
                panel.classList.toggle('is-active', selected);
                if (selected) {
                    panel.removeAttribute('aria-hidden');
                    panel.inert = false;
                } else {
                    panel.setAttribute('aria-hidden', 'true');
                    panel.inert = true;
                }
            });
            if (moveFocus) tabs[activeIndex].focus();
        }

        tabs.forEach(function(tab, index) {
            tab.addEventListener('click', function(event) {
                event.preventDefault();
                activate(index, false);
            });
            tab.addEventListener('keydown', function(event) {
                var nextIndex;
                if (event.key === 'ArrowRight') nextIndex = (index + 1) % tabs.length;
                else if (event.key === 'ArrowLeft') nextIndex = (index - 1 + tabs.length) % tabs.length;
                else if (event.key === 'Home') nextIndex = 0;
                else if (event.key === 'End') nextIndex = tabs.length - 1;
                else return;
                event.preventDefault();
                activate(nextIndex, true);
            });
        });

        var hashIndex = panels.findIndex(function(panel) {
            return '#' + panel.id === window.location.hash;
        });
        activate(hashIndex >= 0 ? hashIndex : activeIndex, false);
    }

    document.addEventListener('DOMContentLoaded', function() {
        document.querySelectorAll('[data-product-carousel]').forEach(initialize);
    });
})();
