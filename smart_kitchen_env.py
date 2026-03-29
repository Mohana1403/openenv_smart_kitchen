import random

class SmartKitchenEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.temperature = random.randint(25, 35)
        self.gas = random.randint(0, 2)
        self.smoke = random.randint(0, 2)
        self.stove_on = random.choice([0, 1])
        self.done = False
        return self.state()

    def state(self):
        return {
            "temperature": self.temperature,
            "gas": self.gas,
            "smoke": self.smoke,
            "stove_on": self.stove_on
        }

    def step(self, action):
        reward = 0
        info = {}

        self.temperature += random.randint(-1, 3)
        self.gas += random.randint(0, 2)
        self.smoke += random.randint(0, 2)

        self.temperature = max(20, min(self.temperature, 120))
        self.gas = max(0, min(self.gas, 10))
        self.smoke = max(0, min(self.smoke, 10))

        danger = (self.temperature > 80 or self.gas > 6 or self.smoke > 6)

        if action == 1:
            self.stove_on = 0
            reward += 5
        elif action == 2:
            if danger:
                reward += 10
            else:
                reward -= 2
        elif action == 3:
            self.gas = max(0, self.gas - 3)
            self.smoke = max(0, self.smoke - 3)
            reward += 3
        elif action == 0:
            reward += 1

        if danger:
            if action == 0:
                reward -= 20
            elif action in [1, 2, 3]:
                reward += 5

        if self.temperature > 100 or self.gas > 9:
            self.done = True
            reward -= 50

        return self.state(), reward, self.done, info
