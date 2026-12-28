"""رابط وب؛ محاسبات فقط از طریق توابع دانشجو انجام می‌شوند."""
import random
import re
from pathlib import Path
from time import perf_counter

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException
from primality import fermat_test, miller_rabin_test

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"
app = Flask(__name__, static_folder=str(FRONTEND), static_url_path="/static")
app.config["MAX_CONTENT_LENGTH"] = 8192
ALGORITHMS = {"fermat": fermat_test, "miller_rabin": miller_rabin_test}


@app.get("/")
def index():
    """صفحه فارسی آزمایشگاه."""
    return app.send_static_file("index.html")


@app.get("/api/health")
def health():
    """زنده بودن سرویس، مستقل از تکمیل تکلیف."""
    return jsonify(status="ok", message="سرویس آماده است.")


def inputs():
    """ورودی شبکه و حدود مصرف منابع را بررسی می‌کند."""
    body = request.get_json()
    if not isinstance(body, dict):
        raise ValueError("بدنه درخواست باید یک شیء JSON باشد.")
    raw = body.get("n")
    if type(raw) not in (int, str):
        raise ValueError("عدد را به صورت رشته ده‌دهی یا عدد صحیح ارسال کنید.")
    raw = str(raw)
    if not re.fullmatch(r"-?[0-9]{1,150}", raw):
        raise ValueError("عدد باید حداکثر ۱۵۰ رقم ده‌دهی داشته باشد.")
    k = body.get("k", 10)
    if type(k) is not int or not 1 <= k <= 40:
        raise ValueError("تعداد دور باید عدد صحیح بین ۱ و ۴۰ باشد.")
    seed = body.get("seed")
    if seed is not None:
        if type(seed) not in (int, str) or not re.fullmatch(r"-?[0-9]{1,100}", str(seed)):
            raise ValueError("بذر باید عدد صحیح با حداکثر ۱۰۰ رقم باشد.")
        seed = int(seed)
    return body, int(raw), k, seed


def experiment(name, n, k, seed):
    """نتیجه، مراحل و کران معتبر را بدون تکرار الگوریتم گردآوری می‌کند."""
    trace = []
    rng = random.SystemRandom() if seed is None else random.Random(seed)
    start = perf_counter()
    result = ALGORITHMS[name](n, k, rng=rng, trace=trace)
    elapsed = (perf_counter() - start) * 1000
    bases = [event["base"] for event in trace if "base" in event]
    if n < 2:
        status, explanation = "not_prime", "این عدد اول نیست و در تعریف عدد مرکب نیز نمی‌گنجد."
    elif not result:
        status, explanation = "composite", "عدد قطعاً مرکب است؛ مراحل، دلیل رد شدن را نشان می‌دهند."
    elif n in (2, 3):
        status, explanation = "prime", "این عدد قطعاً اول است."
    else:
        status, explanation = "probably_prime", "عدد از همه دورها عبور کرده است؛ این نتیجه اثبات اول بودن نیست."
    bound = None
    if status != "probably_prime":
        error_note = "نتیجه قطعی است؛ کران خطای احتمالاتی کاربرد ندارد."
    elif name == "fermat":
        error_note = "به دلیل اعداد کارمایکل، کران عمومی مشابه ۴ به توان منفی k وجود ندارد."
    elif seed is not None:
        error_note = "بذر ثابت برای بازتولید است؛ کران احتمالاتی برای این اجرای ثابت ادعا نمی‌شود."
    else:
        bound = f"4^(-{k})"
        error_note = "برای هر عدد مرکب ثابت، با پایه‌های مستقل و یکنواخت، احتمال عبور همه دورها حداکثر این کران است؛ این احتمال مرکب بودن پس از مشاهده نتیجه نیست."
    return dict(algorithm=name, n=str(n), requested_rounds=k,
                executed_rounds=len(bases), bases=bases, elapsed_ms=elapsed,
                status=status, explanation=explanation, error_bound=bound,
                error_note=error_note, steps=trace)


@app.post("/api/test")
def test_number():
    """اجرای یک آزمون انتخابی."""
    body, n, k, seed = inputs()
    name = body.get("algorithm", "miller_rabin")
    if not isinstance(name, str) or name not in ALGORITHMS:
        raise ValueError("الگوریتم انتخاب‌شده معتبر نیست.")
    return jsonify(experiment(name, n, k, seed))


@app.post("/api/compare")
def compare():
    """مقایسه دو آزمون؛ در حالت بذر ثابت، جریان پایه‌ها یکسان آغاز می‌شود."""
    _, n, k, seed = inputs()
    return jsonify(results=[experiment(name, n, k, seed) for name in ALGORITHMS])


@app.errorhandler(NotImplementedError)
def unfinished(error):
    """پیام قابل فهم برای نسخه تمرین."""
    return jsonify(error="توابع دانشجو هنوز کامل نشده‌اند. فایل‌های src/primality را تکمیل کنید."), 501


@app.errorhandler(ValueError)
@app.errorhandler(TypeError)
def invalid(error):
    """خطای ورودی فارسی."""
    return jsonify(error=str(error)), 400


@app.errorhandler(HTTPException)
def http_error(error):
    """خطاهای پروتکل بدون صفحه انگلیسی."""
    messages = {400: "بدنه JSON معتبر نیست.", 404: "مسیر پیدا نشد.",
                405: "روش درخواست مجاز نیست.", 413: "حجم درخواست بیش از حد مجاز است.",
                415: "نوع محتوای درخواست باید application/json باشد."}
    return jsonify(error=messages.get(error.code, "درخواست قابل پردازش نیست.")), error.code


@app.errorhandler(500)
def internal_error(error):
    """جزئیات خطای داخلی تنها در گزارش سرور باقی می‌ماند."""
    return jsonify(error="خطای داخلی رخ داد؛ گزارش سرور را بررسی کنید."), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
