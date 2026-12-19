"""Build data/us-counties.csv from the Census Bureau files in archive/.
    python3 scripts/build.py        (standard library only)

One row per county or county-equivalent (3,222, including Connecticut's planning regions and Puerto
Rico's municipios), joining:
  2025_Gaz_counties_national.zip   2025 Gazetteer: FIPS code, ANSI code, name, land and water area, internal point
  co-est2025-alldata.csv           Vintage 2025 population estimates: base, July 2020-2025 (not Puerto Rico)
on the five-digit FIPS code. Values copied unchanged (a leading "+" on coordinates is dropped). The build stops if a header changes, a code
repeats, or an estimates county has no gazetteer match.
"""
import csv, io, pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"


def fail(msg):
    raise SystemExit(f"build: {msg}")


with zipfile.ZipFile(A / "2025_Gaz_counties_national.zip") as z:
    gaz = list(csv.DictReader(io.TextIOWrapper(z.open("2025_Gaz_counties_national.txt"), encoding="utf-8"), delimiter="|"))
if list(gaz[0]) != ["USPS", "GEOID", "GEOIDFQ", "ANSICODE", "NAME", "ALAND", "AWATER", "ALAND_SQMI", "AWATER_SQMI", "INTPTLAT", "INTPTLONG"]:
    fail(f"gazetteer header changed: {list(gaz[0])}")
pep = list(csv.DictReader(open(A / "co-est2025-alldata.csv", encoding="latin-1")))  # Census PEP files are Latin-1 (Doña Ana)
need = ["SUMLEV", "STATE", "COUNTY", "STNAME", "CTYNAME", "ESTIMATESBASE2020"] + [f"POPESTIMATE{y}" for y in range(2020, 2026)]
if any(k not in pep[0] for k in need):
    fail("estimates header changed")
states = {r["STATE"]: r["STNAME"] for r in pep if r["SUMLEV"] == "040"}
states["72"] = "Puerto Rico"
est = {}
for r in pep:
    if r["SUMLEV"] == "050":
        k = r["STATE"] + r["COUNTY"]
        if k in est:
            fail(f"repeated estimates code {k}")
        est[k] = r
out, seen = [], set()
for g in gaz:
    k = g["GEOID"].strip()
    if k in seen:
        fail(f"repeated gazetteer code {k}")
    seen.add(k)
    e = est.get(k, {})
    row = {"fips": k, "state_fips": k[:2], "county_fips": k[2:], "state_abbr": g["USPS"], "state": states.get(k[:2], ""),
           "county": g["NAME"].strip(), "ansi_code": g["ANSICODE"], "land_area_sqmi": g["ALAND_SQMI"], "water_area_sqmi": g["AWATER_SQMI"],
           "land_area_m2": g["ALAND"], "water_area_m2": g["AWATER"], "latitude": g["INTPTLAT"].strip().lstrip("+"), "longitude": g["INTPTLONG"].strip().lstrip("+"),
           "population_base_2020": e.get("ESTIMATESBASE2020", "")}
    for y in range(2020, 2026):
        row[f"population_{y}"] = e.get(f"POPESTIMATE{y}", "")
    out.append(row)
missing = [k for k in est if k not in seen]
if missing:
    fail(f"estimates counties without gazetteer match: {missing[:5]}")
out.sort(key=lambda r: r["fips"])
with open(ROOT / "data" / "us-counties.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/us-counties.csv: {len(out)} rows, {sum(1 for r in out if r['population_2025'])} with population")
