
# Рябчук Лілія
# Лабораторна робота №3
# Варіант 4, рівень 3

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def prime_sums(n, start=2, parts=None):
    if parts is None:
        parts = []

    if n == 0:
        print(" + ".join(map(str, parts)))
        return

    for i in range(start, n + 1):
        if is_prime(i):
            prime_sums(n - i, i, parts + [i])


number = int(input("Введіть число від 2 до 20: "))

if 2 <= number <= 20:
    print("Варіанти розкладання:")
    prime_sums(number)
else:
    print("Некоректне число.")
