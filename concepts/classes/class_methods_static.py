class User:
    count = 0

    def __init__(self, name: str):
        self.name = name
        User.count += 1

    @classmethod
    def total_users(cls):
        return cls.count

    @staticmethod
    def is_valid_name(name):
        return bool(name.strip())
