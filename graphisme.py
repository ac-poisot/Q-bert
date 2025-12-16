import pygame
from pygame.locals import *
from Core import *

MAX_SCORE=7000

def play(draw=True, player=None, on_start=None, on_step=None):
    pygame.init()
    #pygame.key.set_repeat(400, 30) # delai avant cte deplacement et temps entre deplacement #pourra servir pour le deplacement des ennemis

    fenetre = pygame.display.set_mode((700, 700))
    fond = pygame.image.load("frame/background.png")
    g = Game()

    # plateau de jeu
    liste_cases = g.board
    liste_blue = [[],[],[],[],[],[],[]]
    liste_brown = [[],[],[],[],[],[],[]]
    liste_res = [[],[],[],[],[],[],[]]
    for i in range(7):
        for j in range(len(liste_cases[i])):
            liste_blue[i].append(pygame.image.load("frame/blue_cube.png").convert_alpha())
            liste_brown[i].append(pygame.image.load("frame/brown_cube.png").convert_alpha())
            liste_res[i].append(liste_blue[i][j])
            fenetre.blit(liste_res[i][j], (300+j*100-50*i,150+75*i))


    #qbert
    qbert = pygame.image.load("frame/qbert_left_down.png").convert_alpha() #parce que png c'est bien
    qbert_rect = qbert.get_rect()
    qbert_beg = (295,90)
    qbert_rect.topleft = qbert_beg

    #discs
    discs = g.discs
    liste_discs = []
    for i in range(len(discs)):
        liste_discs.append(pygame.image.load("frame/disk.png").convert_alpha())
        fenetre.blit(liste_discs[i], (300+100*discs[i][1]-50*discs[i][0], 150+75*discs[i][0]))

    fenetre.blit(fond, (0,0))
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
                        elif g.check_disc() != -1:#TODO actualiser par rapport mvt réel disques (disque temp allégés)
                            g.activate_disc(g.check_disc())
                            qbert_rect.topleft = qbert_beg
                        elif (g.board[g.player[0]][g.player[1]] == 0):
                            g.paintplayerpos()
                            liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
                if event.key == K_RIGHT :
                    if qbert_rect.right<=710 :
                        qbert_rect = qbert_rect.move(50,-75)
                        move_up_right(g.player)
                        if g.checkdeath():
                            g.deathreset()
                            qbert_rect.topleft = qbert_beg
                        elif g.check_disc() != -1:
                            g.activate_disc(g.check_disc())
                            qbert_rect.topleft = qbert_beg
                        elif (g.board[g.player[0]][g.player[1]] == 0):
                            g.paintplayerpos()
                            liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
                if event.key == K_UP :
                    if qbert_rect.left>=-10 :
                        qbert_rect = qbert_rect.move(-50,-75)
                        move_up_left(g.player)
                        if g.checkdeath():
                            g.deathreset()
                            qbert_rect.topleft = qbert_beg
                        elif g.check_disc() != -1:
                            g.activate_disc(g.check_disc())
                            qbert_rect.topleft = qbert_beg
                        elif (g.board[g.player[0]][g.player[1]] == 0):
                            g.paintplayerpos()
                            liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
                if event.key == K_DOWN :
                    if qbert_rect.right<=710 :
                        qbert_rect = qbert_rect.move(50,75)
                        move_down_right(g.player)
                        if g.checkdeath():
                            g.deathreset()
                            qbert_rect.topleft = qbert_beg
                        elif g.check_disc() != -1:
                            g.activate_disc(g.check_disc())
                            qbert_rect.topleft = qbert_beg
                        elif (g.board[g.player[0]][g.player[1]] == 0):
                            g.paintplayerpos()
                            liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]

        fenetre.blit(fond, (0,0))
        for i in range(7):
            for j in range(len(liste_cases[i])):
                fenetre.blit(liste_res[i][j], (300+j*100-50*i,150+75*i))
        for i in range(len(discs)):
            if discs[i][2] == 0:
                fenetre.blit(liste_discs[i], (300+100*discs[i][1]-50*discs[i][0], 150+75*discs[i][0]))
        fenetre.blit(qbert, qbert_rect)
        if g.lives == 0:
            continuer = False
        if g.checkvictory():
            g.resetlevel()
            liste_blue = [[],[],[],[],[],[],[]]
            liste_brown = [[],[],[],[],[],[],[]]
            liste_res = [[],[],[],[],[],[],[]]
            for i in range(7):
                for j in range(len(liste_cases[i])):
                    liste_blue[i].append(pygame.image.load("frame/blue_cube.png").convert_alpha())
                    liste_brown[i].append(pygame.image.load("frame/brown_cube.png").convert_alpha())
                    liste_res[i].append(liste_blue[i][j])
                    fenetre.blit(liste_res[i][j], (300+j*100-50*i,150+75*i))
            qbert_rect.topleft = qbert_beg
        pygame.display.update()

    pygame.quit()
    return g.score

########################## MAIN ##############################################

def main() :
    player = None
    score = play(draw=True,player=player)
    print(score)

if __name__ == "__main__":
    main()
