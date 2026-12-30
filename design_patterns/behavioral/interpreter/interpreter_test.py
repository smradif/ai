from interpreter import NumberExpression, AdditionExpression, MultiplicationExpression

def handle_addion_expression():
    left = NumberExpression(5)
    right = NumberExpression(6)
    add_expression = AdditionExpression(left=left, right=right)
    result = add_expression.interpret()
    print(f"Additional expression result is: {result}")
    
def handle_multiplication_expression():
    left = NumberExpression(5)
    right = NumberExpression(6)
    add_expression = MultiplicationExpression(left=left, right=right)
    result = add_expression.interpret()
    print(f"Multiplication expression result is: {result}")
    
    
if __name__ == "__main__":
    handle_addion_expression()
    handle_multiplication_expression()