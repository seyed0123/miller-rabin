"""تمرین دانشجو: آزمون میلر–رابین."""
from .utils import gcd, modular_exponentiation
from .support import validate, record


def miller_rabin_test(n: int, k: int = 10, *, rng=None, trace=None) -> bool:
    """آزمون میلر–رابین؛ True یعنی احتمالاً اول و False یعنی اول نیست.

    rng دارای متد randrange است؛ trace فهرست اختیاری رویدادهای فارسی است.
    قرارداد ورودی، رویدادها و خروجی در docs/assignment.fa.tex آمده است.
    """
    # TODO: اعتبارسنجی، حالت‌های مرزی، انتخاب پایه و ثبت مراحل را تکمیل کنید.
    raise NotImplementedError("تابع آزمون دانشجو هنوز پیاده‌سازی نشده است.")
