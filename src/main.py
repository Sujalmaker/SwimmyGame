import pygame
import random
import os   # <-- Add this
import sys  # <-- Add this

# Automatically set the working directory to where main.py actually is
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

#Set up the bubble brain
class Bubble():
    #bubble constructer
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = random.randint(1,3)
        self.pic = pygame.image.load("../assets/Bubble.png")
        self.on_screen = True

        #shrink the bubble
        self.pic = pygame.transform.scale(self.pic, (15, 15))
    #bubble update function
    def update(self, screen):
        self.y -= self.speed
        screen.blit(self.pic, (self.x, self.y))
        if self.y < -15:
            self.on_screen = False


#end of bubble class
#Set up the enemy's code

class Enemy():
    def __init__(self, x, y, speed, size):
        self.x = x
        self.y = y
        self.type = random.randint(0,2)
        if self.type == 0:
            self.pic = pygame.image.load("../assets/Fish01_A.png")
            self.pic_2 = pygame.image.load("../assets/Fish01_B.png")
        if self.type == 1:
            self.pic = pygame.image.load("../assets/Fish02_A.png")
            self.pic_2 = pygame.image.load("../assets/Fish02_B.png")
        if self.type == 2:
            self.pic = pygame.image.load("../assets/Fish03_A.png")
            self.pic_2 = pygame.image.load("../assets/Fish03_B.png")

        self.speed = speed
        self.size = size
        self.hitbox =  pygame.Rect(self.x, self.y, int(self.size * 1.25), self.size)
        self.animation_timer_max = 40
        self.animation_timer = self.animation_timer_max
        self.animation_frame = 0


        #shrink enemies
        self.pic = pygame.transform.scale(self.pic, (int(self.size * 1.25), self.size))
        self.pic_2 = pygame.transform.scale(self.pic_2, (int(self.size * 1.25), self.size))

        #Flip enemy if moving left
        if self.speed < 0:
            self.pic = pygame.transform.flip(self.pic, True, False)
            self.pic_2 = pygame.transform.flip(self.pic_2, True, False)

        #Function to update the enemy
    def update(self, screen):
        self.animation_timer -= 1
        if self.animation_timer <= 0:
            self.animation_timer = self.animation_timer_max
            self.animation_frame += 1
            if self.animation_frame > 1:
                self.animation_frame = 0

        self.x += self.speed
        self.hitbox.x += self.speed
        #pygame.draw.rect(screen, (255, 0 , 0), self.hitbox)
        if self.animation_frame == 0:
            screen.blit(self.pic, (self.x, self.y))
        else:
            screen.blit(self.pic_2, (self.x, self.y))


# Start the game

pygame.init()
game_width = 1000
game_height = 650
screen = pygame.display.set_mode((game_width, game_height))
clock = pygame.time.Clock()
running = True

#load all pics for the game
background_pic = pygame.image.load("../assets/Scene_A.png")
background_pic_2 = pygame.image.load("../assets/Scene_B.png")
player_pic =  pygame.image.load("../assets/Fish04_A.png")
player_eating_pic = pygame.image.load("../assets/Fish04_open.png")
player_pic_2 = pygame.image.load("../assets/Fish04_B.png")

#make some variables for the background animation
bg_animation_timer_max = 25
bg_animation_timer = bg_animation_timer_max
bg_animation_frame = 0

#player position variables
player_starting_x = 480
player_starting_y = 310
player_starting_size = 30
player_x = player_starting_x
player_y = player_starting_y
player_speed = 0.3
player_speed_x = 0
player_speed_y = 0
player_size = player_starting_size
player_facing_left = False
player_hitbox = pygame.Rect(player_x, player_y, int(player_size * 1.25), player_size )
player_alive = False 

#make some variables for the player animation
player_eating_timer_max = 10
player_eating_timer = 0
player_swimming_timer_max = 40
player_swimming_timer = player_swimming_timer_max
player_swimming_frame = 0

#Make some Heds up variables(HUD)
score = -1
score_font = pygame.font.SysFont("default", 30)
score_text = score_font.render("score : " + str(score), 1, (255,255,255))
play_button_pic = pygame.image.load("../assets/BtnPlayIcon.png")
play_button_x = game_width / 2 - play_button_pic.get_width() / 2
play_button_y = game_height / 2 - play_button_pic.get_height() / 2 + 150
title_pic = pygame.image.load("../assets/title.png")
title_pic_x = game_width / 2 - title_pic.get_width() / 2
title_pic_y = play_button_y - 150

# Make the enemy spawning timer

enemy_timer_max = 40
enemy_timer = enemy_timer_max

#bubbles spawning timer

bubble_timer = 0

#bubbles array
bubbles = []

#Enemies array
enemies = []

