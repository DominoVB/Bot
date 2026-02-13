
import sys
# Initialize Pygame
pygame.init()
# Set up the game window
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Stickman Game")
# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
# Stickman class
class Stickman:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.width = 20
        self.height = 40
        self.color = BLACK
        self.velocity = 5
        self.is_jumping = False
        self.jump_count = 10
    def draw(self, screen):
        # Draw the stickman body
        pygame.draw.line(screen, self.color, (self.x, self.y), (self.x, self.y - self.height), 2)
        # Draw the stickman arms
        pygame.draw.line(screen, self.color, (self.x, self.y - self.height // 2), (self.x - 10, self.y - self.height // 2 + 10), 2)
        pygame.draw.line(screen, self.color, (self.x, self.y - self.height // 2), (self.x + 10, self.y - self.height // 2 + 10), 2)
        # Draw the stickman legs
        pygame.draw.line(screen, self.color, (self.x, self.y), (self.x - 10, self.y + 20), 2)
        pygame.draw.line(screen, self.color, (self.x, self.y), (self.x + 10, self.y + 20), 2)
    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.x -= self.velocity
        if keys[pygame.K_RIGHT]:
            self.x += self.velocity
        if not self.is_jumping:
            if keys[pygame.K_SPACE]:
                self.is_jumping = True
        else:
            if self.jump_count >= -10:
                neg = 1 if self.jump_count > 0 else -1
                self.y -= (self.jump_count ** 2) * 0.5 * neg
                self.jump_count -= 1
            else:
                self.is_jumping = False
                self.jump_count = 10
# Main game loop
def main():
    clock = pygame.time.Clock()
    stickman = Stickman()
    running = True
    while running:
        clock.tick(60)  # Limit to 60 frames per second
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        stickman.move()
        screen.fill(WHITE)  # Clear the screen
        stickman.draw(screen)  # Draw the stickman
        pygame.display.flip()  # Update the display
    pygame.quit()
    sys.exit()
if __name__ == "__main__":    main()
pygame .quit()
