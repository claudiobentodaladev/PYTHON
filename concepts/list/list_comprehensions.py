numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]
print(squares)

evens = [number for number in numbers if number % 2 == 0]
print(evens)
