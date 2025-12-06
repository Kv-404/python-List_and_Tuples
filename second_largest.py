nums = []

print("Enter 10 numbers:")
for i in range(10):
    n = int(input(f"Number {i+1}: "))
    nums.append(n)

unique_nums = list(set(nums))

if len(unique_nums) < 2:
    print("Second largest does not exist.")
else:
    unique_nums.sort()
    print("Second largest number is:", unique_nums[-2])
