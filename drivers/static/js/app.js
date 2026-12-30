/* ==========================================================================
   F1Drivers — Interactive Landing Page Script (Vanilla JS, Zero Deps)
   ========================================================================== */

(function () {
    "use strict";

    var SAFE_COLOR_RE = /^(#[0-9a-fA-F]{3,8}|rgb\([0-9,\s.%]+\)|rgba\([0-9,\s.%]+\)|hsl\([0-9,\s.%deg]+\))$/;
    var REDUCED_MOTION = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    /* 3-letter broadcast-style ISO codes (avoids broken Windows flag emojis) */
    var NATIONALITY_ISO = {
        "british": "GBR",
        "monégasque": "MON",
        "monegasque": "MON",
        "dutch": "NLD",
        "new zealander": "NZL",
        "australian": "AUS",
        "italian": "ITA",
        "spanish": "ESP",
        "canadian": "CAN",
        "french": "FRA",
        "thai": "THA",
        "japanese": "JPN",
        "german": "DEU",
        "brazilian": "BRA",
        "mexican": "MEX",
        "finnish": "FIN",
        "danish": "DNK",
        "american": "USA",
        "chinese": "CHN",
        "argentine": "ARG",
        "austrian": "AUT",
        "belgian": "BEL",
        "swiss": "CHE",
        "polish": "POL",
        "swedish": "SWE"
    };

    function sanitizeColor(value) {
        if (!value) {
            return "#e10600";
        }
        var trimmed = String(value).trim();
        return SAFE_COLOR_RE.test(trimmed) ? trimmed : "#e10600";
    }

    function getIsoCode(nationality) {
        if (!nationality) {
            return "";
        }
        return NATIONALITY_ISO[String(nationality).trim().toLowerCase()] || "";
    }

    /* ----------------------------------------------------------------------
       1. Roster Controls (Search, Team Chips, Select, Sort, Reset, URL Sync)
       (Theme switching is handled by shared static/js/theme.js.)
       ---------------------------------------------------------------------- */
    var grid = document.getElementById("driverGrid");
    if (!grid) {
        return;
    }

    var cards = Array.prototype.slice.call(grid.querySelectorAll(".driver-card"));
    var totalCards = cards.length;

    var searchInput = document.getElementById("search");
    var clearSearchBtn = document.getElementById("clearSearch");
    var searchShortcut = document.getElementById("searchShortcut");
    var teamSelect = document.getElementById("teamFilter");
    var sortSelect = document.getElementById("sortSelect");
    var resetBtn = document.getElementById("resetFilters");
    var emptyResetBtn = document.getElementById("emptyResetBtn");
    var teamChipsWrap = document.getElementById("teamChips");
    var resultsCount = document.getElementById("resultsCount");
    var noResults = document.getElementById("noResults");

    /* Crisp minimal inline SVG flags (render sharply across Windows/macOS/mobile) */
    var FLAG_SVGS = {
        "GBR": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#012169"/><path d="M0 0L21 14M21 0L0 14" stroke="#FFF" stroke-width="2.6"/><path d="M0 0L21 14M21 0L0 14" stroke="#C8102E" stroke-width="1.2"/><path d="M10.5 0V14M0 7H21" stroke="#FFF" stroke-width="4.2"/><path d="M10.5 0V14M0 7H21" stroke="#C8102E" stroke-width="2.4"/></svg>',
        "MON": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="7" fill="#CE1126"/><rect y="7" width="21" height="7" fill="#FFFFFF"/></svg>',
        "NLD": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="4.67" fill="#AE1C28"/><rect y="4.67" width="21" height="4.67" fill="#FFFFFF"/><rect y="9.33" width="21" height="4.67" fill="#21468B"/></svg>',
        "NZL": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#012169"/><path d="M0 0L10.5 7M10.5 0L0 7" stroke="#FFF" stroke-width="1.5"/><path d="M0 0L10.5 7M10.5 0L0 7" stroke="#C8102E" stroke-width="0.7"/><path d="M5.25 0V7M0 3.5H10.5" stroke="#FFF" stroke-width="2.3"/><path d="M5.25 0V7M0 3.5H10.5" stroke="#C8102E" stroke-width="1.2"/><g fill="#CC142B" stroke="#FFF" stroke-width="0.35"><circle cx="15.8" cy="3.1" r="0.95"/><circle cx="18.2" cy="5.7" r="0.9"/><circle cx="13.8" cy="6.2" r="0.9"/><circle cx="16.1" cy="10.4" r="1.05"/></g></svg>',
        "AUS": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#012169"/><path d="M0 0L10.5 7M10.5 0L0 7" stroke="#FFF" stroke-width="1.5"/><path d="M0 0L10.5 7M10.5 0L0 7" stroke="#C8102E" stroke-width="0.7"/><path d="M5.25 0V7M0 3.5H10.5" stroke="#FFF" stroke-width="2.3"/><path d="M5.25 0V7M0 3.5H10.5" stroke="#C8102E" stroke-width="1.2"/><g fill="#FFF"><circle cx="5.25" cy="10.4" r="1.35"/><circle cx="15.8" cy="2.9" r="0.75"/><circle cx="18.2" cy="5.5" r="0.75"/><circle cx="13.8" cy="6" r="0.75"/><circle cx="16.1" cy="10.5" r="0.8"/><circle cx="17.6" cy="7.9" r="0.5"/></g></svg>',
        "ITA": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="7" height="14" fill="#009246"/><rect x="7" width="7" height="14" fill="#FFFFFF"/><rect x="14" width="7" height="14" fill="#CE2B37"/></svg>',
        "ESP": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#AA151B"/><rect y="3.5" width="21" height="7" fill="#F1BF00"/><rect x="4.6" y="5.1" width="2.4" height="3.2" rx="0.8" fill="#AD1519"/><rect x="5.1" y="5.7" width="1.4" height="1.9" rx="0.3" fill="#F1BF00"/></svg>',
        "CAN": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#FFFFFF"/><rect width="5" height="14" fill="#D80621"/><rect x="16" width="5" height="14" fill="#D80621"/><path d="M10.5 2.7L11.2 4.9L12.6 4.4L12 6.6L13.5 6.4L12.6 7.8L13.3 8.5L11.1 8.8L10.9 11.2H10.1L9.9 8.8L7.7 8.5L8.4 7.8L7.5 6.4L9 6.6L8.4 4.4L9.8 4.9Z" fill="#D80621"/></svg>',
        "FRA": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="7" height="14" fill="#002395"/><rect x="7" width="7" height="14" fill="#FFFFFF"/><rect x="14" width="7" height="14" fill="#ED2939"/></svg>',
        "THA": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#A51931"/><rect y="2.33" width="21" height="9.34" fill="#F4F5F8"/><rect y="4.67" width="21" height="4.66" fill="#2D2A4A"/></svg>',
        "JPN": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#FFFFFF"/><circle cx="10.5" cy="7" r="4.1" fill="#BC002D"/></svg>',
        "DEU": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="4.67" fill="#000000"/><rect y="4.67" width="21" height="4.67" fill="#DD0000"/><rect y="9.33" width="21" height="4.67" fill="#FFCE00"/></svg>',
        "BRA": '<svg viewBox="0 0 21 14" xmlns="http://www.w3.org/2000/svg"><rect width="21" height="14" fill="#009739"/><polygon points="10.5,1.8 18.7,7 10.5,12.2 2.3,7" fill="#FEDD00"/><circle cx="10.5" cy="7" r="3.2" fill="#012169"/><path d="M7.6 6.2C9.6 5.6 11.7 6.1 13.5 7.4" fill="none" stroke="#FFF" stroke-width="0.7"/></svg>'
    };

    /* Hydrate First/SURNAME editorial typography, country SVG flags & image fallbacks */
    cards.forEach(function (card) {
        var iso = getIsoCode(card.dataset.nationality);
        card.dataset.iso = iso;

        var flagSlot = card.querySelector(".flag-slot");
        if (flagSlot) {
            if (iso && FLAG_SVGS[iso]) {
                flagSlot.innerHTML = FLAG_SVGS[iso];
                flagSlot.hidden = false;
            } else {
                flagSlot.hidden = true;
            }
        }

        /* Progressive First Name (smaller) + SURNAME (large bold uppercase) split */
        var nameHeading = card.querySelector(".card-name");
        var fullName = (card.dataset.name || "").trim();
        if (nameHeading && fullName) {
            var spaceIdx = fullName.indexOf(" ");
            if (spaceIdx > 0) {
                var firstName = fullName.slice(0, spaceIdx);
                var surname = fullName.slice(spaceIdx + 1);
                nameHeading.textContent = "";

                var firstSpan = document.createElement("span");
                firstSpan.className = "card-firstname";
                firstSpan.textContent = firstName;

                var spaceNode = document.createTextNode(" ");

                var lastSpan = document.createElement("span");
                lastSpan.className = "card-surname";
                lastSpan.textContent = surname;

                nameHeading.appendChild(firstSpan);
                nameHeading.appendChild(spaceNode);
                nameHeading.appendChild(lastSpan);
            }
        }

        var stage = card.querySelector(".card-stage");
        var img = card.querySelector(".card-portrait");
        if (stage && img) {
            var showFallback = function () {
                stage.classList.add("is-fallback");
            };
            img.addEventListener("error", showFallback, { once: true });
            if (img.complete && img.naturalWidth === 0) {
                showFallback();
            }
        }
    });

    /* Build Team Quick-Filter Chips dynamically from rendered DB cards */
    var teamMap = Object.create(null);
    cards.forEach(function (card) {
        var team = card.dataset.team || "";
        if (!team) {
            return;
        }
        if (!teamMap[team]) {
            teamMap[team] = {
                name: team,
                color: sanitizeColor(card.dataset.teamColor),
                count: 0
            };
        }
        teamMap[team].count += 1;
    });

    var teamsSorted = Object.keys(teamMap)
        .sort(function (a, b) {
            return a.localeCompare(b);
        })
        .map(function (key) {
            return teamMap[key];
        });

    function createChip(label, value, count, color) {
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "team-chip";
        btn.dataset.teamValue = value;
        btn.setAttribute("aria-pressed", value === "" ? "true" : "false");
        if (color) {
            btn.style.setProperty("--chip-color", color);
        }

        if (color) {
            var dot = document.createElement("span");
            dot.className = "chip-dot";
            dot.setAttribute("aria-hidden", "true");
            btn.appendChild(dot);
        }

        var text = document.createElement("span");
        text.textContent = label;
        btn.appendChild(text);

        var countEl = document.createElement("span");
        countEl.className = "chip-count";
        countEl.textContent = String(count);
        btn.appendChild(countEl);

        return btn;
    }

    var chipButtons = [];
    if (teamChipsWrap) {
        var frag = document.createDocumentFragment();
        var allChip = createChip("All Teams", "", totalCards, "");
        frag.appendChild(allChip);
        chipButtons.push(allChip);

        teamsSorted.forEach(function (team) {
            var chip = createChip(team.name, team.name, team.count, team.color);
            frag.appendChild(chip);
            chipButtons.push(chip);
        });

        teamChipsWrap.appendChild(frag);
    }

    function syncChipState(selectedTeam) {
        chipButtons.forEach(function (chip) {
            var isActive = (chip.dataset.teamValue || "") === selectedTeam;
            chip.setAttribute("aria-pressed", String(isActive));
        });
    }

    function getNumericDriverNumber(card) {
        var parsed = parseInt(card.dataset.number, 10);
        return isNaN(parsed) ? Number.MAX_SAFE_INTEGER : parsed;
    }

    function compareCards(a, b, mode) {
        var nameA = a.dataset.name || "";
        var nameB = b.dataset.name || "";
        if (mode === "name-desc") {
            return nameB.localeCompare(nameA);
        }
        if (mode === "number-asc") {
            var diff = getNumericDriverNumber(a) - getNumericDriverNumber(b);
            return diff !== 0 ? diff : nameA.localeCompare(nameB);
        }
        if (mode === "team-asc") {
            var teamDiff = (a.dataset.team || "").localeCompare(b.dataset.team || "");
            return teamDiff !== 0 ? teamDiff : nameA.localeCompare(nameB);
        }
        return nameA.localeCompare(nameB);
    }

    function syncQueryParams(q, team, sort) {
        try {
            var params = new URLSearchParams(window.location.search);
            if (q) {
                params.set("q", q);
            } else {
                params.delete("q");
            }
            if (team) {
                params.set("team", team);
            } else {
                params.delete("team");
            }
            if (sort && sort !== "name-asc") {
                params.set("sort", sort);
            } else {
                params.delete("sort");
            }
            var qs = params.toString();
            var nextUrl = window.location.pathname + (qs ? "?" + qs : "") + window.location.hash;
            window.history.replaceState(null, "", nextUrl);
        } catch (e) {
            /* Ignore history restrictions */
        }
    }

    function updateGrid(options) {
        var rawQuery = searchInput ? searchInput.value.trim() : "";
        var query = rawQuery.toLowerCase();
        var numericQuery = query.replace(/^#/, "");
        var selectedTeam = teamSelect ? teamSelect.value : "";
        var sortMode = sortSelect ? sortSelect.value : "name-asc";

        /* Reorder cards smoothly via DocumentFragment */
        var ordered = cards.slice().sort(function (a, b) {
            return compareCards(a, b, sortMode);
        });

        var frag = document.createDocumentFragment();
        var visibleCount = 0;

        ordered.forEach(function (card) {
            var name = (card.dataset.name || "").toLowerCase();
            var team = card.dataset.team || "";
            var teamLower = team.toLowerCase();
            var nationality = (card.dataset.nationality || "").toLowerCase();
            var numberStr = (card.dataset.number || "").toLowerCase();

            var matchesSearch =
                !query ||
                name.indexOf(query) !== -1 ||
                teamLower.indexOf(query) !== -1 ||
                nationality.indexOf(query) !== -1 ||
                numberStr === numericQuery;

            var matchesTeam = selectedTeam === "" || team === selectedTeam;
            var visible = matchesSearch && matchesTeam;

            card.hidden = !visible;
            if (visible) {
                visibleCount += 1;
                card.classList.remove("reveal-pending");
                card.classList.add("is-visible");
            }
            frag.appendChild(card);
        });

        grid.appendChild(frag);
        syncChipState(selectedTeam);

        if (clearSearchBtn) {
            clearSearchBtn.hidden = rawQuery.length === 0;
        }
        if (searchShortcut) {
            searchShortcut.hidden = rawQuery.length > 0;
        }

        var isFiltered = rawQuery.length > 0 || selectedTeam !== "" || sortMode !== "name-asc";
        if (resetBtn) {
            resetBtn.disabled = !isFiltered;
        }

        if (resultsCount) {
            resultsCount.innerHTML =
                "Showing <strong>" +
                visibleCount +
                "</strong> of <strong>" +
                totalCards +
                "</strong> " +
                (totalCards === 1 ? "driver" : "drivers");
        }

        if (noResults) {
            noResults.hidden = visibleCount !== 0;
        }

        if (!options || options.syncUrl !== false) {
            syncQueryParams(rawQuery, selectedTeam, sortMode);
        }
    }

    function resetAllFilters() {
        if (searchInput) {
            searchInput.value = "";
        }
        if (teamSelect) {
            teamSelect.value = "";
        }
        if (sortSelect) {
            sortSelect.value = "name-asc";
        }
        updateGrid();
        if (searchInput) {
            searchInput.focus();
        }
    }

    /* Restore initial filter/sort state from URL query params if present */
    try {
        var initialParams = new URLSearchParams(window.location.search);
        var qParam = initialParams.get("q");
        var teamParam = initialParams.get("team");
        var sortParam = initialParams.get("sort");

        if (searchInput && qParam) {
            searchInput.value = qParam;
        }
        if (teamSelect && teamParam && teamMap[teamParam]) {
            teamSelect.value = teamParam;
        }
        if (
            sortSelect &&
            (sortParam === "name-asc" ||
                sortParam === "name-desc" ||
                sortParam === "number-asc" ||
                sortParam === "team-asc")
        ) {
            sortSelect.value = sortParam;
        }
    } catch (e) {
        /* Ignore URLSearchParams errors */
    }

    if (searchInput) {
        searchInput.addEventListener("input", function () {
            updateGrid();
        });
    }

    if (clearSearchBtn) {
        clearSearchBtn.addEventListener("click", function () {
            if (searchInput) {
                searchInput.value = "";
                updateGrid();
                searchInput.focus();
            }
        });
    }

    if (teamSelect) {
        teamSelect.addEventListener("change", function () {
            updateGrid();
        });
    }

    if (sortSelect) {
        sortSelect.addEventListener("change", function () {
            updateGrid();
        });
    }

    if (resetBtn) {
        resetBtn.addEventListener("click", resetAllFilters);
    }

    if (emptyResetBtn) {
        emptyResetBtn.addEventListener("click", resetAllFilters);
    }

    chipButtons.forEach(function (chip) {
        chip.addEventListener("click", function () {
            var nextTeam = chip.dataset.teamValue || "";
            if (teamSelect) {
                teamSelect.value = nextTeam;
            }
            updateGrid();
        });
    });

    /* Subtle IntersectionObserver reveal (progressive enhancement) */
    var useReveal =
        !REDUCED_MOTION &&
        typeof window.IntersectionObserver === "function" &&
        (!searchInput || searchInput.value.trim() === "");

    if (useReveal) {
        var viewportH = window.innerHeight || 900;
        var revealObserver = new IntersectionObserver(
            function (entries, observer) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        var el = entry.target;
                        el.classList.remove("reveal-pending");
                        el.classList.add("is-visible");
                        observer.unobserve(el);
                    }
                });
            },
            { rootMargin: "0px 0px -24px 0px", threshold: 0.08 }
        );

        cards.forEach(function (card, index) {
            var rect = card.getBoundingClientRect();
            if (rect.top > viewportH * 0.96) {
                card.classList.add("reveal-pending");
                var delay = (index % 4) * 45;
                card.style.transitionDelay = delay + "ms";
                revealObserver.observe(card);
            } else {
                card.classList.add("is-visible");
            }
        });

        /* Clear stagger delay after entrance so hover remains snappy */
        window.setTimeout(function () {
            cards.forEach(function (card) {
                card.style.transitionDelay = "";
            });
        }, 700);
    }

    updateGrid({ syncUrl: false });

    /* ----------------------------------------------------------------------
       3. Driver Spotlight Modal (Existing DB fields only — no invented stats)
       ---------------------------------------------------------------------- */
    var modal = document.getElementById("spotlightModal");
    var modalStage = document.getElementById("spotlightStage");
    var modalWatermark = document.getElementById("spotlightWatermark");
    var modalPortrait = document.getElementById("spotlightPortrait");
    var modalPlaceholder = document.getElementById("spotlightPlaceholder");
    var modalTeam = document.getElementById("spotlightTeam");
    var modalName = document.getElementById("spotlightName");
    var modalNumber = document.getElementById("spotlightNumber");
    var modalTeamSpec = document.getElementById("spotlightTeamSpec");
    var modalIso = document.getElementById("spotlightIso");
    var modalNationality = document.getElementById("spotlightNationality");
    var modalColorHex = document.getElementById("spotlightColorHex");
    var modalProfileLink = document.getElementById("spotlightProfileLink");
    var modalFilterTeamBtn = document.getElementById("spotlightFilterTeam");
    var modalCloseBtn = document.getElementById("spotlightClose");
    var modalPrevBtn = document.getElementById("spotlightPrev");
    var modalNextBtn = document.getElementById("spotlightNext");
    var modalPosition = document.getElementById("spotlightPosition");

    var activeCard = null;
    var lastFocusedEl = null;

    function getVisibleCards() {
        return Array.prototype.slice
            .call(grid.querySelectorAll(".driver-card"))
            .filter(function (card) {
                return !card.hidden;
            });
    }

    function populateModal(card) {
        if (!modal || !card) {
            return;
        }
        activeCard = card;

        var name = card.dataset.name || "";
        var team = card.dataset.team || "";
        var number = card.dataset.number || "";
        var nationality = card.dataset.nationality || "";
        var image = card.dataset.image || "";
        var iso = card.dataset.iso || getIsoCode(nationality);
        var color = sanitizeColor(card.dataset.teamColor);

        modal.style.setProperty("--team-color", color);
        if (modalWatermark) {
            modalWatermark.textContent = number;
        }
        if (modalPlaceholder) {
            modalPlaceholder.textContent = number;
        }
        if (modalTeam) {
            modalTeam.textContent = team;
        }
        if (modalName) {
            modalName.textContent = name;
        }
        if (modalNumber) {
            modalNumber.textContent = "#" + number;
        }
        if (modalTeamSpec) {
            modalTeamSpec.textContent = team;
        }
        if (modalNationality) {
            modalNationality.textContent = nationality;
        }
        if (modalIso) {
            if (iso) {
                modalIso.textContent = iso;
                modalIso.hidden = false;
            } else {
                modalIso.hidden = true;
            }
        }
        if (modalColorHex) {
            modalColorHex.textContent = color.toUpperCase();
        }
        if (modalProfileLink) {
            var baseProfileUrl = card.dataset.profileUrl || "";
            if (baseProfileUrl) {
                modalProfileLink.href = baseProfileUrl + (window.location.search || "");
                modalProfileLink.hidden = false;
            } else {
                modalProfileLink.removeAttribute("href");
                modalProfileLink.hidden = true;
            }
        }
        if (modalFilterTeamBtn) {
            modalFilterTeamBtn.textContent = "Show all " + team;
        }

        if (modalStage && modalPortrait) {
            if (image) {
                modalStage.classList.remove("is-fallback");
                modalPortrait.src = image;
                modalPortrait.alt = name;
            } else {
                modalPortrait.removeAttribute("src");
                modalPortrait.alt = "";
                modalStage.classList.add("is-fallback");
            }
        }

        var visible = getVisibleCards();
        var idx = visible.indexOf(card);
        if (modalPosition) {
            modalPosition.textContent =
                idx !== -1 ? idx + 1 + " / " + visible.length : "";
        }
        if (modalPrevBtn) {
            modalPrevBtn.disabled = visible.length <= 1;
        }
        if (modalNextBtn) {
            modalNextBtn.disabled = visible.length <= 1;
        }
    }

    if (modalPortrait && modalStage) {
        modalPortrait.addEventListener("error", function () {
            if (modalPortrait.getAttribute("src")) {
                modalStage.classList.add("is-fallback");
            }
        });
    }

    function openSpotlight(card, triggerEl) {
        if (!modal || !card) {
            return;
        }
        lastFocusedEl = triggerEl || document.activeElement;
        populateModal(card);

        document.body.classList.add("modal-open");
        if (typeof modal.showModal === "function") {
            if (!modal.open) {
                modal.showModal();
            }
        } else {
            modal.setAttribute("open", "");
        }

        if (modalCloseBtn) {
            modalCloseBtn.focus();
        }
    }

    function closeSpotlight() {
        if (!modal || !modal.open) {
            return;
        }
        if (typeof modal.close === "function") {
            modal.close();
        } else {
            modal.removeAttribute("open");
            document.body.classList.remove("modal-open");
        }
    }

    function stepSpotlight(delta) {
        var visible = getVisibleCards();
        if (visible.length <= 1) {
            return;
        }
        var currentIndex = visible.indexOf(activeCard);
        var nextIndex =
            currentIndex === -1
                ? 0
                : (currentIndex + delta + visible.length) % visible.length;
        populateModal(visible[nextIndex]);
    }

    cards.forEach(function (card) {
        var trigger = card.querySelector(".driver-card__trigger");
        if (trigger) {
            trigger.addEventListener("click", function () {
                openSpotlight(card, trigger);
            });
        }
    });

    if (modal) {
        modal.addEventListener("close", function () {
            document.body.classList.remove("modal-open");
            if (modalPortrait) {
                modalPortrait.removeAttribute("src");
            }
            if (lastFocusedEl && typeof lastFocusedEl.focus === "function") {
                lastFocusedEl.focus();
            }
        });

        /* Close when clicking the dialog backdrop outside content bounds */
        modal.addEventListener("click", function (event) {
            if (event.target === modal) {
                closeSpotlight();
            }
        });
    }

    if (modalCloseBtn) {
        modalCloseBtn.addEventListener("click", closeSpotlight);
    }

    if (modalPrevBtn) {
        modalPrevBtn.addEventListener("click", function () {
            stepSpotlight(-1);
        });
    }

    if (modalNextBtn) {
        modalNextBtn.addEventListener("click", function () {
            stepSpotlight(1);
        });
    }

    if (modalFilterTeamBtn) {
        modalFilterTeamBtn.addEventListener("click", function () {
            if (!activeCard) {
                return;
            }
            var team = activeCard.dataset.team || "";
            closeSpotlight();
            if (teamSelect && teamMap[team]) {
                teamSelect.value = team;
                updateGrid();
            }
            var controls = document.getElementById("roster");
            if (controls) {
                controls.scrollIntoView({
                    behavior: REDUCED_MOTION ? "auto" : "smooth",
                    block: "start"
                });
            }
        });
    }

    /* ----------------------------------------------------------------------
       4. Keyboard Shortcuts (/ to search, Arrow keys inside modal)
       ---------------------------------------------------------------------- */
    document.addEventListener("keydown", function (event) {
        if (modal && modal.open) {
            if (event.key === "ArrowLeft") {
                event.preventDefault();
                stepSpotlight(-1);
            } else if (event.key === "ArrowRight") {
                event.preventDefault();
                stepSpotlight(1);
            }
            return;
        }

        var tag = (event.target && event.target.tagName) || "";
        var isTyping =
            tag === "INPUT" ||
            tag === "TEXTAREA" ||
            tag === "SELECT" ||
            (event.target && event.target.isContentEditable);

        if (event.key === "/" && !isTyping && !event.ctrlKey && !event.metaKey && !event.altKey) {
            if (searchInput) {
                event.preventDefault();
                searchInput.focus();
                searchInput.select();
            }
        } else if (
            event.key === "Escape" &&
            document.activeElement === searchInput &&
            searchInput &&
            searchInput.value.length > 0
        ) {
            searchInput.value = "";
            updateGrid();
        }
    });
})();
