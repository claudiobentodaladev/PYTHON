user = {
    "name": "Ana",
    "age": 25,
    "active": True
}

print(user.get("email"))
print(user.get("email", "Not provided"))

print(user)

user["email"] = "ana@example.com"
user["age"] = 26

print(user)

user.pop("active")
del user["email"]

print(user)
