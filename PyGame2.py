import pygame
pygame.init()
white = (165, 176, 233)
clock = pygame.time.Clock()
display_surface = pygame.display.set_mode((500, 500))
pygame .display.set_caption('Image')
image = pygame.image.load('download.jpg')
DEFAULT_IMAGE_SIZE = (100, 100)
image = pygame.transform.scale(image, DEFAULT_IMAGE_SIZE)
DEFAULT_IMAGE_POSITION = (100,100)
while True:
    display_surface.fill(white)
    display_surface.blit(image, DEFAULT_IMAGE_POSITION)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
         pygame.quit()
         quit()
    pygame.display.flip()
    clock.tick(30)