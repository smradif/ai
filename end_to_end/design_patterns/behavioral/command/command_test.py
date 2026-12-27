from command import Cart, CartManager, AddItemCommand

def handle_shopping_cart():
    cart = Cart()
    manager = CartManager()
    
    command1 = AddItemCommand(cart=cart, item="Keyboard")
    command2 = AddItemCommand(cart=cart, item="Mouse")
    
    manager.invoke(command=command1)
    manager.invoke(command=command2)
    
    manager.undo_last()
    manager.undo_last()
    manager.undo_last()
    
    
if __name__ == "__main__":
    handle_shopping_cart()