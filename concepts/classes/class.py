class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def introduce(self):
        return f"I am {self.name}"


user = User("Cláudio", "claudio@example.com")

print(user.name)
print(user.introduce())
