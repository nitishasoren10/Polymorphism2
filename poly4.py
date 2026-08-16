class Agent():
    def __init__(self, name, agent_ID, salary):
        self.name = name
        self.id = agent_ID
        self.__s = salary

    def get_salary(self):
        print("Salary:", self.__s)

class FieldAgent(Agent):
    def mission(self):
        print(f"{self.name} completing a feild mission")

class CyberAgent(Agent):
    def mission(self):
        print(f"{self.name} hacking into the system")

agents = [FieldAgent("J", "FX101", 50000),
        CyberAgent("Sun", "CD023", 60000)]
for agent in agents:
    agent.mission()
    agent.get_salary()