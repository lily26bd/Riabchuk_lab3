
# Рябчук Лілія
# Лабораторна робота №3
# Варіант 4, рівень 1

def reverse_numbers():
    number = int(input("Введіть число: "))

    if number == 0:
        return

    reverse_numbers()
    print(number)

print("Введіть числа. Для завершення введіть 0.")
reverse_numbers()
