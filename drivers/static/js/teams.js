/* ==========================================================================
   F1Drivers — Teams Listing & Car Image Fallback Script (Vanilla JS)
   Theme switching is handled by shared static/js/theme.js.
   ========================================================================== */

(function () {
    "use strict";

    /* Graceful fallback to technical blueprint if any car image fails */
    document.querySelectorAll("[data-car-stage]").forEach(function (stage) {
        var img = stage.querySelector(".team-car-img");
        if (!img) {
            return;
        }
        var showBlueprint = function () {
            stage.classList.remove("has-photo");
            stage.classList.add("is-blueprint");
        };
        img.addEventListener("error", showBlueprint, { once: true });
        if (img.complete && img.naturalWidth === 0) {
            showBlueprint();
        }
    });

    /* Live client-side team search on /teams/ */
    var grid = document.getElementById("teamsGrid");
    var searchInput = document.getElementById("teamSearch");
    var clearBtn = document.getElementById("teamClearSearch");
    var shortcut = document.getElementById("teamSearchShortcut");
    var resetBtn = document.getElementById("teamResetBtn");
    var emptyResetBtn = document.getElementById("teamEmptyReset");
    var resultsCount = document.getElementById("teamResultsCount");
    var noResults = document.getElementById("teamNoResults");

    if (!grid || !searchInput) {
        return;
    }

    var cards = Array.prototype.slice.call(grid.querySelectorAll(".team-card"));
    var total = cards.length;

    function filterTeams() {
        var raw = searchInput.value.trim();
        var q = raw.toLowerCase();
        var visible = 0;

        cards.forEach(function (card) {
            var haystack = (card.dataset.search || "").toLowerCase();
            var match = !q || haystack.indexOf(q) !== -1;
            card.hidden = !match;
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
        if (resultsCount) {
            resultsCount.innerHTML =
                "Showing <strong>" +
                visible +
                "</strong> of <strong>" +
                total +
                "</strong> " +
                (total === 1 ? "team" : "teams");
        }
        if (noResults) {
            noResults.hidden = visible !== 0;
        }
    }

    function resetSearch() {
        searchInput.value = "";
        filterTeams();
        searchInput.focus();
    }

    searchInput.addEventListener("input", filterTeams);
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
        if (event.key === "/" && !isTyping && !event.ctrlKey && !event.metaKey && !event.altKey) {
            event.preventDefault();
            searchInput.focus();
            searchInput.select();
        } else if (event.key === "Escape" && document.activeElement === searchInput && searchInput.value.length > 0) {
            resetSearch();
        }
    });

    filterTeams();
})();
