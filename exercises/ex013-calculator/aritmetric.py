def aritmetric(nums: list, operation: str) -> int:
    try:
        match operation:
            case "+":
                return nums[0] + nums[1]
            case "-":
                return nums[0] - nums[1]
            case "*":
                return nums[0] * nums[1]
            case "/":
                return nums[0] / nums[1]
            case _:
                print("Invalid operator")
                return None
    except ZeroDivisionError:
        print("Error in operation!!!")
    except KeyboardInterrupt:
        print("\nKeyboard intorruption.")
