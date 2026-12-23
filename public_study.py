"""India Union Budget FY2025-26 estimate revision bridge, amounts in INR crore."""
from decimal import Decimal
import json

SOURCE = "https://www.indiabudget.gov.in/doc/eb/stat1.pdf"
# Expenditure Profile 2026-27, Statement 1, rows 2, 3, 4, total columns.
DATA = [
    ("Establishment", "868096.00", "782701.04"),
    ("Central Sector Schemes", "1621898.90", "1637155.53"),
    ("Other Central Expenditure", "1526007.63", "1699444.75"),
]

def run():
    entries = []
    for name, be, re in DATA:
        b, r = Decimal(be), Decimal(re); v = r-b
        entries.append(dict(category=name,budget_estimate_crore=str(b),revised_estimate_crore=str(r),
                            revision_crore=str(v),revision_pct=str((100*v/b).quantize(Decimal(".01")))))
    budget = sum(Decimal(x[1]) for x in DATA)
    revised = sum(Decimal(x[2]) for x in DATA)
    # Source row 1 equals the three component totals exactly.
    assert budget == Decimal("4016002.53") and revised == Decimal("4119301.32")
    return dict(source=SOURCE, fiscal_year="2025-26", units="INR crore", categories=entries,
                central_expenditure_be=str(budget),central_expenditure_re=str(revised),
                net_revision_crore=str(revised-budget), scope="Budget estimate versus revised estimate, not actual expenditure or corporate profit.")

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
