
# Рябчук Лілія
# Лабораторна робота №3
# Варіант 4, рівень 2

def sort_tuples(numbers):
    n = len(numbers)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if numbers[j][1] > numbers[j + 1][1]:
                numbers[j], numbers[j + 1] = (
                    numbers[j + 1], numbers[j]
                )

    return numbers

data = [(1, 8), (2, 3), (4, 7), (5, 1), (6, 4)]

print("Початковий список:", data)
print("Відсортований список:", sort_tuples(data))
