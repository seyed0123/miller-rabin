"""آزمون‌های فرما؛ پذیرش کارمایکل با پایه هم‌اول، رفتار مورد انتظار است."""
import math
import pytest


@pytest.mark.parametrize("n", [2, 3, 5, 17, 97, 101, 997, 10007])
def test_primes(implementations, fixed, n):
    assert implementations[0].fermat_test(n, 3, rng=fixed([2]*3)), "عدد اول نباید رد شود."


@pytest.mark.parametrize("n,base", [(4,2),(9,3),(15,3),(21,3),(25,5),(91,7),(341,11),(561,3),(1105,5),(1729,7)])
def test_composites(implementations, fixed, n, base):
    assert not implementations[0].fermat_test(n, 1, rng=fixed([base])), "این پایه باید مرکب بودن را آشکار کند."


@pytest.mark.parametrize("n", [561, 1105, 1729, 2465, 2821])
def test_carmichael_limitation(implementations, fixed, n):
    bases = [a for a in range(2, 30) if math.gcd(a, n) == 1]
    assert implementations[0].fermat_test(n, len(bases), rng=fixed(bases)), "کارمایکل همه پایه‌های هم‌اول را فریب می‌دهد."


def test_fermat_pseudoprime(implementations, fixed):
    test = implementations[0].fermat_test
    assert test(341, 1, rng=fixed([2])), "۳۴۱ با پایه دو از فرما عبور می‌کند."
    assert not test(15, 1, rng=fixed([2])), "پایه هم‌اول هم می‌تواند شاهد باشد."
