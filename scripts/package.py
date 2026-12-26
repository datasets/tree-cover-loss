"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
MEAS = [
    F("loss_ha", "integer", "Tree cover loss, hectares: removal or death of trees taller than 5 m where canopy cover in 2000 was 30% or more (forest or plantation, any cause)."),
    F("fire_loss_ha", "integer", "Of which loss caused by fire (stand-replacing fires), hectares."),
    F("primary_forest_loss_ha", "integer", "Loss of humid tropical primary forest (mature natural forest as mapped in 2001), hectares; 0 outside the humid tropics. Use from 2002: the 2001 figure is too low to compare."),
    F("emissions_t_co2e", "integer", "Gross greenhouse gas emissions from the loss, tonnes of CO2 equivalent (GFW's full-extent estimate)."),
]
pkg = {
    "name": "tree-cover-loss",
    "title": "Tree Cover Loss by Country since 2001",
    "description": "Fires caused a record 13.5 million hectares of tree cover loss in 2024, when the world lost about 30 million hectares in all, as in 2016, and humid tropical primary forest loss also hit a record 6.7 million hectares. Satellite-measured tree cover loss for every country, each year from 2001 to 2025, with loss from fires, loss of humid tropical primary forest and the emissions from all tree cover loss, from Global Forest Watch (University of Maryland). Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "tree cover loss by country", "global forest loss per year", "Global Forest Watch data", "Hansen tree cover loss",
        "deforestation by country satellite", "primary forest loss tropics", "forest fires loss", "Brazil forest loss",
        "forest loss emissions", "tree cover loss 2024 record", "UMD GLAD", "forest loss since 2001",
    ],
    "licenses": [{"name": "CC-BY-4.0", "title": "Creative Commons Attribution 4.0 (Hansen/UMD/Google/USGS/NASA tree cover loss via Global Forest Watch)",
                  "path": "http://creativecommons.org/licenses/by/4.0/"}],
    "sources": [
        {"title": "Global Forest Watch data API, dataset gadm__tcl__iso_change (tree cover loss by country), version v20260424", "path": "https://data-api.globalforestwatch.org/dataset/gadm__tcl__iso_change"},
        {"title": "Hansen et al. (2013), High-Resolution Global Maps of 21st-Century Forest Cover Change, Science 342 (updated annually by UMD GLAD)", "path": "https://glad.earthengine.app/view/global-forest-change"},
        {"title": "Global Forest Watch dashboard", "path": "https://www.globalforestwatch.org/dashboards/global/"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"by-country": {"key": ["iso3", "year"], "minRows": 4800, "maxKeyLoss": 0.01}}}},
    "resources": [
        {"path": "data/global.csv", "name": "global", "title": "World tree cover loss per year, 2001 to 2025", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("year", "integer", "Year of loss.")] + MEAS + [
             F("loss_mha", "number", "Tree cover loss, million hectares."), F("fire_loss_mha", "number", "Loss from fires, million hectares."),
             F("primary_forest_loss_mha", "number", "Humid tropical primary forest loss, million hectares."),
         ], "primaryKey": ["year"]}},
        {"path": "data/by-country.csv", "name": "by-country", "title": "Tree cover loss by country and year, 2001 to 2025", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("iso3", "string", "ISO 3166-1 alpha-3 code as GADM uses it (GADM's own codes for disputed and special areas)."),
                               F("country", "string", "Country or area name."), F("year", "integer", "Year of loss.")] + MEAS,
                    "primaryKey": ["iso3", "year"]}},
    ],
    "views": [{
        "name": "global-loss",
        "title": "Fires caused a record 13.5 million hectares of tree cover loss in 2024",
        "description": "World tree cover loss each year, million hectares, 2001 to 2025: all causes (black) and loss caused by fires (orange). About 30 million hectares were lost in both 2016 and 2024; fires caused a record 13.5 million in 2024. The 2011-2025 data use an updated method, so compare with 2001-2010 with caution.",
        "resourceName": "global",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": None},
            "y": {"grid": True, "label": "Million hectares a year", "domain": [0, 32]},
            "marks": [
                {"type": "areaY", "x": "year", "y": "loss_mha", "fill": "#111827", "fillOpacity": 0.85},
                {"type": "areaY", "x": "year", "y": "fire_loss_mha", "fill": "#ea580c"},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
