import pygame
import random
import numpy as np

# ==========================
# Constants
# ==========================

BLOCK_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20

SCREEN_WIDTH = GRID_WIDTH * BLOCK_SIZE
SCREEN_HEIGHT = GRID_HEIGHT * BLOCK_SIZE

COLOR_BG = (15, 23, 42)
COLOR_SNAKE = (34, 197, 94)
COLOR_FOOD = (239, 68, 68)
COLOR_SCORE = (241, 245, 249)


class SnakeEnv:

    def __init__(self, render_mode=True):

        self.game_speed = 4000

        self.render_mode = render_mode

        if render_mode:
            pygame.init()
            self.screen = pygame.display.set_mode(
                (SCREEN_WIDTH, SCREEN_HEIGHT)
            )
            pygame.display.set_caption("Snake AI")

            self.clock = pygame.time.Clock()
            self.font = pygame.font.SysFont("arial", 24)

        self.reset()

    # ==========================
    # Environment API
    # ==========================

    def reset(self):

        self.snake_head = [
            GRID_WIDTH // 2 * BLOCK_SIZE,
            GRID_HEIGHT // 2 * BLOCK_SIZE
        ]

        self.snake_body = [
            list(self.snake_head),
            [self.snake_head[0] - BLOCK_SIZE, self.snake_head[1]],
            [self.snake_head[0] - 2 * BLOCK_SIZE, self.snake_head[1]]
        ]

        self.direction = "RIGHT"

        self.score = 0
        self.game_speed = 1000
        self.done = False

        self.food_pos = self.spawn_food()

        return self.get_state()

    def step(self, action):
        """
        Actions

        0 = Straight
        1 = Turn Right
        2 = Turn Left
        """

        directions = ["UP", "RIGHT", "DOWN", "LEFT"]

        idx = directions.index(self.direction)

        if action == 0:
            new_direction = directions[idx]

        elif action == 1:
            new_direction = directions[(idx + 1) % 4]

        elif action == 2:
            new_direction = directions[(idx - 1) % 4]

        else:
            raise ValueError("Action must be 0, 1 or 2")

        self.direction = new_direction

        # ------------------------
        # Move Snake
        # ------------------------

        if self.direction == "UP":
            self.snake_head[1] -= BLOCK_SIZE

        elif self.direction == "DOWN":
            self.snake_head[1] += BLOCK_SIZE

        elif self.direction == "LEFT":
            self.snake_head[0] -= BLOCK_SIZE

        elif self.direction == "RIGHT":
            self.snake_head[0] += BLOCK_SIZE

        self.snake_body.insert(0, list(self.snake_head))

        reward = -0.02

        # ------------------------
        # Food
        # ------------------------

        if self.snake_head == self.food_pos:

            self.score += 1
            reward = 10

            self.food_pos = self.spawn_food()

            if self.score % 3 == 0:
                self.game_speed += 1

        else:
            self.snake_body.pop()

        # ------------------------
        # Wall Collision
        # ------------------------

        if (
            self.snake_head[0] < 0 or
            self.snake_head[0] >= SCREEN_WIDTH or
            self.snake_head[1] < 0 or
            self.snake_head[1] >= SCREEN_HEIGHT
        ):
            self.done = True
            reward = -30

        # ------------------------
        # Self Collision
        # ------------------------

        elif self.snake_head in self.snake_body[1:]:
            self.done = True
            reward = -30

        return self.get_state(), reward, self.done, {}

    # ==========================
    # Helper Methods
    # ==========================

    def spawn_food(self):

        while True:

            x = random.randint(0, GRID_WIDTH - 1) * BLOCK_SIZE
            y = random.randint(0, GRID_HEIGHT - 1) * BLOCK_SIZE

            if [x, y] not in self.snake_body:
                return [x, y]
    
    def is_collision(self, point):
        x, y = point

        # Wall collision
        if (
            x < 0 or
            x >= SCREEN_WIDTH or
            y < 0 or
            y >= SCREEN_HEIGHT
        ):
            return True

        # Snake collision
        if point in self.snake_body[1:]:
            return True

        return False

    def get_state(self):

        head = self.snake_head

        point_left = [head[0] - BLOCK_SIZE, head[1]]
        point_right = [head[0] + BLOCK_SIZE, head[1]]
        point_up = [head[0], head[1] - BLOCK_SIZE]
        point_down = [head[0], head[1] + BLOCK_SIZE]

        dir_up = self.direction == "UP"
        dir_down = self.direction == "DOWN"
        dir_left = self.direction == "LEFT"
        dir_right = self.direction == "RIGHT"

        # Danger straight
        danger_straight = (
            (dir_up and self.is_collision(point_up)) or
            (dir_down and self.is_collision(point_down)) or
            (dir_left and self.is_collision(point_left)) or
            (dir_right and self.is_collision(point_right))
        )

        # Danger right
        danger_right = (
            (dir_up and self.is_collision(point_right)) or
            (dir_down and self.is_collision(point_left)) or
            (dir_left and self.is_collision(point_up)) or
            (dir_right and self.is_collision(point_down))
        )

        # Danger left
        danger_left = (
            (dir_up and self.is_collision(point_left)) or
            (dir_down and self.is_collision(point_right)) or
            (dir_left and self.is_collision(point_down)) or
            (dir_right and self.is_collision(point_up))
        )

        state = np.array([

            # Danger
            danger_straight,
            danger_right,
            danger_left,

            # Direction
            dir_up,
            dir_right,
            dir_down,
            dir_left,

            # Food location
            self.food_pos[0] < head[0],   # food left
            self.food_pos[0] > head[0],   # food right
            self.food_pos[1] < head[1],   # food up
            self.food_pos[1] > head[1],   # food down

        ], dtype=np.float32)

        return state

    def render(self):

        if not self.render_mode:
            return

        self.screen.fill(COLOR_BG)

        # Snake
        for segment in self.snake_body:

            pygame.draw.rect(
                self.screen,
                COLOR_SNAKE,
                pygame.Rect(
                    segment[0],
                    segment[1],
                    BLOCK_SIZE,
                    BLOCK_SIZE
                )
            )

        # Food
        pygame.draw.rect(
            self.screen,
            COLOR_FOOD,
            pygame.Rect(
                self.food_pos[0],
                self.food_pos[1],
                BLOCK_SIZE,
                BLOCK_SIZE
            )
        )

        # Score
        score_surface = self.font.render(
            f"Score: {self.score}",
            True,
            COLOR_SCORE
        )

        self.screen.blit(score_surface, (10, 10))

        pygame.display.flip()

        self.clock.tick(self.game_speed)


# =====================================================
# Test the environment manually
# =====================================================

if __name__ == "__main__":

    env = SnakeEnv(render_mode=True)

    state = env.reset()

    done = False

    action = 0

    game_over_printed = False

    while True:
        action = 0

        # Handle events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    action = 2          # Turn Left

                elif event.key == pygame.K_RIGHT:
                    action = 1          # Turn Right

                elif event.key == pygame.K_SPACE:
                    action = 0          # Straight

                elif event.key == pygame.K_r and done:
                    state = env.reset()
                    done = False
                    game_over_printed = False

        if not done:
            state, reward, done, _ = env.step(action)

            if done:
                game_over_printed = False

        env.render()

        if done and not game_over_printed:
            print("Game Over! Press R to restart.")
            game_over_printed = True