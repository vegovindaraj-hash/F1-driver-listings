"""Verified pre-2025 Formula 1 driver profile dataset.

Statistics cutoff: 2024-12-08 (conclusion of the 2024 Abu Dhabi Grand Prix,
prior to the opening 2025 Australian Grand Prix).

Unknown or genuinely conflicting figures are intentionally left as None so the
application renders an explicit "Not available" state rather than guessing or
substituting zero.
"""

from datetime import date
from decimal import Decimal

STATS_CUTOFF_DATE = date(2024, 12, 8)

DRIVER_PROFILES_DATA = [
    {
        "name": "Lewis Hamilton",
        "date_of_birth": date(1985, 1, 7),
        "birthplace": "Stevenage, Hertfordshire, England",
        "height_cm": 173,
        "f1_debut_year": 2007,
        "first_f1_team": "McLaren",
        "previous_teams": "McLaren, Mercedes",
        "world_championships": 7,
        "gp_entries": 356,
        "race_victories": 105,
        "podium_finishes": 202,
        "pole_positions": 104,
        "career_points": Decimal("4862.5"),
        "biography": (
            "Lewis Hamilton entered Formula 1 with McLaren in 2007 and won his first "
            "World Drivers' Championship in 2008. Moving to Mercedes in 2013, he led the "
            "sport's hybrid era with six further titles between 2014 and 2020, setting "
            "all-time benchmarks for Grand Prix victories, podium finishes, pole positions, "
            "and career points before joining Scuderia Ferrari for the 2025 season."
        ),
        "notable_achievements": (
            "7× Formula 1 World Drivers' Champion (2008, 2014, 2015, 2017–2020)\n"
            "All-time record holder for Grand Prix victories (105), podiums (202), and pole positions (104) entering 2025\n"
            "First driver to reach 100 Grand Prix wins and 100 pole positions\n"
            "Winner of the record-setting ninth British Grand Prix in 2024"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Lewis Hamilton | https://www.formula1.com/en/drivers/lewis-hamilton\n"
            "Wikipedia — Lewis Hamilton | https://en.wikipedia.org/wiki/Lewis_Hamilton\n"
            "StatsF1 — Lewis Hamilton | https://www.statsf1.com/en/lewis-hamilton.aspx"
        ),
    },
    {
        "name": "Charles Leclerc",
        "date_of_birth": date(1997, 10, 16),
        "birthplace": "Monte Carlo, Monaco",
        "height_cm": 180,
        "f1_debut_year": 2018,
        "first_f1_team": "Sauber",
        "previous_teams": "Sauber",
        "world_championships": 0,
        "gp_entries": 149,
        "race_victories": 8,
        "podium_finishes": 43,
        "pole_positions": 26,
        "career_points": Decimal("1430.0"),
        "biography": (
            "A graduate of the Ferrari Driver Academy, Charles Leclerc won GP3 and Formula 2 "
            "titles back to back before debuting with Sauber in 2018. Promoted to Scuderia "
            "Ferrari in 2019, he earned a reputation as one of the sharpest qualifiers of his "
            "generation, taking 26 pole positions and memorable victories at Spa, Monza, and "
            "his home race in Monaco in 2024."
        ),
        "notable_achievements": (
            "2016 GP3 Series Champion and 2017 FIA Formula 2 Champion\n"
            "2024 Monaco Grand Prix winner (first Monégasque winner in modern F1 history)\n"
            "Two-time Italian Grand Prix winner at Monza (2019, 2024)\n"
            "2022 Formula 1 World Championship runner-up"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Charles Leclerc | https://www.formula1.com/en/drivers/charles-leclerc\n"
            "Wikipedia — Charles Leclerc | https://en.wikipedia.org/wiki/Charles_Leclerc\n"
            "StatsF1 — Charles Leclerc | https://www.statsf1.com/en/charles-leclerc.aspx"
        ),
    },
    {
        "name": "Max Verstappen",
        "date_of_birth": date(1997, 9, 30),
        "birthplace": "Hasselt, Belgium",
        "height_cm": 181,
        "f1_debut_year": 2015,
        "first_f1_team": "Toro Rosso",
        "previous_teams": "Toro Rosso",
        "world_championships": 4,
        "gp_entries": 209,
        "race_victories": 63,
        "podium_finishes": 112,
        "pole_positions": 40,
        "career_points": Decimal("3023.5"),
        "biography": (
            "Max Verstappen became the youngest driver to start a Formula 1 race when he "
            "debuted with Toro Rosso in 2015 at age 17, and the youngest Grand Prix winner "
            "upon his promotion to Red Bull Racing in 2016. Combining relentless race pace "
            "with wet-weather mastery, he captured four consecutive World Drivers' "
            "Championships from 2021 through 2024."
        ),
        "notable_achievements": (
            "4× consecutive Formula 1 World Drivers' Champion (2021, 2022, 2023, 2024)\n"
            "Youngest Grand Prix starter (17 years, 166 days) and winner (18 years, 228 days)\n"
            "Single-season record holder with 19 Grand Prix wins in 2023\n"
            "Record 10 consecutive Grand Prix victories in 2023"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Max Verstappen | https://www.formula1.com/en/drivers/max-verstappen\n"
            "Wikipedia — Max Verstappen | https://en.wikipedia.org/wiki/Max_Verstappen\n"
            "StatsF1 — Max Verstappen | https://www.statsf1.com/en/max-verstappen.aspx"
        ),
    },
    {
        "name": "Liam Lawson",
        "date_of_birth": date(2002, 2, 11),
        "birthplace": "Hastings, New Zealand",
        "height_cm": 174,
        "f1_debut_year": 2023,
        "first_f1_team": "AlphaTauri",
        "previous_teams": "AlphaTauri, RB",
        "world_championships": 0,
        "gp_entries": 11,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 0,
        "career_points": Decimal("6.0"),
        "biography": (
            "Developed through the Red Bull Junior Team, Liam Lawson impressed across DTM "
            "and Super Formula before earning five substitute Grand Prix starts for "
            "AlphaTauri in 2023, scoring points in Singapore. He returned for six races with "
            "RB in late 2024, scoring twice more to earn promotion alongside Max Verstappen "
            "at Red Bull Racing for 2025."
        ),
        "notable_achievements": (
            "2019 Toyota Racing Series Champion\n"
            "2021 DTM runner-up and 2023 Super Formula runner-up\n"
            "Scored points on just his third F1 start at the 2023 Singapore Grand Prix\n"
            "Promoted to a full-time Red Bull Racing seat for 2025 after 11 substitute starts"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Liam Lawson | https://www.formula1.com/en/drivers/liam-lawson\n"
            "Wikipedia — Liam Lawson | https://en.wikipedia.org/wiki/Liam_Lawson\n"
            "StatsF1 — Liam Lawson | https://www.statsf1.com/en/liam-lawson.aspx"
        ),
    },
    {
        "name": "Lando Norris",
        "date_of_birth": date(1999, 11, 13),
        "birthplace": "Bristol, England",
        "height_cm": 177,
        "f1_debut_year": 2019,
        "first_f1_team": "McLaren",
        "previous_teams": "",
        "world_championships": 0,
        "gp_entries": 128,
        "race_victories": 4,
        "podium_finishes": 26,
        "pole_positions": 8,
        "career_points": Decimal("1007.0"),
        "biography": (
            "Lando Norris rose through McLaren's junior programme to make his Formula 1 debut "
            "in 2019 and has spent his entire career with the Woking team. After years of "
            "strong podium finishes, he claimed his maiden Grand Prix win in Miami in 2024 "
            "and added three more victories, finishing runner-up in the Drivers' Championship "
            "and helping secure McLaren's first Constructors' title since 1998."
        ),
        "notable_achievements": (
            "2024 Formula 1 World Drivers' Championship runner-up\n"
            "2024 World Constructors' Champion with McLaren\n"
            "Four Grand Prix victories and eight pole positions during the 2024 season\n"
            "2017 FIA Formula 3 European Champion and 2018 FIA Formula 2 runner-up"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Lando Norris | https://www.formula1.com/en/drivers/lando-norris\n"
            "Wikipedia — Lando Norris | https://en.wikipedia.org/wiki/Lando_Norris\n"
            "StatsF1 — Lando Norris | https://www.statsf1.com/en/lando-norris.aspx"
        ),
    },
    {
        "name": "Oscar Piastri",
        "date_of_birth": date(2001, 4, 6),
        "birthplace": "Melbourne, Australia",
        "height_cm": 178,
        "f1_debut_year": 2023,
        "first_f1_team": "McLaren",
        "previous_teams": "",
        "world_championships": 0,
        "gp_entries": 46,
        "race_victories": 2,
        "podium_finishes": 10,
        "pole_positions": 0,
        "career_points": Decimal("389.0"),
        "biography": (
            "After winning Formula Renault Eurocup, FIA Formula 3, and FIA Formula 2 titles "
            "in three consecutive seasons, Oscar Piastri joined McLaren for his 2023 debut. "
            "Known for his composure under pressure, he earned two podiums and a Sprint win "
            "as a rookie before taking maiden Grand Prix wins in Hungary and Azerbaijan in "
            "2024 to help deliver McLaren's Constructors' Championship."
        ),
        "notable_achievements": (
            "Consecutive Formula Renault Eurocup (2019), FIA F3 (2020), and FIA F2 (2021) Champion\n"
            "2024 World Constructors' Champion with McLaren\n"
            "Grand Prix victories in Hungary and Azerbaijan in 2024\n"
            "4th in the 2024 World Drivers' Championship in his second season"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Oscar Piastri | https://www.formula1.com/en/drivers/oscar-piastri\n"
            "Wikipedia — Oscar Piastri | https://en.wikipedia.org/wiki/Oscar_Piastri\n"
            "StatsF1 — Oscar Piastri | https://www.statsf1.com/en/oscar-piastri.aspx"
        ),
    },
    {
        "name": "George Russell",
        "date_of_birth": date(1998, 2, 15),
        "birthplace": "King's Lynn, Norfolk, England",
        "height_cm": 185,
        "f1_debut_year": 2019,
        "first_f1_team": "Williams",
        "previous_teams": "Williams",
        "world_championships": 0,
        "gp_entries": 128,
        "race_victories": 3,
        "podium_finishes": 15,
        "pole_positions": 5,
        "career_points": Decimal("714.0"),
        "biography": (
            "George Russell entered Formula 1 with Williams in 2019 after consecutive GP3 and "
            "Formula 2 championships as a Mercedes junior. Following three rebuilding seasons "
            "and a memorable stand-in drive for Mercedes in 2020, he joined the works team in "
            "2022, earning his first Grand Prix win in São Paulo before adding victories in "
            "Austria and Las Vegas in 2024."
        ),
        "notable_achievements": (
            "2017 GP3 Series Champion and 2018 FIA Formula 2 Champion\n"
            "Maiden Grand Prix victory at the 2022 São Paulo Grand Prix\n"
            "2024 Grand Prix winner in Austria and Las Vegas\n"
            "Director of the Grand Prix Drivers' Association (GPDA)"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — George Russell | https://www.formula1.com/en/drivers/george-russell\n"
            "Wikipedia — George Russell | https://en.wikipedia.org/wiki/George_Russell_(racing_driver)\n"
            "StatsF1 — George Russell | https://www.statsf1.com/en/george-russell.aspx"
        ),
    },
    {
        "name": "Kimi Antonelli",
        "date_of_birth": date(2006, 8, 25),
        "birthplace": "Bologna, Italy",
        "height_cm": 172,
        "f1_debut_year": 2025,
        "first_f1_team": "Mercedes",
        "previous_teams": "",
        "world_championships": 0,
        "gp_entries": 0,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 0,
        "career_points": Decimal("0.0"),
        "biography": (
            "Andrea Kimi Antonelli joined the Mercedes Junior Team in 2019 and rapidly climbed "
            "through European single-seaters, capturing Italian F4, ADAC F4, and Formula "
            "Regional European titles. Skipping FIA Formula 3 to compete directly in Formula 2 "
            "in 2024, he won twice and was selected by Mercedes to succeed Lewis Hamilton for "
            "his Formula 1 debut at the 2025 Australian Grand Prix."
        ),
        "notable_achievements": (
            "2022 Italian F4 and ADAC F4 Champion\n"
            "2023 Formula Regional European Champion\n"
            "Two-time FIA Formula 2 race winner in 2024\n"
            "Promoted directly to Mercedes-AMG Petronas F1 Team for the 2025 season"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Kimi Antonelli | https://www.formula1.com/en/drivers/kimi-antonelli\n"
            "Wikipedia — Kimi Antonelli | https://en.wikipedia.org/wiki/Andrea_Kimi_Antonelli"
        ),
    },
    {
        "name": "Fernando Alonso",
        "date_of_birth": date(1981, 7, 29),
        "birthplace": "Oviedo, Asturias, Spain",
        "height_cm": 171,
        "f1_debut_year": 2001,
        "first_f1_team": "Minardi",
        "previous_teams": "Minardi, Renault, McLaren, Ferrari, Alpine",
        "world_championships": 2,
        "gp_entries": 404,
        "race_victories": 32,
        "podium_finishes": 106,
        "pole_positions": 22,
        "career_points": Decimal("2337.0"),
        "biography": (
            "Debuting with Minardi in 2001, Fernando Alonso ended Michael Schumacher's five-year "
            "title run by winning back-to-back World Championships with Renault in 2005 and 2006. "
            "Across stints with McLaren, Ferrari, Alpine, and Aston Martin, plus Le Mans wins "
            "outside F1, he became the first driver in history to start 400 Grands Prix in late 2024."
        ),
        "notable_achievements": (
            "2× Formula 1 World Drivers' Champion (2005, 2006)\n"
            "First driver to reach 400 Grand Prix entries and 400 starts (2024)\n"
            "32 Grand Prix victories and 106 podium finishes entering 2025\n"
            "2× 24 Hours of Le Mans winner (2018, 2019) and FIA WEC Champion"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Fernando Alonso | https://www.formula1.com/en/drivers/fernando-alonso\n"
            "Wikipedia — Fernando Alonso | https://en.wikipedia.org/wiki/Fernando_Alonso\n"
            "StatsF1 — Fernando Alonso | https://www.statsf1.com/en/fernando-alonso.aspx"
        ),
    },
    {
        "name": "Lance Stroll",
        "date_of_birth": date(1998, 10, 29),
        "birthplace": "Montreal, Quebec, Canada",
        "height_cm": 182,
        "f1_debut_year": 2017,
        "first_f1_team": "Williams",
        "previous_teams": "Williams, Racing Point",
        "world_championships": 0,
        "gp_entries": None,  # Omitted: sources differ on 2020 Eifel GP withdrawal (166 starts; 166–169 entries)
        "race_victories": 0,
        "podium_finishes": 3,
        "pole_positions": 1,
        "career_points": Decimal("292.0"),
        "biography": (
            "Lance Stroll moved into Formula 1 with Williams in 2017 after winning the 2016 "
            "FIA Formula 3 European Championship, securing a maiden podium at Baku in his rookie "
            "year. Joining Racing Point in 2019—later rebranded Aston Martin—he took a wet-weather "
            "pole position in Turkey in 2020 and surpassed Jacques Villeneuve's Canadian F1 "
            "appearance mark in 2024."
        ),
        "notable_achievements": (
            "2016 FIA Formula 3 European Champion\n"
            "Three Formula 1 podium finishes (Azerbaijan 2017, Italy 2020, Sakhir 2020)\n"
            "Pole position at the 2020 Turkish Grand Prix\n"
            "Most-entered Canadian driver in Formula 1 history"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Lance Stroll | https://www.formula1.com/en/drivers/lance-stroll\n"
            "Wikipedia — Lance Stroll | https://en.wikipedia.org/wiki/Lance_Stroll\n"
            "StatsF1 — Lance Stroll | https://www.statsf1.com/en/lance-stroll.aspx"
        ),
    },
    {
        "name": "Pierre Gasly",
        "date_of_birth": date(1996, 2, 7),
        "birthplace": "Rouen, Seine-Maritime, France",
        "height_cm": 177,
        "f1_debut_year": 2017,
        "first_f1_team": "Toro Rosso",
        "previous_teams": "Toro Rosso, Red Bull Racing, AlphaTauri",
        "world_championships": 0,
        "gp_entries": 154,
        "race_victories": 1,
        "podium_finishes": 5,
        "pole_positions": 0,
        "career_points": Decimal("436.0"),
        "biography": (
            "Pierre Gasly won the 2016 GP2 Series before making his Formula 1 debut with Toro "
            "Rosso in late 2017. After a brief half-season with Red Bull Racing in 2019, he "
            "rebuilt impressively at Toro Rosso/AlphaTauri, claiming a celebrated maiden win "
            "at Monza in 2020. Joining Alpine in 2023, he returned to the podium with third "
            "place in a chaotic 2024 São Paulo Grand Prix."
        ),
        "notable_achievements": (
            "2016 GP2 Series Champion\n"
            "Winner of the 2020 Italian Grand Prix at Monza\n"
            "Five Formula 1 podium finishes across Toro Rosso/AlphaTauri and Alpine\n"
            "Double podium for Alpine alongside Esteban Ocon at the 2024 São Paulo Grand Prix"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Pierre Gasly | https://www.formula1.com/en/drivers/pierre-gasly\n"
            "Wikipedia — Pierre Gasly | https://en.wikipedia.org/wiki/Pierre_Gasly\n"
            "StatsF1 — Pierre Gasly | https://www.statsf1.com/en/pierre-gasly.aspx"
        ),
    },
    {
        "name": "Jack Doohan",
        "date_of_birth": date(2003, 1, 20),
        "birthplace": "Gold Coast, Queensland, Australia",
        "height_cm": 183,
        "f1_debut_year": 2024,
        "first_f1_team": "Alpine",
        "previous_teams": "",
        "world_championships": 0,
        "gp_entries": 1,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 0,
        "career_points": Decimal("0.0"),
        "biography": (
            "Son of five-time 500cc motorcycle champion Mick Doohan, Jack Doohan finished "
            "runner-up in FIA Formula 3 in 2021 and third in FIA Formula 2 in 2023 while "
            "developing inside the Alpine Academy. After serving as Alpine's reserve driver in "
            "2024, he made his Grand Prix debut at the 2024 Abu Dhabi season finale ahead of "
            "stepping into a full-time race seat for 2025."
        ),
        "notable_achievements": (
            "2021 FIA Formula 3 runner-up\n"
            "3rd in the 2023 FIA Formula 2 Championship with six career F2 wins\n"
            "Formula 1 race debut at the 2024 Abu Dhabi Grand Prix with Alpine"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Jack Doohan | https://www.formula1.com/en/drivers/jack-doohan\n"
            "Wikipedia — Jack Doohan | https://en.wikipedia.org/wiki/Jack_Doohan\n"
            "StatsF1 — Jack Doohan | https://www.statsf1.com/en/jack-doohan.aspx"
        ),
    },
    {
        "name": "Carlos Sainz",
        "date_of_birth": date(1994, 9, 1),
        "birthplace": "Madrid, Spain",
        "height_cm": 178,
        "f1_debut_year": 2015,
        "first_f1_team": "Toro Rosso",
        "previous_teams": "Toro Rosso, Renault, McLaren, Ferrari",
        "world_championships": 0,
        "gp_entries": 208,
        "race_victories": 4,
        "podium_finishes": 27,
        "pole_positions": 6,
        "career_points": Decimal("1272.5"),
        "biography": (
            "Carlos Sainz debuted alongside Max Verstappen at Toro Rosso in 2015 before "
            "establishing himself as a consistent, analytical racer with Renault and McLaren. "
            "Joining Ferrari in 2021, he won four Grands Prix—including Silverstone 2022, "
            "Singapore 2023, and both Australia and Mexico City in 2024—before signing with "
            "Williams Racing for the 2025 campaign."
        ),
        "notable_achievements": (
            "4× Grand Prix winner (Great Britain 2022, Singapore 2023, Australia 2024, Mexico City 2024)\n"
            "27 Formula 1 podium finishes entering 2025\n"
            "Winner of the 2024 Australian Grand Prix two weeks after appendicitis surgery\n"
            "2014 Formula Renault 3.5 Series Champion"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Carlos Sainz | https://www.formula1.com/en/drivers/carlos-sainz\n"
            "Wikipedia — Carlos Sainz Jr. | https://en.wikipedia.org/wiki/Carlos_Sainz_Jr.\n"
            "StatsF1 — Carlos Sainz | https://www.statsf1.com/en/carlos-sainz.aspx"
        ),
    },
    {
        "name": "Alexander Albon",
        "date_of_birth": date(1996, 3, 23),
        "birthplace": "London, England",
        "height_cm": 186,
        "f1_debut_year": 2019,
        "first_f1_team": "Toro Rosso",
        "previous_teams": "Toro Rosso, Red Bull Racing",
        "world_championships": 0,
        "gp_entries": 105,
        "race_victories": 0,
        "podium_finishes": 2,
        "pole_positions": 0,
        "career_points": Decimal("240.0"),
        "biography": (
            "Racing under the Thai flag, Alexander Albon debuted with Toro Rosso in 2019 and "
            "was promoted mid-season to Red Bull Racing, claiming two podiums in 2020. After "
            "a year on the sidelines as reserve driver and DTM competitor, he returned with "
            "Williams in 2022, quickly becoming the team's technical leader and regular points "
            "contender across 2023 and 2024."
        ),
        "notable_achievements": (
            "Two Formula 1 podium finishes in 2020 (Tuscan and Bahrain Grands Prix)\n"
            "2016 GP3 Series runner-up and 3rd in 2018 FIA Formula 2\n"
            "Scored 27 of Williams' 28 points in the 2023 Constructors' Championship"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Alexander Albon | https://www.formula1.com/en/drivers/alexander-albon\n"
            "Wikipedia — Alex Albon | https://en.wikipedia.org/wiki/Alex_Albon\n"
            "StatsF1 — Alexander Albon | https://www.statsf1.com/en/alexander-albon.aspx"
        ),
    },
    {
        "name": "Esteban Ocon",
        "date_of_birth": date(1996, 9, 17),
        "birthplace": "Évreux, Eure, France",
        "height_cm": 186,
        "f1_debut_year": 2016,
        "first_f1_team": "Manor",
        "previous_teams": "Manor, Force India, Renault, Alpine",
        "world_championships": 0,
        "gp_entries": 156,
        "race_victories": 1,
        "podium_finishes": 4,
        "pole_positions": 0,
        "career_points": Decimal("445.0"),
        "biography": (
            "Esteban Ocon captured the 2014 European Formula 3 and 2015 GP3 titles before "
            "entering Formula 1 mid-season with Manor in 2016. Following solid seasons with "
            "Force India, Renault, and Alpine—highlighted by his maiden victory at the 2021 "
            "Hungarian Grand Prix and second place in Brazil in 2024—he moved to Haas F1 Team "
            "for 2025."
        ),
        "notable_achievements": (
            "Winner of the 2021 Hungarian Grand Prix\n"
            "Four Formula 1 podium finishes (Sakhir 2020, Hungary 2021, Monaco 2023, São Paulo 2024)\n"
            "2014 FIA Formula 3 European Champion and 2015 GP3 Series Champion"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Esteban Ocon | https://www.formula1.com/en/drivers/esteban-ocon\n"
            "Wikipedia — Esteban Ocon | https://en.wikipedia.org/wiki/Esteban_Ocon\n"
            "StatsF1 — Esteban Ocon | https://www.statsf1.com/en/esteban-ocon.aspx"
        ),
    },
    {
        "name": "Oliver Bearman",
        "date_of_birth": date(2005, 5, 8),
        "birthplace": "Chelmsford, Essex, England",
        "height_cm": None,  # Omitted: public sources vary substantially (182–188 cm)
        "f1_debut_year": 2024,
        "first_f1_team": "Ferrari",
        "previous_teams": "Ferrari",
        "world_championships": 0,
        "gp_entries": 3,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 0,
        "career_points": Decimal("7.0"),
        "biography": (
            "A Ferrari Driver Academy standout who won both the Italian and ADAC F4 titles in "
            "2021, Oliver Bearman made headlines on his short-notice Formula 1 debut at the "
            "2024 Saudi Arabian Grand Prix, finishing seventh for Ferrari at age 18. Two "
            "further substitute appearances with Haas in 2024—including a point in Baku—paved "
            "the way for his full-time Haas seat in 2025."
        ),
        "notable_achievements": (
            "2021 Italian F4 and ADAC F4 Champion (first driver to win both in the same year)\n"
            "7th place on short-notice Ferrari debut at the 2024 Saudi Arabian Grand Prix\n"
            "Scored points in both of his first two F1 appearances with two different teams (Ferrari & Haas)"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Oliver Bearman | https://www.formula1.com/en/drivers/oliver-bearman\n"
            "Wikipedia — Oliver Bearman | https://en.wikipedia.org/wiki/Oliver_Bearman\n"
            "StatsF1 — Oliver Bearman | https://www.statsf1.com/en/oliver-bearman.aspx"
        ),
    },
    {
        "name": "Yuki Tsunoda",
        "date_of_birth": date(2000, 5, 11),
        "birthplace": "Sagamihara, Kanagawa, Japan",
        "height_cm": 159,
        "f1_debut_year": 2021,
        "first_f1_team": "AlphaTauri",
        "previous_teams": "AlphaTauri",
        "world_championships": 0,
        "gp_entries": 90,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 0,
        "career_points": Decimal("91.0"),
        "biography": (
            "Backed by Honda and Red Bull, Yuki Tsunoda surged to third in the 2020 FIA Formula 2 "
            "Championship as a rookie before stepping into Formula 1 with AlphaTauri in 2021. "
            "Remaining with the Faenza outfit through its 2024 rebrand to Racing Bulls, he "
            "matured into a sharp qualifier and scored a career-best 30 points during the "
            "2024 campaign."
        ),
        "notable_achievements": (
            "2018 Japanese F4 Champion\n"
            "3rd in the 2020 FIA Formula 2 Championship (Rookie of the Year)\n"
            "Career-best Formula 1 finish of 4th at the 2021 Abu Dhabi Grand Prix\n"
            "Led Racing Bulls in points during the 2024 season (30 points)"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Yuki Tsunoda | https://www.formula1.com/en/drivers/yuki-tsunoda\n"
            "Wikipedia — Yuki Tsunoda | https://en.wikipedia.org/wiki/Yuki_Tsunoda\n"
            "StatsF1 — Yuki Tsunoda | https://www.statsf1.com/en/yuki-tsunoda.aspx"
        ),
    },
    {
        "name": "Isack Hadjar",
        "date_of_birth": date(2004, 9, 28),
        "birthplace": "Paris, France",
        "height_cm": 167,
        "f1_debut_year": 2025,
        "first_f1_team": "Racing Bulls",
        "previous_teams": "",
        "world_championships": 0,
        "gp_entries": 0,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 0,
        "career_points": Decimal("0.0"),
        "biography": (
            "A member of the Red Bull Junior Team, Isack Hadjar gained attention across "
            "Formula Regional and FIA Formula 3 before finishing runner-up in the 2024 FIA "
            "Formula 2 Championship with four feature-race victories. That title fight earned "
            "the French youngster a full-time promotion to Racing Bulls alongside Yuki Tsunoda "
            "for the 2025 Formula 1 season."
        ),
        "notable_achievements": (
            "2024 FIA Formula 2 Championship runner-up (4 feature-race wins)\n"
            "4th in the 2022 FIA Formula 3 Championship\n"
            "Graduated from the Red Bull Junior Team to Racing Bulls for 2025"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Isack Hadjar | https://www.formula1.com/en/drivers/isack-hadjar\n"
            "Wikipedia — Isack Hadjar | https://en.wikipedia.org/wiki/Isack_Hadjar"
        ),
    },
    {
        "name": "Nico Hulkenberg",
        "date_of_birth": date(1987, 8, 19),
        "birthplace": "Emmerich am Rhein, Germany",
        "height_cm": 184,
        "f1_debut_year": 2010,
        "first_f1_team": "Williams",
        "previous_teams": "Williams, Force India, Sauber, Renault, Racing Point, Aston Martin, Haas",
        "world_championships": 0,
        "gp_entries": 230,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 1,
        "career_points": Decimal("571.0"),
        "biography": (
            "Nico Hülkenberg captured GP2 and Formula 3 Euro Series titles before debuting with "
            "Williams in 2010, immediately taking a shock pole position in Brazil. Widely "
            "respected for his qualifying speed and adaptability across seven teams—plus an "
            "overall victory at the 2015 24 Hours of Le Mans—he returned full-time with Haas "
            "in 2023 before joining Kick Sauber for 2025."
        ),
        "notable_achievements": (
            "2009 GP2 Series Champion and 2008 Formula 3 Euro Series Champion\n"
            "Overall winner of the 2015 24 Hours of Le Mans (on debut)\n"
            "Pole position at the 2010 Brazilian Grand Prix\n"
            "571 career Formula 1 points entering the 2025 season"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Nico Hulkenberg | https://www.formula1.com/en/drivers/nico-hulkenberg\n"
            "Wikipedia — Nico Hülkenberg | https://en.wikipedia.org/wiki/Nico_H%C3%BClkenberg\n"
            "StatsF1 — Nico Hulkenberg | https://www.statsf1.com/en/nico-hulkenberg.aspx"
        ),
    },
    {
        "name": "Gabriel Bortoleto",
        "date_of_birth": date(2004, 10, 14),
        "birthplace": "Osasco, São Paulo, Brazil",
        "height_cm": 184,
        "f1_debut_year": 2025,
        "first_f1_team": "Kick Sauber",
        "previous_teams": "",
        "world_championships": 0,
        "gp_entries": 0,
        "race_victories": 0,
        "podium_finishes": 0,
        "pole_positions": 0,
        "career_points": Decimal("0.0"),
        "biography": (
            "Gabriel Bortoleto became one of the hottest prospects in junior motorsport by "
            "winning the 2023 FIA Formula 3 Championship and immediately following it with the "
            "2024 FIA Formula 2 title as a rookie. Signing with Kick Sauber for 2025, he "
            "returned Brazil to a full-time Formula 1 race seat for the first time since 2017."
        ),
        "notable_achievements": (
            "2023 FIA Formula 3 Champion (rookie season)\n"
            "2024 FIA Formula 2 Champion (rookie season)\n"
            "Joined Kick Sauber as Brazil's first full-time F1 driver since Felipe Massa (2017)"
        ),
        "stats_as_of": STATS_CUTOFF_DATE,
        "sources": (
            "Formula 1 — Gabriel Bortoleto | https://www.formula1.com/en/drivers/gabriel-bortoleto\n"
            "Wikipedia — Gabriel Bortoleto | https://en.wikipedia.org/wiki/Gabriel_Bortoleto"
        ),
    },
]
