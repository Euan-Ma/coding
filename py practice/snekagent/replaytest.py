from replay_buffer import ReplayBuffer
import numpy as np

buffer = ReplayBuffer()

for i in range(10):
    buffer.push(
        np.zeros(11),
        0,
        1.0,
        np.ones(11),
        False
    )

print(len(buffer))

batch = buffer.sample(4)

print(len(batch))