// Automatic OpenStor-style product stages with accessible manual controls.
(function() {
    function initialize(carousel) {
        var tabs = Array.from(carousel.querySelectorAll('[role="tab"]'));
        var panels = tabs.map(function(tab) {
            return document.getElementById(tab.getAttribute('aria-controls'));
        });
        if (tabs.length < 2 || panels.some(function(panel) { return !panel; })) return;

        var interval = Number(carousel.getAttribute('data-interval')) || 7000;
        var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
        var playPause = carousel.querySelector('[data-carousel-playpause]');
        var playPauseText = playPause ? playPause.querySelector('[data-playpause-text]') : null;
        var pauseLabel = playPause ? playPause.getAttribute('aria-label') : 'Pause';
        var playLabel = playPause && playPause.getAttribute('data-play-label') ? playPause.getAttribute('data-play-label') : 'Play';
        var activeIndex = 0;
        var timer = null;
        var interactionPaused = false;
        var userPaused = reducedMotion.matches;

        function canRotate() {
            return !userPaused && !interactionPaused && !document.hidden && !reducedMotion.matches;
        }

        function updatePlayPause() {
            if (!playPause) return;
            var running = timer !== null;
            playPause.setAttribute('aria-label', running ? pauseLabel : playLabel);
            playPause.setAttribute('aria-pressed', userPaused ? 'true' : 'false');
            if (playPauseText) playPauseText.textContent = running ? pauseLabel : playLabel;
        }

        function stopTimer() {
            if (timer !== null) {
                clearInterval(timer);
                timer = null;
            }
            updatePlayPause();
        }

        function startTimer() {
            if (timer === null && canRotate()) {
                timer = setInterval(function() {
                    activate(activeIndex + 1, false);
                }, interval);
            }
            updatePlayPause();
        }

        function activate(index, moveFocus) {
            activeIndex = (index + tabs.length) % tabs.length;
            tabs.forEach(function(tab, tabIndex) {
                var selected = tabIndex === activeIndex;
                var panel = panels[tabIndex];
                tab.setAttribute('aria-selected', selected ? 'true' : 'false');
                tab.tabIndex = selected ? 0 : -1;
                if (selected) tab.setAttribute('aria-current', 'true');
                else tab.removeAttribute('aria-current');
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

        function pauseInteraction() {
            interactionPaused = true;
            stopTimer();
        }

        function resumeInteraction() {
            interactionPaused = false;
            startTimer();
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

        carousel.addEventListener('mouseenter', pauseInteraction);
        carousel.addEventListener('mouseleave', resumeInteraction);
        carousel.addEventListener('focusin', pauseInteraction);
        carousel.addEventListener('focusout', function(event) {
            if (!carousel.contains(event.relatedTarget)) resumeInteraction();
        });
        document.addEventListener('visibilitychange', function() {
            if (document.hidden) stopTimer();
            else startTimer();
        });
        document.addEventListener('pagehide', stopTimer);
        document.addEventListener('pageshow', startTimer);
        reducedMotion.addEventListener('change', function() {
            userPaused = reducedMotion.matches;
            if (userPaused) stopTimer();
            else startTimer();
        });

        if (playPause) {
            playPause.setAttribute('data-play-label', playLabel);
            playPause.addEventListener('click', function() {
                userPaused = !userPaused;
                if (userPaused) stopTimer();
                else resumeInteraction();
            });
        }

        var hashIndex = panels.findIndex(function(panel) {
            return '#' + panel.id === window.location.hash;
        });
        activate(hashIndex >= 0 ? hashIndex : activeIndex, false);
        startTimer();
    }

    document.addEventListener('DOMContentLoaded', function() {
        document.querySelectorAll('[data-product-carousel]').forEach(initialize);
    });
})();
