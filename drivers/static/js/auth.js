/* ==========================================================================
   F1Drivers — Authentication Pages Script (Vanilla JS, Zero Deps)
   Theme switching is handled by shared static/js/theme.js.
   ========================================================================== */

(function () {
    "use strict";

    var toggles = document.querySelectorAll("[data-password-toggle]");
    toggles.forEach(function (btn) {
        var targetId = btn.getAttribute("data-password-toggle");
        var input = targetId ? document.getElementById(targetId) : null;
        if (!input) {
            return;
        }

        var showLabel = btn.getAttribute("data-label-show") || "Show password";
        var hideLabel = btn.getAttribute("data-label-hide") || "Hide password";

        btn.addEventListener("click", function () {
            var show = input.type === "password";
            input.type = show ? "text" : "password";
            var label = show ? hideLabel : showLabel;
            btn.setAttribute("aria-pressed", String(show));
            btn.setAttribute("aria-label", label);
            btn.setAttribute("title", label);
        });
    });
})();
