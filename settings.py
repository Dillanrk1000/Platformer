import pygame

pygame.init()

character_colors = ['#0000FF', '#FF8000', '#FF0000', '#00FF00', '#F0E010']
#character_colors = ['#0000FF', '#FF8000', '#FF0000', '#00FF00', '#F0E010', '#FF0800', '#1C09EB'] #just for testing purposes

settings_open = False
change_character = False
options_open = False

color_number = 0
key_type = 'touchscreen'

cabin = pygame.font.Font('cabin.ttf', 65)
cabin_large = pygame.font.Font('cabin.ttf', 45)
cabin_medium = pygame.font.Font('cabin.ttf', 40)
cabin_smallest = pygame.font.Font('cabin.ttf', 15)

def settings(screen):
  global change_character, options_open, settings_open, color_number

  back_button_text = cabin.render('Back', True, '#000000')
  back_button_text_rect = back_button_text.get_rect(center = (250, 425))

  if change_character == False and options_open == False:
    pygame.draw.rect(screen, ('#B0B0B0'), (50, 250, 400, 100), border_radius = 10)
    change_character_text = cabin_large.render('Change Character', True, '#000000')
    change_character_text_rect = change_character_text.get_rect(center = (250, 300))
    screen.blit(change_character_text, change_character_text_rect)

    pygame.draw.rect(screen, ('#B0B0B0'), (50, 125, 400, 100), border_radius = 10)
    options_text = cabin.render('Options', True, '#000000')
    options_text_rect = options_text.get_rect(center = (250, 175))
    screen.blit(options_text, options_text_rect)
    
    pygame.draw.rect(screen, ('#FFBA00'), (100, 375, 300, 100), border_radius = 10)
    screen.blit(back_button_text, back_button_text_rect)
  
  #change character

  if change_character == True:
    pygame.draw.rect(screen, ('#0000FF'), (25, 25, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#FF8000'), (125, 25, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#FF0000'), (225, 25, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#00FF00'), (325, 25, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#F0E010'), (425, 25, 50, 50), border_radius = 5)
    
    if '#FF0800' in character_colors:
      pygame.draw.rect(screen, ('#FF0800'), (25, 125, 50, 50), border_radius = 5)
      pygame.draw.rect(screen, ('#7C4000'), (45, 100, 10, 25), border_radius = 5)
      pygame.draw.rect(screen, ('#599400'), (55, 107.5, 20, 10), border_radius = 5)
      apple_text = cabin_smallest.render('Jump higher', True, '#000000')
      apple_text_rect = apple_text.get_rect(center = (50, 195))
      screen.blit(apple_text, apple_text_rect)
    if '#1C09EB' in character_colors:
      pygame.draw.rect(screen, ('#1C09EB'), (125, 125, 50, 50), border_radius = 5)
      pygame.draw.rect(screen, ('#FFFFFF'), (137.5, 137.5, 25, 25), border_radius = 5)

    for i in range(len(character_colors) + 1):
      if i <= 5:
        if i - 1 == color_number:
          pygame.draw.rect(screen, ('#FFBA00'), (100 * i - 85, 15, 70, 70), 5, border_radius = 5)
      elif i == 6:
        if i - 1 == color_number:
          pygame.draw.rect(screen, ('#FFBA00'), ((100 * i - 85) % 500, 90, 70, 95), 5, border_radius = 5)
      elif i <= 10:
        if i - 1 == color_number:
          pygame.draw.rect(screen, ('#FFBA00'), ((100 * i - 85) % 500, 115, 70, 70), 5, border_radius = 5)

    pygame.draw.rect(screen, ('#FFBA00'), (100, 375, 300, 100), border_radius = 10)
    screen.blit(back_button_text, back_button_text_rect)

  #options

  if options_open == True:
    options_title = cabin.render('Options', True, '#000000')
    options_title_rect = options_title.get_rect(center = (250, 50))
    screen.blit(options_title, options_title_rect)
    
    #arrow keys/wasd
    if key_type == 'arrow keys':
      pygame.draw.rect(screen, ('#000000'), (30, 120, 210, 150), 10, border_radius = 10)
      
    pygame.draw.rect(screen, ('#B0B0B0'), (50, 200, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#B0B0B0'), (110, 200, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#B0B0B0'), (170, 200, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#B0B0B0'), (110, 140, 50, 50), border_radius = 5)
    left_arrow = cabin.render('⬅️', True, '#000000')
    right_arrow = cabin.render('➡️', True, '#000000')
    up_arrow = cabin.render('⬆️', True, '#000000')
    arrow_keys_text = cabin_medium.render('ARROW KEYS', True, '#000000')
    left_arrow_rect = left_arrow.get_rect(center = (75, 225))
    right_arrow_rect = right_arrow.get_rect(center = (195, 225))
    up_arrow_rect = up_arrow.get_rect(center = (135, 165))
    arrow_keys_text_rect = arrow_keys_text.get_rect(center = (135, 300))
    screen.blit(left_arrow, left_arrow_rect)
    screen.blit(right_arrow, right_arrow_rect)
    screen.blit(up_arrow, up_arrow_rect)
    screen.blit(arrow_keys_text, arrow_keys_text_rect)

    if key_type == 'wasd':
      pygame.draw.rect(screen, ('#000000'), (260, 120, 210, 150), 10, border_radius = 10)
      
    pygame.draw.rect(screen, ('#B0B0B0'), (280, 200, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#B0B0B0'), (340, 200, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#B0B0B0'), (400, 200, 50, 50), border_radius = 5)
    pygame.draw.rect(screen, ('#B0B0B0'), (340, 140, 50, 50), border_radius = 5)
    a_text = cabin_large.render('A', True, '#000000')
    d_text = cabin_large.render('D', True, '#000000')
    w_text = cabin_large.render('W', True, '#000000')
    wasd_text = cabin_medium.render('WASD', True, '#000000')
    a_text_rect = a_text.get_rect(center = (305, 225))
    d_text_rect = d_text.get_rect(center = (425, 225))
    w_text_rect = w_text.get_rect(center = (365, 165))
    wasd_text_rect = wasd_text.get_rect(center = (365, 300))
    screen.blit(a_text, a_text_rect)
    screen.blit(d_text, d_text_rect)
    screen.blit(w_text, w_text_rect)
    screen.blit(wasd_text, wasd_text_rect)

    pygame.draw.rect(screen, ('#FFBA00'), (100, 375, 300, 100), border_radius = 10)
    screen.blit(back_button_text, back_button_text_rect)
