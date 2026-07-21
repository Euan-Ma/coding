import numpy as np
from agent import Agent

agent = Agent()

# Turn off exploration
agent.epsilon = 0.0

state = np.zeros(11, dtype=np.float32)

for i in range(10):
    print(agent.choose_action(state))