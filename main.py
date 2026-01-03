import pygame
import time

pygame.init()

WIDTH = 600
HEIGHT = 600

display_Surface = pygame.display.set_mode((WIDTH,HEIGHT)) #Set the display length and width 
pygame.display.set_caption("Birthday Greeting Card") #Set the captions for the output

img = pygame.image.load("/Users/javinkamalakkanann/Desktop/Pro Python Game Development /Birthday_Animation.py/images/birthday_page.jpg") # Find path of the beginning image 'birthday_page' and load it onto the output.
image = pygame.transform.scale(img, (WIDTH,HEIGHT)) #Change the width and height to ensure the image doesn't leave the output screen.
hello = True

while hello:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            hello = False
    display_Surface.blit(image,(0,0))
    pygame.display.update()
    time.sleep(2)
    img2 = pygame.image.load("/Users/javinkamalakkanann/Desktop/Pro Python Game Development /Birthday_Animation.py/images/birthday_wish.jpg")
    image2 = pygame.transform.scale(img2, (WIDTH,HEIGHT))
    display_Surface.blit(image2, (0,0))
    pygame.display.update()