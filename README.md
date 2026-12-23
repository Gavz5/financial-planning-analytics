# Financial Planning & Analytics

## Technical review (24 December 2026)

Added two exact bridge attribution orders, bounded decimal arithmetic and gross-versus-net public budget revision evidence. **10 local tests passed.** Read the [technical review](docs/technical_review.md) for verified results, failure cases, reproduction steps and limitations.

## Public-data / public-reference case study (23 December 2026)

The public study compares FY 2025–26 budget estimates and revised estimates for the three components of central expenditure, using published Government of India figures in INR crore. The initial ₹40,16,002.53 crore and revised ₹41,19,301.32 crore reconcile to their published totals; the net revision is ₹1,03,298.79 crore. These are estimates, **not actual expenditure or company profit**. The separate synthetic profit-bridge and scenario tests remain.

Reproduce: `python public_study.py`; verify: `python -m unittest discover -v`. Inspect the [published result](public_results.json) and [runner](public_study.py). 
**Source:** [Government of India, Union Budget 2026–27 Expenditure Profile, Statement 1](https://www.indiabudget.gov.in/doc/eb/stat1.pdf), rows 1–4, FY2025–26 BE and RE total columns. Selected published numeric figures transcribed; no proprietary or employer records.



A reproducible FP&A case study using synthetic business-unit financial data in the original profit model, plus a public government expenditure-revision study. It explains why profitability deviates from budget and evaluates transparent volume, pricing and variable-cost scenarios.

## Business question
Did profit change because of volume, net selling price, variable cost or fixed overhead? Can a downside or upside operating scenario preserve contribution margin?

## Calculation
Revenue = units × price. Contribution = revenue − units × variable cost. Operating profit = contribution − fixed cost.

The exact operating-profit bridge is:
- Volume: (actual units − budget units) × budget unit contribution
- Price: actual units × (actual price − budget price)
- Variable cost: actual units × (budget unit cost − actual unit cost)
- Fixed cost: budget fixed cost − actual fixed cost

All figures are INR for the fictional example. Decimal arithmetic avoids floating-point money rounding. The additive bridge is validated for every row.

## Run
Python 3.10+; no external packages.
```bash
python fpna.py --demo --out output
python -m unittest discover -v
```
For test data: `python fpna.py --input demo_financials.csv --out output`. All columns are described by the included CSV.
The output folder contains `variance_bridge.csv`, `scenario_results.csv`, and `summary.json`. Scenarios are explicitly hypothetical, not forecasts or investment advice.

## Applications
Management reporting, corporate finance, profitability analytics, FP&A, scenario analysis and finance transformation.

## Reproducible demonstration result
Demo result: budget operating profit ₹49,98,000 vs actual ₹48,77,200, an unfavorable ₹1,20,800 variance. The four drivers reconcile exactly.

See the updated test count above.
