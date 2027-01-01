frontend = {"JavaScript", "TypeScript", "HTML"}
backend = {"Python", "JavaScript", "Go"}

print(frontend | backend)  # Union
print(frontend & backend)  # Intersection
print(frontend - backend)  # Difference
