> Test run on a real public document with skill version c6eb72a. The skill was improved after this run, using the gaps listed at the end. Figures are as read by AI and spot-checked; check each one against the cited page before you use it.

# MF Factsheet Reader test: Parag Parikh Flexi Cap Fund, with overlap vs Parag Parikh ELSS Tax Saver Fund

Source used: `/Users/abhilash/Code/market-skills-tests/raw/ppfas_factsheet_nov2026.pdf`, the PPFAS Mutual Fund Factsheet for November 2026, downloaded from https://amc.ppfas.com/downloads/factsheet/ (32 pages).
Skill version: commit c6eb72a

Test request: "Explain Parag Parikh Flexi Cap Fund from this factsheet, and show the overlap with Parag Parikh ELSS Tax Saver Fund." The ELSS scheme is in the file (pp. 6-9), so no substitute was needed.

Factsheet month: **November 2026** (data as on 30-Nov-2026, p. 1, p. 2). "p." means the PDF page, which matches the printed page number. Pages read: 1-9 (Flexi Cap and ELSS), 32 (glossary), plus a search of every page for category limits and lock-in text. Pages 10-31 (other schemes) were not used.

Reading method: the Read tool could not render the PDF because pdftoppm is not installed. I extracted the text with macOS PDFKit and rendered each page to an image. I took the table figures from the page images, because the table text comes out of PDFKit in scrambled order.

---

## 1. Watch-outs first

- **Expense ratio:** the Regular plan is 1.04% and the Direct plan is 0.52% (p. 2). These are the **base expense ratio**. The factsheet does not print the total expense ratio (TER); it points to the AMC website for it (p. 2, p. 4). I do not call the fee high or low, because the factsheet gives no category figure to compare it with. *Expense ratio = the fee taken from your money every year, even when the fund loses money.*
- **Regular plan vs direct plan:** the Regular plan costs 0.52 percentage points a year more than the Direct plan (calculated: 1.04% − 0.52%, p. 2). That gap usually pays the distributor.
- **Risk-o-meter:** Very High, unchanged from last month (p. 2, p. 4). The benchmark is also Very High (p. 4).
- **Exit load:** 10% of the units can be redeemed free. Above that limit, the load is 2.00% if you redeem within 365 days and 1.00% from day 366 to day 730. There is no load after 730 days (p. 2). *Exit load = a fee for leaving early.*
- **Concentration:** the top 10 holdings are **53.25%** of net assets (calculated: 8.59 + 6.00 + 5.83 + 5.40 + 5.19 + 4.97 + 4.90 + 4.36 + 4.14 + 3.87, p. 3). This is above the 50% watch-out level.
- **Style drift: not checked.** The factsheet does not state the category's minimum limits (no SID was given). The facts are: large cap 69.86%, mid cap 8.07%, small cap 5.35%, counting domestic securities only (p. 4). Overseas stocks are 9.43% (p. 2, p. 3).
- **Fund managers:** there are seven named managers. Three have managed the fund since 01-Sep-2025: Raj Mehta, Tejas Soman and Aishwarya Dhar (p. 2). The factsheet shows no change this month.
- **Overseas and currency:** 9.43% is in US stocks: Alphabet, Netflix, Amazon and Microsoft (p. 3). Currency risk is listed as a major risk (p. 2).

## 2. The fund in one line

A flexi cap equity fund ("open-ended dynamic Equity scheme investing across large cap, mid cap, small cap stocks", p. 2), benchmarked to the **NIFTY 500 TRI** (p. 2), with an AUM of **₹1,61,562.09 crore** on 30-Nov-2026 (p. 2), and a risk-o-meter of **Very High** (p. 2).

Other facts: inception 24-May-2013. NAV: Direct Growth 97.7858, Regular Growth 88.9662 (p. 2). Average AUM (AAUM) ₹1,55,554.33 crore (p. 2).

## 3. Cost

| Plan | Base expense ratio (p. 2) |
|---|---|
| Regular | 1.04% (1.05% last month, p. 4) |
| Direct | 0.52% (0.53% last month, p. 4) |

**Calculated example.** ₹1 lakh for 10 years at an assumed 10% a year before costs. **The 10% is an assumption, not a forecast.** The formula is value = 1,00,000 × (1 + 0.10 − expense ratio)^10. This is an approximation.

The factsheet gives only the **base** expense ratio, not the total, so I used the **base expense ratio**. The real cost (TER) is likely a little higher.

