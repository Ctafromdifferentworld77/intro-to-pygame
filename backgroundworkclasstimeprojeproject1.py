import pygame
pygame.init()
screen = pygame.display.set_mode( (500,500))
pygame display set_caption("Background Only")

background = pygame.transform.scale(
    pygame.image.load("67brainrot-Picsart-AiImageEnhancer.jpg"),(500,500))
running = True
while running:
  for event in pygame.event.get() : 
    if event.type == pygame.QUIT:
      running = False
  screen.blit(background, (0, 0)) 
  pygame.display.update()
pygame-quit()
