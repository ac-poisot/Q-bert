import pygame as pg
from pygame.locals import *
import time

from Core import *
#from Graphics import *

MAX_SCORE=1000000 #arret si atteint
MAX_DURATION = 60  # In seconds
TICK_DURATION = 50  # In milliseconds
MAX_TICK = int(1000 * MAX_DURATION / TICK_DURATION)



def play(draw=True, player=None, max_tick=MAX_TICK, on_start=None, on_step=None):
    """ arguments :
    - draw : permet de savoir si on dessine
    - player : sert a savoir si l'ia joue ou si un joueur humain joue
    - max_tick : le nombre maximal de tick
    - on_start : permet de savoir si on est au debut du jeu
    - on_step :  assume que c'etait quand flappy sautait, pour nous cela sera le deplacement (on_move ?)

    return :
    - score : le score
    """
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
            game.resetlevel()
        i=game.check_disc()
        if i!=-1:
            game.activate_disc(i)
        game.move_all_enemies()
        if(game.checkdeath()):
            if game.lives==0:
                print("defeat")
                break
            else :
                game.deathreset()

        #game.paintplayerpos()

        #game.displaydebug() #ca fait moins psychedelique sans

        if(round(time.time() * 1000)-looper10 > 80000/(game.level+10)):
            game.summon_ennemy()
            looper10 = round(time.time() * 1000)

        if(game.player[2]>0):
            game.player[2] = max(0, game.player[2]-game.delta())

        #time.sleep(max(0, (16-game.delta())/1000))

    pg.quit()
    return game.score

########################## MAIN ##############################################

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("--max_duration", "-maxd", type=int,
                        help="maximum duration of a game in seconds")
    parser.add_argument("--max_tick", "-maxt", type=int, default=MAX_TICK,
                        help="maximum duration of a game in ticks")

    args = parser.parse_args()
    return args


def main() :
    max_tick = int(1000 * args.max_duration / TICK_DURATION) if args.max_duration is not None else args.max_duration
    player = None
    # charger les images ?
    # pygame.image.load("frame/blue_cube")
    # pygame.image.load("frame/brown_cube")
    # pygame.image.load("frame/qbert_left_down")
    # pygame.image.load("frame/qbert_left_up")
    # pygame.image.load("frame/qbert_right_down")
    # pygame.image.load("frame/qbert_right_up")
    # image = tout le bordel de pygame
    score = play(draw=True, max_tick=max_tick, player=player)
    print(score)

if __name__ == "__main__":
    main(parse_args)