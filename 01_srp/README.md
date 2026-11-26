# SRP: Single Responsibility Principle

A class should have only one reason to change. When it does too much, a change in one area can break another.

## Violation

[`violation.py`](violation.py): `Order` calculates the total, saves to the database and sends an email. That is three jobs in one class. If the database changes, `Order` changes. If the email changes, `Order` changes again, and a mistake in either change can break the total calculation.

## Solution

[`solution.py`](solution.py): the work is split into three classes.

- `Order`: holds the data and calculates the total.
- `OrderRepository`: saves the order.
- `EmailNotifier`: sends the confirmation email.

Replacing the database now only affects `OrderRepository`. `Order` does not know about it.

## Run

```bash
python 01_srp/violation.py
python 01_srp/solution.py
```

Both print the same output. Only the organization of the code changes.
