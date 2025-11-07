from Product import Product
from CartItem import CartItem
from ShoppingCart import ShoppingCart
try:
    # Create products
    laptop = Product("Laptop", 10, 5)
    mouse = Product("Mouse", 20, 10)
    keyboard = Product("Keyboard", 30, 3)
    
    # Create cart
    cart = ShoppingCart()
    print(cart.add_item(laptop, 5))
    print(cart.add_item(mouse, 3))
    print(cart.add_item(keyboard, 1))
    
    # Test magic methods
    print(len(cart))  
    print(laptop in cart)  # Should print True
    print(cart.total())  # Should calculate correct total
    
    # Test iteration
    for item in cart:
        print(item)
    
    # # Test checkout
    print(cart.checkout())  # Should reduce stock and clear cart
    print(len(cart))  # Should print 0
    print(laptop.stock) 
except ValueError as e:
    print(f'This is the error: {e}')