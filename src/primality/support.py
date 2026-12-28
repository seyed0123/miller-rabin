"""قرارداد مشترک اعتبارسنجی و ثبت مراحل؛ فاقد الگوریتم آزمون."""
import random


def validate(n, k, rng):
    """ورودی صحیح و تعداد دور مثبت را بررسی و منبع پایه را آماده می‌کند."""
    if type(n) is not int or type(k) is not int:
        raise TypeError("عدد و تعداد دور باید صحیح باشند؛ مقدار منطقی مجاز نیست.")
    if k < 1:
        raise ValueError("تعداد دور باید مثبت باشد.")
    return random.SystemRandom() if rng is None else rng


def record(trace, message, **values):
    """رویداد فارسی را با اعداد رشته‌ای برای جلوگیری از افت دقت مرورگر ثبت می‌کند."""
    if trace is not None:
        trace.append({"message": message, **{key: str(value) for key, value in values.items()}})
