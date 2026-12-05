# Exposure ledger

Every run whose outputs were seen before the seal.

- 2026-12-02, baseline development slice: 2-parity, d in {20, 40}, n / d in {2, 8, 32}, seeds 1000 to 1005 (36 trials). Output results/baseline-dev.jsonl, receipt results/receipts/baseline-dev.json.gz.
- 2026-12-02, discriminating-power check: 3-parity, d in {10, 20, 30}, n / d^1.5 in {1, 2, 4, 8}, seeds 2000 to 2005 (72 trials). Output results/power-dev.jsonl, receipt results/receipts/power-dev.json.gz. This slice was used to pick the primary cell (d = 30, ratio 8) and the cohort size.
- Evaluation seeds 10000 to 10029 have never been run.
- 2026-12-02, after the seal: the sealed evaluation run used seeds 10000 to 10029 in all 6 cells (180 trials). Output results/extension/, receipts results/receipts/extension.json.gz and results/receipts/analysis.json.gz. The line above was true at the seal and is kept as written.
