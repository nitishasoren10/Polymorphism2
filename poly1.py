class Character():
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        print(f"{self.name} attack!")

class warrior(Character):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health)
        self.ap = attack_power

    def attack(self):
        print(f"{self.name} warrior attack!"
            f"Damage {self.ap}")

class Mage(Character):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health)
        self.ap = attack_power

    def attack(self):
        print(f"{self.name} Mage attack!"
            f"Damage {self.ap}")

class Archer(Character):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health)
        self.ap = attack_power

    def attack(self):
        print(f"{self.name} archer attack!"
            f"Damage {self.ap}")

w = warrior("Jay", 250, 100)
m = Mage("Apple", 200, 80)
a = Archer("K", 220, 90)

characters = [w, m, a]
for c in characters:
    c.attack()