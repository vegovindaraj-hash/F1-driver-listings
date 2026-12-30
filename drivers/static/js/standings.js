/* ==========================================================================
   F1Drivers — Championship Standings Tabs & Driver Search (Vanilla JS)
   Theme switching is handled by shared static/js/theme.js.
   ========================================================================== */

(function () {
    "use strict";

    var tabs = Array.prototype.slice.call(document.querySelectorAll("[data-tab-target]"));
    var panels = {
        drivers: document.getElementById("panelDrivers"),
        constructors: document.getElementById("panelConstructors"),
    };

    function activateTab(target, focusTab) {
        if (!panels[target]) {
            return;
        }
        tabs.forEach(function (btn) {
            var isMatch = btn.dataset.tabTarget === target;
            btn.classList.toggle("is-active", isMatch);
            btn.setAttribute("aria-selected", isMatch ? "true" : "false");
            btn.setAttribute("tabindex", isMatch ? "0" : "-1");
            if (isMatch && focusTab) {
                btn.focus();
            }
        });

        Object.keys(panels).forEach(function (key) {
            panels[key].hidden = key !== target;
        });

        if (window.history && window.history.replaceState) {
            var url = new URL(window.location.href);
            if (target === "drivers") {
                url.searchParams.delete("tab");
            } else {
                url.searchParams.set("tab", target);
            }
            window.history.replaceState({}, "", url.pathname + url.search + url.hash);
        }
    }

    tabs.forEach(function (btn, index) {
        btn.addEventListener("click", function () {
            activateTab(btn.dataset.tabTarget, false);
        });
        btn.addEventListener("keydown", function (event) {
            if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
                event.preventDefault();
                var dir = event.key === "ArrowRight" ? 1 : -1;
                var nextIdx = (index + dir + tabs.length) % tabs.length;
                activateTab(tabs[nextIdx].dataset.tabTarget, true);
            }
        });
    });

    /* Live search for Drivers' Championship table */
    var table = document.getElementById("driversStandingTable");
    var searchInput = document.getElementById("standingDriverSearch");
    var clearBtn = document.getElementById("standingClearSearch");
    var shortcut = document.getElementById("standingSearchShortcut");
    var resetBtn = document.getElementById("standingResetBtn");
    var emptyResetBtn = document.getElementById("standingEmptyReset");
    var countEl = document.getElementById("driverStandingCount");
    var noResults = document.getElementById("standingNoResults");

    if (!table || !searchInput) {
        return;
    }

    var rows = Array.prototype.slice.call(table.querySelectorAll("tbody tr.standing-row"));
    var total = rows.length;

    function filterRows() {
        var raw = searchInput.value.trim();
        var q = raw.toLowerCase();
        var visible = 0;

        rows.forEach(function (row) {
            var haystack = (row.dataset.search || "").toLowerCase();
            var match = !q || haystack.indexOf(q) !== -1;
            row.hidden = !match;
            if (match) {
                visible += 1;
            }
        });

        if (clearBtn) {
            clearBtn.hidden = raw.length === 0;
        }
        if (shortcut) {
            shortcut.hidden = raw.length > 0;
        }
        if (resetBtn) {
            resetBtn.disabled = raw.length === 0;
        }
        if (countEl) {
            countEl.innerHTML =
                "Showing <strong>" +
                visible +
                "</strong> of <strong>" +
                total +
                "</strong> " +
                (total === 1 ? "driver" : "drivers");
        }
        if (noResults) {
            noResults.hidden = visible !== 0;
        }
        table.closest(".standings-table-wrap").hidden = visible === 0;
    }

    function resetSearch() {
        searchInput.value = "";
        filterRows();
        searchInput.focus();
    }

    searchInput.addEventListener("input", filterRows);
    if (clearBtn) {
        clearBtn.addEventListener("click", resetSearch);
    }
    if (resetBtn) {
        resetBtn.addEventListener("click", resetSearch);
    }
    if (emptyResetBtn) {
        emptyResetBtn.addEventListener("click", resetSearch);
    }

    document.addEventListener("keydown", function (event) {
        var tag = (event.target && event.target.tagName) || "";
        var isTyping = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT";
        if (
            event.key === "/" &&
            !isTyping &&
            !event.ctrlKey &&
            !event.metaKey &&
            !event.altKey &&
            panels.drivers &&
            !panels.drivers.hidden
        ) {
            event.preventDefault();
            searchInput.focus();
            searchInput.select();
        } else if (event.key === "Escape" && document.activeElement === searchInput && searchInput.value.length > 0) {
            resetSearch();
        }
    });

    filterRows();
})();
