def check_age(age):
    try:
        age = int(age)

        if age < 0:
            raise ValueError("age cannot be negative")
        if age % 2 == 0:
            print(f"The age {age} is even.")
        else:
            print(f"The age {age} is odd") 
    except ValueError as e:
        print(f"Invalid age entered: {age}")
user_input = int(input("Please enter your age here: "))
check_age(user_input)

