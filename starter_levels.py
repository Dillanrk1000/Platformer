import pygame
import settings
import platforms
import variables

pygame.init()

courier_medium = pygame.font.SysFont('Courier', 30)
courier_small = pygame.font.SysFont('Courier', 25)
courier_smaller = pygame.font.SysFont('Courier', 20)

def starter_levels(screen):
  
  if variables.level[0] == 1:
    level_1_text = courier_medium.render('Use arrow keys to move.', True, '#000000')
    text_rect_1 = level_1_text.get_rect(center = (250, 250))
    screen.blit(level_1_text, text_rect_1)
      
  if variables.level[0] == 2:
    platforms.platform(screen, 225, 450, 50, 50)
    level_2_text = courier_medium.render('Go over platforms to', True, '#000000')
    level_2_1_text = courier_medium.render('reach the goal.', True, '#000000')
    text_rect_2 = level_2_text.get_rect(center = (250, 225))
    text_rect_2_1 = level_2_1_text.get_rect(center = (250, 275))
    screen.blit(level_2_text, text_rect_2)
    screen.blit(level_2_1_text, text_rect_2_1)
  
  if variables.level[0] == 3:
    platforms.platform(screen, 200, 350, 100, 150)
    level_3_text = courier_medium.render('Platforms will get bigger.', True, '#000000')
    text_rect_3 = level_3_text.get_rect(center = (250, 250))
    screen.blit(level_3_text, text_rect_3)
    
  if variables.level[0] == 4:
    platforms.death_platform(screen, 225, 450, 50, 50)
    level_4_text = courier_small.render('But not all platforms are good.', True, '#000000')
    text_rect_4 = level_4_text.get_rect(center = (250, 250))
    screen.blit(level_4_text, text_rect_4)
    
  if variables.level[0] == 5:
    platforms.platform(screen, 200, 400, 50, 50)
    platforms.platform(screen, 250, 450, 50, 50)
    platforms.death_platform(screen, 200, 450, 50, 50)
    platforms.death_platform(screen, 250, 400, 50, 50)
    level_5_text = courier_medium.render('Combinations.', True, '#000000')
    text_rect_5 = level_5_text.get_rect(center = (250, 250))
    screen.blit(level_5_text, text_rect_5)

    if '#FF0800' not in settings.character_colors:
      settings.character_colors.append('#FF0800')

  if variables.level[0] == 6:
    platforms.death_platform(screen, 85, 450, 50, 50)
    platforms.death_platform(screen, 210, 375, 80, 50)
    platforms.death_platform(screen, 365, 450, 50, 50)
    level_6_text = courier_medium.render('Getting harder.', True, '#000000')
    text_rect_6 = level_6_text.get_rect(center = (250, 250))
    screen.blit(level_6_text, text_rect_6)

  if variables.level[0] == 7:
    platforms.death_platform(screen, 225, 300, 50, 200)
    level_7_text = courier_smaller.render("If you haven't already done so,", True, '#000000')
    level_7_1_text = courier_smaller.render('go to Settings -> Change Character, and', True, '#000000')
    level_7_2_text = courier_smaller.render('then click on the Apple to jump higher.', True, '#000000')
    text_rect_7 = level_7_text.get_rect(center = (250, 175))
    text_rect_7_1 = level_7_1_text.get_rect(center = (250, 225))
    text_rect_7_2 = level_7_2_text.get_rect(center = (250, 275))
    screen.blit(level_7_text, text_rect_7)
    screen.blit(level_7_1_text, text_rect_7_1)
    screen.blit(level_7_2_text, text_rect_7_2)
    
  if variables.level[0] == 8:
    platforms.platform(screen, 150, 310, 200, 190)
    platforms.death_platform(screen, 192.5, 260, 115, 50)
    level_8_text = courier_small.render('Just another platformer game.', True, '#000000')
    text_rect_8 = level_8_text.get_rect(center = (250, 200))
    screen.blit(level_8_text, text_rect_8)

  if variables.level[0] == 9:
    platforms.death_platform(screen, 85, 300, 50, 200)
    platforms.death_platform(screen, 225, 300, 50, 200)
    platforms.death_platform(screen, 365, 300, 50, 200)
    level_9_text = courier_medium.render('Three of a kind.', True, '#000000')
    text_rect_9 = level_9_text.get_rect(center = (250, 200))
    screen.blit(level_9_text, text_rect_9)

  if variables.level[0] == 10:
    platforms.death_platform(screen, 0, 200, 500, 50)
    platforms.death_platform(screen, 225, 450, 50, 50)
    level_10_text = courier_medium.render('Jumping too high.', True, '#000000')
    text_rect_10 = level_10_text.get_rect(center = (250, 350))
    screen.blit(level_10_text, text_rect_10)

  if variables.level[0] == 11:
    platforms.platform(screen, 225, 175, 50, 325)
    platforms.platform(screen, 175, 325, 50, 50)
    platforms.platform(screen, 175, 175, 50, 50)
    level_11_text = courier_medium.render('A new challenge.', True, '#000000')
    text_rect_11 = level_11_text.get_rect(center = (250, 125))
    screen.blit(level_11_text, text_rect_11)

  if variables.level[0] == 12:
    platforms.platform(screen, 150, 450, 200, 50)
    platforms.death_platform(screen, 0, 200, 500, 50)
    platforms.death_platform(screen, 150, 275, 50, 50)
    platforms.death_platform(screen, 300, 275, 50, 50)
    level_12_text = courier_medium.render('Smiley face.', True, '#000000')
    text_rect_12 = level_12_text.get_rect(center = (250, 150))
    screen.blit(level_12_text, text_rect_12)

  if variables.level[0] == 13:
    platforms.platform(screen, 450, 200, 50, 300)
    platforms.platform(screen, 0, 400, 400, 50)
    platforms.platform(screen, 50, 300, 400, 50)
    platforms.platform(screen, 0, 200, 400, 50)
    level_13_text = courier_medium.render('Back and forth.', True, '#000000')
    text_rect_13 = level_13_text.get_rect(center = (250, 275))
    screen.blit(level_13_text, text_rect_13)

  if variables.level[0] == 14:
    platforms.platform(screen, 200, 450, 100, 50)
    platforms.death_platform(screen, 120, 330, 80, 170)
    platforms.death_platform(screen, 300, 280, 80, 220)
    level_14_text = courier_medium.render('Just 2 jumps.', True, '#000000')
    text_rect_14 = level_14_text.get_rect(center = (250, 225))
    screen.blit(level_14_text, text_rect_14)

  if variables.level[0] == 15:
    platforms.platform(screen, 245, 400, 10, 50)
    platforms.death_platform(screen, 100, 450, 300, 50)
    level_15_text = courier_medium.render('Smaller platforms.', True, '#000000')
    text_rect_15 = level_15_text.get_rect(center = (250, 250))
    screen.blit(level_15_text, text_rect_15)

  if variables.level[0] == 16:
    platforms.platform(screen, 150, 350, 10, 25)
    platforms.platform(screen, 250, 250, 10, 25)
    platforms.platform(screen, 350, 300, 10, 25)
    platforms.death_platform(screen, 100, 450, 350, 50)
    platforms.death_platform(screen, 400, 200, 50, 300)
    level_16_text = courier_medium.render('Precision jumps.', True, '#000000')
    text_rect_16 = level_16_text.get_rect(center = (250, 225))
    screen.blit(level_16_text, text_rect_16)

  if variables.level[0] == 17:
    platforms.platform(screen, 100, 235, 300, 50, True) #this last parameter makes it invisible
    platforms.death_platform(screen, 150, 450, 250, 50)
    level_17_text = courier_medium.render('Something new.', True, '#000000')
    text_rect_17 = level_17_text.get_rect(center = (250, 260))
    screen.blit(level_17_text, text_rect_17)

  if variables.level[0] == 18:
    platforms.death_platform(screen, 180, 475, 160, 25)
    level_18_text = courier_medium.render('The long jump.', True, '#000000')
    text_rect_18 = level_18_text.get_rect(center = (250, 250))
    screen.blit(level_18_text, text_rect_18)

  if variables.level[0] == 19:
    platforms.platform(screen, 150, 175, 50, 325)
    platforms.platform(screen, 100, 325, 50, 50)
    platforms.platform(screen, 100, 175, 50, 50)
    platforms.platform(screen, 200, 400, 50, 50)
    platforms.platform(screen, 300, 400, 50, 50)
    platforms.death_platform(screen, 260, 0, 50, 300)
    platforms.death_platform(screen, 200, 450, 150, 50)
    level_19_text = courier_small.render('The penultimate', True, '#000000')
    level_19_1_text = courier_small.render('challenge.', True, '#000000')
    text_rect_19 = level_19_text.get_rect(center = (125, 100))
    text_rect_19_1 = level_19_1_text.get_rect(center = (125, 150))
    screen.blit(level_19_text, text_rect_19)
    screen.blit(level_19_1_text, text_rect_19_1)

  if variables.level[0] == 20:
    platforms.platform(screen, 0, 275, 350, 25)
    platforms.platform(screen, 50, 200, 350, 25)
    platforms.platform(screen, 350, 375, 50, 15)
    platforms.platform(screen, 400, 200, 15, 300)
    platforms.death_platform(screen, 125, 425, 15, 75)
    platforms.death_platform(screen, 225, 400, 15, 100)
    platforms.death_platform(screen, 175, 185, 70, 15)
    level_20_text = courier_small.render('The final level.', True, '#000000')
    text_rect_20 = level_20_text.get_rect(center = (250, 250))
    screen.blit(level_20_text, text_rect_20)

  if variables.level[0] == 21:
    variables.win_screen_open = True
    if 'Starter Levels' not in variables.beaten_packs:
      variables.beaten_packs.append('Starter Levels')

  platforms.platform(screen, 0, -50, 500, 50, True) #ceiling