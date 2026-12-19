"""Build data/*.csv from the Global Forest Watch extracts in archive/.

- by-country.csv: tree cover loss per country and year (hectares), loss from fires, humid tropical primary forest
  loss and gross greenhouse gas emissions from the loss.
- global.csv: the same summed over all countries, per year.
Country names come from archive/country-names.csv (DataHub's country-codes, plus GADM's own codes).

    python3 scripts/build.py
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    names = {r["iso3"]: r["name"] for r in csv.DictReader(open(ROOT / "archive" / "country-names.csv"))}
    primary = {(r["iso"], r["umd_tree_cover_loss__year"]): float(r["primary_loss_ha"]) for r in csv.DictReader(open(ROOT / "archive" / "primary.csv"))}
    rows = []
    for r in csv.DictReader(open(ROOT / "archive" / "loss.csv")):
        k = (r["iso"], r["umd_tree_cover_loss__year"])
        rows.append({"iso3": r["iso"], "country": names.get(r["iso"], r["iso"]), "year": int(r["umd_tree_cover_loss__year"]),
                     "loss_ha": round(float(r["loss_ha"])), "fire_loss_ha": round(float(r["fire_loss_ha"] or 0)),
                     "primary_forest_loss_ha": round(primary.get(k, 0.0)),
                     "emissions_t_co2e": round(float(r["emissions_mg_co2e"] or 0))})
    rows.sort(key=lambda r: (r["country"], r["year"]))
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "by-country.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    g = collections.defaultdict(collections.Counter)
    for r in rows:
        for c in ("loss_ha", "fire_loss_ha", "primary_forest_loss_ha", "emissions_t_co2e"):
            g[r["year"]][c] += r[c]
    glob = [{"year": y, **{c: g[y][c] for c in ("loss_ha", "fire_loss_ha", "primary_forest_loss_ha", "emissions_t_co2e")},
             "loss_mha": round(g[y]["loss_ha"] / 1e6, 2), "fire_loss_mha": round(g[y]["fire_loss_ha"] / 1e6, 2),
             "primary_forest_loss_mha": round(g[y]["primary_forest_loss_ha"] / 1e6, 2)} for y in sorted(g)]
    with open(ROOT / "data" / "global.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(glob[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(glob)
    print(len(rows), "country-years;", len(glob), "years")


if __name__ == "__main__":
    main()
