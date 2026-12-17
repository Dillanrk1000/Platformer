import pygame
import asyncio
import settings
import platforms
import starter_levels
import ice_and_propellers
import variables

pygame.init()

screen = pygame.display.set_mode((500, 500))

clock = pygame.time.Clock()
running = True

color = '#0000FF'

version = '1.0.2'

gravity = 0.7
jump_strength = -17

x_velo = 0

cabin = pygame.font.Font('cabin.ttf', 65)
cabin_large = pygame.font.Font('cabin.ttf', 45)
cabin_medium = pygame.font.Font('cabin.ttf', 40)
cabin_small = pygame.font.Font('cabin.ttf', 33)
cabin_smaller = pygame.font.Font('cabin.ttf', 30)

display_font = pygame.font.SysFont('Verasans', 70, bold = True)

trail = []

home_open = True

first_time = True
setup_controls_open = False

packs_open = False
pack = None
pack_names = ['Starter Levels', 'Ice and Propellers']
stored_pack = None

touchscreen_arrows_surface = pygame.Surface((500, 500), pygame.SRCALPHA)
touchscreen_down = [False, False]
current_fingers = {}

def home():
  home_text = display_font.render('PLATFORMER', True, '#000000')
  home_text_rect = home_text.get_rect(center = (250, 100))
  screen.blit(home_text, home_text_rect)

  pygame.draw.rect(screen, ('#0000FF'), (150, 250, 200, 100), border_radius = 10)
  pygame.draw.polygon(screen, ('#E0E0E0'), ((225, 275), (225, 325), (275, 300)))

  version_text = cabin_smaller.render(f'Version: {version}', True, '#000000')
  version_text_rect = version_text.get_rect(center = (400, 475))
  screen.blit(version_text, version_text_rect)

