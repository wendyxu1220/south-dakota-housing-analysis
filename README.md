# South Dakota Housing Market Analysis

**Wendy Xu | University of Wisconsin–Madison | LIS 440 | Fall 2026**

A descriptive analysis of South Dakota single-family home values using December observations from the Zillow Home Value Index (ZHVI), 2016–2025.

## Highlights

- 2016: $181,956.05
- 2025: $313,098.83
- Cumulative increase: approximately 72.1% (nominal values)

![South Dakota housing value trend](housing_trend.svg)

## Original coursework

The original Python exercise (`analysis.py`) reads the ten-observation dataset with pandas, creates a Series, retrieves observations using positional indexing (`iloc`), assigns descriptive row labels, and retrieves rows using label-based indexing (`loc`).

## Portfolio extensions

The following files were added during portfolio preparation with AI assistance, separate from the original submitted coursework:

- `prepare_data.py`: extracts South Dakota's December observations from the original state-level Zillow file and rounds values to two decimals.
- `trend_analysis.py`: calculates cumulative and year-over-year changes and generates a trend chart.
- `housing_trend.svg`: a visual summary of the ten observations.

## Reproduce locally

From the repository root:

```bash
pip install -r requirements.txt
python analysis.py
python trend_analysis.py
```

To rebuild the CSV from the source snapshot:

```bash
python prepare_data.py /path/to/zillow_state_file.csv
```

## Data source and limitations

Source: [Zillow Research Data](https://www.zillow.com/research/data/). State-level single-family ZHVI, middle tier (33rd–67th percentile), smoothed and seasonally adjusted. The bundled ten-row CSV is an extract of the supplied historical snapshot; the full nationwide source file is not redistributed here. Updated Zillow downloads may contain historical revisions.

ZHVI represents a typical home value, not an arithmetic average of sales prices. This project is descriptive; it does not forecast future prices or adjust for inflation.
