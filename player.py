import pygame
from constants import (
    PLAYER_RADIUS, 
    LINE_WIDTH, 
    PLAYER_TURN_SPEED, 
    PLAYER_SPEED,
    SHOT_RADIUS,
    PLAYER_SHOT_SPEED,
    PLAYER_SHOOT_COOLDOWN_SECONDS
)
from shot import Shot
from circleshape import CircleShape

class Player(CircleShape):
    """docstring for Player"""
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shot(self, dt):
        if self.shot_cooldown > 0:
            return

        shot = Shot(*self.position, SHOT_RADIUS)
        shot.velocity = pygame.Vector2(0, 1)
        shot.velocity = shot.velocity.rotate(self.rotation) * PLAYER_SHOT_SPEED
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.shot_cooldown -= dt
        
        if keys[pygame.K_LEFT]:
            self.rotate(-dt)
        
        if keys[pygame.K_RIGHT]:
            self.rotate(dt)

        if keys[pygame.K_UP]:
            self.move(dt)
        
        if keys[pygame.K_DOWN]:
            self.move(-dt)

        if keys[pygame.K_SPACE]:
            self.shot(dt)
