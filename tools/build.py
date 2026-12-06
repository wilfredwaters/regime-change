"""Build data.js for the regime-change map from data/cases.csv.

One CSV row is one attempt by a foreign power to remove a government. Columns:
  country, polygon (world-atlas 50m name, blank = point only), lat, lon,
  start, end (years; end blank = ongoing), target,
  method   overt | covert | both
  aim      achieved | partial | failed | ongoing  (did the US get its way?)
  evidence documented | alleged
  deaths   best estimate for the attempt itself (blank = no figure)
  after    deaths under the regime it installed (blank = no figure)
  cited_by K = Kinzer's Overthrow (2006), W = Weiner, NYT 5 Dec 2026
  actors   powers responsible, ';'-separated: US, USSR (incl. Russia), UK, France, Germany
  same_toll  tag shared by cases that count the same war's dead (counted once)

Output: data.js with CASES rows (see HEADER) and the year range.
The build exits on any bad value so a typo can't reach the map.
"""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
METHODS = {"overt", "covert", "both"}
AIMS = {"achieved", "partial", "failed", "ongoing"}
EVIDENCE = {"documented", "alleged"}
ACTORS = {"US", "USSR", "UK", "France", "Germany"}
HEADER = ["country", "polygon", "lat", "lon", "start", "end", "target", "method", "aim", "evidence",
          "deaths", "deaths_range", "deaths_note", "after", "after_note", "summary", "cited_by", "source", "url",
          "leaders", "actors", "same_toll"]

# President credited with a case: the one in office in its start year,
# counted from their first full year where they took over late in one
# (Johnson from 1964, Kennedy keeps 1963).
PRESIDENTS = [(1889, "Harrison"), (1893, "Cleveland"), (1897, "McKinley"), (1901, "T. Roosevelt"), (1909, "Taft"),
              (1913, "Wilson"), (1921, "Harding"), (1923, "Coolidge"), (1929, "Hoover"), (1933, "F. D. Roosevelt"),
              (1945, "Truman"), (1953, "Eisenhower"), (1961, "Kennedy"), (1964, "Johnson"), (1969, "Nixon"),
              (1974, "Ford"), (1977, "Carter"), (1981, "Reagan"), (1989, "G. H. W. Bush"), (1993, "Clinton"),
              (2001, "G. W. Bush"), (2009, "Obama"), (2017, "Trump"), (2021, "Biden"), (2025, "Trump")]
# Heads of government for the other powers: (first year, name, party).
# Party None = one-party state; name None = not tracked (build stops if a
# case lands there). Someone taking over late in a year counts from the next.
LEADERS = {
    "UK": [(1895, "Salisbury", "Conservative"), (1902, "Balfour", "Conservative"),
           (1906, "Campbell-Bannerman", "Liberal"), (1908, "Asquith", "Liberal"), (1917, "Lloyd George", "Liberal"),
           (1922, "Bonar Law", "Conservative"), (1923, "Baldwin", "Conservative"), (1924, "MacDonald", "Labour"),
           (1925, "Baldwin", "Conservative"), (1929, "MacDonald", "Labour"), (1935, "Baldwin", "Conservative"),
           (1937, "Chamberlain", "Conservative"), (1940, "Churchill", "Conservative"), (1945, "Attlee", "Labour"),
           (1952, "Churchill", "Conservative"), (1955, "Eden", "Conservative"), (1957, "Macmillan", "Conservative"),
           (1964, "Douglas-Home", "Conservative"), (1965, "Wilson", "Labour"), (1970, "Heath", "Conservative"),
           (1974, "Wilson", "Labour"), (1976, "Callaghan", "Labour"), (1979, "Thatcher", "Conservative"),
           (1991, "Major", "Conservative"), (1997, "Blair", "Labour"), (2007, "Brown", "Labour"),
           (2010, "Cameron", "Conservative"), (2016, "May", "Conservative"), (2019, "Johnson", "Conservative"),
           (2023, "Sunak", "Conservative"), (2024, "Starmer", "Labour")],
    "USSR": [(1917, "Lenin", None), (1924, "Stalin", None), (1953, "Khrushchev", None), (1965, "Brezhnev", None),
             (1983, "Andropov", None), (1984, "Chernenko", None), (1985, "Gorbachev", None), (1992, "Yeltsin", None),
             (2000, "Putin", None), (2008, "Medvedev", None), (2012, "Putin", None)],
    "France": [(1917, "Clemenceau", "Radical"), (1920, "Millerand", "Independent republican"), (1921, None, None),
               (1953, "Laniel", "CNIP"), (1954, None, None), (1956, "Mollet", "SFIO (Socialist)"), (1957, None, None),
               (1959, "de Gaulle", "Gaullist"), (1969, "Pompidou", "Gaullist"), (1974, "Giscard d'Estaing", "UDF"),
               (1981, "Mitterrand", "Socialist"), (1995, "Chirac", "Gaullist"), (2007, "Sarkozy", "Gaullist"),
               (2012, "Hollande", "Socialist"), (2017, "Macron", "Renaissance")],
    "Germany": [(1909, "Bethmann Hollweg", None), (1918, None, None), (1933, "Hitler", None), (1945, None, None)],
}

