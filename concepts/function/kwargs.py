def show_details(**details):
    for key, value in details.items():
        print(key, value)

show_details(name="Ana", age=25, active=True)
