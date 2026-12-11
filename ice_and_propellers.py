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
    platforms.death_platform(screen, 250, 450, 100, 50)
    level_2_text = cabin_medium.render("Don't slide into death.", True, '#000000')
    text_rect_2 = level_2_text.get_rect(center = (250, 250))
    screen.blit(level_2_text, text_rect_2)

  if variables.level[1] == 3:
    platforms.ice_platform(screen, 300, 450, 100, 50)
    platforms.ice_platform(screen, 100, 450, 100, 50)
    platforms.death_platform(screen, 200, 440, 100, 60)
    level_3_text = cabin_small.render('From one side to the other.', True, '#000000')
    text_rect_3 = level_3_text.get_rect(center = (250, 250))
    screen.blit(level_3_text, text_rect_3)

  if variables.level[1] == 4:
    platforms.ice_platform(screen, 150, 450, 200, 50)
    platforms.death_platform(screen, 300, 300, 50, 150)
    level_4_text = cabin_medium.render('Slide carefully.', True, '#000000')
    text_rect_4 = level_4_text.get_rect(center = (250, 250))
    screen.blit(level_4_text, text_rect_4)

  if variables.level[1] == 5:
    platforms.ice_platform(screen, 200, 325, 100, 175)
    platforms.death_platform(screen, 250, 275, 50, 50)
    level_5_text = cabin_medium.render('Small landing space.', True, '#000000')
    text_rect_5 = level_5_text.get_rect(center = (250, 225))
    screen.blit(level_5_text, text_rect_5)

  if variables.level[1] == 6:
    platforms.ice_platform(screen, 100, 450, 300, 50)
    platforms.death_platform(screen, 175, 300, 25, 150)
    platforms.death_platform(screen, 300, 300, 25, 150)
    level_6_text = cabin_medium.render('Slippery jumps.', True, '#000000')
    text_rect_6 = level_6_text.get_rect(center = (250, 250))
    screen.blit(level_6_text, text_rect_6)

  if variables.level[1] == 7:
    platforms.platform(screen, 100, 150, 50, 200)
    platforms.ice_platform(screen, 100, 450, 300, 50)
    platforms.ice_platform(screen, 150, 300, 185, 25)
    platforms.death_platform(screen, 400, 250, 50, 250)
    platforms.death_platform(screen, 150, 325, 185, 25)
    level_7_text = cabin_medium.render('Time it right.', True, '#000000')
    text_rect_7 = level_7_text.get_rect(center = (275, 250))
    screen.blit(level_7_text, text_rect_7)

  if variables.level[1] == 8:
    platforms.ice_platform(screen, 150, 400, 100, 50)
    platforms.ice_platform(screen, 200, 250, 100, 50)
    platforms.ice_platform(screen, 250, 100, 100, 50)
    platforms.death_platform(screen, 350, 250, 50, 250)
    level_8_text = cabin_medium.render('Staircase.', True, '#000000')
    text_rect_8 = level_8_text.get_rect(center = (250, 325))
    screen.blit(level_8_text, text_rect_8)

  if variables.level[1] == 9:
    platforms.ice_platform(screen, 245, 450, 10, 50)
    platforms.death_platform(screen, 150, 460, 95, 40)
    platforms.death_platform(screen, 255, 460, 95, 40)
    level_9_text = cabin_medium.render('Small but slippery.', True, '#000000')
    text_rect_9 = level_9_text.get_rect(center = (250, 250))
    screen.blit(level_9_text, text_rect_9)

  if variables.level[1] == 10:
    platforms.ice_platform(screen, 212.5, 490, 75, 10)
    platforms.death_platform(screen, 150, 450, 62.5, 50)
    platforms.death_platform(screen, 287.5, 450, 62.5, 50)
    level_10_text = cabin_medium.render('The ice hole.', True, '#000000')
    text_rect_10 = level_10_text.get_rect(center = (250, 250))
    screen.blit(level_10_text, text_rect_10)

  platforms.platform(screen, 0, -50, 500, 50, True) #ceiling
