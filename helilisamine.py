import pygame, sys

pygame.init()
pygame.mixer.init()

# ekraan
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Heli näide")

# heli laadimine
jump_sound = pygame.mixer.Sound("Jump.wav")

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # kui vajutad SPACE
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                jump_sound.play()

    screen.fill((153, 204, 255))
    pygame.display.flip()

pygame.quit()
sys.exit()