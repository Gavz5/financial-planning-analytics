# Technical review — 24 December 2026

### Variance and scenario verification

Profit equals units × (price − variable cost) − fixed cost. The original budget-margin-first bridge and a second actual-margin-first bridge now both reconcile exactly. Driver amounts can differ because interaction terms are attributed according to calculation order; neither attribution proves causality. Input bounds and decimal precision are explicit, intermediate calculations use high-precision Decimal arithmetic and scenario units round half-up.

The [official Government of India Expenditure Profile, statement 1](https://www.indiabudget.gov.in/doc/eb/stat1.pdf) reports FY2025–26 budget and revised estimates. The three components reconcile to INR 4,016,002.53 crore and INR 4,119,301.32 crore. Increases total 188,693.75 crore; decreases −85,394.96 crore; gross absolute revisions 274,088.71 crore; net revision 103,298.79 crore. Gross share percentages may not sum exactly to 100 because of display rounding.

Tests cover alternative bridge order, negative profit, zero revenue (margin undefined), large decimal amounts, invalid precision and published gross/net reconciliation.

### Boundaries

Revised estimates are not actual government expenditure, profit or cause attribution. The public budget bridge is separate from the fictional corporate scenarios. Assumptions are illustrative, not forecasts or guaranteed savings. No employer financial records.

### Reproduce and verify

Run `python public_study.py` to reproduce the published JSON and `python -m unittest discover -v` to execute the full suite (10 local tests passed during this review). Before publishing a new result, regenerate the JSON, run the tests, compare against source values, report all relevant benchmarks and failures, and document any data or scope changes. Tests are finite checks, not independent production certification.
