import pygame
from pygame.locals import *
from Core import *
import time
import os

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

MAX_SCORE= 7000
MAX_IA_TURN = 10000
SPAWNDELAY = 20

def play(draw=True, player=None, on_start=None, on_step=None, training = False, balls=True, coily=True):
    #if not draw or training:
    #    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    #    os.environ['SDL_AUDIODRIVER'] = 'dummy'
    #pygame.init()
    global SPAWNDELAY
    if(not training):
        pygame.init()
    else:
        SPAWNDELAY=0.2
    ia_clock=MAX_IA_TURN
    #pygame.key.set_repeat(400, 30) # delai avant cte deplacement et temps entre deplacement #pourra servir pour le deplacement des ennemis
    g=Game(True)
    if draw:
        fenetre = pygame.display.set_mode((700, 700))
        fond = pygame.image.load("frame/background.png")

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

        liste_ennemies = []
        fenetre.blit(fond, (0,0))
    continuer = True
    SpawnLoop=0
    stagnation=0
    begin = round(time.time() * 1000)
    while continuer :
        #print("loop: %d",ia_clock)
        g.tickstart = round(time.time() * 1000)
        #print(g.player[2])
        if(not training):
            for event in pygame.event.get():
                if event.type == QUIT:
                    continuer = False
        if player==None:
            inputs = g.getPlayerInput()
        else:
            inputs = player(g)
            ia_clock-=1
        if(draw):
            #old_x = g.player[0]
            #old_y = g.player[1]
            qbert_rect = g.applyInputGVer(inputs, qbert_rect)
            #if((g.player[0] != old_x) or (g.player[1] != old_y)):
            #    print("moved")
            #else:
            #    print("did not move")
        else:
            #old_x = g.player[0]
            #old_y = g.player[1]
            g.applyInput(inputs)
            #if((g.player[0] != old_x) or (g.player[1] != old_y)):
            #    print("moved")
            #else:
            #    print("did not move")
        if g.checkdeath():
            g.deathreset()
            if draw:
                liste_ennemies=[]
                qbert_rect.topleft = qbert_beg
        elif g.check_disc() != -1:#TODO actualiser par rapport mvt réel disques (disque temp allégés)
            g.activate_disc(g.check_disc())
            if draw:
                qbert_rect.topleft = qbert_beg
        elif (g.board[g.player[0]][g.player[1]] == 0):
            oldscore = g.score
            g.paintplayerpos()
            newscore = g.score
            if(oldscore == newscore):
                stagnation+=1
            else:
                stagnation=0
            if draw:
                liste_res[g.player[0]][g.player[1]] = liste_brown[g.player[0]][g.player[1]]
        if draw:
            fenetre.blit(fond, (0,0))
            for i in range(7):
                for j in range(len(liste_cases[i])):
                    fenetre.blit(liste_res[i][j], (300+j*100-50*i,150+75*i))
            for i in range(len(discs)):
                if discs[i][2] == 0:
                    fenetre.blit(liste_discs[i], (300+100*discs[i][1]-50*discs[i][0], 150+75*discs[i][0]))
            fenetre.blit(qbert, qbert_rect)
        if g.lives == 0  or ia_clock==0 or stagnation==5000:
            continuer = False
        if g.checkvictory():
            g.resetlevel()
            if draw:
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

        #ennemies
        if(SpawnLoop > GLOBALDELAY*SPAWNDELAY):
            SpawnLoop=0
            if(coily == True):
                g.summon_ennemy()
            elif(balls == True):
                g.summon_red()
            if (draw and (coily or balls)):
                if (g.enemies[-1][3]==0):
                    liste_ennemies.append(pygame.image.load("frame/red_ball.png").convert_alpha())
                if (g.enemies[-1][3]==1):
                    liste_ennemies.append(pygame.image.load("frame/purple_ball.png").convert_alpha())#passer à une balle violette
            #looper10 = round(time.time() * 1000)
        g.move_all_enemies(training=training)
        if draw and g.coilyid!=-1 and g.enemies[g.coilyid][0]==6 and (coily):
            liste_ennemies[g.coilyid]=(pygame.image.load("frame/coily.png").convert_alpha())
        i=0
        while i<(len(g.enemies)):
            current_ennemy=g.enemies[i]
            if not test_on_board(current_ennemy):
                g.enemies[i]=g.enemies[-1]
                if draw:
                    liste_ennemies[i]=liste_ennemies[-1]
                if(g.coilyid == (len(g.enemies)-1)):
                    g.coilyid = i
                elif(g.coilyid == i):
                    g.coilyid = -1
                g.enemies.pop()
                if draw:
                    liste_ennemies.pop()
            i+=1
        if draw:
            for i in range(len(g.enemies)):
                fenetre.blit(liste_ennemies[i], (300+100*g.enemies[i][1]-50*g.enemies[i][0], 100+75*g.enemies[i][0]))

        if draw:
            pygame.display.update()
        #print("delta:",g.delta())
        if(g.player[2]>0):
            if(not training):
                g.player[2] = max(0, g.player[2]-g.delta())
            else:
                g.player[2] = max(0, g.player[2]-1)
        if(not training):
            SpawnLoop=SpawnLoop+g.delta()
        else:
            SpawnLoop=SpawnLoop+1
    pygame.quit()
    end = round(time.time() * 1000)
    #print("single game duration:", end-begin)
    return g.score

########################## MAIN ##############################################

def main() :
    player = None
    score = play(draw=True,player=player)
    print(score)

if __name__ == "__main__":
    main()
