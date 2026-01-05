import pygame

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Adding Background Image with Characters")

# Load background
background = pygame.transform.scale(
    pygame.image.load("Grass_Block.png"), (500, 500)
)

# Load characters
char1 = pygame.transform.scale(
    pygame.image.load("character1.png").convert_alpha(), (80, 80)
)
char2 = pygame.transform.scale(
    pygame.image.load("character2.png").convert_alpha(), (80, 80)
)

# Character positions
char1_rect = char1.get_rect(center=(150, 250))
char2_rect = char2.get_rect(center=(350, 250))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background, (0, 0))
    screen.blit(char1, char1_rect)
    screen.blit(char2, char2_rect)

    pygame.display.update()

pygame.quit()
