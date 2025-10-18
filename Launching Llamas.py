import pygame
import os
import time
import random
import math
pygame.font.init()


WIDTH, HEIGHT = 1000, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Launching Llamas")


BG = pygame.transform.scale(pygame.image.load("mountainrange.png"), (WIDTH-200, HEIGHT))
bg_width = BG.get_width()

tiles = math.ceil(WIDTH / bg_width) + 1


BORDER = pygame.Rect(0, 0, WIDTH, HEIGHT)

FPS = 60
VEL = 5
LLAMA_WIDTH, LLAMA_HEIGHT = (100,100)

OBSTACLE_WIDTH = 60
OBSTACLE_HEIGHT = 60

jumping = False

FONT = pygame.font.SysFont("impact", 30)

LLAMA_IMAGE0 = pygame.image.load("Llama_0.png")
LLAMA_IMAGE1 = pygame.image.load("Llama_1.png")

LLAMA0 = pygame.transform.scale(LLAMA_IMAGE0, (LLAMA_WIDTH, LLAMA_HEIGHT))
LLAMA1 = pygame.transform.scale(LLAMA_IMAGE1, (LLAMA_WIDTH, LLAMA_HEIGHT))

LLAMAFL0 = pygame.transform.flip (pygame.transform.scale(LLAMA_IMAGE0, (LLAMA_WIDTH, LLAMA_HEIGHT)), True, False)
LLAMAFL1 = pygame.transform.flip (pygame.transform.scale(LLAMA_IMAGE1, (LLAMA_WIDTH, LLAMA_HEIGHT)), True, False)

HAYBAIL_IMAGE0 = pygame.image.load("haybail0.png")
HAYBAIL_IMAGE1 = pygame.image.load("haybail1.png")

HAYBAIL0 = pygame.transform.scale(HAYBAIL_IMAGE0, (OBSTACLE_WIDTH, OBSTACLE_HEIGHT))
HAYBAIL1 = pygame.transform.scale(HAYBAIL_IMAGE1, (OBSTACLE_WIDTH, OBSTACLE_HEIGHT))

def draw(llama, counter, keys_pressed, elapsed_time, obstacles):

    if counter % 2 == 0:
        WIN.blit(LLAMA0, (llama.x, llama.y))
    else:
        WIN.blit(LLAMA1, (llama.x, llama.y))

    for obstacle in obstacles:
        if counter % 2 == 0:
            WIN.blit(HAYBAIL0, (obstacle.x, obstacle.y))
        else:
            WIN.blit(HAYBAIL1, (obstacle.x, obstacle.y))

    time_text = FONT.render(f"Score: {round(elapsed_time)}", 1 , "black")
    WIN.blit(time_text, (WIDTH/2 -60, 10))

    pygame.display.update()


def llama_movement(keys_pressed, llama):
            
    if keys_pressed[pygame.K_s] and llama.y < 365: # DOWN
        llama.y += VEL + 12
    if llama.y > 365:
        llama.y = 365



def main():


    llama = pygame.Rect(210, 365, LLAMA_WIDTH, LLAMA_HEIGHT)
    clock = pygame.time.Clock()
    scroll = 0
    counter = 0
    currentTime = time.time()
    start_time = time.time()
    previousCounterAwardedTime = currentTime
    elapsed_time = 0
    jumping = False

    obstacle_vel = 7

    Y_GRAVITY = 1
    JUMP_HEIGHT = 20
    Y_VELOCITY = JUMP_HEIGHT

    keys_pressed = pygame.key.get_pressed()
    obstacle_add_increment = 2000
    obstacle_count = 0
    obstacles = []
    hit = False
    run = True

    while run:
        obstacle_count += clock.tick(FPS)
        elapsed_time = time.time() - start_time

        if obstacle_count > obstacle_add_increment:
            for _ in range(1):
                obstacle = pygame.Rect(1050, 400, OBSTACLE_WIDTH, OBSTACLE_HEIGHT)
                obstacles.append(obstacle)
        
            obstacle_add_increment = max(850, obstacle_add_increment - 50)
            obstacle_count = 0

        if counter == 22:
            obstacle_vel += 0.07
            
        if counter == 40:
            obstacle_vel += 0.07

        if counter == 54:
            obstacle_vel += 0.07
        


        currentTime = time.time()
        if (currentTime - previousCounterAwardedTime) >= .5:
            counter += 1
            previousCounterAwardedTime = currentTime

        #background
        for i in range(0, tiles):
            WIN.blit(BG, (i * bg_width + scroll, 0))

        #scroll background
        scroll -= 2.5

        #reset scroll
        if abs(scroll) > bg_width:
            scroll = 0


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break


        for obstacle in obstacles[:]:
            obstacle.x -= obstacle_vel
            if obstacle.y < 0:
                obstacles.remove(obstacle)
            elif obstacle.colliderect(llama):
                obstacles.remove(obstacle)
                hit = True
                break

        if hit:
            lost_text = FONT.render("You Lost!", 1, "white")
            time_text = FONT.render(f"SCORE: {round(elapsed_time)}", 1 , "white")
            WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
            WIN.blit(time_text, (WIDTH/2 - time_text.get_width()/2, HEIGHT/2+33 - time_text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(2500)
            main()

        keys_pressed = pygame.key.get_pressed()

        if keys_pressed[pygame.K_SPACE]: # UP
            jumping = True


        if jumping:
            llama.y -= Y_VELOCITY
            Y_VELOCITY -= Y_GRAVITY
            if Y_VELOCITY < -JUMP_HEIGHT:
                jumping = False
                Y_VELOCITY = JUMP_HEIGHT


        llama_movement(keys_pressed, llama)
        draw(llama, counter, keys_pressed, elapsed_time, obstacles)
        
    pygame.quit()

if __name__ == "__main__":
    main()

