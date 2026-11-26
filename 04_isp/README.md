# ISP: Interface Segregation Principle

A class should not be forced to implement methods it does not use. Several small interfaces are better than one large one.

## Violation

[`violation.py`](violation.py): the `Device` interface has `print_document`, `scan` and `send_fax`. `MultifunctionPrinter` uses all of them. `SimplePrinter` only prints, but it is still forced to write `scan` and `send_fax`, which just raise errors. That is useless code, and anyone using a simple printer can call a method that will never work.

## Solution

[`solution.py`](solution.py): the large interface is split into three small ones: `Printable`, `Scannable` and `Faxable`. Each has a single method.

`SimplePrinter` inherits only from `Printable`. `MultifunctionPrinter` inherits from all three. Each class has exactly what it does, and the simple printer does not even have a `scan` method.

## Run

```bash
python 04_isp/violation.py
python 04_isp/solution.py
```
