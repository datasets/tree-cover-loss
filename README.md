Fires caused a record 13.5 million hectares of tree cover loss in 2024, when the world lost about 30 million hectares of tree cover in all, as it did in 2016. Loss of humid tropical primary forest, mature rainforest that had not been cleared before, also hit a record 6.7 million hectares in 2024. This dataset has satellite-measured tree cover loss for every country, each year from 2001 to 2025, with the loss caused by fires, the loss of humid tropical primary forest and the greenhouse gas emissions from all tree cover loss, from Global Forest Watch and the University of Maryland.

## What stands out

- **More loss, more fire.** The world lost on average 21 million hectares a year in 2011-2015, 27 million in 2016-2020 and 26 million in 2021-2025. Loss from fires kept rising, from 6 million to 8 million to 10 million a year.
- **A record year for rainforest.** 6.7 million hectares of humid tropical primary forest were lost in 2024, ahead of 6.1 million in 2016; Brazil (2.8 million) and Bolivia (1.5 million) lost the most, about two-thirds of it to fire. In 2025 it fell back to 4.3 million.
- **Five countries account for more than half.** Since 2001 Russia lost 92 million hectares, Brazil 76 million, Canada 69 million, the United States 51 million and Indonesia 33 million, of 543 million worldwide.

## Data

- `data/global.csv`: world tree cover loss per year since 2001, with loss from fires, humid tropical primary forest loss and emissions, in hectares and million hectares.
- `data/by-country.csv`: the same for each country and area (216) and year.

## Caveats

- **Loss is not deforestation.** Tree cover loss counts any removal or death of trees taller than 5 metres, from logging, plantation harvests, fire, disease or storms; some of it grows back. Tree cover gain is not netted off.
- **Method change in 2011.** The 2011-2025 data were produced with an updated method, so comparisons with 2001-2010 need caution.
- **Primary forest loss: start from 2002.** Primary forest is mapped as it stood in 2001, so the 2001 figure (1 million hectares) is too low to compare with later years; the [World Resources Institute](https://gfr.wri.org/forest-extent-indicators/primary-forest-loss) reports the series from 2002.
- **30% canopy threshold.** Loss is counted where tree canopy covered at least 30% in 2000, Global Forest Watch's default.
- **Accuracy varies.** The original study estimated 13% false positives and 12% false negatives overall, with lower accuracy in smallholder landscapes such as sub-Saharan Africa; loss can be dated to the year before or after, so multi-year averages are safer.

## Source and licence

Global Forest Watch [data API](https://data-api.globalforestwatch.org/dataset/gadm__tcl__iso_change), dataset gadm__tcl__iso_change (tree cover loss by country), version v20260424, from Hansen, M. C. and others (2013), "High-Resolution Global Maps of 21st-Century Forest Cover Change", Science 342, updated annually by the University of Maryland's GLAD lab with Google, USGS and NASA; retrieved 19 December 2026. The query results and the queries are archived in `archive/`.

CC BY 4.0. Credit: "Hansen et al. 2013, High-Resolution Global Maps of 21st-Century Forest Cover Change (Hansen/UMD/Google/USGS/NASA), accessed through Global Forest Watch on 19 December 2026."

Changes made here: loss summed over GFW's breakdowns for each country and year at the 30% canopy threshold, country names added, and world totals summed from the countries.

## Upkeep

Living, updated monthly. The University of Maryland adds each year's loss in the spring; a GitHub Action (`.github/workflows/update.yml`) runs on the 6th of each month, queries the latest version of the Global Forest Watch dataset, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