| Plan | Ratio used | Value after 10 years (calculated) |
|---|---|---|
| Direct | 0.0052 | ₹2,47,370 |
| Regular | 0.0104 | ₹2,35,869 |
| **Difference** | | **₹11,501** (calculated) |

## 4. Returns vs benchmark (p. 2)

*Past returns do not show future returns.* The figures are compounded annual returns as on 30-Nov-2026, and the benchmark is NIFTY 500 TRI.

| Period | Regular | Direct | Benchmark |
|---|---|---|---|
| 1 year | 2.28% | 2.91% | 2.79% |
| 3 years | 12.66% | 13.41% | 11.71% |
| 5 years | 12.09% | 12.95% | 11.83% |
| 10 years | 17.21% | 18.11% | 14.39% |
| Since inception | 17.53% | 18.36% | 14.23% |

Over 1 year, the Regular plan is below the benchmark and the Direct plan is above it. Over 3, 5 and 10 years, both plans are above the benchmark. The factsheet also gives SIP returns (p. 2) and rolling returns (p. 5).

## 5. Risk numbers (p. 2; risk-free rate 5.64%, p. 5)

- **Standard deviation 10.74%:** how much returns swung around their average. Higher means a bumpier ride.
- **Beta 0.61:** the fund moved about 0.61 times as much as the market. Below 1 means it moved less than the market (p. 4 defines it).
- **Sharpe ratio 0.64:** the extra return over a risk-free rate for each unit of risk taken. Higher is better for the same risk.
- **Information ratio 0.01:** the extra return over the benchmark per unit of tracking risk.
- **Portfolio turnover:** 19.94% excluding equity arbitrage and 42.38% including it. This shows how much of the portfolio was bought and sold.

## 6. Holdings

**Asset mix (p. 2):**

| Holding type | % of net assets |
|---|---|
| Core equity | 77.84% |
| Arbitrage and special situations (hedged) | 1.24% |
| Overseas stocks | 9.43% |
| REITs | 5.44% |
| Certificates of deposit | 1.62% |
| Commercial paper | 0.95% |
| Mutual fund units | 0.36% |
| T-bills | 0.41% |
| TREPS and net current assets | 2.71% |

Cash, debt and arbitrage add up to 7.29% (calculated: 1.24 + 1.62 + 0.95 + 0.36 + 0.41 + 2.71). This matches the "about 7.29%" in the Outlook (p. 5).

**Top 10 holdings (p. 3):**

| # | Holding | % |
|---|---|---|
| 1 | HDFC Bank | 8.59% |
| 2 | ICICI Bank | 6.00% |
| 3 | ITC | 5.83% |
| 4 | Power Grid | 5.40% |
| 5 | Bajaj Holdings & Investment | 5.19% |
| 6 | Coal India | 4.97% |
| 7 | Kotak Mahindra Bank | 4.90% |
| 8 | Mahindra & Mahindra | 4.36% |
| 9 | HCL Technologies | 4.14% |
| 10 | DLF | 3.87% |

**Sector split (top 10 sectors, chart on p. 4):**

| Sector | % |
|---|---|
| Banks | 22.39% |
| IT - Software | 10.12% |
| Realty | 9.31% |
| Automobiles | 7.11% |
| Diversified FMCG | 5.83% |
| Power | 5.40% |
| Finance | 5.30% |
| Consumable Fuels | 4.97% |
| Computer Software | 4.36% |
| Pharmaceuticals & Biotechnology | 3.92% |

Two sums check out (calculated):
- Realty 9.31% = DLF 3.87 + REITs 5.44.
- Computer Software 4.36% = Alphabet 3.19 + Microsoft 1.17. So the sector chart includes overseas stocks, even though the market-cap table does not.

**Market-cap split (p. 4, domestic only):**

| Large cap | Mid cap | Small cap |
|---|---|---|
| 69.86% | 8.07% | 5.35% |

These add up to 83.28% (calculated). That equals core equity 77.84% + REITs 5.44%.

## 7. Overlap with Parag Parikh ELSS Tax Saver Fund

**Categories differ.** Flexi Cap is a flexi cap equity fund. ELSS Tax Saver is an Equity Linked Saving Scheme (p. 6). Both use NIFTY 500 TRI as the benchmark (p. 2, p. 6). The facts are shown side by side and not ranked. The factsheet does not state the ELSS lock-in ("Not given in the document"). Its exit load is "Not Applicable" (p. 6).

**Side by side:**

