t = (10, 20, 30, 40, 50, 60)

value = int(input("Enter value to find: "))

if value in t:
    print("Index:", t.index(value))
else:
    print("Value not present in tuple.")
