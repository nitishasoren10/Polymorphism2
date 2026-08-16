class Shop:
    def __init__(self, shop_name, owner):
        self.sn = shop_name
        self.o = owner
        self.__revenue = 0

    def sell(self):
        print("Shop is selling")

    def add_revenue(self, amount):
        self.__revenue =+ amount

    def get_revenue(self):
        print("Revenue:", self.__revenue)

class ClothingShop(Shop):
    def __init__(self, shop_name, owner):
        super().__init__(shop_name, owner)

    def sell(self):
        print(f"{self.sn} is selling clothes")
        self.add_revenue(5000)

class FoodShop(Shop):
    def __init__(self, shop_name, owner):
        super().__init__(shop_name, owner)

    def sell(self):
        print(f"{self.sn} is selling food")
        self.add_revenue(3000)

class ElectronicsShop(Shop):
    def __init__(self, shop_name, owner):
        super().__init__(shop_name, owner)

    def sell(self):
        print(f"{self.sn} is selling electronics")
        self.add_revenue(10000)

s1 = ClothingShop("Apple Blossom", "Apple")
s2 = FoodShop("Cravings", "K")
s3 = ElectronicsShop("Tech world", "T.J")
shops = [s1, s2, s3]
for shop in shops:
    shop.sell()
    shop.get_revenue()