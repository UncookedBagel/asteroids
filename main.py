from constants import *
import pygame
from logger import log_state
from logger import log_event
import player
import asteroid
import asteroidfield
import sys
import shot

def main():
    #Intro
    print("Starting Asteroids!")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)

    #pygame must haves    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    #Groups -> BE SURE TO ADD THE CONTAINERS TO THE GROUPS!!!!
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    asteroidfields = pygame.sprite.Group()


    #Containers
    shot.Shot.containers = (shots,updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    asteroid.Asteroid.containers = (asteroids,updatable,drawable)
    player.Player.containers = (updatable,drawable)

    #instances
    a = asteroidfield.AsteroidField()
    p = player.Player((SCREEN_WIDTH/2),(SCREEN_HEIGHT/2))
    

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        
                
        for a in asteroids:
            if a.collides_with(p):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    a.split()    
        for sprite in drawable:
        
            sprite.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60)/1000 
        
if __name__ == "__main__":
    main()
