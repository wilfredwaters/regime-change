# Regime Change by Five Powers, 1893–2026

Animated map of attempts by the United States, the USSR/Russia, Britain,
France and Germany to remove foreign governments: 118 cases, successes and
failures, overt and covert, with death tolls. Pick any of the five powers;
for the US, a president ranking and a party counter.

Live: https://wilfredwaters.github.io/regime-change/

## Sources

- Stephen Kinzer, *Overthrow: America's Century of Regime Change from Hawaii to Iraq* (2006).
- Tim Weiner, "The C.I.A. Didn't Kill J.F.K. What It Actually Did Is Bad Enough",
  The New York Times, 5 December 2026.
- Wikipedia, "United States involvement in regime change", and each case's own article
  (linked per case in `data/cases.csv`), for all five powers.
- Alexander Downes, *Catastrophic Success* (2021), for which powers rank after the US.

Death figures are best estimates with ranges, all sides counted; see the map's About box.

## Build

    python3 tools/build.py   # data/cases.csv -> data.js

Static page: Leaflet, Esri base map, Natural Earth borders via world-atlas.
