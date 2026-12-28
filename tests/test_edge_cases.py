"""قرارداد ورودی، توابع کمکی، توقف زودهنگام و بازتولید."""
import random
import pytest


@pytest.mark.parametrize("n", [-100,-1,0,1,6,100])
def test_nonprimes(implementations, fixed, n):
    for module, name in zip(implementations, ['fermat_test','miller_rabin_test']):
        assert not getattr(module, name)(n, rng=fixed([])), "حالت مرزی باید بدون پایه رسیدگی شود."


@pytest.mark.parametrize("n,k,exception", [(17,0,ValueError),(17,-1,ValueError),(17,1.5,TypeError),(17,True,TypeError),(True,1,TypeError),('17',1,TypeError),(17.0,1,TypeError),(None,1,TypeError),(2,0,ValueError)])
def test_invalid(implementations, n, k, exception):
    for module, name in zip(implementations, ['fermat_test','miller_rabin_test']):
        with pytest.raises(exception):
            getattr(module,name)(n,k)


@pytest.mark.parametrize("a,b,expected", [(0,0,0),(0,8,8),(-12,18,6),(54,-24,6),(17,13,1)])
def test_gcd(implementations, a,b,expected):
    assert implementations[2].gcd(a,b) == expected, "ب.م.م نادرست است."


@pytest.mark.parametrize("a,e,m", [(2,10,17),(-3,7,11),(99,0,1),(0,0,7),(123456789,12345,10007)])
def test_modular_power(implementations,a,e,m):
    assert implementations[2].modular_exponentiation(a,e,m) == pow(a,e,m), "توان پیمانه‌ای نادرست است."


@pytest.mark.parametrize("args,exception", [((2,-1,7),ValueError),((2,3,0),ValueError),((2,3,-7),ValueError),((2,True,7),TypeError),((2,3.0,7),TypeError),((2,3,'7'),TypeError)])
def test_invalid_power(implementations,args,exception):
    with pytest.raises(exception):
        implementations[2].modular_exponentiation(*args)


@pytest.mark.parametrize("args", [(True,2),(2.0,3),('2',3)])
def test_invalid_gcd(implementations,args):
    with pytest.raises(TypeError):
        implementations[2].gcd(*args)


def test_seed_and_trace(implementations):
    for module, name in zip(implementations, ['fermat_test','miller_rabin_test']):
        traces = [[],[]]
        for trace in traces:
            assert getattr(module,name)(97,5,rng=random.Random(42),trace=trace)
        assert traces[0] == traces[1], "بذر ثابت باید مراحل یکسان تولید کند."
        assert len([s for s in traces[0] if 'base' in s]) == 5


def test_early_stop(implementations,fixed):
    for module, name in zip(implementations, ['fermat_test','miller_rabin_test']):
        trace = []
        assert not getattr(module,name)(15,10,rng=fixed([2]),trace=trace)
        assert [s['base'] for s in trace if 'base' in s] == ['2']
