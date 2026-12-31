def validate(data, *validators):
    for validator in validators:
        if not validator(data):
            return False
    return True

is_not_empty = lambda x: bool(x)
is_alpha = lambda x: x.isalpha()

data = "Hello"
is_valid = validate(data, is_not_empty, is_alpha)
print(f"Is valid, {is_valid}")

numbers = [1,2,3,4,5,6]
even_numbers = filter(lambda x: x %2 == 0, numbers)
print("Even numers: ", list(even_numbers))