DEMOCRATS = {"Cleveland", "Wilson", "F. D. Roosevelt", "Truman", "Kennedy", "Johnson", "Carter", "Clinton",
             "Obama", "Biden"}
# Cases that began before a new president's inauguration that year.
EARLY = {("Hawaii", 1893): "Harrison", ("Mexico", 1913): "Taft"}


def president(country, year):
    """('Iran', 1953) -> 'Eisenhower'."""
    if (country, year) in EARLY:
        return EARLY[(country, year)]
    return [name for start, name in PRESIDENTS if start <= year][-1]


def leader(actor, country, year):
    """('UK', 'Iran', 1953) -> ['Churchill', 'Conservative']; US uses presidents."""
    if actor == "US":
        name = president(country, year)
        return [name, "Democratic" if name in DEMOCRATS else "Republican"]
    rows = [r for r in LEADERS[actor] if r[0] <= year]
    if not rows or rows[-1][1] is None:
        raise SystemExit(f"no {actor} leader tracked for {country} {year}")
    return [rows[-1][1], rows[-1][2]]


def num(s):
    """'' -> None, '3216' -> 3216."""
    return int(s) if s.strip() else None


def check(r, line):
    """Exit with the CSV line number on any value outside its set."""
    bad = [(k, r[k]) for k, ok in (("method", METHODS), ("aim", AIMS), ("evidence", EVIDENCE)) if r[k] not in ok]
    bad += [("actors", a) for a in r["actors"].split(";") if a not in ACTORS]
    if not r["end"] and r["aim"] != "ongoing":
        bad.append(("end", "blank but not ongoing"))
    if bad:
        raise SystemExit(f"line {line}: {bad}")


def main():
    cases = []
    for line, r in enumerate(csv.DictReader(open(ROOT / "data" / "cases.csv", newline="")), start=2):
        check(r, line)
        actors = r["actors"].split(";")
        leaders = {a: leader(a, r["country"], int(r["start"])) for a in actors}
        cases.append([r["country"], r["polygon"], float(r["lat"]), float(r["lon"]), int(r["start"]), num(r["end"]),
                      r["target"], r["method"], r["aim"], r["evidence"], num(r["deaths"]), r["deaths_range"],
                      r["deaths_note"], num(r["after"]), r["after_note"], r["summary"], r["cited_by"],
                      r["source"], r["url"], leaders, actors, r["same_toll"]])

    cases.sort(key=lambda c: (c[4], c[0]))
    js = ("// Generated by tools/build.py from data/cases.csv. Do not edit.\n"
          f"// CASES rows: {', '.join(HEADER)}\n"
          f"var CASES = {json.dumps(cases, ensure_ascii=False)};\n")
    (ROOT / "data.js").write_text(js)
    print(f"{len(cases)} cases, {cases[0][4]}–{max(c[4] for c in cases)}")


if __name__ == "__main__":
    main()
