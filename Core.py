from random import randint

def start():
    board=[[0],[0,0],[0,0,0],[0,0,0,0],[0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0,0]]
    player=[0,0,0]
    ennemies=[]
    return 0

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

def summon_red(ennemies):
    side=randint(0,1)
    ennemies.append([1,side,60,0])
    return 0

def summon_coily(ennemies):
    side=randint(0,1)
    ennemies.append([1,side,60,1])
    return 0

def fall(entity):
    side=randint(0,1)
    if side==0:
        entity=move_down_left(entity)
    else:
        entity=move_down_right(entity)
    return entity

def eggfall(coily):
    coily=fall(coily)
    if coily[0]==6:
        coily[3]=2
    return coily

def lateral_value(entity):
    return entity[0]-2*(entity[0]-entity[1])

def coily_move(coily,player):
    if lateral_value(coily)<lateral_value(player):
        coily=move_up_right(coily)
    elif lateral_value(coily)>lateral_value(player):
        coily=move_up_left(coily)
    elif coily[0]<player[0]:
        coily=move_down_left(coily)
    else:
        coily=move_up_right(coily)
    coily[2]+=5
    return coily

def move_all_ennemies(ennemies,player):
    for i in range(len(ennemies)):
        current_ennemy=ennemies[i]
        if current_ennemy[2]==0:
            if not test_on_board(current_ennemy):
                ennemies[i]=ennemies[-1]
                ennemies.pop()
            else:
                if current_ennemy[3]==0:
                    current_ennemy=fall(current_ennemy)
                elif current_ennemy[3]==1:
                    current_ennemy=eggfall(current_ennemy)
                elif current_ennemy[3]==2:
                    current_ennemy=coily_move(current_ennemy,player)
                ennemies[i]=current_ennemy
        else:
            ennemies[i][2]+=-1
    return ennemies

def summon_ennemy(ennemies):
    test_coily=False
    for i in range(len(ennemies)):
        if ennemies[i][3]==1 or ennemies[i][3]==2:
            test_coily=True
    if randint(0,1)==1:
        test_coily=True
    if test_coily:
        summon_red(ennemies)
    else:
        summon_coily(ennemies)
    return 0
