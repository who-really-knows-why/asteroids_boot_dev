import sys
from asteroidfield import AsteroidField
from asteroid import Asteroid
from player import Player
from shot import *
import pygame
from constants import *
from logger import log_state, log_event

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,drawable,updatable)

    asteroid_field1 = AsteroidField()
    player1 = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    while True:
        log_state()

        for event in pygame.event.get():
            pass

        updatable.update(dt)
        
        for item in asteroids:
            if item.collides_with(player1):
                log_event(f"player_hit")
                print(f"Game over!")
                sys.exit()
                
            for shot in shots:
                if item.collides_with(shot):
                    log_event(f"asteroid_shot")
                    item.split()
                    shot.kill()
                    
        screen.fill("black")

        for item in drawable:
            item.draw(screen)
            
        pygame.display.flip()
        dt = game_clock.tick(60)/1000
        #print(f"{dt}")

if __name__ == "__main__":
    main()
