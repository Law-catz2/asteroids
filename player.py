from constants import PLAYER_RADIUS, \
                      PLAYER_TURN_SPEED, \
                      PLAYER_SPEED, \
                      PLAYER_SHOOT_SPEED, \
                      PLAYER_SHOOT_COOLDOWN_SECONDS
                      
from circleshape import CircleShape
from shot import Shot
import pygame


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt:float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.cooldown -= dt
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt: float):
        unit_vector = pygame.Vector2(0, 1)
        rotated = unit_vector.rotate(self.rotation)
        rotation_speed =  rotated * PLAYER_SPEED * dt
        self.position += rotation_speed

    def shoot(self) -> None:
        if self.cooldown > 0:
            return
        else:
            self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        gg = Shot(self.position.x, self.position.y)
        gg.velocity = pygame.Vector2(0, 1) * PLAYER_SHOOT_SPEED
        gg.velocity = gg.velocity.rotate(self.rotation)
    
