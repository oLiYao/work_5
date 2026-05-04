from functools import partial


print("=== Завдання 1 — Звичайні функції ===")
def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def power(base, exponent):
    return base ** exponent


print(add(2, 3))
print(multiply(4, 5))
print(power(2, 3))
print(
    "Пояснення: це НЕ каровані функції, бо приймають кілька аргументів за один виклик."
)


print("\n=== Завдання 2 — Аналіз ===")
def discount(price, percent):
    return price * (1 - percent)


def convert(amount, rate):
    return amount * rate


def greet(greeting, name):
    return f"{greeting}, {name}!"


analysis_rows = [
    ("discount", "no", "yes", "discount_10"),
    ("convert", "no", "yes", "usd_to_uah"),
    ("greet", "no", "yes", "hello_user"),
]
for fn, curried, part, example in analysis_rows:
    print(f"{fn:10} | Карована? {curried} | Partial можливий? {part} | Приклад: {example}")


def discount_curried(price):
    return lambda percent: price * (1 - percent)


print("Карований варіант discount:", discount_curried(100)(0.1))


print("\n=== Завдання 3 — Карування add ===")
def add_curried(a):
    def inner(b):
        return a + b

    return inner


print(add_curried(2)(3))
print(add_curried(10)(5))
add10 = add_curried(10)
print(add10(7))
print(add10(100))


print("\n=== Завдання 4 — Карування multiply ===")
def multiply_curried(a):
    return lambda b: a * b


print(multiply_curried(2)(8))
print(multiply_curried(5)(6))
double = multiply_curried(2)
triple = multiply_curried(3)
data = [1, 2, 3, 4, 5]
print([double(x) for x in data])  # [2, 4, 6, 8, 10]
print([triple(x) for x in data])  # [3, 6, 9, 12, 15]


print("\n=== Завдання 5 — 3 аргументи ===")
def volume_curried(length):
    def second(width):
        def third(height):
            return length * width * height

        return third

    return second


print(volume_curried(2)(3)(4))
box_base = volume_curried(2)(5)
print(box_base(10))
print(box_base(20))


print("\n=== Завдання 6 — Рядки ===")
def message_curried(prefix):
    return lambda name: f"{prefix}: {name}"


error_message = message_curried("ERROR")
warning_message = message_curried("WARNING")
info_message = message_curried("INFO")
print(error_message("File not found"))
print(warning_message("Low memory"))
print(info_message("Process started"))


print("\n=== Завдання 7 — partial ===")
def add_task7(a, b):
    return a + b


add5 = partial(add_task7, 5)
add10_task7 = partial(add_task7, 10)
print(add5(3))
print(add10_task7(7))
print("Різниця: partial фіксує аргумент, currying перетворює на вкладені функції.")


print("\n=== Завдання 8 — Валюта ===")
def convert_task8(amount, rate):
    return amount * rate


usd_to_uah = partial(convert_task8, rate=40)
eur_to_uah = partial(convert_task8, rate=43)
print(usd_to_uah(100))
print(eur_to_uah(100))
print(usd_to_uah(250))


print("\n=== Завдання 9 — Знижки ===")
def apply_discount(price, percent):
    return price * (1 - percent)


discount_10 = partial(apply_discount, percent=0.1)
discount_20 = partial(apply_discount, percent=0.2)
discount_50 = partial(apply_discount, percent=0.5)
prices = [100, 250, 999]
print([discount_10(p) for p in prices])
print([discount_20(p) for p in prices])
print([discount_50(p) for p in prices])


print("\n=== Завдання 10 — Логування ===")
def log(level, message):
    return f"[{level}] {message}"


log_info = partial(log, "INFO")
log_warning = partial(log, "WARNING")
log_error = partial(log, "ERROR")
print(log_info("Application started"))
print(log_warning("Low disk space"))
print(log_error("Unhandled exception"))


print("\n=== Завдання 11 — Power ===")
def power_curried(base):
    return lambda exponent: base ** exponent


square = power_curried(2)
cube = power_curried(3)
print(square(5))
print(cube(4))
square_p = partial(power, exponent=2)
cube_p = partial(power, exponent=3)
print(square_p(7))
print(cube_p(4))
print("Відповіді: простіше читати -> partial, більше контролю/FP стиль -> currying.")


print("\n=== Завдання 12 — Validators ===")
def greater_than_curried(limit):
    return lambda value: value > limit


greater_than_10 = greater_than_curried(10)
numbers = [5, 10, 15, 50, 100, 150]
print(list(filter(greater_than_10, numbers)))


print("\n=== Завдання 13 — Форматування ===")
def format_curried(prefix):
    return lambda suffix: lambda text: f"{prefix}{text}{suffix}"


html_bold = format_curried("<b>")("</b>")
md_bold = format_curried("**")("**")
brackets = format_curried("(")(")")
print(html_bold("Python"))
print(md_bold("Python"))
print(brackets("Python"))


print("\n=== Завдання 14 — Pricing Engine ===")
def add_tax(price, tax):
    return price * (1 + tax)


def apply_discount_task14(price, discount):
    return price * (1 - discount)


def convert_currency(price, rate):
    return price * rate


def add_fee(price, fee):
    return price + fee


tax_20 = partial(add_tax, tax=0.2)
discount_10_task14 = partial(apply_discount_task14, discount=0.1)
usd_to_uah_task14 = partial(convert_currency, rate=40)
fee_50 = partial(add_fee, fee=50)
prices_task14 = [100, 250, 400, 999]


def pipeline(data):
    return [usd_to_uah_task14(fee_50(tax_20(discount_10_task14(p)))) for p in data]


print(pipeline(prices_task14))


print("\n=== Завдання 15 — Пояснення ===")
def curry_add(a):
    return lambda b: a + b


add7 = curry_add(7)
print(add7(5))
print("curry_add(7) повертає функцію, add7 зберігає a=7 -> це closure (замикання).")


print("\n=== Завдання 16 — Типи ===")
double_partial = partial(multiply, 2)  # partial


def multiply_curried_task16(a):
    return lambda b: a * b  # currying


def add_task16(a, b):
    return a + b  # ні те ні інше


print(double_partial(9))
print(multiply_curried_task16(2)(9))
print(add_task16(2, 9))


print("\n=== Завдання 17 — Власний приклад ===")
def log_curried(level):
    return lambda message: f"[{level}] {message}"


error = log_curried("ERROR")
print(error("Crash"))
print("Чому: зручно задавати поведінку наперед і менше дублювання.")