| Item | Flexi Cap | ELSS Tax Saver |
|---|---|---|
| AUM | ₹1,61,562.09 crore (p. 2) | ₹5,959.58 crore (p. 6) |
| Base expense ratio, Regular / Direct | 1.04% / 0.52% (p. 2) | 1.54% / 0.54% (p. 6) |
| Risk-o-meter | Very High (p. 2) | Very High (p. 6) |
| Core equity | 77.84% (p. 3) | 92.38% (p. 7) |
| Overseas stocks | 9.43% (p. 3) | 0% (none listed, p. 7) |
| REITs | 5.44% (p. 3) | 4.90% (p. 7) |
| Large / mid / small cap | 69.86 / 8.07 / 5.35% (p. 4) | 70.60 / 6.74 / 19.94% (p. 7) |
| Top 10 holdings share | 53.25% (calculated, p. 3) | 57.37% (calculated, p. 7) |
| Beta / standard deviation / Sharpe | 0.61 / 10.74% / 0.64 (p. 2) | 0.73 / 12.50% / 0.29 (p. 6) |
| Returns, Direct: 1y / 3y / 5y | 2.91 / 13.41 / 12.95% (p. 2) | −1.76 / 10.09 / 12.65% (p. 6) |

*Past returns do not show future returns.*

**Cost example for ELSS (calculated, same method and the same 10% assumption, base expense ratio from p. 6):**

| Plan | Value after 10 years |
|---|---|
| Direct | ₹2,46,919 |
| Regular | ₹2,25,266 |
| Difference | ₹21,653 |

**Common stocks.** All 34 core-equity stocks of Flexi Cap (p. 3) are also held by ELSS (p. 7). ELSS has 8 more stocks that Flexi Cap does not hold:
- CCL Products
- Medi Assist
- Seshaasai Technologies
- Sharda Motor
- Siyaram Silk
- Sundrop Brands
- VST Industries
- West Coast Paper

Flexi Cap's 4 US stocks are not held by ELSS.

The overlap of a stock is the smaller of its two weights. Weights are from Flexi Cap p. 3 and ELSS p. 7.

| Common stock | Flexi Cap | ELSS | Overlap (smaller weight) |
|---|---|---|---|
| HDFC Bank | 8.59% | 8.47% | 8.47% |
| ICICI Bank | 6.00% | 5.61% | 5.61% |
| Power Grid | 5.40% | 6.41% | 5.40% |
| ITC | 5.83% | 5.38% | 5.38% |
| Bajaj Holdings | 5.19% | 7.43% | 5.19% |
| Coal India | 4.97% | 5.39% | 4.97% |
| Kotak Mahindra Bank | 4.90% | 5.23% | 4.90% |
| HCL Technologies | 4.14% | 4.61% | 4.14% |
| Mahindra & Mahindra | 4.36% | 3.77% | 3.77% |
| Infosys | 3.13% | 3.38% | 3.13% |
| Axis Bank | 2.90% | 3.73% | 2.90% |
| Bharti Airtel | 3.19% | 2.76% | 2.76% |
| Maruti Suzuki | 2.75% | 3.66% | 2.75% |
| TCS | 2.85% | 1.99% | 1.99% |
| Zydus Lifesciences | 1.40% | 1.61% | 1.40% |
| DLF | 3.87% | 1.34% | 1.34% |
| Cipla | 1.29% | 1.34% | 1.29% |
| Dr. Reddy's | 1.23% | 1.40% | 1.23% |
| Zydus Wellness | 0.62% | 0.88% | 0.62% |
| Indian Energy Exchange | 0.57% | 0.72% | 0.57% |
| Indraprastha Gas | 1.16% | 0.51% | 0.51% |
| EID Parry | 0.49% | 0.39% | 0.39% |
| Petronet LNG | 0.94% | 0.36% | 0.36% |
| Narayana Hrudayalaya | 0.25% | 0.35% | 0.25% |
| CDSL | 0.21% | 0.26% | 0.21% |
| AIA Engineering | 0.17% | 0.30% | 0.17% |
| Mahanagar Gas | 0.39% | 0.15% | 0.15% |
| CMS Info System | 0.12% | 2.11% | 0.12% |
| Maharashtra Scooters | 0.11% | 5.07% | 0.11% |
| Indus Towers | 0.50% | 0.10% | 0.10% |
| CIE Automotive | 0.19% | 0.07% | 0.07% |
| ICRA | 0.08% | 0.04% | 0.04% |
| Nesco | 0.04% | 0.03% | 0.03% |
| Swaraj Engines | 0.01% | 0.18% | 0.01% |

