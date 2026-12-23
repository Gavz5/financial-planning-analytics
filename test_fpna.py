import unittest
from decimal import Decimal
from fpna import analyze

class PlanningTests(unittest.TestCase):
    def sample(self):
        return dict(business_unit="A",budget_units="100",budget_price="20",
                    budget_variable_cost="8",budget_fixed_cost="500",
                    actual_units="110",actual_price="21",actual_variable_cost="9",actual_fixed_cost="550")
    def test_exact_bridge(self):
        b,s=analyze([self.sample()])
        r=b[0]
        self.assertEqual(r["profit_variance"],Decimal("70"))
        self.assertEqual(sum(r[k] for k in ("volume_effect","price_effect","variable_cost_effect","fixed_cost_effect")), r["profit_variance"])
        base=next(x for x in s if x["scenario"]=="base")
        self.assertEqual(base["operating_profit"],r["actual_profit"])
    def test_zero_revenue(self):
        row=self.sample();row["actual_units"]="0"
        _,s=analyze([row])
        self.assertTrue(all(x["operating_margin_pct"] is None for x in s))
    def test_duplicate_unit(self):
        with self.assertRaises(ValueError):
            analyze([self.sample(),self.sample()])

if __name__=="__main__":
    unittest.main()
