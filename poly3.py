class Spacecraft():
    def __init__(self, name, fuel):
        self.name = name
        self.__fuel = fuel

    def travel(self):
        print(f"{self.name} is traveling!")

    def get_fuel(self):
        print("Fuel:", self.__fuel)

class CargoShip(Spacecraft):
    def __init__(self, name, fuel, cargo_weight):
        super().__init__(name, fuel)
        self.cw = cargo_weight

    def travel(self):
        print(f"{self.name} is weight of {self.cw} kg")

class ResearchShip(Spacecraft):
    def __init__(self, name, fuel, research_equipment):
        super().__init__(name, fuel)
        self.re = research_equipment

    def travel(self):
        print(f"{self.name} is using reserch equipment {self.re} ")

ships = [CargoShip("Cargo",10000, 50000),
        ResearchShip("Research ship", 8000, "ROVs")]
for ship in ships:
    ship.travel() 
    ship.get_fuel()