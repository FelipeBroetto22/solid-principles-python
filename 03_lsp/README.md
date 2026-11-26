# LSP: Liskov Substitution Principle

A subclass must be usable anywhere its parent class is used. If swapping the parent for the child breaks the program, the inheritance is wrong.

## Violation

[`violation.py`](violation.py): `Bird` has a `fly()` method and `Penguin` inherits from it. Penguins do not fly, so `fly()` raises an error. `make_bird_fly(bird)` works with `Duck` but breaks with `Penguin`, even though both are birds. The penguin cannot replace the bird.

## Solution

[`solution.py`](solution.py): the problem is that not every bird flies, so the hierarchy is split.

- `Bird`: only what every bird does, such as eating.
- `FlyingBird`: extends `Bird` and holds `fly()`.

`Duck` inherits from `FlyingBird` and `Penguin` inherits only from `Bird`. The `feed` function works with any bird, and `fly` exists only on birds that actually fly. No subclass has to raise an error.

## Run

```bash
python 03_lsp/violation.py
python 03_lsp/solution.py
```
