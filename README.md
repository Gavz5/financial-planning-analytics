# Financial Planning & Analytics

A reproducible FP&A case study using synthetic business-unit financial data. It explains why profitability deviates from budget and evaluates transparent volume, pricing and variable-cost scenarios.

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

The three unit tests included in this repository passed locally.
