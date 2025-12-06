items = input("Enter items separated by space: ").split()

count_dict = {}

for item in items:
    if item in count_dict:
        count_dict[item] += 1
    else:
        count_dict[item] = 1

print("Item counts:")
for key, value in count_dict.items():
    print(key, ":", value)
