from collections import deque
import os
import time

from parallel_env import ParallelSnakeEnv
from agent import Agent

# =====================================================
# Settings
# =====================================================

EPISODES = 100000
NUM_ENVS = 4          # Increase later (8,16,32...)

# =====================================================
# Helper
# =====================================================

def format_time(seconds):

    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


# =====================================================
# Create environments
# =====================================================

envs = ParallelSnakeEnv(
    num_envs=NUM_ENVS,
    render_index=0       # Only environment 0 is rendered
)

agent = Agent()

recent_scores = deque(maxlen=100)

best_score = 0
episodes_completed = 0

start_time = time.time()

# =====================================================
# Load checkpoint
# =====================================================

if os.path.exists("checkpoint.pth"):

    print("Loading checkpoint...")

    episodes_completed, best_score = agent.load(
        "checkpoint.pth"
    )

    print(
        f"Resuming from episode {episodes_completed}"
    )

# =====================================================
# Reset all environments
# =====================================================

states = envs.reset()

# =====================================================
# Training Loop
# =====================================================

while episodes_completed < EPISODES:

    # ---------------------------------------
    # Choose one action for every environment
    # ---------------------------------------

    actions = [
        agent.choose_action(state)
        for state in states
    ]

    # ---------------------------------------
    # Step all environments
    # ---------------------------------------

    next_states, rewards, dones, scores, infos = envs.step(actions)

    loss = None

# ---------------------------------------
# Store all experiences
# ---------------------------------------

    for i in range(NUM_ENVS):

        agent.memory.push(
            states[i],
            actions[i],
            rewards[i],
            next_states[i],
            dones[i]
        )

        states[i] = next_states[i]

        agent.total_steps += 1

    # ---------------------------------------
    # Learn
    # ---------------------------------------

    loss = None

    for _ in range(4):

        value = agent.learn()

        if value is not None:
            loss = value

    # ---------------------------------------
    # Handle finished episodes
    # ---------------------------------------

    for i in range(NUM_ENVS):

        if dones[i]:

            episodes_completed += 1

            score = scores[i]

            recent_scores.append(score)

            avg_score = sum(recent_scores) / len(recent_scores)

            if score > best_score:

                best_score = score

                agent.save(
                    "best_model.pth",
                    episode=episodes_completed,
                    best_score=best_score
                )

            if episodes_completed % 100 == 0:

                agent.save(
                    "checkpoint.pth",
                    episode=episodes_completed,
                    best_score=best_score
                )

            elapsed = time.time() - start_time

            agent.total_training_time += elapsed

            sps = (
                agent.total_steps /
                max(agent.total_training_time, 1e-6)
            )

            print(
                f"Episode {episodes_completed:5d} | "
                f"Env {i:2d} | "
                f"Score {score:2d} | "
                f"Best {best_score:2d} | "
                f"Avg100 {avg_score:5.2f} | "
                f"TotalSteps {agent.total_steps:8d} | "
                f"SPS {sps:7.1f} | "
                f"TrainTime {format_time(agent.total_training_time)} | "
                f"Eps {agent.epsilon:.3f} | "
                f"Memory {len(agent.memory):6d} | "
                f"Loss {'N/A' if loss is None else f'{loss:.5f}'}"
            )

            start_time = time.time()

            agent.decay_epsilon()

    # ---------------------------------------
    # Render one environment
    # ---------------------------------------

    envs.render()

print("Training finished.")