# ***************** Loop Land Below *****************
# Everything under 'while running' will be repeated over and over again
while running:
    # Makes the game stop if the player clicks the X or presses esc
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT ]:
        player_speed_x += player_speed
    if keys[pygame.K_LEFT]:
        player_speed_x -= player_speed
    if keys[pygame.K_UP]:
        player_speed_y -= player_speed
    if keys[pygame.K_DOWN]:
        player_speed_y += player_speed

    #make the playre slow down over time
    if player_speed_x > 1:
        player_speed_x -= 0.05
    if player_speed_x < -1:
        player_speed_x += 0.05
    if player_speed_y > 1:
        player_speed_y -= 0.05
    if player_speed_y < -1:
        player_speed_y += 0.05


    #move the player
    player_x += player_speed_x
    player_y += player_speed_y
    if player_speed_x > 0:
        player_facing_left = False
    else:
        player_facing_left = True


    #Stop player from leaving the screen
    if player_x < 0:
        player_x = 0
        player_speed_x = 0
    if player_x > int(1000 - int(player_size * 1.25)):
        player_x = int(1000 - int(player_size * 1.25))
        player_speed_x = 0
    if player_y < 0:
        player_y = 0
        player_speed_y = 0
    if player_y > int(650 - player_size):
        player_y = int(650 - player_size)
        player_speed_y = 0


    #Do the background animation
    bg_animation_timer -= 1
    if bg_animation_timer <= 0:
        bg_animation_frame += 1
        if bg_animation_frame > 1:
            bg_animation_frame = 0
        bg_animation_timer = bg_animation_timer_max

    if bg_animation_frame == 0:
        screen.blit(background_pic, (0,0))
    else:
        screen.blit(background_pic_2, (0,0))

    # Make enemies spawn at a certain
    enemy_timer -= 1
    if enemy_timer <= 0:
        new_enemy_y = random.randint(0, game_height)
        new_enenmy_speed = random.randint(2, 8)
        new_enemy_size = random.randint(int(player_size / 2), int(player_size * 2))
        if random.randint(0,1) == 0:
            enemies.append(Enemy(-new_enemy_size * 2, new_enemy_y, new_enenmy_speed, new_enemy_size))
        else:
            enemies.append(Enemy(game_width, new_enemy_y, -new_enenmy_speed, new_enemy_size))
        enemy_timer = enemy_timer_max

    #for loop through the array of enemies
    for enemy in enemies:
        enemy.update(screen)
        if int(enemy.x < 0 - enemy.size) and enemy.speed < 0:
            enemies.remove(enemy)
        if int(enemy.x > 1000 + enemy.size) and enemy.speed > 0:
            enemies.remove(enemy)
    
    #make bubbles
    bubble_timer -= 1 
    if bubble_timer <= 0 and player_alive:
        if not player_facing_left:
            bubbles.append(Bubble(player_x + int(player_size * 1.25), player_y + int(player_size/2)))
        else:
            bubbles.append(Bubble(player_x , player_y + int(player_size/2)))
        bubble_timer = random.randint(40, 60)

    for bubble in bubbles:
        if bubble.on_screen:
            bubble.update(screen)
        else:
            bubbles.remove(bubble)

    if player_alive:
        #update hitbox
        player_hitbox.x = player_x
        player_hitbox.y = player_y
        player_hitbox.height = player_size
        player_hitbox.width = int(player_size * 1.25)
        #pygame.draw.rect(screen, (0, 255, 0), player_hitbox)

        for enemy in enemies:
            if player_hitbox.colliderect(enemy.hitbox):
                if player_size > enemy.size:
                    score += enemy.size
                    player_size += int(5)
                    enemies.remove(enemy)
                    player_eating_timer = player_eating_timer_max
                else:
                    player_size -= 5
                    enemies.remove(enemy)
                if player_size <= 10:
                    player_alive = False

        #animation timer for fin flapping
        player_swimming_timer -= 1
        if player_swimming_timer <= 0:
            screen.blit(player_pic_small, (player_x,player_y))
            player_swimming_timer = player_swimming_timer_max
            player_swimming_frame += 1
            if player_swimming_frame > 1:
                player_swimming_frame = 0


        #Draw player
        #animation timer for eating
        if player_eating_timer > 0:
            player_pic_small = pygame.transform.scale(player_eating_pic, (int(player_size * 1.25), player_size))
            player_eating_timer -= 1
        else:
            if player_swimming_frame == 0:
                player_pic_small = pygame.transform.scale(player_pic, (int(player_size * 1.25), player_size))
            else:
                player_pic_small = pygame.transform.scale(player_pic_2, (int(player_size * 1.25), player_size))

        if player_facing_left:
            player_pic_small =  pygame.transform.flip(player_pic_small, True, False)

        screen.blit(player_pic_small, (player_x, player_y ))

    #Draw the score text
    if player_alive:
        score_text = score_font.render("Score : " + str(score), 1, (255,255,255))
    else:
        score_text = score_font.render("Final score : " + str(score), 1, (255,255,255))

    if score >= 0:
        screen.blit(score_text, (30, 30))

    #Draw the play button(when player is not alive)
    if not player_alive:
        screen.blit(play_button_pic, (play_button_x, play_button_y))
        screen.blit(title_pic, (title_pic_x, title_pic_y))
        mouse_x, mouse_y = pygame.mouse.get_pos()
        if pygame.mouse.get_pressed()[0]:
            if mouse_x > play_button_x and mouse_x < play_button_x+play_button_pic.get_width():
                if mouse_y > play_button_y and mouse_y < play_button_y+play_button_pic.get_height():
                    player_alive = True
                    score = 0
                    player_x = player_starting_x
                    player_y = player_starting_y
                    player_size = player_starting_size
                    enemies = []
                    bubbles = []
                    player_speed_x = 0
                    player_speed_y = 0 

    # Tell pygame to update the screen
    pygame.display.flip()
    clock.tick(50)
    pygame.display.set_caption("Swimmy fps: " + str(clock.get_fps()))
