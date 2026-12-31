from aritmetric import aritmetric

nums = []

for i in range(2):
    nums.append(int(input(f"Number {i+1}: ")))

print(""" === Operator
addition: +
subtraction: -
multiplication: *
adivision: /
""")

operation = input("Operation: ")

result = aritmetric(nums=nums,operation=operation)

print(f"Result: {result}")
