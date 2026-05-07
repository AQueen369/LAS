import pygame
import random

#initialize pygame
pygame.init()

#custome evnt ids for colour change events
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

#DEFINE BASIC COLOURS USEING PYGAME.GO
# BACKGROUND COLOURS
BLUE = pygame.Color('blue')
LIGHTBLUE = pygame.Color('lightblue')
DARKBLUE = pygame.Color('darkblue')

#sprite colour
VIOLET = pygame.Color('violet')
WHITE = pygame.Color('white')
GREEN = pygame.Color('green')
GREY = pygame.Color('grey')


#sprite class reps moving object
class Sprite(pygame.sprite.Sprite):

    #constructor method
    def __init__(self, color, height, width):
        #call parent class (sprite) constructor
        super().__init__()
        #create the sprite's surface with dimension and colour
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        #get sprtite rect define position and size
        self.rect = self.image.get_rect()
        #sset initiallll velocity with rando m direction
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]
        
        #method to update sprites pposition
    def update(self):
        #move sprite by its velocity
        self.rect.move_ip(self.velocity)
        #flag to drag if sprite hit boundary
        boundary_hit = False
        #check for collision with left or right bound and reverse direct
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        #chek for collisionwith top botttom and backwards
        if self.rect.top <= 0 or self.rect.right >= 500:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        
        #if a bound hit post event to change colors