from SnakeEnv import SnakeEnv


class ParallelSnakeEnv:

    def __init__(self, num_envs=32, render_index=None):
        """
        num_envs: number of Snake environments

        render_index:
            None = render nothing
            0    = render environment 0
            5    = render environment 5
        """

        self.envs = []

        for i in range(num_envs):

            render = (i == render_index)

            self.envs.append(
                SnakeEnv(render_mode=render)
            )

    def reset(self):

        return [
            env.reset()
            for env in self.envs
        ]

    def step(self, actions):

        next_states = []
        rewards = []
        dones = []
        infos = []
        scores = []

        for env, action in zip(self.envs, actions):

            next_state, reward, done, info = env.step(action)

            # Save the score BEFORE resetting
            score = env.score

            if done:
                next_state = env.reset()

            next_states.append(next_state)
            rewards.append(reward)
            dones.append(done)
            infos.append(info)
            scores.append(score)

        return next_states, rewards, dones, scores, infos

    def render(self):

        for env in self.envs:
            env.render()