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

match operation:
    case "+":
        result = nums[0] + nums[1]
    case "-":
        result = nums[0] - nums[1]
    case "*":
        result = nums[0] * nums[1]
    case "/":
        if 0 in nums:
            print("Error in operation!!!")
            exit()
        else:
            result = nums[0] / nums[1]
    case _:
        print("Invalid operator")

print(f"Result: {result}")
