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

OBSTACLE_WIDTH = 50
OBSTACLE_HEIGHT = 50
OBSTACLE_VEL = 5

FONT = pygame.font.SysFont("impact", 30)


LLAMA_IMAGE0 = pygame.image.load("Llama_0.png")
LLAMA_IMAGE1 = pygame.image.load("Llama_1.png")

LLAMA0 = pygame.transform.scale(LLAMA_IMAGE0, (LLAMA_WIDTH, LLAMA_HEIGHT))
LLAMA1 = pygame.transform.scale(LLAMA_IMAGE1, (LLAMA_WIDTH, LLAMA_HEIGHT))

LLAMAFL0 = pygame.transform.flip (pygame.transform.scale(LLAMA_IMAGE0, (LLAMA_WIDTH, LLAMA_HEIGHT)), True, False)
LLAMAFL1 = pygame.transform.flip (pygame.transform.scale(LLAMA_IMAGE1, (LLAMA_WIDTH, LLAMA_HEIGHT)), True, False)

HAYBAIL_IMAGE0 = pygame.image.load("haybail0.png")

HAYBAIL0 = pygame.transform.scale(HAYBAIL_IMAGE0, (OBSTACLE_WIDTH, OBSTACLE_HEIGHT))

def draw(llama, counter, keys_pressed, elapsed_time, obstacles):


    
    if keys_pressed[pygame.K_a]:
        if counter % 2 == 0:
            WIN.blit(LLAMAFL0, (llama.x, llama.y))
        else:
            WIN.blit(LLAMAFL1, (llama.x, llama.y))

    else:
        if counter % 2 == 0:
            WIN.blit(LLAMA0, (llama.x, llama.y))
        else:
            WIN.blit(LLAMA1, (llama.x, llama.y))

    for obstacle in obstacles:
        WIN.blit(HAYBAIL0, (obstacle.x, obstacle.y))

    time_text = FONT.render(f"SCORE: {round(elapsed_time)}", 1 , "black")
    WIN.blit(time_text, (10, 10))

    pygame.display.update()


def llama_movement(keys_pressed, llama):
    if keys_pressed[pygame.K_a] and llama.x > -20: # LEFT
        llama.x -= VEL
    if keys_pressed[pygame.K_d] and llama.x < 720: # RIGHT
        llama.x += VEL
    if keys_pressed[pygame.K_w] and llama.y > 0: # UP
        llama.y -= VEL
    if keys_pressed[pygame.K_s] and llama.y < 363: # DOWN
        llama.y += VEL + 5




def main():
    llama = pygame.Rect(125, 365, LLAMA_WIDTH, LLAMA_HEIGHT)
    clock = pygame.time.Clock()
    scroll = 0
    counter = 0
    currentTime = time.time()
    start_time = time.time()
    previousCounterAwardedTime = currentTime
    elapsed_time = 0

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
            for _ in range(3):
                obstacle_x = random.randint(0, WIDTH - OBSTACLE_WIDTH)
                obstacle = pygame.Rect(obstacle_x, 0 - OBSTACLE_HEIGHT, OBSTACLE_WIDTH, OBSTACLE_HEIGHT)
                obstacles.append(obstacle)

            obstacle_add_increment = max(700, obstacle_add_increment - 50)
            obstacle_count = 0

        currentTime = time.time()
        if (currentTime - previousCounterAwardedTime) >= .5:
            counter += 1
            previousCounterAwardedTime = currentTime

        #background
        for i in range(0, tiles):
            WIN.blit(BG, (i * bg_width + scroll, 0))

        #scroll background
        scroll -= 1.5

        #reset scroll
        if abs(scroll) > bg_width:
            scroll = 0


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
                
        for obstacle in obstacles[:]:
            obstacle.y += OBSTACLE_VEL
            if obstacle.y > HEIGHT:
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

        llama_movement(keys_pressed, llama)

        draw(llama, counter, keys_pressed, elapsed_time, obstacles)
        
    pygame.quit()

if __name__ == "__main__":
    main()