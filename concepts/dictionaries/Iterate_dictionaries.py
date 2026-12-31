user = {
    "name": "Ana",
    "age": 25,
    "active": True
}

for key in user:
    print(key)

for key, value in user.items():
    print(f"{key}: {value}")
