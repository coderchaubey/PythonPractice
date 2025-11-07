from CartItem import CartItem
class ShoppingCart:
    
    def __init__(self):
        self.items = [] #For list of cartItems
    
    # Magic methods
    def __len__(self):
        sum = 0
        for items in self.items:
            print(items)
            sum += items.quantity
        return sum
    
    def __iter__(self):
        return iter(self.items)
    
    def __contains__(self, key):
            for items in self.items:
                if items.product == key:
                    return True
            return False
    
    
    # methods
    def add_item(self, product, quantity):
        for items in self.items:
            if product == items.product:
                items.quantity += quantity
                return f'Quantity increased to {items.quantity} for product {items.product.name} already present'
        self.items.append(CartItem(product, quantity))
        return f"Product {product.name} added successfully"
    
    def remove_item(self, product):
        if product in self.items:
            self.items.remove(product)
            return f'Product {product.name} removed successfully!'
        else:
            return f'Product with name: {product.name} is not available'
            
    def total(self):
        sum = 0
        for items in self.items:
            sum += items.product.price * items.quantity
        return sum
        
    def checkout(self):
        for items in self.items:
            items.product.reduce_stock(items.quantity)
        
        self.items = []
        return "You order has been placed! Thank you for shopping with us."