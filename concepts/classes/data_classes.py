from dataclasses import dataclass


@dataclass
class User:
    name: str
    age: int
    active: bool = True


user = User("Ana", 25)
print(user)
