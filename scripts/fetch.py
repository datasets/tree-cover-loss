"""Download tree cover loss by country and year from the Global Forest Watch data API (no key) into archive/.

Uses the latest version of dataset gadm__tcl__iso_change and its download/csv endpoint with SQL, at the 30% tree
canopy density threshold (GFW's default): total loss, loss from fires and gross emissions, and loss of humid
tropical primary forest. Writes archive/loss.csv, archive/primary.csv and archive/source.json.

    python3 scripts/fetch.py
"""
import json, pathlib, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://data-api.globalforestwatch.org/dataset/gadm__tcl__iso_change"
QUERIES = {
    "loss.csv": 'select iso, umd_tree_cover_loss__year, sum(umd_tree_cover_loss__ha) as loss_ha, '
                'sum(umd_tree_cover_loss_from_fires__ha) as fire_loss_ha, sum("gfw_full_extent_gross_emissions__Mg_CO2e") as emissions_mg_co2e '
                'from data where umd_tree_cover_density_2000__threshold = 30 group by iso, umd_tree_cover_loss__year order by iso, umd_tree_cover_loss__year',
    "primary.csv": "select iso, umd_tree_cover_loss__year, sum(umd_tree_cover_loss__ha) as primary_loss_ha from data "
                   "where umd_tree_cover_density_2000__threshold = 30 and is__umd_regional_primary_forest_2001 = 'true' "
                   "group by iso, umd_tree_cover_loss__year order by iso, umd_tree_cover_loss__year",
}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.read()


def main():
    version = json.loads(get(API))["data"]["versions"][-1]
    for name, sql in QUERIES.items():
        body = get(f"{API}/{version}/download/csv?sql=" + urllib.parse.quote(sql))
        if not body.startswith(b'"iso","umd_tree_cover_loss__year"') or body.count(b"\n") < 2000:
            raise SystemExit(f"{name}: unexpected response")
        (ROOT / "archive" / name).write_bytes(body.replace(b"\r\n", b"\n"))
    (ROOT / "archive" / "source.json").write_text(json.dumps({"dataset": "gadm__tcl__iso_change", "version": version,
                                                               "queries": QUERIES}, indent=2) + "\n")
    print("fetched version", version)


if __name__ == "__main__":
    main()
