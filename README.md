# College-town home sales: ten questions

A public website that answers ten business questions about 35,442 home sales near 11 US university campuses, from the College-town home sales dataset. Each question has a written answer and a chart. Every number on the site is computed from `data/college_town_home_sales.csv` when the page loads.

**Live site:** https://aparnanil06.github.io/Campustown-home-sales-site/

## What the site shows

- **Ten questions (Q1 to Q10).** Q1 to Q6 use the full data under the price rule: city medians, mean against median, rank changes, campus growth, days on market and tax burden. Q7 to Q10 have their own settings (bedroom count, price range, city and year, and campus, budget and bedrooms), and their answers and charts update as you change them.
- **Explore the sales.** Filters for campus area, city, sale year, bedrooms, price, living area and home features. The key numbers, map, yearly chart, two-place comparison and sortable table all follow the same filters. The address bar keeps the filters, so a copied link reopens the same view.
- **Insights.** Two written insights. P1 is a data-quality check computed on the page. P2 is a note on the coding-agent experience.
- **Data and methods.** The price rule, the definitions of median and days on market, and the rounding used.
- **Light and dark themes.** The theme follows your system setting by default. The button at the top switches it.

## Data notes

- **Price rule:** sales from $10,000 to $5,000,000, inclusive, for every question except Q2 and Q3. Q2 and Q3 use all 35,442 rows, as the questions ask. 35,371 sales are in scope.
- **Median:** the middle sale price of the sales counted. With an even number of sales, it is the average of the two middle prices. Ties are all reported.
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

## How it was built

The site was built in stages with Claude Code, an AI coding agent. The steps, prompts and checks are in `AGENT_LOG.md`. The commit history shows each build and each design round as its own commit.

The site is plain HTML, CSS and JavaScript with no build step. Charts are drawn as SVG by hand-written code, and the map uses Leaflet with OpenStreetMap tiles. GitHub Pages publishes the repository root.

## Repository contents

- `index.html`: the website.
- `data/college_town_home_sales.csv`: the dataset the site reads. The same data is also in `data/` as Excel, SQLite, DuckDB and Parquet files.
- `docs/data_description_sheet.md`: what each column means and the known problems in the data.
- `scripts/check_answers.py`: recomputes the answers from the data.
- `AGENT_LOG.md`: the log of agent sessions.
- `AGENTS.md`: the project rules followed by the coding agent.
- `.github/workflows/pages.yml`: publishes the site to GitHub Pages on each push to `main`.
