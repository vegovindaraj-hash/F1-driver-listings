"""Verified 2025 opening-lineup Formula 1 constructor/team dataset.

Cutoffs:
- Historical constructor statistics (`stats_as_of`): 2024-12-08
  (conclusion of the 2024 Abu Dhabi Grand Prix, matching DriverProfile cutoff).
- Opening-round personnel (`team_principal`), chassis, and power unit: opening
  2025 Australian Grand Prix (14–16 March 2025).

Historical statistics policy (applied uniformly across all 10 teams):
- Numeric fields (`first_entry_year`, `constructor_championships`,
  `race_victories`, `pole_positions`, `podium_finishes`) count ONLY World
  Championship entries raced under the current FIA constructor name through
  8 December 2024 (matching STATS F1 constructor separation).
- Earlier identities of the same factory/franchise are NEVER mixed into those
  totals; where relevant, predecessor constructor names and their separate
  historical totals are documented explicitly in `biography` and
  `notable_achievements`.
- Unknown or unavailable figures remain `None` rather than substituting zero.

Car images: `car_image` is intentionally blank so templates retain the
original local inline SVG technical schematics until authorized, attributed
2025 car photographs are added in a separate upgrade.
"""

from datetime import date

STATS_CUTOFF_DATE = date(2024, 12, 8)

