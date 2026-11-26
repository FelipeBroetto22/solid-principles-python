# OCP: Open/Closed Principle

Software should be open for extension and closed for modification. New behavior should be added without editing code that already works.

## Violation

[`violation.py`](violation.py): `DiscountCalculator` has an `if/elif` branch for each discount type. A new discount, such as Black Friday, means opening the calculator and adding another `elif`. That risks breaking the discounts that were already correct, and the chain only gets longer.

## Solution

[`solution.py`](solution.py): there is a `Discount` base class and one class per type: `RegularDiscount`, `VipDiscount` and `ChristmasDiscount`. Each one knows how to calculate its own discount. `DiscountCalculator` just calls `calculate` on the discount it receives, without knowing which one it is.

At the bottom of the file, `BlackFridayDiscount` shows the point of the principle: it is a new class, and neither the calculator nor the other discounts were changed.

## Run

```bash
python 02_ocp/violation.py
python 02_ocp/solution.py
```
