# Fact check: tree-cover-loss

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/loss.csv` and `archive/primary.csv` (GFW version v20260424, 30% threshold; sum over all iso codes): loss 2016 29.67 Mha and 2024 29.59 Mha (the two largest), 2001 13.35; fire loss 2024 13.46 Mha (the maximum); primary forest loss 2024 6.73 Mha (the maximum), 2016 6.13, 2025 4.29; means 2011-2015 21.0 and 2021-2025 26.3 (fire 5.9 and 10.4). Brazil 2024 primary loss 2,823,647 ha, Bolivia 1,480,901. Cumulative 2001-2025: RUS 92.1 Mha, BRA 76.2, CAN 68.8, USA 51.0, IDN 33.1; world 543.

Claims not in the data: the licence and the cautions (GFW umd_tree_cover_loss dataset metadata: CC BY 4.0; method update for 2011-2025; 13% commission and 12% omission errors).
