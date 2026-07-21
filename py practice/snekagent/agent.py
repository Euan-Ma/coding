import torch.nn as nn
import torch.optim as optim
import random
import numpy as np
import torch

from model import DQN
from replay_buffer import ReplayBuffer



class Agent:

    def __init__(self):

        # Neural network
        self.model = DQN()

        # Experience replay
        self.memory = ReplayBuffer()

        # Exploration rate
        self.epsilon = 1.0

        # Smallest exploration rate
        self.epsilon_min = 0.001

        # How quickly exploration decreases
        self.epsilon_decay = 0.995

        self.gamma = 0.99          # Discount factor
        self.batch_size = 64

        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=0.001
        )

        self.loss_fn = nn.MSELoss()

        self.total_steps = 0
        self.total_training_time = 0.0

    def choose_action(self, state):
        """
        Epsilon-greedy action selection.

        Returns:
            0 = Straight
            1 = Right
            2 = Left
        """

        # Explore
        if random.random() < self.epsilon:
            return random.randint(0, 2)

        # Exploit
        state = torch.tensor(
            state,
            dtype=torch.float32
        )

        with torch.no_grad():
            q_values = self.model(state)

        return torch.argmax(q_values).item()

    # def remember(self, state, action, reward, next_state, done):

    #     self.memory.push(
    #         state,
    #         action,
    #         reward,
    #         next_state,
    #         done
    #     )

    #     return self.learn()

    def decay_epsilon(self):

        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay

            if self.epsilon < self.epsilon_min:
                self.epsilon = self.epsilon_min
    def learn(self):

        # Wait until we have enough experiences
        if len(self.memory) < self.batch_size:
            return

        # ----------------------------
        # Sample a random batch
        # ----------------------------

        batch = self.memory.sample(self.batch_size)

        states, actions, rewards, next_states, dones = zip(*batch)

        states = torch.from_numpy(np.array(states, dtype=np.float32))
        actions = torch.tensor(actions, dtype=torch.long)
        rewards = torch.tensor(rewards, dtype=torch.float32)
        next_states = torch.from_numpy(np.array(next_states, dtype=np.float32))
        dones = torch.tensor(dones, dtype=torch.float32)

        # ----------------------------
        # Current Q-values
        # ----------------------------

        current_q = self.model(states)

        current_q = current_q.gather(
            1,
            actions.unsqueeze(1)
        ).squeeze()

        # ----------------------------
        # Target Q-values
        # ----------------------------

        with torch.no_grad():

            next_q = self.model(next_states)

            max_next_q = next_q.max(dim=1)[0]

            target_q = rewards + (1 - dones) * self.gamma * max_next_q

        # ----------------------------
        # Backpropagation
        # ----------------------------

        loss = self.loss_fn(current_q, target_q)

        self.optimizer.zero_grad()

        loss.backward()

        self.optimizer.step()

        if len(self.memory) < self.batch_size:
            return None
        else:
            return loss.item()

    def save(self, filename, episode=0, best_score=0):
        checkpoint = {
            "model_state_dict": self.model.state_dict(),
            "optimizer_state_dict": self.optimizer.state_dict(),

            "epsilon": self.epsilon,

            "episode": episode,

            "best_score": best_score,

            "total_steps": self.total_steps,

            "total_training_time": self.total_training_time,
        }

        torch.save(checkpoint, filename)


    def load(self, filename):
        checkpoint = torch.load(filename)

        self.model.load_state_dict(checkpoint["model_state_dict"])
        self.optimizer.load_state_dict(checkpoint["optimizer_state_dict"])

        self.epsilon = checkpoint["epsilon"]

        self.total_steps = checkpoint.get("total_steps", 0)

        self.total_training_time = checkpoint.get(
            "total_training_time",
            0.0
        )

        episode = checkpoint.get("episode", 0)
        best_score = checkpoint.get("best_score", 0)

        return episode, best_score