def packs():
  difficulty_text = cabin_smaller.render('Difficulty:', True, '#000000')
  very_easy_text = cabin_smaller.render('Very Easy', True, '#3DEB34')
  easy_text = cabin_smaller.render('Easy', True, '#89A203')

  #Pack 1: Starter Levels
  if 'Starter Levels' in variables.beaten_packs:
    pygame.draw.rect(screen, ('#008000'), (50, 150, 175, 300), border_radius = 10)
    
  pack1_1_text = cabin_medium.render('Starter', True, '#000000')
  pack1_2_text = cabin_medium.render('Levels', True, '#000000')
  pack1_percentage = cabin_large.render(f'{round(5 * (platforms.variables.level[0] - 1), 1):1g}%', True, '#000000')
  pack1_1_text_rect = pack1_1_text.get_rect(center = (137.5, 180))
  pack1_2_text_rect = pack1_2_text.get_rect(center = (137.5, 210))
  difficulty_text_rect1_1 = difficulty_text.get_rect(center = (137.5, 270))
  difficulty_text_rect1_2 = very_easy_text.get_rect(center = (137.5, 300))
  pack1_percentage_rect = pack1_percentage.get_rect(center = (137.5, 400))
  screen.blit(pack1_1_text, pack1_1_text_rect)
  screen.blit(pack1_2_text, pack1_2_text_rect)
  screen.blit(difficulty_text, difficulty_text_rect1_1)
  screen.blit(very_easy_text, difficulty_text_rect1_2)
  screen.blit(pack1_percentage, pack1_percentage_rect)

  #Pack 2: Ice and Propellers
  if len(variables.beaten_packs) < 1:
    pygame.draw.rect(screen, ('#D3D3D3'), (275, 150, 175, 300), border_radius = 10)
    pygame.draw.circle(screen, ('#707070'), (362.5, 200), 25)
    pygame.draw.circle(screen, ('#D3D3D3'), (362.5, 200), 15)
    pygame.draw.rect(screen, ('#707070'), (325, 195, 75, 60), border_radius = 5)
    packs_remaining_2_1_text = cabin_smaller.render(f'Beat {1 - len(variables.beaten_packs)} pack', True, '#000000')
    packs_remaining_2_2_text = cabin_smaller.render('to unlock', True, '#000000')
    packs_remaining_2_1_text_rect = packs_remaining_2_1_text.get_rect(center = (362.5, 370))
    packs_remaining_2_2_text_rect = packs_remaining_2_2_text.get_rect(center = (362.5, 400))
    screen.blit(packs_remaining_2_1_text, packs_remaining_2_1_text_rect)
    screen.blit(packs_remaining_2_2_text, packs_remaining_2_2_text_rect)

  if len(variables.beaten_packs) >= 1:
    if 'Ice and Propellers' in variables.beaten_packs:
      pass

    pack2_1_text = cabin_small.render('Ice and', True, '#000000')
    pack2_2_text = cabin_small.render('Propellers', True, '#000000')
    pack2_percentage = cabin_large.render(f'{round(10 / 3 * (platforms.variables.level[1] - 1), 1):1g}%', True, '#000000')
    pack2_1_text_rect = pack2_1_text.get_rect(center = (362.5, 180))
    pack2_2_text_rect = pack2_2_text.get_rect(center = (362.5, 210))
    difficulty_text_rect2_1 = difficulty_text.get_rect(center = (362.5, 270))
    difficulty_text_rect2_2 = easy_text.get_rect(center = (362.5, 300))
    pack2_percentage_rect = pack2_percentage.get_rect(center = (362.5, 400))
    screen.blit(pack2_1_text, pack2_1_text_rect)
    screen.blit(pack2_2_text, pack2_2_text_rect)
    screen.blit(difficulty_text, difficulty_text_rect2_1)
    screen.blit(easy_text, difficulty_text_rect2_2)
    screen.blit(pack2_percentage, pack2_percentage_rect)
    
  #outlines
  pygame.draw.rect(screen, ('#000000'), (50, 150, 175, 300), 10, border_radius = 10)
  pygame.draw.rect(screen, ('#000000'), (275, 150, 175, 300), 10, border_radius = 10)
  
  pygame.draw.rect(screen, ('#FFBA00'), (25, 25, 120, 50), border_radius = 5)
  home_button = cabin_medium.render('Back', True, '#000000')
  home_button_rect = home_button.get_rect(center = (85, 50))
  screen.blit(home_button, home_button_rect)

def setup_controls():
  #mobile
  pygame.draw.rect(screen, ('#000000'), (50, 150, 175, 200), 10, border_radius = 5)
  pygame.draw.rect(screen, ('#000000'), (100, 180, 75, 140), border_radius = 5)
  pygame.draw.rect(screen, ('#FFFFFF'), (105, 217.5, 65, 65))
  pygame.draw.rect(screen, ('#0000FF'), (120, 272.5, 10, 10), border_radius = 2)
  mobile_text = cabin_medium.render('MOBILE', True, '#000000')
  mobile_text_rect = mobile_text.get_rect(center = (137.5, 100))
  screen.blit(mobile_text, mobile_text_rect)
  #keyboard
  pygame.draw.rect(screen, ('#000000'), (275, 150, 175, 200), 10, border_radius = 5)
  pygame.draw.rect(screen, ('#000000'), (300, 200, 125, 75), 10, border_radius = 5)
  pygame.draw.rect(screen, ('#202020'), (300, 275, 125, 50), border_radius = 5)
  pygame.draw.rect(screen, ('#000000'), (300, 275, 125, 50), 5, border_radius = 5)
  pygame.draw.rect(screen, ('#0000FF'), (330, 255, 10, 10), border_radius = 2)
  keyboard_text = cabin_medium.render('KEYBOARD', True, '#000000')
  keyboard_text_rect = keyboard_text.get_rect(center = (362.5, 100))
  screen.blit(keyboard_text, keyboard_text_rect)

