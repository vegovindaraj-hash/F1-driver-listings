/* ==========================================================================
   F1Drivers — Individual Driver Profile Page Script (Vanilla JS, Zero Deps)
   Theme switching is handled by shared static/js/theme.js.
   ========================================================================== */

(function () {
    "use strict";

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
        "brazilian": "BRA"
    };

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

    var flagSlot = document.getElementById("profileFlag");
    if (flagSlot) {
        var nat = (flagSlot.getAttribute("data-nationality") || "").trim().toLowerCase();
        var iso = NATIONALITY_ISO[nat] || "";
        if (iso && FLAG_SVGS[iso]) {
            flagSlot.innerHTML = FLAG_SVGS[iso];
            flagSlot.hidden = false;
        }
    }

    /* Fallback placeholder if portrait image fails to load */
    var stage = document.getElementById("profileStage");
    var img = document.getElementById("profilePortrait");
    if (stage && img) {
        var showFallback = function () {
            stage.classList.add("is-fallback");
        };
        img.addEventListener("error", showFallback, { once: true });
        if (img.complete && img.naturalWidth === 0) {
            showFallback();
        }
    }
})();
