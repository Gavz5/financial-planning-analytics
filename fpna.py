"""Exact profit variance decomposition and hypothetical operating scenarios."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation, localcontext, ROUND_HALF_UP
from pathlib import Path

NUMBER_FIELDS=("budget_units","budget_price","budget_variable_cost","budget_fixed_cost",
               "actual_units","actual_price","actual_variable_cost","actual_fixed_cost")
SCENARIOS={"base":("1","1","1"),"downside":(".90",".98","1.05"),"upside":("1.10","1.02",".97")}


def parse(row):
    unit=str(row.get("business_unit") or "").strip()
    if not unit:
        raise ValueError("Missing business_unit")
    try:
        numbers={k:Decimal(row[k]) for k in NUMBER_FIELDS}
    except (InvalidOperation,KeyError,TypeError,ValueError):
        raise ValueError("Missing/invalid number")
    if any(not x.is_finite() or x<0 for x in numbers.values()):
        raise ValueError("Numbers must be finite and nonnegative")
    if any(numbers[k]!=numbers[k].to_integral_value() for k in ("budget_units","actual_units")):
        raise ValueError("Units must be whole numbers")
    for k,v in numbers.items():
        limit=Decimal("1000000000") if k.endswith("_units") else Decimal("1000000000000")
        places=0 if k.endswith("_units") else 2 if k.endswith("_fixed_cost") else 4
        if v>limit or v!=v.quantize(Decimal(1).scaleb(-places)):
            raise ValueError("Input outside supported amount bounds or decimal precision")
    return unit,numbers


def profit(units,price,variable,fixed):
    return units*(price-variable)-fixed


def analyze(rows):
    with localcontext() as ctx:
        ctx.prec=50
        return _analyze(rows)

def _analyze(rows):
    bridges=[]
    scenarios=[]
    seen=set()
    for raw in rows:
        unit,n=parse(raw)
        if unit in seen:
            raise ValueError("Duplicate business unit")
        seen.add(unit)
        bu,bp,bv,bf=(n[k] for k in NUMBER_FIELDS[:4])
        au,ap,av,af=(n[k] for k in NUMBER_FIELDS[4:])
        base=profit(bu,bp,bv,bf)
        actual=profit(au,ap,av,af)
        volume=(au-bu)*(bp-bv)
        price=au*(ap-bp)
        var=au*(bv-av)
        fixed=bf-af
        alt_volume=(au-bu)*(ap-av)
        alt_price=bu*(ap-bp)
        alt_var=bu*(bv-av)
        if actual-base!=volume+price+var+fixed or actual-base!=alt_volume+alt_price+alt_var+fixed:
            raise RuntimeError("Variance bridge does not reconcile")
        bridges.append(dict(business_unit=unit,budget_profit=base,actual_profit=actual,
                            volume_effect=volume,price_effect=price,variable_cost_effect=var,
                            fixed_cost_effect=fixed,profit_variance=actual-base,
                            alternative_volume_effect=alt_volume,alternative_price_effect=alt_price,alternative_variable_cost_effect=alt_var))
        for name,factors in SCENARIOS.items():
            uv,pv,cv=map(Decimal,factors)
            units=(au*uv).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
            selling=ap*pv
            variable=av*cv
            revenue=units*selling
            operating=profit(units,selling,variable,af)
            scenarios.append(dict(business_unit=unit,scenario=name,units=units,revenue=revenue,
                                  operating_profit=operating,profit_variance_vs_actual=operating-actual,
                                  operating_margin_pct=(100*operating/revenue).quantize(Decimal(".01")) if revenue else None))
    return bridges,scenarios


def encode(obj):
    return format(obj,"f") if isinstance(obj,Decimal) else obj


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--demo",action="store_true")
    p.add_argument("--input")
    p.add_argument("--out",default="output")
    a=p.parse_args()
    path=Path(__file__).with_name("demo_financials.csv") if a.demo else a.input
    if not path:
        p.error("Choose --demo or --input")
    with open(path,newline="",encoding="utf-8") as f:
        rows=list(csv.DictReader(f))
    if not rows:
        raise ValueError("No financial rows")
    bridge,scenario=analyze(rows)
    out=Path(a.out)
    out.mkdir(parents=True,exist_ok=True)
    for filename,records in (("variance_bridge.csv",bridge),("scenario_results.csv",scenario)):
        with (out/filename).open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(records[0]))
            w.writeheader()
            w.writerows({k:encode(v) for k,v in row.items()} for row in records)
    totals={k:sum(r[k] for r in bridge) for k in bridge[0] if k!="business_unit"}
    summary=dict(currency="INR",business_units=len(bridge),portfolio={k:encode(v) for k,v in totals.items()})
    (out/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))


if __name__=="__main__":
    main()
