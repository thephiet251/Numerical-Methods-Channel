"""Đổi ký hiệu toán trong lời giảng thành chữ để giọng đọc nói đúng; phụ đề vẫn giữ ký hiệu."""
import re

_SO = "zero one two three four five six seven eight nine".split()
_DUOI = dict(zip("₀₁₂₃₄₅₆₇₈₉ₙₖᵢ", [*_SO, "n", "k", "i"]))
_TREN = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹", range(10)))
_CHUC = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
_LE = "ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()


def dem(n):
    """Số nguyên dưới một nghìn thành chữ."""
    n = int(n)
    if n < 10:
        return _SO[n]
    if n < 20:
        return _LE[n - 10]
    if n < 100:
        return _CHUC[n // 10] + (" " + _SO[n % 10] if n % 10 else "")
    if n < 1000:
        return _SO[n // 100] + " hundred" + (" " + dem(n % 100) if n % 100 else "")
    return str(n)


def _mu(m):
    s = m.group(1)
    am, so = s[0] == "⁻", int("".join(str(_TREN[c]) for c in s.lstrip("⁻")))
    if not am and so == 2:
        return " squared"
    if not am and so == 3:
        return " cubed"
    return f" to the {'minus ' if am else ''}{dem(so)}"


def _ten_chi_so(m):
    a, d = m.groups()
    if a in "xytn" and all(c in "₀₁₂₃₄₅₆₇₈₉" for c in d):  # x₁₀ là "x ten", còn a₁₁ là "a one one"
        return f"{a} " + dem("".join(str("₀₁₂₃₄₅₆₇₈₉".index(c)) for c in d))
    return a + " " + " ".join(_DUOI[c] for c in d)


def noi(s):
    s = re.sub(r"([A-Za-z])([₀-₉ₙₖᵢ]+)", _ten_chi_so, s)
    s = re.sub(r"([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", _mu, s)
    s = re.sub(r"(\d+)\.(\d+)", lambda m: dem(m.group(1)) + " point " + " ".join(_SO[int(c)] for c in m.group(2)), s)
    s = re.sub(r"(?<![\w.])\d{1,3}(?![\w%]|\.\d)", lambda m: dem(m.group(0)), s)
    for a, b in ((" × ", " times "), ("−", "minus "), (" = ", " equals "), (" + ", " plus "), ("√", "the square root of "),
                 (" / ", " over "), (" < ", " is less than "), (" > ", " is greater than "), ("°", " degrees"), ("λ", "lambda"), ("π", "pie"), ("Ans", "answer")):
        s = s.replace(a, b)
    return s
