# Verification • 25 December 2026

Tested revision [0168674](https://github.com/Gavz5/financial-planning-analytics/tree/0168674f0b328a273641d960372ef7ebfbc0f2cb). Python 3.12.16, local run. All 10 tests passed. The rerun matched [the saved results](../public_results.json) by JSON value.

The three central expenditure categories increased by ₹1,03,298.79 crore in total from budget to revised estimate. Actual spending was outside the comparison.

## Worked example

Separate teaching example with hypothetical inputs. Copy into Python 3 with assertions enabled. [Reference](https://numpy.org/doc/stable/reference/generated/numpy.average.html)

```python
# Course completion | two hypothetical courses, disjoint learner groups
from fractions import Fraction
courses = [(9,10),(45,90)]
assert all(0 <= done <= total and total > 0 for done,total in courses)
equal = sum(Fraction(d,n) for d,n in courses)/len(courses)
pooled = Fraction(sum(d for d,n in courses),sum(n for d,n in courses))
assert equal == Fraction(70,100) and pooled == Fraction(54,100)
assert (equal-pooled)*100 == 16
print("Equal course weight", equal*100, "% | Per learner", pooled*100, "%")
```

Observed output

```text
Equal course weight 70 % | Per learner 54 %
```

## Reproduce the project checks

From the tested revision run `python -m unittest discover -v` and `python public_study.py`. Compare the second command’s JSON with public_results.json. The test count excludes any separate teaching example above. These checks cover the documented scenarios only.

[Technical review](technical_review.md)

```text
test_alternative_attribution_same_total (test_deep_review.ReviewTests.test_alternative_attribution_same_total) ... ok
test_large_decimal_precision (test_deep_review.ReviewTests.test_large_decimal_precision) ... ok
test_public_gross_net_bridge (test_deep_review.ReviewTests.test_public_gross_net_bridge) ... ok
test_reject_excess_precision_and_missing_id (test_deep_review.ReviewTests.test_reject_excess_precision_and_missing_id) ... ok
test_zero_sales_and_negative_profit (test_deep_review.ReviewTests.test_zero_sales_and_negative_profit) ... ok
test_duplicate_unit (test_fpna.PlanningTests.test_duplicate_unit) ... ok
test_exact_bridge (test_fpna.PlanningTests.test_exact_bridge) ... ok
test_zero_revenue (test_fpna.PlanningTests.test_zero_revenue) ... ok
test_case_invariants (test_public_study.PublicStudyTests.test_case_invariants) ... ok
test_published_output_reproducible (test_public_study.PublicStudyTests.test_published_output_reproducible) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK
```
