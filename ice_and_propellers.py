import pygame
import settings
import platforms
import variables

pygame.init()

cabin_medium = pygame.font.Font('cabin.ttf', 40)
cabin_small = pygame.font.Font('cabin.ttf', 33)
cabin_smaller = pygame.font.Font('cabin.ttf', 30)

def ice_and_propellers(screen):

  if variables.level[1] == 1:
    platforms.ice_platform(screen, 150, 450, 200, 50)
    level_1_text = cabin_medium.render('Ice platforms are slippery.', True, '#000000')
    text_rect_1 = level_1_text.get_rect(center = (250, 250))
    screen.blit(level_1_text, text_rect_1)

  if variables.level[1] == 2:
    platforms.ice_platform(screen, 150, 450, 100, 50)
    platforms.ice_platform(screen, 250, 450, 100, 50)
    level_2_text = cabin_medium.render("Don't slide into death platforms.", True, '#000000')
    text_rect_2 = level_2_text.get_rect(center = (250, 250))
    screen.blit(level_2_text, text_rect_2)

  platforms.platform(screen, 0, -50, 500, 50, True) #ceiling
