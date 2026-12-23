# Reproducible demonstration results

These results were computed locally from the repository's fictional demo inputs. They demonstrate the workflow, not real operational performance.

## summary.json

```json
{
  "currency": "INR",
  "business_units": 3,
  "portfolio": {
    "budget_profit": "4998000",
    "actual_profit": "4877200",
    "volume_effect": "129400",
    "price_effect": "181800",
    "variable_cost_effect": "-322000",
    "fixed_cost_effect": "-110000",
    "profit_variance": "-120800"
  }
}
```

## scenario_results.csv

```csv
business_unit,scenario,units,revenue,operating_profit,profit_variance_vs_actual,operating_margin_pct
Digital products,base,11200,5824000,2247000,0,38.58
Digital products,downside,10080,5136768.00,1704528.00,-542472.00,33.18
Digital products,upside,12320,6534528.00,2781184.00,534184.00,42.56
Payments services,base,21800,3182800,1225200,0,38.49
Payments services,downside,19620,2807229.60,917972.60,-307227.40,32.70
Payments services,upside,23980,3571101.60,1530247.40,305047.40,42.85
Advisory,base,450,4095000,1405000,0,34.31
Advisory,downside,405,3611790.00,1000990.00,-404010.00,27.71
Advisory,upside,495,4594590.00,1808110.00,403110.00,39.35
```

## variance_bridge.csv

```csv
business_unit,budget_profit,actual_profit,volume_effect,price_effect,variable_cost_effect,fixed_cost_effect,profit_variance
Digital products,2460000,2247000,-224000,224000,-168000,-45000,-213000
Payments services,1260000,1225200,176400,-87200,-109000,-15000,-34800
Advisory,1278000,1405000,177000,45000,-45000,-50000,127000
```
