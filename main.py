import sys
import pygame

from logger import log_state, log_event
from player import Player
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField

from constants import SCREEN_WIDTH, SCREEN_HEIGHT

VERSION = pygame.version.ver

def main():
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    #--------- setup ---------
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    fps = 60
    screen_center = SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #--------- register in groups ----------
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)
    
    #--------- make game objects ---------
    player = Player(*screen_center)
    asteroid_field = AsteroidField()
    #--------- game loop ---------
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        #--------- draw heare ---------
        
        screen.fill("black")
        
        # player.update(dt) # call update on registered group istead instance
        updatable.update(dt)

        # check collision
        for asteroid in asteroids:
            is_collide = asteroid.collides_with(player)
            if is_collide:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()



        # player.draw(screen) # same this for draweble registered objects
        # drawable.draw(screen) # or call individually in loop
        for reg_obj in drawable:
            reg_obj.draw(screen)

        #------------------------------

        pygame.display.flip() # make everything visible
        dt = clock.tick(fps) / 1000 # get frame time and convert to millisec


if __name__ == "__main__":
    main()
