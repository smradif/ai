from visitor import Book, Electronics, TaxCalculatorVisitor, ShippingCalculatorVisitor

def handle_tax():
    book = Book(title="Harry Potter", price=15)
    electronics = Electronics(name="Keyboard", price=25, weight=1.2)
    tax_calculator = TaxCalculatorVisitor()
    book.accept(tax_calculator)
    electronics.accept(tax_calculator)
    print(f"Tax: {tax_calculator.get_total_tax()}" )
    
def handle_shipping():
    book = Book(title="Harry Potter", price=15)
    electronics = Electronics(name="Keyboard", price=25, weight=1.2)
    shipping_calculator = ShippingCalculatorVisitor()
    book.accept(shipping_calculator)
    electronics.accept(shipping_calculator)
    print(f"Shipping: {shipping_calculator.get_total_shipping()}" )
    
    
if __name__ == "__main__":
    print("Calcualte tax")
    handle_tax()
    
    print("----------------")
    print("Shipping cost")
    handle_shipping()