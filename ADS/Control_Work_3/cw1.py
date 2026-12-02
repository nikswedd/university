import random
import time


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def from_string(s):
    return trim([int(ch) for ch in reversed(s)])


def to_string(a):
    return ''.join(str(d) for d in reversed(a))


def generate(n):
    a = [random.randint(0, 9) for _ in range(n)]
    a[-1] = random.randint(1, 9)
    return a


def compare(a, b):
    if len(a) != len(b):
        return -1 if len(a) < len(b) else 1
    for i in range(len(a) - 1, -1, -1):
        if a[i] != b[i]:
            return -1 if a[i] < b[i] else 1
    return 0


def add(a, b):
    result = []
    carry = 0
    for i in range(max(len(a), len(b))):
        s = carry
        if i < len(a):
            s += a[i]
        if i < len(b):
            s += b[i]
        result.append(s % 10)
        carry = s // 10
    if carry:
        result.append(carry)
    return result


def sub(a, b):
    result = a[:]
    borrow = 0
    for i in range(len(result)):
        d = result[i] - borrow - (b[i] if i < len(b) else 0)
        if d < 0:
            d += 10
            borrow = 1
        else:
            borrow = 0
        result[i] = d
    return trim(result)


def fast_add(x, y, base):
    length = max(len(x), len(y)) + 1
    x = x + [0] * (length - len(x))
    y = y + [0] * (length - len(y))
    while any(y):
        s = [0] * length
        carry = [0] * length
        for i in range(length):
            value = x[i] + y[i]
            s[i] = value % base
            if i + 1 < length:
                carry[i + 1] = value // base
        x, y = s, carry
    return trim(x)


def mul_school(a, b):
    result = [0] * (len(a) + len(b))
    for i in range(len(a)):
        for j in range(len(b)):
            result[i + j] += a[i] * b[j]
    for i in range(len(result) - 1):
        result[i + 1] += result[i] // 10
        result[i] %= 10
    return trim(result)


def karatsuba(a, b):
    n = max(len(a), len(b))
    if n <= 32:
        return mul_school(a, b)
    a = a + [0] * (n - len(a))
    b = b + [0] * (n - len(b))
    k = n // 2
    a0, a1 = a[:k], a[k:]
    b0, b1 = b[:k], b[k:]
    z0 = karatsuba(a0, b0)
    z2 = karatsuba(a1, b1)
    z1 = karatsuba(trim(add(a0, a1)), trim(add(b0, b1)))
    z1 = sub(sub(z1, z0), z2)
    result = add(z0, [0] * k + z1)
    result = add(result, [0] * (2 * k) + z2)
    return trim(result)


def div_by_2(a):
    result = [0] * len(a)
    remainder = 0
    for i in range(len(a) - 1, -1, -1):
        current = remainder * 10 + a[i]
        result[i] = current // 2
        remainder = current % 2
    return trim(result)


def divide(a, b):
    low, high = [0], a[:]
    while compare(low, high) < 0:
        middle = div_by_2(add(add(low, high), [1]))
        if compare(mul_school(b, middle), a) <= 0:
            low = middle
        else:
            high = sub(middle, [1])
    product = mul_school(b, low)
    return low, sub(a, product)


def task():
    a, b = map(from_string, input().split())
    print('A =', to_string(a))
    print('B =', to_string(b))
    print('Сравнение =', compare(a, b))
    print('Сумма =', to_string(add(a, b)))

    if compare(a, b) >= 0:
        print('Разность A-B =', to_string(sub(a, b)))
    else:
        print('Разность A-B = -' + to_string(sub(b, a)))

    print('Быстрое сложение =', to_string(fast_add(a, b, 10)))
    print('Произведение =', to_string(mul_school(a, b)))

    start = time.perf_counter()
    result1 = mul_school(a, b)
    time1 = time.perf_counter() - start
    start = time.perf_counter()
    result2 = karatsuba(a, b)
    time2 = time.perf_counter() - start
    print('Карацуба совпадает =', result1 == result2)
    print('Время умножения столбиком =', round(time1, 6), 'с')
    print('Время Карацубы =', round(time2, 6), 'с')

    if all(d == 0 for d in b):
        print('Деление невозможно')
    else:
        quotient, remainder = divide(a, b)
        print('Частное =', to_string(quotient))
        print('Остаток =', to_string(remainder))

    binary_a, binary_b = input().split()
    x = trim([int(ch) for ch in reversed(binary_a)])
    y = trim([int(ch) for ch in reversed(binary_b)])
    print('Сумма двоичных чисел =', to_string(fast_add(x, y, 2)))


task()
