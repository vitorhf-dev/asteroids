import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from utils import *
from nuke_pickup import *
import random
from particle import Particle


def main():
   pygame.init()
   clock = pygame.time.Clock()

   def reset_game():
      
      pickups = pygame.sprite.Group()
      updatable = pygame.sprite.Group()
      drawable = pygame.sprite.Group()
      asteroids = pygame.sprite.Group()
      shots = pygame.sprite.Group()
      particles = pygame.sprite.Group()

      Shot.containers = (shots, updatable, drawable)
      AsteroidField.containers = (updatable,)
      Asteroid.containers = (asteroids, updatable, drawable)
      Player.containers = (updatable, drawable)
      NukePickup.containers = (pickups, updatable, drawable)
      Particle.containers = (particles, updatable, drawable)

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
         "pickups": pickups,
         "nuke_effect": {"timer": 0.0, "pos": None, "duration": 0.6, "elapsed": 0.0},
         "particles": particles,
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
   
   
   def trigger_nuke(state, pos):
      for a in list(state["asteroids"]):
         state["score"] += points_for(a.radius, nuked=True)
         a.kill()
      state["nuke_effect"]["pos"] = pygame.Vector2(pos)
      state["nuke_effect"]["elapsed"] = 0.0
      state["nuke_effect"]["timer"] = state["nuke_effect"]["duration"]

   def draw_score(screen, score):
      font = pygame.font.SysFont(None, 28)
      surf = font.render(f"Score: {score}", True, (255, 255, 255))
      screen.blit(surf, (10, 10))
   
   def draw_nuke_effect(screen, eff):
      if eff["timer"] <= 0.0 or eff["pos"] is None:
         return
      t = max(0.0, min(1.0, eff["elapsed"] / eff["duration"]))
      flash_alpha = int(60 * (1.0 - t))
      overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
      overlay.fill((255, 255, 255, flash_alpha))
      screen.blit(overlay, (0, 0))
      max_radius = int((SCREEN_WIDTH**2 + SCREEN_HEIGHT**2) ** 0.5)
      radius = int(max_radius * t)
      width = max(1, int(8 * (1.0 - t)))
      color = (255, 255, int(200 + 55 * (1.0 - t)))
      center = (int(eff["pos"].x), int(eff["pos"].y))
      pygame.draw.circle(screen, color, center, radius, width)
   
   def spawn_explosion(x, y, base_color=(255,255,255), count=12):
      for _ in range(count):
         angle = random.uniform(0, 300)
         speed = random.uniform(80, 200)
         vel = pygame.Vector2(0, -1).rotate(angle) * speed
         size = random.randint(1, 3)
         life = random.uniform(0.25, 0.5)
         Particle(x, y, vel, base_color, life, size)
   

   while True:
      for event in pygame.event.get():
         if event.type == pygame.QUIT:
           return  
         if event.type == pygame.KEYDOWN:
            if game_state == MENU and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
               state = reset_game()
               game_state = PLAYING
            elif game_state == GAME_OVER and event.key == pygame.K_RETURN:
               game_state = MENU
      if game_state == MENU:
         screen.fill((0,0,0))
         draw_text(screen, "ASTEROIDS", SCREEN_HEIGHT // 2 - 40, 56)
         draw_text(screen, "Press Enter to Play", SCREEN_HEIGHT // 2 + 20, 28)
           
      if game_state == PLAYING:
         if not state:
            continue
         updatable = state["updatable"]
         drawable = state["drawable"]
         asteroids = state["asteroids"]
         shots = state["shots"]
         player = state["player"]

         updatable.update(dt)

         eff = state["nuke_effect"]
         if eff["timer"] > 0.0:
            eff["elapsed"] += dt
            eff["timer"] = max(0.0, eff["duration"] - eff["elapsed"])

         for pickup in list(state["pickups"]):
            if state["player"].collision(pickup):
               trigger_nuke(state, pickup.position)
               pickup.kill()
         for asteroid in asteroids:
           if player.collision(asteroid):
               game_state = GAME_OVER

         for asteroid in asteroids:
            for shot in shots:
               if shot.collision(asteroid):
                  spawn_explosion(asteroid.position.x, asteroid.position.y, (200,200,200), count=10)
                  if asteroid.radius <= ASTEROID_MIN_RADIUS and random.random() < 0.10:
                  spawn_explosion(asteroid.position.x, asteroid.position.y, (200,200,200), count=10)
                  if asteroid.radius <= ASTEROID_MIN_RADIUS and random.random() < 0.20:
                     NukePickup(asteroid.position.x, asteroid.position.y)
                  state["score"] += points_for(asteroid.radius, nuked=False)
                  asteroid.split()
                  shot.kill()
                  break

         screen.fill((0,0,0))
         for sprite in drawable:
            sprite.draw(screen)
         
         for sprite in state["drawable"]:
           sprite.draw(screen)
           draw_score(screen, state["score"])
           draw_nuke_effect(screen, state["nuke_effect"])
            
      elif game_state == GAME_OVER:
         screen.fill((0,0,0))
         draw_text(screen, "GAME OVER", SCREEN_HEIGHT // 2 - 20, 56)
         draw_text(screen, "Press Enter for Menu", SCREEN_HEIGHT // 2 + 30, 28)
        

      pygame.display.flip()
      dt = clock.tick(60) / 1000





if __name__ == "__main__":
    main()
