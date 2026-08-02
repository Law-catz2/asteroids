import pygame
import sys
import player as p
import asteroid as a
from shot import Shot
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt: float = 0.0

    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()

    p.Player.containers = (updatable, drawable)
    a.Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = p.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid = AsteroidField()
    
    
    
    while True: # GAME LOOP
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0,0,0))
        player.draw(screen)
        
        

        updatable.update(dt)
        for asd in asteroids:
            if player.collides_with(asd):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asf in asteroids:
            for s in shots:
                if s.collides_with(asf):
                    log_event("asteroid_shot")
                    asf.split()
                    s.kill()
                 
            
        for z in drawable:
            z.draw(screen)
        dt = clock.tick(60) / 1000
        pygame.display.flip()

        


    


if __name__ == "__main__":
    main()
