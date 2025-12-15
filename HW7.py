#TASK 1
# n = int(input("Введите положительное число: "))
# if n > 0:
#     for i in range(1, n + 1):
#         print(''.join(map(str, range(1, i + 1))))
# else:
#     print("Пожалуйста, введите положительное число!")


#TASK 2

n = int(input("Введите размер таблицы (n): "))
print("    ", end="")
for j in range(1, n + 1):
    print(f"{j:2}", end="  ")
print("\n" + "-" * (n * 4 + 4))
for i in range(1, n + 1):
    print(f"{i:2} |", end="")
    for j in range(1, n + 1):
        print(f"{i * j:2}", end="  ")
    print()
