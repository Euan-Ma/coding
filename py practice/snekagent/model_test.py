import torch
from model import DQN

model = DQN()

state1 = torch.zeros(11)
state2 = torch.ones(11)

print(model(state1))
print(model(state2))