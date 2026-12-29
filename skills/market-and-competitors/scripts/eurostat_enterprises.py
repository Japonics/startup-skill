#!/usr/bin/env python3
"""Counts enterprises in European countries by activity, from Eurostat's public data API.

Use it for the first line of a bottom-up market size: how many businesses of this kind exist
in this country. Figures come from structural business statistics, which Eurostat collects
from the national statistical offices.

    eurostat_enterprises.py --search dental
    eurostat_enterprises.py --nace Q862 --geo PL DE FR NL EE
    eurostat_enterprises.py --nace Q8623 --geo PL --detailed
    eurostat_enterprises.py --nace M692 --geo DE --indicator ENT_NR EMP_NR NETTUR_MEUR
    eurostat_enterprises.py --population --geo PL EE

What it sends: only the dataset code, activity codes and country codes you pass, to
ec.europa.eu. Nothing about the founder or the project. Nothing is written to disk.

Limits to tell the founder about:
  - An "enterprise" is a statistical unit, not a legal entity and not a location.
  - Agriculture and public administration are outside these tables.
  - The United Kingdom is not in these tables: use the Office for National Statistics.
  - A missing cell means not published (often confidential), not zero.
  - Codes follow the version of NACE named in the title of the table. National registers may already
    use another version, so match codes by their description, not by the number.
  - The reference year is usually two years behind. Print it next to every figure.

Standard library only. Exit code 0 on success, 2 on a usage or network error.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
BROWSER = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
BY_SIZE = "sbs_sc_ovw"      # NACE to 3 digits, with size classes and money indicators
DETAILED = "sbs_ovw_act"    # NACE to 4 digits, number of enterprises
POPULATION = "demo_pjan"
SIZES = ["TOTAL", "0-9", "10-19", "20-49", "50-249", "GE250"]


def fetch(dataset, params, soft=False):
    """Returns the parsed answer. With soft=True an HTTP error returns None instead of stopping."""
    query = [("format", "JSON"), ("lang", "EN")]
    for key, value in params.items():
        for item in value if isinstance(value, list) else [value]:
            query.append((key, item))
    url = API + dataset + "?" + urllib.parse.urlencode(query)
    request = urllib.request.Request(url, headers={"User-Agent": "eurostat-enterprises-script"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if soft:
            return None
        body = error.read().decode("utf-8", "replace")[:300]
        sys.exit(f"Eurostat answered HTTP {error.code} for {dataset}. Either a code is not in this "
                 f"table (check with --search) or the server failed (try again in a minute). Detail: {body}")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
        sys.exit(f"Could not reach Eurostat ({error}). Without network access, open "
                 f"{BROWSER.format(dataset)} by hand and note the year and the update date.")


def cells(data):
    """Yields (labels by dimension, value or None) for every cell of a JSON-stat answer."""
    ids, sizes = data["id"], data["size"]
    codes = []
    for dim in ids:
        index = data["dimension"][dim]["category"]["index"]
        codes.append(sorted(index, key=index.get))
    values = data.get("value", {})
    total = 1
    for size in sizes:
        total *= size
    for position in range(total):
        rest, picked = position, []
        for size in reversed(sizes):
            picked.append(rest % size)
            rest //= size
        picked.reverse()
        key = {dim: codes[i][picked[i]] for i, dim in enumerate(ids)}
        if isinstance(values, list):
            value = values[position]
        else:
            value = values.get(str(position))
        yield key, value


def label(data, dim, code):
    return data["dimension"][dim]["category"].get("label", {}).get(code, code)


def search(text, detailed):
    dataset = DETAILED if detailed else BY_SIZE
    params = {"geo": "EU27_2020", "indic_sbs": "ENT_NR", "lastTimePeriod": "1"}
    if not detailed:
        params["size_emp"] = "TOTAL"
    data = fetch(dataset, params)
    labels = data["dimension"]["nace_r2"]["category"]["label"]
    hits = [(code, name) for code, name in labels.items()
            if re.search(r"\b" + re.escape(text.lower()), name.lower())]
    if not hits:
        print(f"No activity label contains '{text}' in {dataset}. Try an English word from the "
              "official NACE Rev. 2 wording, or --detailed for four-digit classes.")
        return
    print(f"NACE Rev. 2 codes in {dataset} whose label contains '{text}':\n")
    print("| Code | Activity |\n|---|---|")
    for code, name in hits:
        print(f"| `{code}` | {name} |")


def fmt(value):
    if value is None:
        return "not published"
    if float(value).is_integer():
        return f"{int(value):,}".replace(",", " ")
    return f"{value:,.1f}".replace(",", " ")


def enterprises(args):
    dataset = DETAILED if args.detailed else BY_SIZE
    rows, data, missing = [], None, []
    # One request per country and activity: Eurostat answers a mixed request with an error
    # as soon as one combination is not published, which would hide the ones that are.
    for geo in args.geo:
        for nace in args.nace:
            params = {"geo": geo, "nace_r2": nace, "indic_sbs": args.indicator,
                      "lastTimePeriod": str(args.years)}
            if not args.detailed:
                params["size_emp"] = SIZES
            answer = fetch(dataset, params, soft=True)
            if answer is None and args.years > 1:
                params["lastTimePeriod"] = "1"
                answer = fetch(dataset, params, soft=True)
            if answer is None or not answer.get("value"):
                missing.append(f"{nace} in {geo}")
                continue
            if data is None:
                data = answer
            else:
                for dim in ("geo", "nace_r2", "indic_sbs", "time"):
                    data["dimension"][dim]["category"].setdefault("label", {}).update(
                        answer["dimension"][dim]["category"].get("label", {}))
            rows += list(cells(answer))
    if not rows:
        sys.exit(f"Eurostat returned no data for these codes in {dataset}. Check them with --search. "
                 "Three-digit groups need the default table, four-digit classes need --detailed. "
                 "If the codes are right, the server may be failing: try again in a minute.")
    if args.json:
        out = [{**key, "value": value} for key, value in rows]
        print(json.dumps({"dataset": dataset, "updated": data.get("updated"), "rows": out}, indent=1))
        return
    years = sorted({key["time"] for key, _ in rows})
    for nace in args.nace:
        for indicator in args.indicator:
            print(f"\n## {label(data, 'nace_r2', nace)} (`{nace}`): {label(data, 'indic_sbs', indicator)}\n")
            if args.detailed:
                print("| Country | " + " | ".join(years) + " |\n|---|" + "---|" * len(years))
                for geo in args.geo:
                    line = []
                    for year in years:
                        found = [v for k, v in rows if k["geo"] == geo and k["nace_r2"] == nace
                                 and k["indic_sbs"] == indicator and k["time"] == year]
                        line.append(fmt(found[0] if found else None))
                    print(f"| {label(data, 'geo', geo)} | " + " | ".join(line) + " |")
                continue
            head = ["All sizes", "0 to 9 people", "10 to 19", "20 to 49", "50 to 249", "250 or more"]
            for year in years:
                print(f"Reference year {year}.\n")
                print("| Country | " + " | ".join(head) + " |\n|---|" + "---|" * len(head))
                for geo in args.geo:
                    line = []
                    for size in SIZES:
                        found = [v for k, v in rows if k["geo"] == geo and k["nace_r2"] == nace
                                 and k["indic_sbs"] == indicator and k["time"] == year
                                 and k["size_emp"] == size]
                        line.append(fmt(found[0] if found else None))
                    print(f"| {label(data, 'geo', geo)} | " + " | ".join(line) + " |")
                print()
    print(f"\nSource: Eurostat, dataset `{dataset}` ({data.get('label', '')}), "
          f"last updated by Eurostat {str(data.get('updated', 'unknown'))[:10]}. "
          f"{BROWSER.format(dataset)}")
    if missing:
        print("No answer for: " + ", ".join(missing) + ". Not published at this level, a wrong code, "
              "or a server error: try the three-digit group, then the national statistical office.")
    print("Read with care: enterprises are statistical units, a missing cell is not zero, "
          "and the United Kingdom is not covered.")


def population(args):
    data = fetch(POPULATION, {"geo": args.geo, "sex": "T", "age": "TOTAL", "lastTimePeriod": "1"})
    rows = list(cells(data))
    year = rows[0][0]["time"] if rows else "?"
    print(f"\n## Population on 1 January {year}\n\n| Country | People |\n|---|---|")
    for key, value in rows:
        print(f"| {label(data, 'geo', key['geo'])} | {fmt(value)} |")
    print(f"\nSource: Eurostat, dataset `{POPULATION}`, last updated "
          f"{str(data.get('updated', 'unknown'))[:10]}. {BROWSER.format(POPULATION)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--search", metavar="TEXT", help="list activity codes whose English label contains TEXT")
    parser.add_argument("--nace", nargs="+", metavar="CODE", help="NACE Rev. 2 codes as Eurostat writes them, e.g. Q862, M692, J62")
    parser.add_argument("--geo", nargs="+", metavar="CC", default=["EU27_2020"],
                        help="country codes: PL DE FR NL EE ... or EU27_2020 (default)")
    parser.add_argument("--indicator", nargs="+", default=["ENT_NR"], metavar="IND",
                        help="ENT_NR enterprises (default), EMP_NR persons employed, NETTUR_MEUR net turnover in million euro")
    parser.add_argument("--detailed", action="store_true",
                        help="four-digit activity classes (number of enterprises, no size classes)")
    parser.add_argument("--years", type=int, default=1, help="how many latest years to show (default 1)")
    parser.add_argument("--population", action="store_true", help="population on 1 January for --geo")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()
    args.geo = [g.upper() if g.upper() != "EU" else "EU27_2020" for g in args.geo]
    if "UK" in args.geo or "GB" in args.geo:
        sys.exit("The United Kingdom is not in these Eurostat tables. Use the Office for National "
                 "Statistics release 'UK business: activity, size and location' or Nomis.")
    if args.search:
        search(args.search, args.detailed)
    elif args.population:
        population(args)
    elif args.nace:
        enterprises(args)
    else:
        parser.error("give --search TEXT, --nace CODE ... or --population")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as stop:
        if isinstance(stop.code, str):
            print(stop.code, file=sys.stderr)
            sys.exit(2)
        raise
