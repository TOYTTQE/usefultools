import numbers
from numpy import ndarray

def eq_default(data, result, default):
	if data != result:
		return default
	return data

def strict_eq(a, b):
	if isinstance(a, ndarray) or isinstance(b, ndarray):
		if type(a) is not type(b):
			return False
		if a.shape != b.shape:
			return False
		return bool((a == b).all())
	return type(a) is type(b) and bool(a == b)

def clamp(v, lo, hi):
	return max(lo, min(v, hi))

def is_empty(val):
	if val is None:
		return True
	if isinstance(val, ndarray):
		return val.size == 0
	if val == 0:
		return True
	try:
		return len(val) == 0
	except TypeError:
		return False

def swap(a, b):
	return b, a

def sign(n):
	return (n > 0) - (n < 0)

def between(v, lo, hi):
	return lo <= v <= hi

def human_size(n):
	for unit in ("B", "KB", "MB", "GB", "TB"):
		if n < 1024:
			return f"{n} B" if unit == "B" else f"{n:.1f} {unit}"
		n /= 1024
	return f"{n:.1f} PB"

def mean(ls):
	if not isinstance(ls, (tuple, set, list, frozenset, ndarray)):
		raise TypeError(f"container expected, '{type(ls)}' given")
	if isinstance(ls, ndarray):
		if ls.size == 0:
			raise ValueError("the length of the 'ls' is 0")
		if not all(isinstance(x, numbers.Number) for x in ls.flat):
			raise TypeError("the 'ls' contains a non-numeric object")
		return ls.sum() / ls.size
	if len(ls) == 0:
		raise ValueError("the length of the 'ls' is 0")
	for obj in ls:
		if not isinstance(obj, numbers.Number):
			raise TypeError("the 'ls' contains a non-numeric object")
	return sum(ls) / len(ls)

def truncate(string, n, suffix="..."):
	if not isinstance(string, str):
		raise TypeError(f"'string' cannot be '{type(string).__name__}' (expected 'str')")
	cut = string[:n]
	return cut if len(cut) == len(string) else cut + suffix


if __name__ == "__main__":
	pass