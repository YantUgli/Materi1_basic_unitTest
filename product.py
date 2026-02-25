class Product:
    def __init__(self, name, price, qty= 0):
        if not isinstance(name, str):
            raise ValueError('Name must be a string')
        
        if not isinstance(price, (int,float)) or price < 0:
                raise ValueError('price must be a non-negative number')
        
        if not isinstance(qty, int) or qty < 0:
                raise ValueError('qty must be a non-negative number')
        
        self.name = name
        self.price = price
        self.qty = qty
        self.description = ''


    def apply_discount(self, discount):
        if not isinstance(discount, (int,float)) or discount < 0 or discount > 100:
                raise ValueError('discount must be a non-negative number')
        
        self.price -= self.price * (discount/100)

    def update_description(self, description):
        if not isinstance(description, str):
            raise ValueError('Description must be a string')
        
        if len(description) > 300:
            raise ValueError('Description must be 300 character or less')
        
        self.description = description

    def increase_qty(self, amount):
        if not isinstance(amount, int) or amount <= 0:
                raise ValueError('amount must be positif integer')
        
        self.qty += amount

    def decrease_qty(self, amount):
        if not isinstance(amount, int) or amount <= 0:
                raise ValueError('amount must be positif integer')
        
        if self.qty < amount:
            raise ValueError('amount is greater than the current quantity')
        
        self.qty -= amount

            