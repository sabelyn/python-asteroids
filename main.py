import pygame
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_event, log_state
from player import Player
from shot import Shot

def main():
  print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
  print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

  pygame.init()

  clock = pygame.time.Clock()
  dt = 0.0

  updatable = pygame.sprite.Group()
  drawable = pygame.sprite.Group()
  asteroids = pygame.sprite.Group()
  shots = pygame.sprite.Group()
  
  Player.containers = (updatable, drawable)
  Asteroid.containers = (updatable, drawable, asteroids)
  AsteroidField.containers = (updatable,)
  Shot.containers = (updatable, drawable, shots)

  player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
  asteroid_field = AsteroidField()

  screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
  while True:
    log_state()
    for event in pygame.event.get():
      if event.type is pygame.QUIT:
         return
    
    updatable.update(dt)

    for a in asteroids:
      if a.collides_with(player):
        log_event("player_hit")
        print("Game over!")
        sys.exit()
      for s in shots:
        if a.collides_with(s):
          log_event("asteroid_shot")
          a.split()
          s.kill()

    # render
    screen.fill("black")
    for d in drawable:
      d.draw(screen)
    
    pygame.display.flip()
    dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
