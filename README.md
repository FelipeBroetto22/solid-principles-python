# SOLID Principles in Python

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-green)
![License](https://img.shields.io/badge/license-MIT-yellow)

A hands-on study of the five SOLID principles. Each principle has its own folder with two small scripts that do the same thing: `violation.py` shows the problem and `solution.py` shows the refactored version. A README in each folder explains the reasoning.

Everything uses only the Python standard library.

## The principles

| Folder | Principle | Idea | Example |
|--------|-----------|------|---------|
| [`01_srp`](01_srp) | Single Responsibility | A class should have only one reason to change. | `Order` was splitting its time between totals, storage and email. Now each job has its own class. |
| [`02_ocp`](02_ocp) | Open/Closed | Add new behavior without editing code that already works. | An `if/elif` chain of discounts became one class per discount. |
| [`03_lsp`](03_lsp) | Liskov Substitution | A subclass must work wherever its parent works. | `Penguin` no longer inherits `fly()`. `FlyingBird` holds it. |
| [`04_isp`](04_isp) | Interface Segregation | No class should implement methods it does not use. | One large `Device` interface became `Printable`, `Scannable` and `Faxable`. |
| [`05_dip`](05_dip) | Dependency Inversion | Depend on abstractions, not on concrete classes. | `NotificationService` receives its channel instead of creating an `EmailChannel`. |

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/FelipeBroetto22/solid-principles-python.git
cd solid-principles-python
```

Run any example:

```bash
python 01_srp/violation.py
python 01_srp/solution.py
```

The same pattern works for `02_ocp`, `03_lsp`, `04_isp` and `05_dip`.

## Project structure

```text
.
├── 01_srp/
│   ├── README.md
│   ├── violation.py
│   └── solution.py
├── 02_ocp/
├── 03_lsp/
├── 04_isp/
├── 05_dip/
├── LICENSE
└── README.md
```

## Design notes

- **`ABC` instead of `Protocol`:** the base classes use `ABC` with `@abstractmethod`. The inheritance is easy to see in the code, and Python raises an error right away if an abstract method is not implemented.
- **Dependency injection:** in the DIP example, the dependency is passed through `__init__`, which is the simplest way to do it.

## License

Released under the [MIT License](LICENSE).
