#  Practical Example 2: Write a Python program to find the length of each string in List1.


list1 = []

for i in range(1, 6):
    fruit = input("Enter the fruit name = ")
    list1.append(fruit)

print("\nLengths of each string in the list:")
for item in list1:
    print(f"{item} ===> {len(item)}")
