# Awesome WinUI

Preserve a selected destination when navigation collapses.

## Decision

A permanent pane keeps labels visible on wide windows. A compact pane leaves more space for content. Preserve a stable destination key across the transition.

## Reading path

1. [Configure NavigationView](https://learn.microsoft.com/en-us/windows/apps/design/controls/navigationview)
2. [Review breakpoints](https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design)
3. [Plan destinations](https://learn.microsoft.com/en-us/windows/apps/design/basics/navigation-basics)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def layout(width, selected, destinations):
    mode = "expanded" if width >= 1008 else "compact"
    page = selected if selected in destinations else next(iter(destinations), None)
    return mode, page

assert layout(800,"x",["a","x"]) == ("compact","x")
assert layout(1008,"x",["a","x"]) == ("expanded","x")
assert layout(500,"x",[]) == ("compact",None)
```

## Limitations

Example breakpoint only. Verify focus order, localization and actual window scaling in WinUI. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
