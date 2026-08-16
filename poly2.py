class SmartHome():
    def __init__(self, name):
        self.name = name

class Light(SmartHome):
    def __init__(self, name):
        super().__init__(name)

    def turn_on(self):
        print(f"{self.name} Light turned on!")

class Speaker(SmartHome):
    def __init__(self, name):
        super().__init__(name)

    def turn_on(self):
        print(f"{self.name} Speaker started!")

class SecurityCamera(SmartHome):
    def __init__(self, name):
        super().__init__(name)

    def turn_on(self):
        print(f"{self.name} Camera recording!")

l = Light("abc")
s = Speaker("def")
c = SecurityCamera("jj")

devices = [l, s, c]
for x in devices:
    x.turn_on()