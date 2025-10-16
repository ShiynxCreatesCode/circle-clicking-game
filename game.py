# Importing
import pygame
import sys
import math
import random

# Initiation game
pygame.init()
ScreenSize = pygame.display.set_mode((1280, 720))

# Starting positions and Colours
PosCircle = (1280 / 2, 720 / 2)
PosCounter = (1280 / 2 - 17, 720 / 2 - 30)
PosSmallCircle = (1280 / 2, 720 / 2)
ColourBackground = (128, 128, 128)
ColourCircle = (255, 0, 0)

# Counters and Fonts
counter = 1
TextCounter = pygame.font.Font(None, 100)
score = 0
TextScore = pygame.font.Font(None, 50)

# Collision check
def CircleCollisionCheck():
    PosMouse = pygame.mouse.get_pos()
    if math.sqrt((PosMouse[0] - PosCircle[0])**2 + (PosMouse[1] - PosCircle[1])**2) <= 50:
        return True
    return False

# Main
while True:

    # Random Integer for Colour and Position
    r1 = random.randint(50, 1230)
    r2 = random.randint(50, 670)
    r3 = random.randint(0, 255)
    r4 = random.randint(0, 255)
    r5 = random.randint(0, 255)

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if CircleCollisionCheck():
                    score += 1
                    counter += 1
                    PosCircle = (r1, r2)
                    PosSmallCircle = (r1, r2)
                    PosCounter = (r1 - 17, r2 - 30)

                    # Random Hitnumber colour / counter reset
                    if counter >= 10:
                        counter = 1
                        ColourCircle = (r3, r4, r5)

    VisableScore = TextScore.render(f'{score}', True, (255, 255, 255))
    VisableCounter = TextCounter.render(f'{counter}', True, (ColourCircle))

    ScreenSize.fill((ColourBackground))
    pygame.draw.circle(ScreenSize, (ColourCircle), (PosCircle), 50)
    pygame.draw.circle(ScreenSize, (ColourBackground), (PosSmallCircle), 45)
    ScreenSize.blit(VisableCounter, (PosCounter))
    ScreenSize.blit(VisableScore, (1280 / 2,50))


    pygame.display.update()