def win_screen(beaten_pack):
  if 'Starter Levels' not in variables.beaten_packs:
    variables.beaten_packs.append(pack_names[pack - 1])
  win_screen_text1 = cabin_large.render('CONGRATULATIONS ON', True, '#000000')
  win_screen_text2 = cabin_large.render('BEATING THE', True, '#000000')
  win_screen_text3 = cabin_large.render(f'{beaten_pack}!', True, '#000000')
  win_screen_text_rect1 = win_screen_text1.get_rect(center = (250, 125))
  win_screen_text_rect2 = win_screen_text2.get_rect(center = (250, 200))
  win_screen_text_rect3 = win_screen_text3.get_rect(center = (250, 275))
  screen.blit(win_screen_text1, win_screen_text_rect1)
  screen.blit(win_screen_text2, win_screen_text_rect2)
  screen.blit(win_screen_text3, win_screen_text_rect3)

  pygame.draw.rect(screen, ('#FFBA00'), (115, 375, 270, 100), border_radius = 10)
  continue_text = cabin.render('Continue', True, '#000000')
  continue_text_rect = continue_text.get_rect(center = (250, 425))
  screen.blit(continue_text, continue_text_rect)

screen.fill('#000000')

async def main():
  global running, home_open, packs_open, pack, stored_pack, color, x_velo, trail, first_time, setup_controls_open
  while running:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False
      if event.type == pygame.KEYDOWN and variables.jumping == False:
        if settings.settings_open == False and home_open == False and packs_open == False and variables.win_screen_open == False:
          if settings.key_type == 'arrow keys' and event.key == pygame.K_UP:
            variables.y_velo = jump_strength
            variables.jumping = True
          if settings.key_type == 'wasd' and event.key == pygame.K_w:
            variables.y_velo = jump_strength
            variables.jumping = True

      #touchscreen

      if event.type == pygame.FINGERDOWN:
        if pack is not None and settings.key_type == 'touchscreen':
          current_fingers[event.finger_id] = (event.x * 500, event.y * 500)
          jump_touch_x = event.x
          jump_touch_y = event.y
          if pow(pow(jump_touch_x - 400, 2) + pow(jump_touch_y - 387.5, 2), 0.5) <= 35 and variables.jumping == False:
            variables.y_velo = jump_strength
            variables.jumping = True
            
      if event.type == pygame.FINGERMOTION:
        if pack is not None and settings.key_type == 'touchscreen':
          if event.finger_id in current_fingers:
            current_fingers[event.finger_id] = (event.x * 500, event.y * 500)
            
      if event.type == pygame.FINGERUP:
        if pack is not None:
          current_fingers.pop(event.finger_id, None)

      if event.type == pygame.MOUSEBUTTONDOWN:
        if pack is not None and settings.key_type == 'touchscreen' and event.button == 1:
          touch_x, touch_y = event.pos
          jump_touch_x, jump_touch_y = event.pos
          if pow(pow(jump_touch_x - 400, 2) + pow(jump_touch_y - 387.5, 2), 0.5) <= 35 and variables.jumping == False:
            variables.y_velo = jump_strength
            variables.jumping = True
          
          if touch_x >= 25 and touch_x <= 112.5 and touch_y >= 350 and touch_y <= 425:
            touchscreen_down[0] = True
          if touch_x >= 137.5 and touch_x <= 225 and touch_y >= 350 and touch_y <= 425:
            touchscreen_down[1] = True

      if event.type == pygame.MOUSEBUTTONUP:
        if pack is not None and settings.key_type == 'touchscreen' and event.button == 1:
          touchscreen_down = [False, False]
  
      #mouse presses
          
      if event.type == pygame.MOUSEBUTTONDOWN:
        
        if event.button == 1:
    
          mouse_x, mouse_y = event.pos
          
          if settings.settings_open == False and home_open == False and packs_open == False and variables.win_screen_open == False:
            if mouse_x >= 425 and mouse_x <= 475 and mouse_y >= 25 and mouse_y <= 75:
              settings.settings_open = True
              stored_pack = pack
              pack = None
            if mouse_x >= 350 and mouse_x <= 400 and mouse_y >= 25 and mouse_y <= 75:
              pack = None
              packs_open = True
  
          if home_open == True:
            if mouse_x >= 150 and mouse_x <= 350 and mouse_y >= 250 and mouse_y <= 350:
              if first_time == False:
                home_open = False
                packs_open = True
              elif first_time == True:
                setup_controls_open = True
                home_open = False
  
          elif packs_open == True:
            if mouse_x >= 50 and mouse_x <= 225 and mouse_y >= 150 and mouse_y <= 450:
              if 'Starter Levels' not in variables.beaten_packs:  
                packs_open = False
                pack = 1
            if mouse_x >= 275 and mouse_x <= 450 and mouse_y >= 150 and mouse_y <= 450:
              if 'Ice and Propellers' not in variables.beaten_packs and len(variables.beaten_packs) >= 1:
                packs_open = False
                pack = 2
            if mouse_x >= 25 and mouse_x <= 145 and mouse_y >= 25 and mouse_y <= 75:
              packs_open = False
              home_open = True
              
          elif settings.settings_open == True:
            
            if settings.change_character == False and settings.options_open == False:
              if mouse_x >= 50 and mouse_x <= 450 and mouse_y >= 250 and mouse_y <= 350:
                settings.change_character = True
              if mouse_x >= 50 and mouse_x <= 450 and mouse_y >= 125 and mouse_y <= 225:
                settings.options_open = True
              if mouse_x >= 100 and mouse_x <= 400 and mouse_y >= 375 and mouse_y <= 475:
                settings.settings_open = False
                pack = stored_pack
                
            elif settings.change_character == True:
              for i, hexcode_color, in enumerate(settings.character_colors):
                if mouse_x >= (100 * i + 25) % 500 and mouse_x <= (100 * i + 75) % 500:
                  if mouse_y >= 25 and mouse_y <= 75 and i < 5:
                    color = hexcode_color
                    settings.color_number = i
                  if mouse_y >= 125 and mouse_y <= 175 and i < 10 and i >= 5:
                    color = hexcode_color
                    settings.color_number = i
  
            elif settings.options_open == True:
              if mouse_x >= 30 and mouse_x <= 240 and mouse_y >= 120 and mouse_y <= 270:
                settings.key_type = 'arrow keys'
              if mouse_x >= 260 and mouse_x <= 470 and mouse_y >= 120 and mouse_y <= 270:
                settings.key_type = 'wasd'
                
            if mouse_x >= 100 and mouse_x <= 400 and mouse_y >= 375 and mouse_y <= 475:
              settings.change_character = False
              settings.options_open = False

          elif setup_controls_open == True:
            if mouse_x >= 50 and mouse_x <= 225 and mouse_y >= 150 and mouse_y <= 350:
              settings.key_type = 'touchscreen'
              setup_controls_open = False
              packs_open = True
              first_time = False
            if mouse_x >= 275 and mouse_x <= 450 and mouse_y >= 150 and mouse_y <= 350:
              settings.key_type = 'arrow keys'
              setup_controls_open = False
              packs_open = True
              first_time = False
          
          elif variables.win_screen_open == True:
            if mouse_x >= 115 and mouse_x <= 385 and mouse_y >= 375 and mouse_y <= 475:
              variables.win_screen_open = False
              pack = None
              packs_open = True
  
    pygame.draw.rect(screen, ('#FFFFFF'), (0, 0, 500, 500))

    touchscreen_down = [False, False]
    if pack is not None and settings.key_type == 'touchscreen':
      for touch_x, touch_y in current_fingers.values():
        if touch_x >= 25 and touch_x <= 112.5 and touch_y >= 350 and touch_y <= 425:
          touchscreen_down[0] = True
        if touch_x >= 137.5 and touch_x <= 225 and touch_y >= 350 and touch_y <= 425:
          touchscreen_down[1] = True
      mouse_buttons = pygame.mouse.get_pressed()
      if mouse_buttons[0] == True:
        mouse_x, mouse_y = pygame.mouse.get_pos()
        if mouse_x >= 25 and mouse_x <= 112.5 and mouse_y >= 350 and mouse_y <= 425:
          touchscreen_down[0] = True
        if mouse_x >= 137.5 and mouse_x <= 225 and mouse_y >= 350 and mouse_y <= 425:
          touchscreen_down[1] = True
  
    #game logic
    
    if settings.settings_open == False and home_open == False and packs_open == False and variables.win_screen_open == False and setup_controls_open == False:
      
      keys = pygame.key.get_pressed()
      
      if settings.key_type == 'arrow keys' and keys[pygame.K_LEFT]:
        variables.x_pos -= 4
      if settings.key_type == 'wasd' and keys[pygame.K_a]:
        variables.x_pos -= 4
      if settings.key_type == 'touchscreen' and touchscreen_down[0] == True:
        variables.x_pos -= 4
      if settings.key_type == 'arrow keys' and keys[pygame.K_RIGHT]:
        variables.x_pos += 4
      if settings.key_type == 'wasd' and keys[pygame.K_d]:
        variables.x_pos += 4
      if settings.key_type == 'touchscreen' and touchscreen_down[1] == True:
        variables.x_pos += 4
      
      if variables.x_pos < 0:
        variables.x_pos = 0
      if variables.x_pos >= 450:
        variables.x_pos = 25
        variables.y_pos = 450
        platforms.variables.level[pack - 1] += 1
  
      #ice platforms
      
      if settings.key_type == 'arrow keys':
        x_velo = max(-10, min(10, x_velo + (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * 0.2) * 0.98)
      if settings.key_type == 'wasd':
        x_velo = max(-10, min(10, x_velo + (keys[pygame.K_a] - keys[pygame.K_d]) * 0.2) * 0.98)
      if variables.on_ice == True:
        variables.x_pos += x_velo
        
      variables.y_velo += gravity
      variables.y_pos += variables.y_velo

      #more game logic

      variables.on_ice = False
  
      if color == '#FF0800':
        jump_strength = -20
      else:
        jump_strength = -17
      
      if variables.y_pos >= 450:
        variables.y_velo = 0
        variables.y_pos = 450
        variables.jumping = False

      if variables.y_velo > 0:
        variables.jumping = True
    
      trail.append((variables.x_pos, variables.y_pos))
      if len(trail) > 10:
        trail.pop(0)
    
      #trail
    
      for i, (tx, ty) in enumerate(trail):
        progress = (i + 1) / len(trail)
        whiteness = int(255 * (1 - progress))
        if color == '#0000FF':
          pygame.draw.rect(screen, (whiteness, whiteness, 255), (tx, ty, variables.size, variables.size), border_radius = 5)
        if color == '#FF8000':
          pygame.draw.rect(screen, (255, int(128 + 127 * whiteness / 255), whiteness), (tx, ty, variables.size, variables.size), border_radius = 5)
        if color == '#FF0000':
          pygame.draw.rect(screen, (255, whiteness, whiteness), (tx, ty, variables.size, variables.size), border_radius = 5)
        if color == '#00FF00':
          pygame.draw.rect(screen, (whiteness, 255, whiteness), (tx, ty, variables.size, variables.size), border_radius = 5)
        if color == '#F0E010':
          pygame.draw.rect(screen, (int(240 + 15 * whiteness / 255), int(224 + 31 * whiteness / 255), int(16 + 239 * whiteness / 255)), (tx, ty, variables.size, variables.size), border_radius = 5)
        if color == '#FF0800':
          pygame.draw.rect(screen, (255, int(8 + 247 * whiteness / 255), whiteness), (tx, ty, variables.size, variables.size), border_radius = 5)
          pygame.draw.rect(screen, (int(124 + 131 * whiteness / 255), int(64 + 191 * whiteness / 255), whiteness), (tx + 20, ty - 25, 10, 25), border_radius = 5)
          pygame.draw.rect(screen, (int(89 + 166 * whiteness / 255), int(148 + 107 * whiteness / 255), whiteness), (tx + 30, ty - 17.5, 20, 10), border_radius = 5)
        if color == '#1C09EB':
          pygame.draw.rect(screen, (int(28 + 227 * whiteness / 255), int(9 + 246 * whiteness / 255), int(235 + 20 * whiteness / 255)), (tx, ty, variables.size, variables.size), border_radius = 5)
          pygame.draw.rect(screen, ('#FFFFFF'), (tx + 12.5, ty + 12.5, 25, 25), border_radius = 5)
      
      #game rendering
      
      pygame.draw.rect(screen, color, (variables.x_pos, variables.y_pos, variables.size, variables.size), border_radius = 5)
      
      if color == '#FF0800':
        pygame.draw.rect(screen, ('#7C4000'), (variables.x_pos + 20, variables.y_pos - 25, 10, 25), border_radius = 5)
        pygame.draw.rect(screen, ('#599400'), (variables.x_pos + 30, variables.y_pos - 17.5, 20, 10), border_radius = 5)
      if color == '#1C09EB':
        pygame.draw.rect(screen, ('#FFFFFF'), (variables.x_pos + 12.5, variables.y_pos + 12.5, 25, 25), border_radius = 5)

      level_display = cabin.render(str(platforms.variables.level[pack - 1]), True, ('#000000'))
      screen.blit(level_display, (5, 5))

      pygame.draw.rect(touchscreen_arrows_surface, ('#F8F8F8D0'), (0, 0, 87.5, 75), border_radius = 5)
      pygame.draw.rect(touchscreen_arrows_surface, ('#F8F8F8D0'), (112.5, 0, 87.5, 75), border_radius = 5)
      pygame.draw.rect(touchscreen_arrows_surface, ('#C0C0C0D0'), (0, 0, 87.5, 75), 5, border_radius = 5)
      pygame.draw.rect(touchscreen_arrows_surface, ('#C0C0C0D0'), (112.5, 0, 87.5, 75), 5, border_radius = 5)
      pygame.draw.circle(touchscreen_arrows_surface, ('#F8F8F8D0'), (375, 37.5), 35)
      pygame.draw.circle(touchscreen_arrows_surface, ('#C0C0C0D0'), (375, 37.5), 35, width = 5)
      if settings.key_type == 'touchscreen':
        screen.blit(touchscreen_arrows_surface, (25, 350))
  
      pygame.draw.rect(screen, ('#FFBA00'), (425, 25, 50, 50), border_radius = 5)
      pygame.draw.rect(screen, ('#000000'), (447.5, 32.5, 7, 35))
      pygame.draw.rect(screen, ('#000000'), (432.5, 47.5, 35, 7))
      pygame.draw.polygon(screen, ('#000000'), ((435, 40), (440, 35), (465, 60), (460, 65)))
      pygame.draw.polygon(screen, ('#000000'), ((465, 40), (460, 35), (435, 60), (440, 65)))
      pygame.draw.circle(screen, ('#000000'), (450, 50), 12)
      pygame.draw.circle(screen, ('#FFBA00'), (450, 50), 6)
      
      pygame.draw.rect(screen, ('#FFBA00'), (350, 25, 50, 50), border_radius = 5)
      pygame.draw.rect(screen, ('#000000'), (370, 45, 20, 10))
      pygame.draw.polygon(screen, ('#000000'), ((360, 50), (370, 40), (370, 60)))
  
    if home_open == True:
      home()
  
    if packs_open == True:
      packs()
  
    if settings.settings_open == True:
      settings.settings(screen)

    if setup_controls_open == True:
      setup_controls()
    
    if pack == 1:
      starter_levels.starter_levels(screen)
    if pack == 2:
      ice_and_propellers.ice_and_propellers(screen)
    
    if variables.win_screen_open == True:
      win_screen(str(pack_names[pack - 1]).upper())
  
    #end stuff
    
    pygame.display.flip()
    clock.tick(60)
    await asyncio.sleep(0)

asyncio.run(main())
