from Product import Product
class CartItem:
    
    def __init__(self, product: Product, quantity: int):
            
            self.product = product
            self.quantity = quantity
       
    @property     
    def product(self):
        return self._product
    
    @property    
    def quantity(self):
        return self._quantity
    
    @product.setter
    def product(self, product):
        if isinstance(product, Product):
            self._product = product
        else:
            raise ValueError('product is not the instance of type Product')
            
    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError('Value quantity cannot be lesser than 0')
        self._quantity = value
    
    # Magic methods
    def __str__(self):
        return f"{self.quantity} {self.product.name} @ ${self.product.price} each"
    
    # methods
    def total_price(self):
        return self.product.price * self.quantity