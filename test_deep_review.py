import unittest
from decimal import Decimal as D
from fpna import analyze, NUMBER_FIELDS
from public_study import run

def row(values):
    return dict(business_unit="A",**dict(zip(NUMBER_FIELDS,map(str,values))))

class ReviewTests(unittest.TestCase):
    def test_alternative_attribution_same_total(self):
        b,_=analyze([row([10,8,4,1,20,7,5,2])]);r=b[0]
        self.assertEqual(r["profit_variance"],-1)
        self.assertNotEqual(r["volume_effect"],r["alternative_volume_effect"])
        self.assertEqual(sum(r[k] for k in ("alternative_volume_effect","alternative_price_effect","alternative_variable_cost_effect","fixed_cost_effect")),r["profit_variance"])
    def test_zero_sales_and_negative_profit(self):
        b,s=analyze([row([1,1,2,1,0,1,2,5])])
        self.assertEqual(b[0]["actual_profit"],-5)
        self.assertTrue(all(r["operating_margin_pct"] is None for r in s))
    def test_large_decimal_precision(self):
        b,_=analyze([row(["1000000000","999999999999.9999","0","0","999999999","999999999999.9998","0","0"])])
        self.assertEqual(b[0]["profit_variance"],D("-1000000099999.9998"))
    def test_reject_excess_precision_and_missing_id(self):
        for r in (row([1,1,1,1,1,"1.00001",1,1]),dict(row([1]*8),business_unit=None)):
            with self.assertRaises(ValueError):analyze([r])
    def test_public_gross_net_bridge(self):
        r=run()
        self.assertEqual(D(r["gross_increases_crore"])+D(r["gross_decreases_crore"]),D(r["net_revision_crore"]))
        self.assertEqual(D(r["gross_absolute_revision_crore"]),D("274088.71"))
