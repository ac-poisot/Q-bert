import pygame as pg
from random import randint
import time

GLOBALDELAY = 100
COILYDELAYSUP=10

def simple_argmax(array):
    res = array[0]
    ires = 0
    lenght = len(array)
    for i in range(lenght):
        if(array[i] > res):
            res = array[i]
            ires = i
    return ires

class Game:
    def __init__(self):
        self.board=[[0],[0,0],[0,0,0],[0,0,0,0],[0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0,0]]
        self.player=[0,0,0]
        self.enemies=[]
        self.coilyid=-1
        self.fps=-1
        self.tickstart = round(time.time() * 1000)
        self.gamestart = round(time.time() * 1000)
        self.level = 1
        self.d = False
        self.discs = [[3,-1,0],[3,4,0]]
        self.score = 0
        self.lives = 3

    def deathreset(self):
        self.player=[0,0,GLOBALDELAY]
        self.enemies=[]
        self.coilyid=-1
        self.lives = self.lives-1

    def resetlevel(self):
        self.board=[[0],[0,0],[0,0,0],[0,0,0,0],[0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0,0]]
        self.player=[0,0,0]
        self.enemies=[]
        self.coilyid=-1
        self.fps=-1
        self.tickstart = round(time.time() * 1000)
        self.gamestart = round(time.time() * 1000)
        self.level = self.level+1
        self.d = False
        self.discs = [[3,-1,0],[3,4,0]] #modifications à effectuer selon niveau
    
    def displaydebug(self):
        if(self.d):
            for i in range(len(self.board)+1):
                print("\r\x1b[1A\x1b[2K", end="", flush=True)
        else:
            self.d = True
        print(self.enemies)
        done = False
        for i in range(len(self.board)):
            for k in range(6-i):
                print(" ", end="")
            for j in range(i+1):
                #print("i =", i, "j =", j)
                if(i == self.player[0] and j == self.player[1]):
                    print("q", end=" ")
                    done = True
                else:
                    for e in self.enemies:
                        if(i == e[0] and j == e[1]):
                            if(e[3] == 0):
                                print("b", end=" ")
                            elif(e[3] == 1 or e[3] == 2):
                                print("c", end=" ")
                            done = True
                if not done:
                    print(self.board[i][j], end=" ")
                done = False
            print("\n", end="")
        #time.sleep(0.00001)

    def paintplayerpos(self):
        initial_val=self.board[self.player[0]][self.player[1]]
        self.board[self.player[0]][self.player[1]] = min(1, self.board[self.player[0]][self.player[1]]+1)
        if initial_val!=self.board[self.player[0]][self.player[1]]:
            self.score+=25
        

    def checkvictory(self):
        for i in range(len(self.board)):
            for j in range(i+1):
                if(self.board[i][j] == 0):
                    return False
        return True

    def checkdeath(self):
        if not test_on_board(self.player):
            on_disk = False
            for disc in self.discs :
                if disc[0]!=self.player[0] and disc[1]!=self.player[1]:
                    on_disk = True
            return on_disk
        #print(self.enemies)
        for i in range(len(self.enemies)):
            if(self.player[0] == self.enemies[i][0]):
                if(self.player[1] == self.enemies[i][1]):
                    return True
        return False

    def delta(self):
        res = (round(time.time() * 1000) - self.tickstart)
        return res

    def summon_red(self):
        side=randint(0,1)
        self.enemies.append([1,side,60,0])

    def summon_coily(self):
        side=randint(0,1)
        self.enemies.append([1,side,60,1])
        self.coilyid = len(self.enemies)-1
    
    def eggfall(self):
        assert(self.coilyid != -1)
        coily = self.enemies[self.coilyid]
        coily=fall(coily)
        if coily[0]==6:
            coily[3]=2
        return coily
    
    def coily_move(self):
        assert(self.coilyid != -1)
        coily = self.enemies[self.coilyid]
        if coily[0]>self.player[0]:
            if coily[1]>self.player[1]:
                coily=move_up_left(coily)
            else:
                coily=move_up_right(coily)
        elif coily[0]<self.player[0]:
            if coily[1]<self.player[1]:
                coily=move_down_right(coily)
            else:
                coily=move_down_left(coily)
        else:
            if coily[1]<self.player[1]:
                coily=move_up_right(coily)
            else:
                coily=move_up_left(coily)
        coily[2]+=COILYDELAYSUP
        return coily
    
    def move_all_enemies(self, training = False):
        for i in range(len(self.enemies)):
            current_ennemy=self.enemies[i]
            if current_ennemy[2]==0:
                if not test_on_board(current_ennemy):
                    self.enemies[i]=self.enemies[-1]
                    if(self.coilyid == (len(self.enemies)-1)):
                        self.coilyid = i
                    elif(self.coilyid == i):
                        self.coilyid = -1
                    self.enemies.pop()
                else:
                    if current_ennemy[3]==0:
                        current_ennemy=fall(current_ennemy)
                    elif current_ennemy[3]==1:
                        current_ennemy=self.eggfall()
                    elif current_ennemy[3]==2:
                        current_ennemy=self.coily_move()
                    self.enemies[i]=current_ennemy
            else:
                #if(not training):
                #    self.enemies[i][2]=max(0,self.enemies[i][2]-self.delta())
                #else:
                    #delta en moyenne égal à 6
                self.enemies[i][2]=max(0,self.enemies[i][2]-1)

    def summon_ennemy(self):
        test_coily=False
        #can replace with test_coily = (self.coilyid != -1)
        for i in range(len(self.enemies)):
            if self.enemies[i][3]==1 or self.enemies[i][3]==2:
                test_coily=True
        if randint(0,1)==1:
            test_coily=True
        if test_coily:
            self.summon_red()
        else:
            self.summon_coily()

    def check_disc(self):
        for i in range(len(self.discs)):
            if self.player[0]==self.discs[i][0] and self.player[1]==self.discs[i][1]:
                return i
        return -1
    
    def activate_disc(self,i):
        #if self.discs[i][2]==0:
        #    if self.discs[i][1]==-1:
        #        self.player=move_up_left(self.player)
        #        self.discs[i]=move_up_left(self.discs[i])
        #    elif self.discs[i][1]==(self.discs[i][0]+1):
        #        self.player=move_up_right(self.player)
        #        self.discs[i]=move_up_right(self.discs[i])
        #    elif self.discs[i][0]==-2 and self.discs[i][1]!=-1:
        #        self.discs[i][1]=-1
        #        self.player[1]=-1
        #        self.discs[i][2]=GLOBALDELAY
        #        self.player[2]=GLOBALDELAY
        #    elif self.discs[i][0]==-2:
        #        self.discs[i][1]=-666
        #        self.player[1]=0
        #        self.player[0]=0
        #        self.discs[i][2]=GLOBALDELAY
        #        self.player[2]=GLOBALDELAY
        #    elif self.discs[i][1]==-2:
        #        self.player=move_up_right(self.player)
        #        self.discs[i]=move_up_right(self.discs[i])
        #    elif self.discs[i][1]==(self.discs[i][0]+2):
        #        self.player=move_up_left(self.player)
        #        self.discs[i]=move_up_left(self.discs[i])
        self.player=[0,0,GLOBALDELAY]
        self.discs[i][1]=-666
    
    def getPlayerInput(self):
        pg.event.get()
        inputs = [0,0,0,0,1]
        if((pg.key.get_pressed()[pg.K_z] or pg.key.get_pressed()[pg.K_UP]) and (self.player[2] == 0)):
            #print("qbert_change2")
            inputs = [1,0,0,0,0]
        elif((pg.key.get_pressed()[pg.K_q] or pg.key.get_pressed()[pg.K_LEFT]) and (self.player[2] == 0)):
            #print("qbert_change2")
            inputs = [0,1,0,0,0]
        elif((pg.key.get_pressed()[pg.K_s] or pg.key.get_pressed()[pg.K_DOWN]) and (self.player[2] == 0)):
            #print("qbert_change2")
            inputs = [0,0,1,0,0]
        elif((pg.key.get_pressed()[pg.K_d] or pg.key.get_pressed()[pg.K_RIGHT]) and (self.player[2] == 0)):
            #print("qbert_change2")
            inputs = [0,0,0,1,0]
        return inputs
    
    def applyInput(self, inputs):
        chosenInput = simple_argmax(inputs)
        #print(GLOBALDELAY)
        if self.player[2]==0:
            if(chosenInput == 0):
                move_up_right(self.player)
            elif(chosenInput == 1):
                move_up_left(self.player)
            elif(chosenInput == 2):
                move_down_left(self.player)
            elif(chosenInput == 3):
                move_down_right(self.player)

    def applyInputGVer(self, inputs, qbert_rect):
        #print(inputs)
        chosenInput = simple_argmax(inputs)
        #print(inputs)
        if self.player[2]==0:
            if(chosenInput == 0):
                #print("qbert_change")
                move_up_right(self.player)
                qbert_rect = qbert_rect.move(50,-75)
            elif(chosenInput == 1):
                #print("qbert_change")
                move_up_left(self.player)
                qbert_rect = qbert_rect.move(-50,-75)
            elif(chosenInput == 2):
                #print("qbert_change")
                move_down_left(self.player)
                qbert_rect = qbert_rect.move(-50,75)
            elif(chosenInput == 3):
                #print("qbert_change")
                move_down_right(self.player)
                qbert_rect = qbert_rect.move(50,75)
        return qbert_rect

#class Entity:
#    def __init__(self):
#        pass

def move_down_left(entity):
    entity[0]+=1
    entity[2]+=GLOBALDELAY
    return entity

def move_down_right(entity):
    entity[0]+=1
    entity[1]+=1
    entity[2]+=GLOBALDELAY
    return entity

def move_up_left(entity):
    entity[0]+=-1
    entity[1]+=-1
    entity[2]+=GLOBALDELAY
    return entity

def move_up_right(entity):
    entity[0]+=-1
    entity[2]+=GLOBALDELAY
    return entity

def test_on_board(entity):
    test=entity[1]<=entity[0]
    test= test and entity[0]>=0
    test= test and entity[1]>=0
    test= test and entity[0]<7
    return test

def fall(entity):
    side=randint(0,1)
    if side==0:
        entity=move_down_left(entity)
    else:
        entity=move_down_right(entity)
    return entity

def lateral_value(entity):
    return entity[0]-2*(entity[0]-entity[1])
