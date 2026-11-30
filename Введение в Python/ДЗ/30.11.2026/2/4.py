number = input("Введите число: ")
result = ""

for i in number:
    if i != "3" and i != "6":
        result = result + i

print(result)