# American Regime Change, 1893–2026

Animated map of every documented US attempt to remove a foreign government,
from Hawaii in 1893 to Cuba today: 72 cases, successes and failures, overt and
covert, with death tolls, a president ranking and a party counter.

Live: https://wilfredwaters.github.io/regime-change/

## Sources

- Stephen Kinzer, *Overthrow: America's Century of Regime Change from Hawaii to Iraq* (2006).
- Tim Weiner, "The C.I.A. Didn't Kill J.F.K. What It Actually Did Is Bad Enough",
  The New York Times, 5 December 2026.
- Wikipedia, "United States involvement in regime change", and each case's own article
  (linked per case in `data/cases.csv`).

Death figures are best estimates with ranges, all sides counted; see the map's About box.

## Build

    python3 tools/build.py   # data/cases.csv -> data.js

Static page: Leaflet, Esri base map, Natural Earth borders via world-atlas.
