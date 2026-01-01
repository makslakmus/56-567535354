print("Введите последовательность чисел через пробел:")
numbers = list(map(int, input().split()))

# Множество для хранения уже встреченных чисел
seen = set()

print("\nРезультат:")
for num in numbers:
    if num in seen:
        print("YES")
    else:
        print("NO")
        seen.add(num)