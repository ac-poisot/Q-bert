from random import randint
import time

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
    
    def paintplayerpos(self):
        self.board[self.player[0]][self.player[1]] = min(self.level, self.board[self.player[0]][self.player[1]]+1)

    def checkvictory(self):
        for i in range(len(self.board)):
            for j in range(i):
                if(self.board[i][j] == 0):
                    return False
        return True

    def checkdeath(self):
        if not test_on_board(self.player):
            return True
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
        if lateral_value(coily)<lateral_value(self.player):
            coily=move_up_right(coily)
        elif lateral_value(coily)>lateral_value(self.player):
            coily=move_up_left(coily)
        elif coily[0]<self.player[0]:
            coily=move_down_left(coily)
        else:
            coily=move_up_right(coily)
        coily[2]+=5
        return coily
    
    def move_all_enemies(self):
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
                        current_ennemy=self.eggfall(current_ennemy)
                    elif current_ennemy[3]==2:
                        current_ennemy=self.coily_move(current_ennemy,self.player)
                    self.enemies[i]=current_ennemy
            else:
                self.enemies[i][2]+=-1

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

#class Entity:
#    def __init__(self):
#        pass

def move_down_left(entity):
    entity[0]+=1
    entity[2]+=30
    return entity

def move_down_right(entity):
    entity[0]+=1
    entity[1]+=1
    entity[2]+=30
    return entity

def move_up_left(entity):
    entity[0]+=-1
    entity[1]+=-1
    entity[2]+=30
    return entity

def move_up_right(entity):
    entity[0]+=-1
    entity[2]+=30
    return entity

def test_on_board(entity):
    test=entity[1]>entity[0]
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
