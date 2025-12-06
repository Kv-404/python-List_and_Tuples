list1 = list(map(int, input("Enter elements of first list separated by spaces: ").split()))
list2 = list(map(int, input("Enter elements of second list separated by spaces: ").split()))

merged_list = list1 + list2
merged_list.sort()

print("Merged and sorted list:", merged_list)
