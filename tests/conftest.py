"""انتخاب پاسخ مرجع یا کد دانشجو برای یک مجموعه آزمون مشترک."""
import importlib
import pytest


def pytest_addoption(parser):
    parser.addoption("--reference", action="store_true", help="اجرای مستقل پاسخ استاد")


@pytest.fixture
def implementations(request):
    if request.config.getoption("--reference"):
        prefix = "instructor.solutions."
        return tuple(importlib.import_module(prefix + name + "_solution") for name in ("fermat", "miller_rabin", "utils"))
    return tuple(importlib.import_module("primality." + name) for name in ("fermat", "miller_rabin", "utils"))


class FixedBases:
    """پایه‌های مشخص؛ خروج از بازه یا مصرف اضافی، خطای تست است."""
    def __init__(self, bases):
        self.bases = iter(bases)

    def randrange(self, start, stop):
        base = next(self.bases)
        assert start <= base < stop, "پایه تست خارج از بازه است."
        return base


@pytest.fixture
def fixed():
    return FixedBases
