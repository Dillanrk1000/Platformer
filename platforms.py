import pygame
import variables

pygame.init()

def platform(screen, x, y, w, h, invisible = False):

  if invisible == False:
    pygame.draw.rect(screen, ('#00C832'), (x, y, w, h), border_radius = 5)

  if variables.x_pos + variables.size > x and variables.x_pos < x + w and variables.y_pos + variables.size > y and variables.y_pos < y + h:
    smallest_overlap = min(variables.x_pos + variables.size - x, x + w - variables.x_pos, variables.y_pos + variables.size - y, y + h - variables.y_pos)

    if smallest_overlap == variables.x_pos + variables.size - x:
      variables.x_pos = x - variables.size
    if smallest_overlap == x + w - variables.x_pos:
      variables.x_pos = x + w
    if smallest_overlap == variables.y_pos + variables.size - y and variables.y_velo >= 0:
      variables.y_pos = y - variables.size
      variables.y_velo = 0
      variables.jumping = False
    if smallest_overlap == y + h - variables.y_pos and variables.y_velo <= 0:
      variables.y_pos = y + h
      variables.y_velo = 0

def death_platform(screen, x, y, w, h):

  pygame.draw.rect(screen, ('#E60000'), (x, y, w, h), border_radius = 5)

  if abs((variables.x_pos + variables.size / 2) - (x + w / 2)) < variables.size / 2 + w / 2:
    if abs((variables.y_pos + variables.size / 2) - (y + h / 2)) < variables.size / 2 + h / 2:
      variables.x_pos = 25
      variables.y_pos = 450
      variables.y_velo = 0
      variables.jumping = False

def ice_platform(screen, x, y, w, h):
  
  pygame.draw.rect(screen, ('#BEEEF9'), (x, y, w, h), border_radius = 5)

  if variables.x_pos + variables.size > x and variables.x_pos < x + w and abs((variables.y_pos + variables.size) - y) <= 5:
    variables.on_ice = True
  else:
    variables.on_ice = False

  if variables.x_pos + variables.size > x and variables.x_pos < x + w and variables.y_pos + variables.size > y and variables.y_pos < y + h:
    smallest_overlap = min(variables.x_pos + variables.size - x, x + w - variables.x_pos, variables.y_pos + variables.size - y, y + h - variables.y_pos)

    if smallest_overlap == variables.x_pos + variables.size - x:
      variables.x_pos = x - variables.size
    if smallest_overlap == x + w - variables.x_pos:
      variables.x_pos = x + w
    if smallest_overlap == variables.y_pos + variables.size - y and variables.y_velo >= 0:
      variables.y_pos = y - variables.size
      variables.y_velo = 0
      variables.jumping = False
    if smallest_overlap == y + h - variables.y_pos and variables.y_velo <= 0:
      variables.y_pos = y + h
      variables.y_velo = 0
