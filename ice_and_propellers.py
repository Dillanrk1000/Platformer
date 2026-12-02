import pygame
import settings
import platforms
import variables

pygame.init()

courier_medium = pygame.font.SysFont('Courier', 30)
courier_small = pygame.font.SysFont('Courier', 25)
courier_smaller = pygame.font.SysFont('Courier', 20)

def ice_and_propellers(screen):

  if variables.level[1] == 1:
    platforms.ice_platform(screen, 150, 450, 200, 50)
    level_1_text = courier_medium.render('Ice platforms are slippery.', True, '#000000')
    text_rect_1 = level_1_text.get_rect(center = (250, 250))
    screen.blit(level_1_text, text_rect_1)

  if variables.level[1] == 2:
    platforms.ice_platform(screen, )

  platforms.platform(screen, 0, -50, 500, 50, True) #ceiling