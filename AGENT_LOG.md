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
  - Later builds (Explore, insights, methods and the design rounds) are logged in the entries below.

## 2026-12-16: Explore section, Build 2 (filters, map, comparison, insights)

- **Asked:** "do all the builds" (approval for Builds 2 to 5 and the design rounds).
- **Agent produced:** An Explore section with filters for campus area, city, sale year, bedrooms, price range, living area (slider with number boxes), and garage, basement and fireplace (Any, Yes, No, Unknown). Its key numbers, map, year chart, comparison and sortable table all follow the same filters. Filters are saved in the page address, so a copied link reopens the same view. Also added the Insights section (P1 computed on the page, P2 is the student's text) and a Data and methods section.
- **Checked or changed:** Compared the Explore numbers with the checker for three filter sets, including an empty result; all matched. Tested the slider and number boxes, reset, the shared link, column sorting, and the empty-result message. Checked the page at 1200 px, 390 px and in dark mode for sideways scrolling: none found. The sandbox cannot reach the map's tile or CDN hosts, so the map was tested with a local copy of the same Leaflet version.

## 2026-12-16: Design round 1 (chart tooltips and hover)

- **Asked:** Part of "do all the builds": design round 1.
- **Agent produced:** Chart tooltips now stay inside the screen: they flip to the left or upward when they would run off an edge, and they close when the page scrolls. Chart marks dim slightly around the one under the pointer, so the hovered mark stands out.
- **Checked or changed:** Re-ran the Q1 to Q10 and Explore browser checks: no failures. Hovered a chart mark at the right edge of a 390 px screen and confirmed the tooltip stays on the screen.

## 2026-12-16: Design round 2 (keyboard focus)

- **Asked:** Part of "do all the builds": design round 2.
- **Agent produced:** Buttons, contents-list links and the expandable headings now show a clear focus ring when reached with the keyboard. The chart images already have text labels, and each chart has an "All values" table, so keyboard and screen-reader users can read every number without hovering.
- **Checked or changed:** Re-ran the Q1 to Q10, Explore and layout checks: no failures and no horizontal scroll at 1200 px, 390 px or in dark mode.

## 2026-12-16: Design round 3 (dark mode and final wording)

- **Asked:** Part of "do all the builds": design round 3.
- **Agent produced:** In dark mode the map's zoom buttons and attribution line now use the dark palette instead of Leaflet's white default. The year chart note writes the last sale date as "March 25, 2026" so it no longer breaks across two lines.
- **Checked or changed:** Took a dark-mode screenshot of the map and read the note text in the browser. Re-ran the Q1 to Q10, Explore and layout checks: no failures and no horizontal scroll.

## 2026-12-16: Final checks, README rewrite and merge to main

- **Asked:** "yes merge" (to merge the working branch into `main`, which publishes the site), then "yes fix" (to correct this log and check the insight word counts).
- **Agent produced:** A README rewritten for visitors, in place of the template table. The working branch was merged into `main` (a fast-forward, so `main` matches the last commit on the branch). This log was corrected and completed.
- **Checked or changed:**
  - Read the live site's address through the repository: `main` contains the new site, and the Pages deploy for that commit succeeded. The sandbox cannot load the live address itself. The old page still appeared in one browser window because of its cache, and it loaded correctly in a private window.
  - Counted the words in the insights as the browser shows them: P1 is 188 words and P2 is about 230, both within the 150 to 300 range.
  - Found that the Build 1 entry above still said later builds were "not done yet". It now points to the later entries.
  - Found that an earlier summary note gave Athens' mean change as 7.8%. The page computes 7.3% from $491,377 to $455,639, which is correct, so the page was right and no site change was needed.

