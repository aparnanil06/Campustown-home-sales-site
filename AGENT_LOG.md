# Agent log

Add a dated entry each time you work with your AI coding agent, with the newest entry at the bottom. Each entry records what you asked the agent, what it produced, and what you checked or changed. Paste your key prompts in exactly as you typed them. Include at least one time the agent got something wrong, and how you caught it.

Copy this outline for each entry:

```markdown
## YYYY-MM-DD: What you worked on

- **Asked:** "Paste your prompt here."
- **Agent produced:** What it made or changed.
- **Checked or changed:** How you checked it, and what you fixed.
```

## 2026-11-19: Median sale price page with bar chart and table

- **Asked:** "1,000 and include a bar chart as well" (after the agent proposed a page of median sale price by city, computed from the CSV, leaving out sales under the threshold and stating the rule; the user chose the $1,000 rule to match the data description sheet).
- **Agent produced:** `index.html` rewritten as a plain HTML, CSS and JavaScript page. It reads `data/college_town_home_sales.csv` in the browser, leaves out sales under $1,000, computes the median sale price and sales count for each city, and shows a sorted bar chart and table. The page states the rule and the number of sales left out. No numbers are typed in by hand.
- **Checked or changed:** Ran the page in a headless browser and compared its 18 medians with a separate calculation from the CSV: all matched. The first phone-width screenshot showed the bars and value labels running past the right edge, so the chart now sizes itself to its container and redraws on resize. Checked again at 390 px and 900 px wide: no clipped labels and no horizontal page scroll.

## 2026-12-16: Ten-question report, Build 1 (working answers)

- **Asked:** "Give me a plan and a design draft before you push anything to the repository." Then, after the plan and the theme previews: "I like collegiate crimson", and "yes go ahead as long as you have made sure every single requirement is being met".
- **Agent produced:** A plan and a design draft (no pushes), then theme previews as a private preview page. After approval, `index.html` was rewritten as a report with sections Q1 to Q10. Each section has a written answer, a chart and an "All values" table. Q7 to Q10 have their own inputs, and their answers and charts update when those inputs change. Charts are drawn as SVG from the data: bars, a dot plot, a slope chart, a column chart and a histogram. The Collegiate Crimson palette is used in light and dark. `scripts/check_answers.py` computes every answer with the Python standard library, from the CSV or the SQLite copy. `README.md` data notes now state the $10,000 to $5,000,000 price rule.
- **Checked or changed:**
  - Ran `scripts/check_answers.py` on the CSV and on the SQLite file. The output was identical.
  - Ran the page in a headless browser and compared every answer with the checker at two sets of inputs: the defaults, and a second set with 2 bedrooms, a $150,000 to $300,000 price range, Athens GA in 2024, and a Georgia campus. All values matched. Q1 to Q6 stayed the same when the Q7 to Q10 inputs changed.
  - Checked a $9,000,000 budget for Q10: the page counts 1,220 sales, the same as the checker, because sales above $5,000,000 are never counted.
  - Found and fixed a sideways scroll at phone width (390 px). It came from the long campus names in the dropdowns. The controls now shrink to fit, and the page has no horizontal scroll at 390, 1200 and dark mode widths.
  - Got two things wrong in my own work, and caught them:
    - In the theme previews I first wrote a made-up "−4.1%" sample figure. I replaced it with a neutral placeholder, because the rules say no invented numbers.
    - My first draft of the Q2 explanation said "a few very large sales". The data shows one sale (Athens, $81,510,000) drives the gap, and without it the gap falls from 32.8% to 25.0%. I changed the sentence to say that.
  - Not done yet (later builds): the Explore filters, map, range slider, feature filter, shareable links, comparison, the sortable table, the Insights section, Data and methods, and the three design rounds.