TEAMS_2025_DATA = [
    {
        "name": "Ferrari",
        "slug": "ferrari",
        "full_name": "Scuderia Ferrari HP",
        "team_color": "#E80020",
        "country": "Italy",
        "headquarters": "Maranello, Italy",
        "team_principal": "Frédéric Vasseur",
        "first_entry_year": 1950,
        "chassis": "SF-25",
        "power_unit": "Ferrari",
        "constructor_championships": 16,
        "race_victories": 248,
        "pole_positions": 253,
        "podium_finishes": 829,
        "biography": (
            "The oldest and most storied constructor in Formula 1 history, Scuderia "
            "Ferrari has competed under the Ferrari constructor name in every World "
            "Championship season since 1950. Operating from Maranello, Italy, the team "
            "holds the all-time records for Constructors' titles, Grand Prix victories, "
            "pole positions, and podiums. After finishing runner-up in the 2024 "
            "Constructors' Championship with five wins and 22 podiums, Ferrari entered "
            "2025 with the SF-25 and a pairing of Charles Leclerc and seven-time champion "
            "Lewis Hamilton."
        ),
        "notable_achievements": (
            "16× Formula 1 World Constructors' Champion (most in F1 history)\n"
            "248 wins, 253 pole positions, and 829 podiums entering 2025 (continuous Ferrari constructor identity since 1950)\n"
            "Only constructor to compete in every Formula 1 season since 1950\n"
            "2024 Constructors' Championship runner-up (652 points, 5 victories, 22 podiums)"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Ferrari | https://www.formula1.com/en/teams/ferrari\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Scuderia Ferrari | https://en.wikipedia.org/wiki/Scuderia_Ferrari\n"
            "Wikimedia Commons — Ferrari SF-25 | https://commons.wikimedia.org/wiki/Category:Ferrari_SF-25"
        ),
    },
    {
        "name": "McLaren",
        "slug": "mclaren",
        "full_name": "McLaren Formula 1 Team",
        "team_color": "#FF8000",
        "country": "United Kingdom",
        "headquarters": "Woking, United Kingdom",
        "team_principal": "Andrea Stella",
        "first_entry_year": 1966,
        "chassis": "MCL39",
        "power_unit": "Mercedes",
        "constructor_championships": 9,
        "race_victories": 189,
        "pole_positions": 164,
        "podium_finishes": 524,
        "biography": (
            "Founded by New Zealander Bruce McLaren in 1963 and debuting as a Formula 1 "
            "constructor in 1966, McLaren has raced continuously under the McLaren "
            "constructor name. Based in Woking, the papaya-liveried squad enjoyed a "
            "remarkable resurgence under team principal Andrea Stella, clinching its ninth "
            "World Constructors' Championship at the 2024 Abu Dhabi Grand Prix—its first "
            "title since 1998—ahead of launching the 2025 MCL39 with Lando Norris and "
            "Oscar Piastri."
        ),
        "notable_achievements": (
            "9× Formula 1 World Constructors' Champion (including 2024)\n"
            "189 wins, 164 pole positions, and 524 podiums entering 2025 (continuous McLaren constructor identity since 1966)\n"
            "2024 World Constructors' Champion (666 points, 6 victories, 21 podiums)\n"
            "12 Formula 1 World Drivers' Championship titles won in McLaren cars"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — McLaren | https://www.formula1.com/en/teams/mclaren\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — McLaren | https://en.wikipedia.org/wiki/McLaren\n"
            "Wikimedia Commons — McLaren MCL39 | https://commons.wikimedia.org/wiki/Category:McLaren_MCL39"
        ),
    },
    {
        "name": "Red Bull Racing",
        "slug": "red-bull-racing",
        "full_name": "Oracle Red Bull Racing",
        "team_color": "#3671C6",
        "country": "Austria",
        "headquarters": "Milton Keynes, United Kingdom",
        "team_principal": "Christian Horner",
        "first_entry_year": 2005,
        "chassis": "RB21",
        "power_unit": "Honda RBPT",
        "constructor_championships": 6,
        "race_victories": 122,
        "pole_positions": 103,
        "podium_finishes": 282,
        "biography": (
            "Racing under an Austrian licence from its campus in Milton Keynes, Red Bull "
            "Racing debuted under the Red Bull constructor name in 2005 following the "
            "acquisition of Jaguar Racing. Primary statistics above reflect Red Bull "
            "constructor entries only (2005–2024) and exclude predecessor identities "
            "Stewart Grand Prix (1997–1999) and Jaguar Racing (2000–2004). Entering 2025 "
            "with the RB21, four-time champion Max Verstappen was joined by Liam Lawson "
            "under opening-round team principal Christian Horner."
        ),
        "notable_achievements": (
            "6× Formula 1 World Constructors' Champion (2010–2013, 2022, 2023)\n"
            "122 wins, 103 pole positions, and 282 podiums as Red Bull (2005–2024)\n"
            "Most dominant single season in F1 history in 2023 (21 wins from 22 races)\n"
            "Prior Milton Keynes lineage excluded from totals: Stewart GP (1997–1999), Jaguar Racing (2000–2004)"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Red Bull Racing | https://www.formula1.com/en/teams/red-bull-racing\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Red Bull Racing | https://en.wikipedia.org/wiki/Red_Bull_Racing\n"
            "Wikimedia Commons — Red Bull RB21 | https://commons.wikimedia.org/wiki/Category:Red_Bull_RB21"
        ),
    },
    {
        "name": "Mercedes",
        "slug": "mercedes",
        "full_name": "Mercedes-AMG Petronas Formula One Team",
        "team_color": "#27F4D2",
        "country": "Germany",
        "headquarters": "Brackley, United Kingdom",
        "team_principal": "Toto Wolff",
        "first_entry_year": 1954,
        "chassis": "W16",
        "power_unit": "Mercedes",
        "constructor_championships": 8,
        "race_victories": 129,
        "pole_positions": 141,
        "podium_finishes": 298,
        "biography": (
            "Mercedes originally competed under the Mercedes constructor name in 1954–1955 "
            "before returning as a works constructor in 2010 out of Brackley, United "
            "Kingdom. Primary statistics count strictly Mercedes constructor entries "
            "(1954–1955 and 2010–2024), excluding separate Brackley predecessor identities "
            "Tyrrell (1970–1998), BAR (1999–2005), Honda (2006–2008), and Brawn GP (2009). "
            "For 2025, Toto Wolff's team fielded the W16 with George Russell and Italian "
            "rookie Andrea Kimi Antonelli."
        ),
        "notable_achievements": (
            "Record 8 consecutive World Constructors' Championships (2014–2021)\n"
            "129 wins, 141 pole positions, and 298 podiums under the Mercedes constructor name (1954–1955, 2010–2024)\n"
            "4 Grand Prix wins and 9 podiums during the 2024 season\n"
            "Prior Brackley lineage excluded from totals: Tyrrell, BAR, Honda, and Brawn GP (2009)"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Mercedes | https://www.formula1.com/en/teams/mercedes\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Mercedes-AMG Petronas | https://en.wikipedia.org/wiki/Mercedes-Benz_in_Formula_One\n"
            "Wikimedia Commons — Mercedes W16 | https://commons.wikimedia.org/wiki/Category:Mercedes-AMG_F1_W16_E_Performance"
        ),
    },
    {
        "name": "Aston Martin",
        "slug": "aston-martin",
        "full_name": "Aston Martin Aramco Formula One Team",
        "team_color": "#229971",
        "country": "United Kingdom",
        "headquarters": "Silverstone, United Kingdom",
        "team_principal": "Andy Cowell",
        "first_entry_year": 1959,
        "chassis": "AMR25",
        "power_unit": "Mercedes",
        "constructor_championships": 0,
        "race_victories": 0,
        "pole_positions": 0,
        "podium_finishes": 9,
        "biography": (
            "Aston Martin first raced as a Formula 1 constructor in 1959–1960 (scoring no "
            "points, wins, poles, or podiums) before returning under the Aston Martin "
            "name in 2021 from Silverstone. Primary statistics reflect Aston Martin "
            "constructor entries only (1959–1960 and 2021–2024), excluding predecessor "
            "Silverstone identities Jordan (1991–2005), Midland (2006), Spyker (2007), "
            "Force India (2008–2018), and Racing Point (2019–2020). Entering 2025, Andy "
            "Cowell led the AMR25 campaign for Fernando Alonso and Lance Stroll."
        ),
        "notable_achievements": (
            "9 podium finishes under the Aston Martin constructor name (1 in 2021 Azerbaijan; 8 in 2023)\n"
            "5th in the Constructors' Championship in both 2023 and 2024\n"
            "Prior Silverstone lineage excluded from totals: Jordan, Midland, Spyker, Force India, and Racing Point"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Aston Martin | https://www.formula1.com/en/teams/aston-martin\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Aston Martin in F1 | https://en.wikipedia.org/wiki/Aston_Martin_in_Formula_One\n"
            "Wikimedia Commons — Aston Martin AMR25 | https://commons.wikimedia.org/wiki/Category:Aston_Martin_AMR25"
        ),
    },
    {
        "name": "Alpine",
        "slug": "alpine",
        "full_name": "BWT Alpine Formula One Team",
        "team_color": "#0093CC",
        "country": "France",
        "headquarters": "Enstone, United Kingdom",
        "team_principal": "Oliver Oakes",
        "first_entry_year": 2021,
        "chassis": "A525",
        "power_unit": "Renault",
        "constructor_championships": 0,
        "race_victories": 1,
        "pole_positions": 0,
        "podium_finishes": 6,
        "biography": (
            "Competing under the Alpine constructor name since 2021, the French-licensed, "
            "Enstone-based squad recorded one victory and six podiums between 2021 and "
            "8 December 2024. Under our consistent constructor-name policy, primary "
            "statistics exclude prior Enstone identities Toleman (1981–1985), Benetton "
            "(1986–2001), Lotus F1 (2012–2015), and Renault (including its 2005–2006 "
            "championship seasons). For 2025, Oliver Oakes led the A525 campaign with "
            "Pierre Gasly and Jack Doohan."
        ),
        "notable_achievements": (
            "6 podiums under the Alpine name (2021–2024): Hungary 1st (2021), Qatar 3rd (2021), Monaco 3rd (2023), Dutch 3rd (2023), São Paulo 2nd & 3rd (2024)\n"
            "Maiden Alpine win at the 2021 Hungarian Grand Prix (Esteban Ocon)\n"
            "6th in the 2024 Constructors' Championship (65 points)\n"
            "Prior Enstone lineage excluded from totals: Toleman, Benetton, Renault (2005–2006 titles), and Lotus F1"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Alpine | https://www.formula1.com/en/teams/alpine\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Alpine F1 Team | https://en.wikipedia.org/wiki/Alpine_F1_Team\n"
            "Wikimedia Commons — Alpine A525 | https://commons.wikimedia.org/wiki/Category:Alpine_A525"
        ),
    },
    {
        "name": "Williams",
        "slug": "williams",
        "full_name": "Atlassian Williams Racing",
        "team_color": "#64C4FF",
        "country": "United Kingdom",
        "headquarters": "Grove, United Kingdom",
        "team_principal": "James Vowles",
        "first_entry_year": 1978,
        "chassis": "FW47",
        "power_unit": "Mercedes",
        "constructor_championships": 9,
        "race_victories": 114,
        "pole_positions": 128,
        "podium_finishes": 313,
        "biography": (
            "Founded by Sir Frank Williams and Patrick Head, Williams Grand Prix "
            "Engineering built its first constructor chassis in 1978 (after entering a "
            "customer March chassis in 1977) and is separate from the earlier Frank "
            "Williams Racing Cars team (1972–1976). Operating from Grove, Oxfordshire, "
            "Williams claimed nine Constructors' Championships, 114 wins, 128 poles, and "
            "313 podiums through 8 December 2024. Rebuilding under James Vowles, the "
            "team entered 2025 with the FW47 for Alexander Albon and Carlos Sainz."
        ),
        "notable_achievements": (
            "9× Formula 1 World Constructors' Champion (1980–1997 era)\n"
            "114 wins, 128 pole positions, and 313 podiums as Williams constructor (1978–2024)\n"
            "7 Formula 1 World Drivers' Championships won in Williams cars\n"
            "Note: Separate from Frank Williams Racing Cars (1972–1976); 1977 used a customer March chassis"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Williams | https://www.formula1.com/en/teams/williams\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Williams Racing | https://en.wikipedia.org/wiki/Williams_Racing\n"
            "Wikimedia Commons — Williams FW47 | https://commons.wikimedia.org/wiki/Category:Williams_FW47"
        ),
    },
    {
        "name": "Haas",
        "slug": "haas",
        "full_name": "MoneyGram Haas F1 Team",
        "team_color": "#B6BABD",
        "country": "United States",
        "headquarters": "Kannapolis, United States",
        "team_principal": "Ayao Komatsu",
        "first_entry_year": 2016,
        "chassis": "VF-25",
        "power_unit": "Ferrari",
        "constructor_championships": 0,
        "race_victories": 0,
        "pole_positions": 1,
        "podium_finishes": 0,
        "biography": (
            "Formula 1's newest entrant prior to 2026, Haas F1 Team debuted in 2016 with "
            "no prior F1 constructor lineage, operating its headquarters in Kannapolis, "
            "North Carolina alongside European race and design facilities. Under team "
            "principal Ayao Komatsu, Haas rebounded to seventh in the 2024 Constructors' "
            "Championship with 58 points. For 2025, the Ferrari-powered VF-25 introduced "
            "an all-new driver pairing of Esteban Ocon and Oliver Bearman."
        ),
        "notable_achievements": (
            "Maiden Formula 1 pole position at the 2022 São Paulo Grand Prix (Kevin Magnussen)\n"
            "7th in the 2024 Constructors' Championship (58 points)\n"
            "Best-ever Constructors' finish of 5th in 2018"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Haas | https://www.formula1.com/en/teams/haas\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Haas F1 Team | https://en.wikipedia.org/wiki/Haas_F1_Team\n"
            "Wikimedia Commons — Haas VF-25 | https://commons.wikimedia.org/wiki/Category:Haas_VF-25"
        ),
    },
    {
        "name": "Racing Bulls",
        "slug": "racing-bulls",
        "full_name": "Visa Cash App Racing Bulls F1 Team",
        "team_color": "#6692FF",
        "country": "Italy",
        "headquarters": "Faenza, Italy",
        "team_principal": "Laurent Mekies",
        "first_entry_year": 2024,
        "chassis": "VCARB 02",
        "power_unit": "Honda RBPT",
        "constructor_championships": 0,
        "race_victories": 0,
        "pole_positions": 0,
        "podium_finishes": 0,
        "biography": (
            "Operating out of Faenza, Italy, Red Bull's sister team adopted the RB "
            "constructor name in 2024 (rebranded Visa Cash App Racing Bulls for 2025). "
            "Under our consistent constructor-name policy, primary statistics cover only "
            "the 2024 RB entry (0 wins, 0 poles, 0 podiums, 46 points, 8th overall) and "
            "exclude earlier Faenza identities: Minardi (1985–2005: 0/0/0), Scuderia Toro "
            "Rosso (2006–2019: 1 win, 1 pole, 3 podiums), and Scuderia AlphaTauri "
            "(2020–2023: 1 win, 0 poles, 2 podiums). Laurent Mekies opened 2025 with "
            "Yuki Tsunoda and rookie Isack Hadjar in the VCARB 02."
        ),
        "notable_achievements": (
            "Current constructor entry (RB in 2024 / Racing Bulls for 2025): 8th in 2024 (46 points; 0 wins, 0 poles, 0 podiums through 8 Dec 2024)\n"
            "Separate prior lineage — Toro Rosso (2006–2019): 1 win & 1 pole (2008 Italian GP), 3 podiums\n"
            "Separate prior lineage — AlphaTauri (2020–2023): 1 win (2020 Italian GP), 0 poles, 2 podiums\n"
            "Combined Faenza lineage (Toro Rosso + AlphaTauri + 2024 RB, excluding Minardi): 2 wins, 1 pole, 5 podiums"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Racing Bulls | https://www.formula1.com/en/teams/racing-bulls\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Racing Bulls | https://en.wikipedia.org/wiki/Racing_Bulls\n"
            "Wikimedia Commons — RB VCARB 02 | https://commons.wikimedia.org/wiki/Category:RB_VCARB_02"
        ),
    },
    {
        "name": "Kick Sauber",
        "slug": "kick-sauber",
        "full_name": "Stake F1 Team Kick Sauber",
        "team_color": "#52E252",
        "country": "Switzerland",
        "headquarters": "Hinwil, Switzerland",
        "team_principal": "Mattia Binotto (COO & CTO)",
        "first_entry_year": 2024,
        "chassis": "C45",
        "power_unit": "Ferrari",
        "constructor_championships": 0,
        "race_victories": 0,
        "pole_positions": 0,
        "podium_finishes": 0,
        "biography": (
            "Ahead of Audi's 2026 works transition, the Hinwil-based Swiss operation "
            "adopted the Kick Sauber constructor identity for 2024–2025. Under our "
            "consistent constructor-name policy, primary statistics cover only Kick "
            "Sauber entries through 8 December 2024 (0 wins, 0 poles, 0 podiums, 10th "
            "overall), excluding earlier Hinwil constructor names: Sauber (1993–2005, "
            "2011–2018: 0 wins, 0 poles, 10 podiums), BMW Sauber (2006–2010: 1 win, "
            "1 pole, 17 podiums), and Alfa Romeo (2019–2023: 0/0/0). At the opening "
            "2025 Australian GP (following Alessandro Alunni Bravi's January 2025 "
            "departure), Mattia Binotto led the team in his official COO & CTO role; "
            "Jonathan Wheatley officially began as Team Principal on 1 April 2025."
        ),
        "notable_achievements": (
            "Current constructor entry (Kick Sauber, 2024–): 0 wins, 0 poles, 0 podiums through 8 Dec 2024\n"
            "Separate prior lineage — Sauber (1993–2005, 2011–2018): 0 wins, 0 poles, 10 podiums\n"
            "Separate prior lineage — BMW Sauber (2006–2010): 1 win (2008 Canada), 1 pole (2008 Bahrain), 17 podiums\n"
            "Separate prior lineage — Alfa Romeo (2019–2023): 0 wins, 0 poles, 0 podiums\n"
            "Combined Hinwil lineage through 8 Dec 2024: 1 win, 1 pole, 27 podiums (no permanent Team Principal in post until Jonathan Wheatley started 1 Apr 2025)"
        ),
        "car_image": "",
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Kick Sauber | https://www.formula1.com/en/teams/kick-sauber\n"
            "STATS F1 — Constructors | https://www.statsf1.com/en/constructeurs.aspx\n"
            "Wikipedia — Sauber Motorsport | https://en.wikipedia.org/wiki/Sauber_Motorsport\n"
            "Wikimedia Commons — Sauber C45 | https://commons.wikimedia.org/wiki/Category:Sauber_C45"
        ),
    },
]
