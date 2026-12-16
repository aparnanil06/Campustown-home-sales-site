# College-town home sales: ten questions

A public website that answers ten business questions about 35,442 home sales near 11 US university campuses, from the College-town home sales dataset. Each question has a written answer and a chart. Every number is computed from `data/college_town_home_sales.csv` when the page loads.

## What this site answers

- **Q1 to Q6** use the full data under the price rule: city medians, mean against median, rank changes, campus growth, days on market and tax burden.
- **Q7 to Q10** have their own settings: bedroom count, price range, city and year, and campus, budget and bedrooms. Their answers and charts update as you change them.

## Live site

https://aparnanil06.github.io/Campustown-home-sales-site/

## Data notes

- **Price rule:** sales from $10,000 to $5,000,000, inclusive, for every question except Q2 and Q3. Q2 and Q3 use all 35,442 rows, as the questions ask. 35,371 sales are in scope.
- **Median:** the middle sale price of the sales counted. Where there is an even number, it is the average of the two middle prices. Ties are all reported.
- **Days on market:** contract date minus list date, in days. Only rows with both dates are used. A blank date is not counted as zero.
- **Year and month:** taken from the sale date. Rows with no sale date are left out of the year and month questions.
- **Campus area:** the `university` column (11 values). **City:** `city` and `state` together (18 values).
- **Rounding:** whole dollars for prices, one decimal for percentages, days and miles.
- **Source:** values are as reported by the collection source in March 2026. They have not been checked against county records.

## Check the numbers

`scripts/check_answers.py` computes every answer from the data with the Python standard library. It reads the CSV or the SQLite copy, and both give identical output:

```bash
python3 scripts/check_answers.py
python3 scripts/check_answers.py --source sqlite
```

## Repository contents

| Path | What it is |
|---|---|
| `index.html` | The website: a plain HTML, CSS and JavaScript page |
| `data/college_town_home_sales.csv` | The dataset, version 1.0. The site reads this file. |
| `data/college_town_home_sales.xlsx`, `.sqlite`, `.duckdb`, `.parquet` | The same data in other formats, for checking numbers |
| `docs/data_description_sheet.md` | What every column means, and the problems in the data |
| `AGENTS.md` | Project instructions for the AI coding agent |
| `AGENT_LOG.md` | A log of agent sessions |
| `.github/workflows/pages.yml` | Publishes the site to GitHub Pages on each push to `main` |