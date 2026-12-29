"""Supplier RankCheck by Simar Babbar. Run: python analysis.py"""
from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).parent
df = pd.read_csv(folder / "sample_data.csv", parse_dates=["promised_date", "delivery_date"])

# Measures for each order
df["on_time"] = (df.delivery_date <= df.promised_date).astype(int)
df["fill"] = (df.qty_received / df.qty_ordered).clip(upper=1)
df["price_ratio"] = df.unit_price / df.groupby("item").unit_price.transform("mean")

# Measures for each supplier
s = df.groupby("supplier").agg(
    orders=("item", "size"), on_time_pct=("on_time", "mean"), fill_pct=("fill", "mean"),
    price_index=("price_ratio", "mean"), received=("qty_received", "sum"),
    defective=("qty_defective", "sum"))
s["on_time_pct"] *= 100
s["fill_pct"] *= 100
s["price_index"] *= 100
s["defect_ppm"] = s.defective / s.received * 1_000_000

# Points: best supplier = 100, worst = 0
def points(col, higher_is_better):
    v = col if higher_is_better else -col
    spread = v.max() - v.min()
    return (v - v.min()) / spread * 100 if spread else v * 0 + 100

s["ontime_pts"] = points(s.on_time_pct, True)
s["quality_pts"] = points(s.defect_ppm, False)
s["fill_pts"] = points(s.fill_pct, True)
s["price_pts"] = points(s.price_index, False)

# Rank check: 5,000 random priority mixes
pts = s[["ontime_pts", "quality_pts", "fill_pts", "price_pts"]].to_numpy()
weights = np.random.default_rng(42).dirichlet(np.ones(4), size=5000)
winners = (weights @ pts.T).argmax(axis=1)
rank = pd.DataFrame({"supplier": s.index,
                     "first_place_pct": np.bincount(winners, minlength=len(s)) / 50})

s.round(2).reset_index().to_csv(folder / "supplier_metrics.csv", index=False)
rank.to_csv(folder / "rank_check.csv", index=False)
print(s[["on_time_pct", "defect_ppm", "fill_pct", "price_index"]].round(1))
print(rank.sort_values("first_place_pct", ascending=False).to_string(index=False))
