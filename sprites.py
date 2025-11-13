import pygame, random
from game.constant import WIDTH, HEIGHT, WHITE, PURPLE, YELLOW, paddle_width, paddle_height, brick_width, brick_height, gap_x, gap_y, wall_width

class Sprite:
    def __init__(self, x, y, width, height, color=WHITE, image=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)

class Bat(Sprite):
    def __init__(self, x, y, width, height, color=WHITE):
        super().__init__(x, y, width, height, color)

#move bat
    def move(self, dx):
        self.rect.x += dx
        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > WIDTH:
            self.rect.right = WIDTH

class Ball(Sprite):
    def __init__(self, x, y, size, color=WHITE):
        super().__init__(x, y, size, size, color)
        self.dx, self.dy = random.choice([-4, 4]), -4

    def update(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

# Bounce walls
        if self.rect.left <= 0 or self.rect.right >= WIDTH:
            self.dx *= -1
        if self.rect.top <= 0:
            self.dy *= -1

class Bricks(Sprite):
    def __init__(self, x, y, width, height, color=WHITE, image=None, hits=1, points=10):
        super().__init__(x, y, width, height, color, image)
        self.hits = hits
        self.points = points

    def hit(self):
        self.hits -= 1
        return self.hits <= 0
    