numbers = [1, 2, 3, 4, 5]

doubled = list(map(lambda n: n * 2, numbers))
evens = list(filter(lambda n: n % 2 == 0, numbers))
ordered = sorted(numbers, reverse=True)

print(doubled)
print(evens)
print(ordered)
