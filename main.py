import pygame as pg
from pygame.locals import *
import time

from Core import *
#from Graphics import *

pg.init()
fenetre = pg.display.set_mode((640, 480))
loop = True
looper10 = round(time.time() * 1000)
game = Game()
while(loop):
    game.tickstart = round(time.time() * 1000)
    for event in pg.event.get():
        if event.type == QUIT:
            print("should quit")
            loop = False
    if(not loop):
        break

    if(pg.key.get_pressed()[pg.K_z] and (game.player[2] == 0)):
        move_up_right(game.player)
        #print("z pressed")
    elif(pg.key.get_pressed()[pg.K_q] and (game.player[2] == 0)):
        move_up_left(game.player)
        #print("q pressed")
    elif(pg.key.get_pressed()[pg.K_s] and (game.player[2] == 0)):
        move_down_left(game.player)
        #print("s pressed")
    elif(pg.key.get_pressed()[pg.K_d] and (game.player[2] == 0)):
        move_down_right(game.player)
        #print("d pressed")

    if(game.checkvictory()):
        print("victory")
        break
    game.move_all_enemies()
    if(game.checkdeath()):
        print("defeat")
        break
    
    game.paintplayerpos()
    
    game.displaydebug()

    if(round(time.time() * 1000)-looper10 > 10000):
        game.summon_ennemy()
        looper10 = round(time.time() * 1000)

    if(game.player[2]>0):
        game.player[2] = max(0, game.player[2]-game.delta())

    #time.sleep(max(0, (16-game.delta())/1000))

pg.quit()