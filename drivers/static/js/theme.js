/* ==========================================================================
   F1Drivers — Shared Theme Switcher (Dark Default + Light Mode)
   Persists preference in localStorage across /, /register/, and /home/.
   ========================================================================== */

(function () {
    "use strict";

    var THEME_KEY = "f1drivers-theme";
    var REDUCED_MOTION =
        window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    var themeToggle = document.getElementById("themeToggle");
    var metaThemeColor = document.getElementById("metaThemeColor");
    var themeTimer = null;

    function applyTheme(theme, animate) {
        var next = theme === "light" ? "light" : "dark";
        var root = document.documentElement;

        if (animate && !REDUCED_MOTION) {
            root.classList.add("theme-transitioning");
            window.clearTimeout(themeTimer);
            themeTimer = window.setTimeout(function () {
                root.classList.remove("theme-transitioning");
            }, 300);
        }

        root.setAttribute("data-theme", next);

        if (metaThemeColor) {
            metaThemeColor.setAttribute(
                "content",
                next === "light" ? "#f4f5f7" : "#08080b"
            );
        }

        if (themeToggle) {
            var isLight = next === "light";
            themeToggle.setAttribute("aria-pressed", String(isLight));
            themeToggle.setAttribute(
                "aria-label",
                isLight ? "Switch to dark mode" : "Switch to light mode"
            );
            themeToggle.setAttribute(
                "title",
                isLight ? "Switch to dark mode" : "Switch to light mode"
            );
        }
    }

    function currentTheme() {
        return document.documentElement.getAttribute("data-theme") === "light"
            ? "light"
            : "dark";
    }

    applyTheme(currentTheme(), false);

    if (themeToggle) {
        themeToggle.addEventListener("click", function () {
            var next = currentTheme() === "light" ? "dark" : "light";
            applyTheme(next, true);
            try {
                localStorage.setItem(THEME_KEY, next);
            } catch (e) {
                /* Storage unavailable in restricted/private mode */
            }
        });
    }
})();
