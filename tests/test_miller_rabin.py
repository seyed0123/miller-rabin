"""آزمون‌های قابل تکرار میلر–رابین."""
import pytest


@pytest.mark.parametrize("n", [2, 3, 5, 17, 97, 101, 997, 10007])
def test_primes(implementations, fixed, n):
    assert implementations[1].miller_rabin_test(n, 3, rng=fixed([2]*3)), "عدد اول نباید رد شود."


@pytest.mark.parametrize("n", [4,9,15,21,25,91,341,561,1105,1729,2465,2821])
def test_composites(implementations, fixed, n):
    assert not implementations[1].miller_rabin_test(n, 1, rng=fixed([2])), "پایه دو برای این نمونه شاهد است."


def test_strong_pseudoprime(implementations, fixed):
    test = implementations[1].miller_rabin_test
    assert test(2047, 1, rng=fixed([2])), "عبور یک مرکب از یک پایه امکان‌پذیر است."
    assert not test(2047, 2, rng=fixed([2,3])), "پایه سه باید عدد را رد کند."


def test_squaring_trace(implementations, fixed):
    steps = []
    assert implementations[1].miller_rabin_test(17, 1, rng=fixed([3]), trace=steps)
    assert [s['value'] for s in steps if 'value' in s] == ['3','9','13','16'], "زنجیره مربع‌ها صحیح نیست."
