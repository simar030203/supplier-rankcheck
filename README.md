# Supplier RankCheck

**Is your best supplier really the best, or does it only look so because of the weights you picked?**

A browser tool by **Simar Babbar** (MBA, Chandigarh Business School of Administration).

## What it does
- Reads purchase records from a CSV file
- Measures each supplier on on-time delivery, defect PPM, quantity filled and price index
- Ranks suppliers using priorities you set with sliders
- Tries 5,000 random priority mixes to show how often each supplier comes first

## Run it
Open `index.html` in any browser. No installation is needed, and your file is not uploaded anywhere.

## Python version
```
pip install pandas numpy
python analysis.py
```
This writes `supplier_metrics.csv` and `rank_check.csv`. Its random mixes differ from the browser version, so shares can differ slightly. `PowerBI_Guide.md` explains how to build an optional Power BI dashboard from these files.

## Method
- On time: share of orders delivered on or before the promised date
- PPM: defective units / received units x 1,000,000
- Quantity filled: average of received / ordered, capped at 100%
- Price index: price compared with the average price of the same item (100 = average)
- Score: each measure is scaled from 0 (worst supplier) to 100 (best), then weighted
- Rank check: weights are drawn evenly from all possible mixes, with a fixed seed so results repeat

## Limitations
- Scaling is relative, so small gaps between suppliers can look large
- Orders count equally when measuring on-time delivery and quantity filled
- Suppliers with very few orders give unreliable results

## Data
`sample_data.csv` is **made up** for demonstration. It does not come from any company.

Built with help from Claude (AI).
