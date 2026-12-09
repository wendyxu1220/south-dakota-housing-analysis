"""Portfolio extension: summarize appreciation and regenerate the trend figure."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

root = Path(__file__).resolve().parent
df = pd.read_csv(root / "SD_TenYearEnd_WendyXu.csv")
df["YearEndData"] = pd.to_datetime(df["YearEndData"], format="%m/%d/%Y")
df = df.sort_values("YearEndData")
values = df["AvgHomeValue"]
years = df["YearEndData"].dt.year
growth = (values.iloc[-1] / values.iloc[0] - 1) * 100
print(f"Cumulative appreciation: {growth:.1f}%")
print(df.assign(YoYPercent=values.pct_change() * 100).to_string(index=False))

fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot(years, values, marker="o", color="#23659a", linewidth=2)
ax.set(title="South Dakota single-family home values, 2016–2025",
       xlabel="Year (December)", ylabel="ZHVI (USD)")
ax.set_xticks(years)
ax.yaxis.set_major_formatter(StrMethodFormatter("$" + "{x:,.0f}"))
ax.grid(axis="y", alpha=.25)
fig.tight_layout()
fig.savefig(root / "housing_trend.svg", bbox_inches="tight")
plt.close(fig)