**Overlap % (calculated) = 70.33%**, the sum of the smaller weights over the 34 common stocks. If you also count the 3 REITs both funds hold, the overlap is **74.32%** (calculated). The REIT part is 3.99%:

| REIT | Flexi Cap (p. 3) | ELSS (p. 7) | Smaller weight |
|---|---|---|---|
| Embassy | 2.17% | 2.26% | 2.17% |
| Brookfield | 1.36% | 2.18% | 1.36% |
| Knowledge Realty | 1.91% | 0.46% | 0.46% |

Notes on this figure:
- Both portfolios are full disclosures dated 30-Nov-2026, so this is not a lower bound and the dates match.
- Flexi Cap's 1.24% arbitrage book is not listed stock by stock (p. 3), so it is left out.
- Weights are % of each fund's own net assets.

## 8. Disclaimer

Educational explanation, not investment advice or a research recommendation. Mutual fund investments are subject to market risks; read all scheme-related documents carefully.

---

## Test verdict

**Pass with gaps.**

Every section was produced in order, and every figure has a page or is labelled calculated. There is no verdict or ranking, and no mismatches were found.

Gaps:
1. **TER not in the factsheet.** PPFAS prints only the base expense ratio and links to the website for TER. The skill's rule ("if both given, use total") does not cover "only base given". I used the base ratio and said so, so the cost example understates the real cost.
2. **Style drift could not be checked.** No category limit is printed in the factsheet. The skill correctly forces "not checked", but the output is weak on a key watch-out.
3. **Overlap scope is not defined.** The skill says "common stocks", but these funds also share REITs (3.99 percentage points), T-bills, and an unitemised arbitrage book. I showed the figure with and without REITs.
4. **"Fund manager change" has no time window.** I reported the managers added on 01-Sep-2025 as a fact, not as a change.
5. **The skill's cost and holdings rules cover only one fund.** For the second fund, I applied the same cost example myself.
6. **Tool gap.** The Read tool could not render the PDF because pdftoppm is missing. I used macOS PDFKit for text and page images. Table text came out in scrambled order, so I read the tables from the page images.

**Spot check.** I re-opened each cited page: the page image, plus the text file `/Users/abhilash/Code/market-skills-tests/txt/ppfas_factsheet_nov2026.txt`.

| # | Figure | Cited | Re-opened page shows | Result |
|---|---|---|---|---|
| 1 | AUM ₹1,61,562.09 crore | p. 2 | ₹1,61,562.09 Crores | match |
| 2 | Base expense ratio, Regular 1.04% / Direct 0.52% | p. 2, p. 4 | 1.04%* / 0.52%* on both pages | match |
| 3 | Standard deviation 10.74% | p. 2 | 10.74% | match |
| 4 | Large cap 69.86% | p. 4 | 69.86% | match |
| 5 | HDFC Bank weight in Flexi Cap 8.59% | p. 3 | 8.59% | match |
| 6 | HDFC Bank weight in ELSS 8.47% | p. 7 | 8.47% | match |
| 7 | Maharashtra Scooters weight in ELSS 5.07% | p. 7 | 5.07% | match |
| 8 | ELSS base expense ratio, Regular 1.54% | p. 6, p. 7 | 1.54%* | match |
| 9 | Banks sector 22.39% | p. 4 (chart) | 22.39% (chart label, image) | match |
| 10 | Cash, debt and arbitrage total 7.29% (calculated) | p. 2, p. 5 | "about 7.29%" in Outlook, p. 5 | match |

Totals check (python3, calculated):

| Item | Sum of rows | Page total | Result |
|---|---|---|---|
| Flexi Cap core equity | 77.84 | 77.84 (p. 3) | match |
| Flexi Cap overseas | 9.43 | 9.43 (p. 3) | match |
| ELSS core equity | 92.38 | 92.38 (p. 7) | match |
| ELSS REITs | 4.90 | 4.90 (p. 7) | match |

**python3 recompute output:**
```
Flexi regular 235,869 direct 247,370 diff 11,501
ELSS regular 225,266 direct 246,919 diff 21,653
overlap stocks 70.33
overlap REITs 3.99 total incl REITs 74.32
top10 flexi core 53.25   top10 elss 57.37
common count 34 of 34 Flexi / 42 ELSS
```
