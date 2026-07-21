import pygame
import random
import sys

# 1. Initialize Pygame Modules
pygame.init()

# 2. Game Grid Dimensions
BLOCK_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
SCREEN_WIDTH = GRID_WIDTH * BLOCK_SIZE    # 600 pixels
SCREEN_HEIGHT = GRID_HEIGHT * BLOCK_SIZE  # 400 pixels

# 3. Design Palette (RGB Colors)
COLOR_BG = (15, 23, 42)        # Deep slate blue
COLOR_SNAKE = (34, 197, 94)    # Emerald green
COLOR_FOOD = (239, 68, 68)     # Bright red
COLOR_SCORE = (241, 245, 249)  # Off-white

# 4. Initialize Screen and Core Engine Clock
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Classic Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)

def spawn_food(snake_body):
    """Generates a random position for food that doesn't overlap the snake."""
    while True:
        x = random.randint(0, GRID_WIDTH - 1) * BLOCK_SIZE
        y = random.randint(0, GRID_HEIGHT - 1) * BLOCK_SIZE
        if [x, y] not in snake_body:
            return [x, y]

def show_score(score):
    """Renders the current score to the screen."""
    score_surface = font.render(f"Score: {score}", True, COLOR_SCORE)
    screen.blit(score_surface, (10, 10))

def game_loop():
    # Snake Initial Configuration (Centered)
    snake_head = [GRID_WIDTH // 2 * BLOCK_SIZE, GRID_HEIGHT // 2 * BLOCK_SIZE]
    snake_body = [
        list(snake_head),
        [snake_head[0] - BLOCK_SIZE, snake_head[1]],
        [snake_head[0] - (2 * BLOCK_SIZE), snake_head[1]]
    ]
    
    # Movement State Vector: (dx, dy)
    direction = "RIGHT"
    change_to = direction
    
    # Game Parameters
    food_pos = spawn_food(snake_body)
    score = 0
    game_speed = 10  # Frames Per Second (Controls difficulty)

    while True:
        # --- PHASE 1: Handle User Input Events ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    change_to = "UP"
                elif event.key == pygame.K_DOWN:
                    change_to = "DOWN"
                elif event.key == pygame.K_LEFT:
                    change_to = "LEFT"
                elif event.key == pygame.K_RIGHT:
                    change_to = "RIGHT"

        # Anti-Reversal Logic: Prevent snake from running backward into itself
        if change_to == "UP" and direction != "DOWN":
            direction = "UP"
        if change_to == "DOWN" and direction != "UP":
            direction = "DOWN"
        if change_to == "LEFT" and direction != "RIGHT":
            direction = "LEFT"
        if change_to == "RIGHT" and direction != "LEFT":
            direction = "RIGHT"

        # --- PHASE 2: Update Game State Positions ---
        if direction == "UP":
            snake_head[1] -= BLOCK_SIZE
        elif direction == "DOWN":
            snake_head[1] += BLOCK_SIZE
        elif direction == "LEFT":
            snake_head[0] -= BLOCK_SIZE
        elif direction == "RIGHT":
            snake_head[0] += BLOCK_SIZE

        # Insert new head element into the body structure
        snake_body.insert(0, list(snake_head))

        # --- PHASE 3: Collision Mechanics & Rules ---
        # Rule A: Eating Food
        if snake_head == food_pos:
            score += 1
            food_pos = spawn_food(snake_body)
            # Gradually speed up the game as the score increases
            if score % 3 == 0:
                game_speed += 1 
        else:
            # If no food was eaten, trim the tail to simulate forward movement
            snake_body.pop()

        # Rule B: Out-of-Bounds Wall Collisions
        if (snake_head[0] < 0 or snake_head[0] >= SCREEN_WIDTH or
            snake_head[1] < 0 or snake_head[1] >= SCREEN_HEIGHT):
            break  # Break out of loop to trigger Game Over Screen

        # Rule C: Self-Cannibalism Collisions
        if snake_head in snake_body[1:]:
            break  # Break out of loop to trigger Game Over Screen

        # --- PHASE 4: Rendering Frame Drawing ---
        screen.fill(COLOR_BG)
        
        # Draw Snake Segments
        for segment in snake_body:
            pygame.draw.rect(screen, COLOR_SNAKE, pygame.Rect(segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE))
            
        # Draw Food Asset
        pygame.draw.rect(screen, COLOR_FOOD, pygame.Rect(food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE))
        
        # Draw HUD Element
        show_score(score)

        # Refresh Double-Buffered Screen & Regulate Tick Frame Rate
        pygame.display.flip()
        clock.tick(game_speed)

    # --- PHASE 5: Game Over Screen Execution ---
    show_game_over_screen(score)

def show_game_over_screen(final_score):
    """Renders a simple end-game state menu loop."""
    while True:
        screen.fill(COLOR_BG)
        
        msg_title = font.render("GAME OVER", True, COLOR_FOOD)
        msg_score = font.render(f"Final Score: {final_score}", True, COLOR_SCORE)
        msg_action = font.render("Press SPACE to Play Again or ESC to Quit", True, COLOR_SCORE)
        
        screen.blit(msg_title, (SCREEN_WIDTH // 2 - msg_title.get_width() // 2, 120))
        screen.blit(msg_score, (SCREEN_WIDTH // 2 - msg_score.get_width() // 2, 170))
        screen.blit(msg_action, (SCREEN_WIDTH // 2 - msg_action.get_width() // 2, 240))
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_loop()  # Restart game
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

if __name__ == "__main__":
    game_loop()