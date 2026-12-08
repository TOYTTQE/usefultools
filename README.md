# usefultools

Small utility helpers for Python.

## Install

```bash
pip install git+https://github.com/TOYTTQE/usefultools.git
```

## Functions

### Numbers
- `clamp(v, lo, hi)` — clamp a value into the range `[lo, hi]`
- `between(v, lo, hi)` — check if `v` is in `[lo, hi]`
- `sign(n)` — return `-1`, `0`, or `1`
- `mean(ls)` — arithmetic mean of a container (list, tuple, set, frozenset, ndarray)
- `human_size(n)` — format bytes as a human-readable string (`1536` → `1.5 KB`)

### Comparison
- `eq_default(data, result, default)` — return `default` if `data == result`, else `data`
- `strict_eq(a, b)` — strict equality: same type and same value (supports `ndarray`)

### Containers
- `is_empty(val)` — check if a value is empty (`None`, `0`, empty container, empty `ndarray`)
- `swap(a, b)` — swap two values: `a, b = swap(a, b)`

### Strings
- `truncate(string, n, suffix="...")` — cut a string to `n` characters and append `suffix` if truncated

## Usage

```python
import usefultools as ut

print(ut.clamp(15, 0, 10))                     # 10
print(ut.sign(-42))                            # -1
print(ut.human_size(1536))                     # 1.5 KB
print(ut.truncate("Hello, catworld", 10, "!")) # Hello, cat!
print(ut.strict_eq(1, 1.0))                    # False
```

## License

MIT
