import pygame
from pygame.locals import *
from Core import *

pygame.init()
#pygame.key.set_repeat(400, 30) # delai avant cte deplacement et temps entre deplacement #pourra servir pour le deplacement des ennemis

fenetre = pygame.display.set_mode((700, 700))
#fond = pygame.image.load("frame/background.jpg") #TODO faire une image de background
g = Game()
liste_cases = g.board #les cubes du jeu, juste pour avoir le bon nombre de cubes charges
liste_blue = [[],[],[],[],[],[],[]]
liste_brown = [[],[],[],[],[],[],[]]
liste_res = [[],[],[],[],[],[],[]]
for i in range(7):
    for j in range(len(liste_cases[i])):
        liste_blue[i].append(pygame.image.load("frame/blue_cube.png").convert_alpha())
        liste_brown[i].append(pygame.image.load("frame/brown_cube.png").convert_alpha())
        liste_res[i].append(liste_blue[i][j])
        fenetre.blit(liste_res[i][j], (300+j*100-50*i,150+75*i))


qbert = pygame.image.load("frame/qbert_left_down.png").convert_alpha() #parce que png c'est bien
qbert_rect = qbert.get_rect()
qbert_beg = (295,90)
qbert_rect.topleft = qbert_beg

#fenetre.blit(fond, (0,0))
continuer = True
while continuer :
    for event in pygame.event.get():
        if event.type == QUIT:
            continuer = False
        if event.type == KEYDOWN :
            if event.key == K_LEFT :
                if qbert_rect.left>=-10 :
                    qbert_rect = qbert_rect.move(-50,75)
                    move_down_left(g.player)
                    if g.checkdeath():
                        g.deathreset()
                        qbert_rect.topleft = qbert_beg
                    elif (g.board[g.player[0]][g.player[1]] == 0):
                        g.board[g.player[0]][g.player[1]] = 1
                        liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
            if event.key == K_RIGHT :
                if qbert_rect.right<=710 :
                    qbert_rect = qbert_rect.move(50,-75)
                    move_up_right(g.player)
                    if g.checkdeath():
                        g.deathreset()
                        qbert_rect.topleft = qbert_beg
                    elif (g.board[g.player[0]][g.player[1]] == 0):
                        g.board[g.player[0]][g.player[1]] = 1
                        liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
            if event.key == K_UP :
                if qbert_rect.left>=-10 :
                    qbert_rect = qbert_rect.move(-50,-75)
                    move_up_left(g.player)
                    if g.checkdeath():
                        g.deathreset()
                        qbert_rect.topleft = qbert_beg
                    elif (g.board[g.player[0]][g.player[1]] == 0):
                        g.board[g.player[0]][g.player[1]] = 1
                        liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
            if event.key == K_DOWN :
                if qbert_rect.right<=710 :
                    qbert_rect = qbert_rect.move(50,75)
                    move_down_right(g.player)
                    if g.checkdeath():
                        g.deathreset()
                        qbert_rect.topleft = qbert_beg
                    elif (g.board[g.player[0]][g.player[1]] == 0):
                        g.board[g.player[0]][g.player[1]] = 1
                        liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
    for i in range(7):
        for j in range(len(liste_cases[i])):
            fenetre.blit(liste_res[i][j], (300+j*100-50*i,150+75*i))
    fenetre.blit(qbert, qbert_rect)
    if g.lives == 0 or g.checkvictory():
        continuer = False
    pygame.display.update()

pygame.quit()
