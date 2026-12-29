# Build the Power BI dashboard

## 1. Get the data
1. Run `python analysis.py` (first time: `pip install pandas numpy`).
2. In Power BI Desktop: **Get data > Text/CSV**. Load `supplier_metrics.csv`, then `rank_check.csv`.
3. In **Model view**, check the two tables are joined on `supplier`.

## 2. Priority sliders
**Modeling > New parameter > Numeric range**, four times. Use minimum 0, maximum 100, increment 5, and keep "Add slicer" on.

| Name | Default |
|---|---|
| W OnTime | 40 |
| W Quality | 30 |
| W Fill | 10 |
| W Price | 20 |

## 3. Measures (New measure, one at a time)

    Score =
    DIVIDE(
        AVERAGE(supplier_metrics[ontime_pts]) * [W OnTime Value]
          + AVERAGE(supplier_metrics[quality_pts]) * [W Quality Value]
          + AVERAGE(supplier_metrics[fill_pts]) * [W Fill Value]
          + AVERAGE(supplier_metrics[price_pts]) * [W Price Value],
        [W OnTime Value] + [W Quality Value] + [W Fill Value] + [W Price Value]
    )

    Supplier Rank =
    IF(
        HASONEVALUE(supplier_metrics[supplier]),
        RANKX(ALL(supplier_metrics[supplier]), [Score])
    )

    Top Supplier =
    CONCATENATEX(
        TOPN(1, ALL(supplier_metrics[supplier]), [Score]),
        supplier_metrics[supplier], ", "
    )

## 4. Visuals
| Visual | Fields |
|---|---|
| Card | Top Supplier |
| Table | supplier, orders, on_time_pct, defect_ppm, fill_pct, price_index, Score, Supplier Rank |
| Bar chart | supplier and Score |
| Bar chart | rank_check supplier and first_place_pct |
| Slicers | the four priority sliders |

Title the page **Supplier RankCheck | Simar Babbar** and note that the data is made up.

## 5. Check your work
With the default weights, Apex Components should rank first with a score of about 78.

## 6. Share
Save as `SupplierRankCheck.pbix`. Upload it to GitHub with `analysis.py`, the three CSV files and a screenshot of the dashboard.
