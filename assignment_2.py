class VendingItem:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def purchase(self, amount_paid):
        if self.stock <= 0:
            print("Error: Out of stock.")
        elif amount_paid < self.price:
            print("Error: Insufficient funds.")
        else:
            self.stock -= 1
            print(f"Dispensing {self.name}.")


item1 = VendingItem("Soda", 1.50, 2)
item2 = VendingItem("Chips", 2.00, 1)

item1.purchase(1.00)
item1.purchase(2.00)

item2.purchase(1.00)
item2.purchase(2.00)
