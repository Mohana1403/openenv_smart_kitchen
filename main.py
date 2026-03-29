from smart_kitchen_env import SmartKitchenEnv
import random

env = SmartKitchenEnv()
state = env.reset()

for step in range(20):
    action = random.randint(0, 3)

    next_state, reward, done, _ = env.step(action)

    print(f"Step: {step}")
    print("State:", next_state)
    print("Reward:", reward)
    print("-------------------")

    if done:
        print(" Episode ended due to danger!")
        break
