import pygame
import random
from .sprites import Bat, Ball, Bricks
from .constant import WIDTH, HEIGHT, FPS, BLACK, WHITE, PURPLE, YELLOW, paddle_width, paddle_height, brick_width, brick_height, gap_x, gap_y, wall_width

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Breakout Game")
        self.clock = pygame.time.Clock()

# Stats
        self.running = True
        self.lives = 3
        self.score = 0

# Bricks
        self.bat = Bat(300, 550, 100, 10, YELLOW)
        self.ball = Ball(WIDTH//2, HEIGHT - 60, 10, WHITE)
        self.bricks = []
        self.create_bricks()

    def create_bricks(self):
        rows, cols = 8, 12
        brick_w, brick_h = brick_width, brick_height
        for r in range(rows):
            for c in range(cols):
                color = PURPLE if r % 2 == 0 else YELLOW
                hits = 1 if color == PURPLE else 2
                x = 10 + c * (brick_w + 10)
                y = 50 + r * (brick_h + 5)
                self.bricks.append(Bricks(x, y, brick_w, brick_h, color, None, hits, hits * 10))

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            if not self.running:
                break
            self.draw()
        pygame.quit()

# Events
    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.running = False

# Keys
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.bat.move(-6)
        if keys[pygame.K_RIGHT]:
            self.bat.move(6)

    def update(self):
        self.ball.update()

# Ball
        if self.ball.rect.colliderect(self.bat.rect) and self.ball.dy > 0:
            self.ball.dy *= -1
            hit_pos = (self.ball.rect.centerx - self.bat.rect.centerx) / (self.bat.rect.width / 2)
            self.ball.dx = hit_pos * 8

# Collisions with bricks
        for brick in self.bricks[:]:
            if self.ball.rect.colliderect(brick.rect):
                # Determine which side was hit
                if abs(self.ball.rect.bottom - brick.rect.top) < 10 and self.ball.dy > 0:
                    self.ball.dy *= -1  # Hit from below
                elif abs(self.ball.rect.top - brick.rect.bottom) < 10 and self.ball.dy < 0:
                    self.ball.dy *= -1  # Hit from above
                elif abs(self.ball.rect.right - brick.rect.left) < 10 and self.ball.dx > 0:
                    self.ball.dx *= -1  # Hit from left
                elif abs(self.ball.rect.left - brick.rect.right) < 10 and self.ball.dx < 0:
                    self.ball.dx *= -1  # Hit from right
                
                # brick hit
                if brick.hit():
                    self.score += brick.points
                    self.bricks.remove(brick)
                break

# Checks win condition (all bricks destroyed)
        if len(self.bricks) == 0:
            self.show_win_screen()
            return

# Or Ball fell below screen
        if self.ball.rect.bottom >= HEIGHT:
            self.lives -= 1
            if self.lives <= 0:
                self.defeat_screen()
                self.running = False
            else:
                # reset ball position
                self.ball.rect.x, self.ball.rect.y = WIDTH//2, HEIGHT - 60
                self.ball.dx, self.ball.dy = random.choice([-4, 4]), -4

#Drawing everything
    def draw(self):
        self.screen.fill(BLACK)
        self.bat.draw(self.screen)
        self.ball.draw(self.screen)
        for brick in self.bricks:
            brick.draw(self.screen)

        font = pygame.font.SysFont("Arial", 24)
        text = font.render(f"Score: {self.score}   Lives: {self.lives}", True, WHITE)
        self.screen.blit(text, (20, 10))
        pygame.display.flip()

    def show_win_screen(self):
        self.screen.fill(BLACK)
        font_large = pygame.font.SysFont("Arial", 64)
        font_small = pygame.font.SysFont("Arial", 36)
        
        win_text = font_large.render("YOU WON!!!", True, WHITE)
        score_text = font_small.render(f"Final Score: {self.score}", True, WHITE)
        
        self.screen.blit(win_text, (WIDTH//2 - win_text.get_width()//2, HEIGHT//2 - 50))
        self.screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 + 30))
        pygame.display.flip()
        
        pygame.time.wait(5000)
        self.running = False

    def defeat_screen(self):
        self.screen.fill(BLACK)
        font_large = pygame.font.SysFont("Arial", 64)
        font_small = pygame.font.SysFont("Arial", 36)
        
        defeat_text = font_large.render("DEFEAT", True, PURPLE)
        score_text = font_small.render(f"Final Score: {self.score}", True, WHITE)
        
        self.screen.blit(defeat_text, (WIDTH//2 - defeat_text.get_width()//2, HEIGHT//2 - 50))
        self.screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 + 30))
        pygame.display.flip()
        
        pygame.time.wait(5000)
        self.running = False
