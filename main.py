import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from utils import point_for


def main():
   pygame.init()
   clock = pygame.time.Clock()

   def reset_game():
      updatable = pygame.sprite.Group()
      drawable = pygame.sprite.Group()
      asteroids = pygame.sprite.Group()
      shots = pygame.sprite.Group()
      Shot.containers = (shots, updatable, drawable)
      AsteroidField.containers = (updatable,)
      Asteroid.containers = (asteroids, updatable, drawable)
      Player.containers = (updatable, drawable)
      player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
      asteroid_field = AsteroidField()
      return {
         "updatable": updatable,
         "drawable": drawable,
         "asteroids": asteroids,
         "shots": shots,
         "player": player,
         "asteroid_field": asteroid_field,
         "score": 0,
      }
   
   print("Starting Asteroids!")
   print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
   screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
   dt = 0
   state = {}
   game_state = MENU

   def draw_text(screen, text, y, size=36):
      font = pygame.font.SysFont(None, size)
      surf = font.render(text, True, (255, 255, 255))
      rect = surf.get_rect(center=(SCREEN_WIDTH // 2, y))
      screen.blit(surf, rect)
   
   def draw_score(screen, score):
    font = pygame.font.SysFont(None, 28)
    surf = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(surf, (10, 10))



   while True:
      for event in pygame.event.get():
         if event.type == pygame.QUIT:
           return  
         if event.type == pygame.KEYDOWN:
            if game_state == MENU and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
               state = reset_game()
               game_state = PLAYING
            if game_state == MENU and event.key == pygame.K_RETURN:
               game_state = PLAYING
            elif game_state == GAME_OVER and event.key == pygame.K_RETURN:
               game_state = MENU
      if game_state == MENU:
         screen.fill((0,0,0))
         draw_text(screen, "ASTEROIDS", SCREEN_HEIGHT // 2 - 40, 56)
         draw_text(screen, "Press Enter to Play", SCREEN_HEIGHT // 2 + 20, 28)
           
      if game_state == PLAYING:
         updatable = state["updatable"]
         drawable = state["drawable"]
         asteroids = state["asteroids"]
         shots = state["shots"]
         player = state["player"]

         updatable.update(dt)

         for asteroid in asteroids:
           if player.collision(asteroid):
               game_state = GAME_OVER

         for asteroid in asteroids:
            for shot in shots:
               if shot.collision(asteroid):
                  state["score"] += point_for(asteroid.radius, nuked=False)
                  asteroid.split()
                  shot.kill()
                  break

         screen.fill((0,0,0))
         for sprite in drawable:
            sprite.draw(screen)
         
         for sprite in state["drawable"]:
           sprite.draw(screen)
           draw_score(screen, state["score"])

      elif game_state == GAME_OVER:
         screen.fill((0,0,0))
         draw_text(screen, "GAME OVER", SCREEN_HEIGHT // 2 - 20, 56)
         draw_text(screen, "Press Enter for Menu", SCREEN_HEIGHT // 2 + 30, 28)


      pygame.display.flip()
      dt = clock.tick(60) / 1000





if __name__ == "__main__":
    main()
