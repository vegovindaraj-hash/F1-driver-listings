/* ==========================================================================
   F1Drivers — 2025 Race Calendar Filters, Flags & Fallback Maps (Vanilla JS)
   ========================================================================== */

(function () {
    "use strict";

    /* Crisp inline SVG country flags (zero emoji/OS inconsistency on Windows) */
    var FLAGS = {
        AUS: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#012169"/><rect width="12" height="8" fill="#012169"/><path d="M0 0L12 8M12 0L0 8" stroke="#fff" stroke-width="1.6"/><path d="M0 0L12 8M12 0L0 8" stroke="#C8102E" stroke-width="0.9"/><path d="M6 0V8M0 4H12" stroke="#fff" stroke-width="2.4"/><path d="M6 0V8M0 4H12" stroke="#C8102E" stroke-width="1.4"/><circle cx="18" cy="4" r="1" fill="#fff"/><circle cx="16" cy="9" r="1" fill="#fff"/><circle cx="20" cy="10" r="1" fill="#fff"/><circle cx="18" cy="13" r="1" fill="#fff"/></svg>',
        CHN: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#DE2910"/><circle cx="5" cy="5" r="2.1" fill="#FFDE00"/><circle cx="9.2" cy="2.6" r="0.7" fill="#FFDE00"/><circle cx="10.4" cy="4.8" r="0.7" fill="#FFDE00"/><circle cx="9.6" cy="7.2" r="0.7" fill="#FFDE00"/><circle cx="7.8" cy="8.4" r="0.7" fill="#FFDE00"/></svg>',
        JPN: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#fff"/><circle cx="12" cy="8" r="4.5" fill="#BC002D"/></svg>',
        BHR: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#CE1126"/><polygon points="0,0 7,0 10,1.6 7,3.2 10,4.8 7,6.4 10,8 7,9.6 10,11.2 7,12.8 10,14.4 7,16 0,16" fill="#fff"/></svg>',
        KSA: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#006C35"/><rect x="5" y="6" width="14" height="1.5" rx="0.5" fill="#fff"/><rect x="6" y="10" width="12" height="1.2" rx="0.5" fill="#fff"/></svg>',
        USA: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#B22234"/><path d="M0 2.4H24M0 5.4H24M0 8.4H24M0 11.4H24M0 14.4H24" stroke="#fff" stroke-width="1.4"/><rect width="10.5" height="8.5" fill="#3C3B6E"/></svg>',
        ITA: '<svg viewBox="0 0 24 16"><rect width="8" height="16" fill="#009246"/><rect x="8" width="8" height="16" fill="#fff"/><rect x="16" width="8" height="16" fill="#CE2B37"/></svg>',
        MON: '<svg viewBox="0 0 24 16"><rect width="24" height="8" fill="#CE1126"/><rect y="8" width="24" height="8" fill="#fff"/></svg>',
        ESP: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#AA151B"/><rect y="4" width="24" height="8" fill="#F1BF00"/></svg>',
        CAN: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#fff"/><rect width="6" height="16" fill="#D80621"/><rect x="18" width="6" height="16" fill="#D80621"/><polygon points="12,4 13.4,7.4 16,6.8 14.3,9.5 15.2,11 12.6,10.6 12.6,13 11.4,13 11.4,10.6 8.8,11 9.7,9.5 8,6.8 10.6,7.4" fill="#D80621"/></svg>',
        AUT: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#ED2939"/><rect y="5.3" width="24" height="5.4" fill="#fff"/></svg>',
        GBR: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#012169"/><path d="M0 0L24 16M24 0L0 16" stroke="#fff" stroke-width="3"/><path d="M0 0L24 16M24 0L0 16" stroke="#C8102E" stroke-width="1.5"/><path d="M12 0V16M0 8H24" stroke="#fff" stroke-width="4.4"/><path d="M12 0V16M0 8H24" stroke="#C8102E" stroke-width="2.6"/></svg>',
        BEL: '<svg viewBox="0 0 24 16"><rect width="8" height="16" fill="#111"/><rect x="8" width="8" height="16" fill="#FAE042"/><rect x="16" width="8" height="16" fill="#ED2939"/></svg>',
        HUN: '<svg viewBox="0 0 24 16"><rect width="24" height="5.4" fill="#CD2A3E"/><rect y="5.3" width="24" height="5.4" fill="#fff"/><rect y="10.6" width="24" height="5.4" fill="#436F4D"/></svg>',
        NED: '<svg viewBox="0 0 24 16"><rect width="24" height="5.4" fill="#AE1C28"/><rect y="5.3" width="24" height="5.4" fill="#fff"/><rect y="10.6" width="24" height="5.4" fill="#21468B"/></svg>',
        AZE: '<svg viewBox="0 0 24 16"><rect width="24" height="5.4" fill="#00B5E2"/><rect y="5.3" width="24" height="5.4" fill="#EF3340"/><rect y="10.6" width="24" height="5.4" fill="#509E2F"/><circle cx="11.6" cy="8" r="1.9" fill="#fff"/><circle cx="12.3" cy="8" r="1.5" fill="#EF3340"/></svg>',
        SGP: '<svg viewBox="0 0 24 16"><rect width="24" height="8" fill="#EF3340"/><rect y="8" width="24" height="8" fill="#fff"/><circle cx="5.2" cy="4" r="2.2" fill="#fff"/><circle cx="6.2" cy="4" r="1.8" fill="#EF3340"/></svg>',
        MEX: '<svg viewBox="0 0 24 16"><rect width="8" height="16" fill="#006847"/><rect x="8" width="8" height="16" fill="#fff"/><rect x="16" width="8" height="16" fill="#CE1126"/><circle cx="12" cy="8" r="1.7" fill="#8C5A2B"/></svg>',
        BRA: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#009739"/><polygon points="12,2 21,8 12,14 3,8" fill="#FEDD00"/><circle cx="12" cy="8" r="3" fill="#012169"/></svg>',
        QAT: '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#8A1538"/><polygon points="0,0 7,0 10,1.6 7,3.2 10,4.8 7,6.4 10,8 7,9.6 10,11.2 7,12.8 10,14.4 7,16 0,16" fill="#fff"/></svg>',
        UAE: '<svg viewBox="0 0 24 16"><rect x="6" width="18" height="5.4" fill="#00732F"/><rect x="6" y="5.3" width="18" height="5.4" fill="#fff"/><rect x="6" y="10.6" width="18" height="5.4" fill="#111"/><rect width="6" height="16" fill="#FF0000"/></svg>',
    };

    document.querySelectorAll("[data-country-code]").forEach(function (el) {
        var code = (el.dataset.countryCode || "").toUpperCase();
        if (FLAGS[code]) {
            el.innerHTML = FLAGS[code];
        }
    });

    /* Graceful fallback to schematic SVG if any circuit map image fails */
    document.querySelectorAll("[data-circuit-stage]").forEach(function (stage) {
        var img = stage.querySelector(".circuit-map-img");
        if (!img) {
            return;
        }
        var showFallback = function () {
            stage.classList.remove("has-map");
            stage.classList.add("is-schematic");
        };
        img.addEventListener("error", showFallback, { once: true });
        if (img.complete && img.naturalWidth === 0) {
            showFallback();
        }
    });

    /* Calendar multi-filter & search */
    var grid = document.getElementById("calendarGrid");
    var searchInput = document.getElementById("calendarSearch");
    var clearBtn = document.getElementById("calendarClearSearch");
    var shortcut = document.getElementById("calendarSearchShortcut");
    var monthSel = document.getElementById("monthFilter");
    var countrySel = document.getElementById("countryFilter");
    var sprintBtn = document.getElementById("sprintOnlyToggle");
    var resetBtn = document.getElementById("calendarResetBtn");
    var emptyReset = document.getElementById("calendarEmptyReset");
    var countEl = document.getElementById("calendarResultsCount");
    var noResults = document.getElementById("calendarNoResults");

    if (!grid || !searchInput) {
        return;
    }

    var cards = Array.prototype.slice.call(grid.querySelectorAll(".race-card"));
    var total = cards.length;
    var sprintOnly = false;

    function applyFilters() {
        var raw = searchInput.value.trim();
        var q = raw.toLowerCase();
        var month = monthSel ? monthSel.value : "";
        var country = countrySel ? countrySel.value : "";
        var visible = 0;

        cards.forEach(function (card) {
            var hay = (card.dataset.search || "").toLowerCase();
            var matchQ = !q || hay.indexOf(q) !== -1;
            var matchM = !month || card.dataset.month === month;
            var matchC = !country || card.dataset.country === country;
            var matchS = !sprintOnly || card.dataset.sprint === "true";
            var show = matchQ && matchM && matchC && matchS;
            card.hidden = !show;
            if (show) {
                visible += 1;
            }
        });

        var hasActive = Boolean(raw || month || country || sprintOnly);
        if (clearBtn) {
            clearBtn.hidden = !raw;
        }
        if (shortcut) {
            shortcut.hidden = Boolean(raw);
        }
        if (resetBtn) {
            resetBtn.disabled = !hasActive;
        }
        if (countEl) {
            countEl.innerHTML =
                "Showing <strong>" + visible + "</strong> of <strong>" + total + "</strong> Grands Prix";
        }
        if (noResults) {
            noResults.hidden = visible !== 0;
        }
    }

    function resetAll() {
        searchInput.value = "";
        if (monthSel) monthSel.value = "";
        if (countrySel) countrySel.value = "";
        sprintOnly = false;
        if (sprintBtn) sprintBtn.setAttribute("aria-pressed", "false");
        applyFilters();
        searchInput.focus();
    }

    searchInput.addEventListener("input", applyFilters);
    if (monthSel) monthSel.addEventListener("change", applyFilters);
    if (countrySel) countrySel.addEventListener("change", applyFilters);
    if (sprintBtn) {
        sprintBtn.addEventListener("click", function () {
            sprintOnly = !sprintOnly;
            sprintBtn.setAttribute("aria-pressed", sprintOnly ? "true" : "false");
            applyFilters();
        });
    }
    if (clearBtn) {
        clearBtn.addEventListener("click", function () {
            searchInput.value = "";
            applyFilters();
            searchInput.focus();
        });
    }
    if (resetBtn) resetBtn.addEventListener("click", resetAll);
    if (emptyReset) emptyReset.addEventListener("click", resetAll);

    document.addEventListener("keydown", function (event) {
        var tag = (event.target && event.target.tagName) || "";
        var isTyping = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT";
        if (event.key === "/" && !isTyping && !event.ctrlKey && !event.metaKey && !event.altKey) {
            event.preventDefault();
            searchInput.focus();
            searchInput.select();
        } else if (event.key === "Escape" && document.activeElement === searchInput && searchInput.value) {
            searchInput.value = "";
            applyFilters();
        }
    });

    applyFilters();
})();
