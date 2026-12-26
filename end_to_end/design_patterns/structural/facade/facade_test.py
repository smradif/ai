from facade import OrderFacade

def test_facade_pattern():
    facade = OrderFacade()
    result = facade.place_order(user_id="1", product_id="2", amount=30.5)
    print(f"Order completed: {result}")
    
    
if __name__ == "__main__":
    test_facade_pattern()