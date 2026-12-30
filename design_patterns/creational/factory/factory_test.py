import traceback
from factory import CompanyFactory

def factory_test():
    try:
        print(CompanyFactory().get_company("MSFT").print_name())
        print(CompanyFactory().get_company("APPL").print_name())
        print(CompanyFactory().get_company("GOOG").print_name())
    except ValueError as ve:
        print(f"Error:", ve)
        print("Full details:\n", traceback.format_exc())

factory_test()