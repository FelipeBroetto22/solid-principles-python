# DIP: Dependency Inversion Principle

High-level classes should not depend on concrete classes. They should depend on abstractions, and the code that uses them decides which concrete class to plug in.

## Violation

[`violation.py`](violation.py): `NotificationService` creates an `EmailChannel()` inside its own `__init__`, so it can only send emails. To send SMS, the service class itself would have to be edited.

## Solution

[`solution.py`](solution.py): the `NotificationChannel` base class only says that every channel has a `send` method. `EmailChannel` and `SmsChannel` inherit from it.

`NotificationService` now receives the channel through `__init__`:

```python
NotificationService(EmailChannel())
NotificationService(SmsChannel())
```

The service only knows it has a channel and calls `send`. If a WhatsApp channel is added later, the service stays the same.

## Run

```bash
python 05_dip/violation.py
python 05_dip/solution.py
```
