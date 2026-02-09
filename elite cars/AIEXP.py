class TableDrivenVacuumAgent:
    def __init__(self):
        self.table = {
            ('A', 'Dirty'): 'Suck',
            ('A', 'Clean'): 'Right',
            ('B', 'Dirty'): 'Suck',
            ('B', 'Clean'): 'Left'
        }

    def perceive(self, location, status):
        return location, status

    def act(self, percept):
        return self.table.get(percept, "NoOp")


class SimpleReflexVacuumAgent:
    def perceive(self, location, status):
        return location, status

    def act(self, percept):
        location, status = percept
        if status == 'Dirty':
            return "Suck"
        elif location == 'A':
            return "Right"
        else:
            return "Left"


class ModelBasedReflexVacuumAgent:
    def __init__(self):
        self.model = {'A': 'Unknown', 'B': 'Unknown'}

    def perceive(self, location, status):
        self.model[location] = status
        return location, status

    def act(self, percept):
        location, status = percept
        if status == 'Dirty':
            return "Suck"
        elif location == 'A':
            return "Right"
        else:
            return "Left"


class VacuumEnvironment:
    def __init__(self, initial_states):
        self.locations = initial_states
        self.agent_location = 'A'

    def get_status(self):
        return self.locations[self.agent_location]

    def perform_action(self, action):
        if action == 'Suck':
            self.locations[self.agent_location] = 'Clean'
        elif action == 'Right':
            self.agent_location = 'B'
        elif action == 'Left':
            self.agent_location = 'A'

    def is_clean(self):
        return all(status == 'Clean' for status in self.locations.values())


if __name__ == "__main__":

    initial_states = {
        'A': input("Enter status of location A (Clean/Dirty): "),
        'B': input("Enter status of location B (Clean/Dirty): ")
    }

    # -------------------- TABLE AGENT -------------------
    environment = VacuumEnvironment(initial_states)
    table_agent = TableDrivenVacuumAgent()

    print("\nRunning Table-Driven Agent:")
    steps = 0
    while not environment.is_clean():
        location = environment.agent_location
        status = environment.get_status()
        percept = table_agent.perceive(location, status)
        action = table_agent.act(percept)
        steps += 1
        print(f"Step {steps}: At {location} ({status}), Action: {action}")
        environment.perform_action(action)
    print("Environment is clean.\n")

    # -------------------- SIMPLE REFLEX -------------------
    environment = VacuumEnvironment(initial_states)
    simple_agent = SimpleReflexVacuumAgent()

    print("Running Simple Reflex Agent:")
    while not environment.is_clean():
        location = environment.agent_location
        status = environment.get_status()
        percept = simple_agent.perceive(location, status)
        action = simple_agent.act(percept)
        environment.perform_action(action)
    print("Environment is clean.\n")

    # -------------------- MODEL BASED -------------------
    environment = VacuumEnvironment(initial_states)
    model_agent = ModelBasedReflexVacuumAgent()

    print("Running Model-Based Reflex Agent:")
    while not environment.is_clean():
        location = environment.agent_location
        status = environment.get_status()
        percept = model_agent.perceive(location, status)
        action = model_agent.act(percept)
        environment.perform_action(action)
    print("Environment is clean.")