def aritmetric(nums: list, operation: str) -> int:
    match operation:
        case "+":
            return nums[0] + nums[1]
        case "-":
            return nums[0] - nums[1]
        case "*":
            return nums[0] * nums[1]
        case "/":
            if 0 in nums:
                print("Error in operation!!!")
                return None
            else:
                return nums[0] / nums[1]
        case _:
            print("Invalid operator")
            return None