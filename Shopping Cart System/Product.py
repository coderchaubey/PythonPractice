class Product:
    
    def __init__(self, name: str, price: int, stock: int):
        
        if isinstance(name, str):
            self.name = name
        else:
            raise ValueError('Name should be a string!')
        self.price = price
        self.stock = stock
        
    @property
    def price(self):
        return self._price
        
    @property
    def stock(self):
        return self._stock
    
    @price.setter
    def price(self, price):
        if price < 0:
            raise ValueError("Price cannot be lesser than 0!")
        self._price = price
    
    @stock.setter
    def stock(self, stock):
        if stock < 0:
            raise ValueError("Stock cannot be lesser than 0!")
        self._stock = stock
    
    # Magic methods
    def __str__(self):
        return f"Product (name={self.name}, price={self.price}, stock={self.stock})"
    
    def __repr__(self):
        return f"Product (name={self.name}, price={self.price}, stock={self.stock})"
    
    def __eq__(self, other):
        if isinstance(other, Product):
            return self.name.lower() == other.name.lower()
        else:
            raise ValueError('Equality works when both quantities have same instance')

            
    # Methods:
    def reduce_stock(self, quantity):
        res = self.stock - quantity
        if res < 0:
            raise ValueError('Not enough stock!')
        self.stock = res
        print(f"Current available stock for {self.name} is: {self.stock}")