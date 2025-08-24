#  Write a Python program that filters out even numbers using the filter() function.

numbers = [10, 15, 20, 25, 30, 35]
evens = list(filter(lambda x: x % 2 == 0, numbers))

print("Original list:", numbers)
print("Even numbers:", evens)
