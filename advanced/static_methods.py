class CustomClass:
    @staticmethod
    def is_valid_amount(amount: int):
        return amount > 0


# Call i as a static method
is_valid = CustomClass.is_valid_amount(5)
print("Static - Is valid amount:", is_valid)

# Call i as a class method
is_valid = CustomClass().is_valid_amount(5)
print("Class - Is valid amount:", is_valid)