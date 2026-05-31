#turtle Person_Eat_Coins game
#The first level is that person getsn gold coins,eat up all gold coins is to win.
#Add boss in the second level. The person will die when he meets boss. Eat up all the gold coins and win.
#division of labour:
#赵柏淇 draw the PEC,about the player
#任星语 Game background ，Art，add gold coins,get coins,massion pass
#宋函洁 add boss,move the boss randomly,boss kill person,mission fail

import turtle as t
import random

screensize=900
t.bgcolor('lightsteelblue')
t.title('PEC_by_team1')
t.register_shape('wall.gif')
t.register_shape('person.gif')
t.register_shape('boss.gif')
t.register_shape('coin.gif')
t.register_shape('level1.gif')
t.register_shape('lose.gif')
t.register_shape('red flag.gif')
t.tracer(0)

levels=[]
level_1 = [
"WWWWWWWWWWWWWWWWWWWWWWWWW",
"WWWWB    WWWWWWWWWWWWWWWW",
"WWW          WWC WWWWWWWW",
"WWW  WW               WWW",
"WWW WWW    CWWW       WWW",
"WWW  W    WWWWC        WW",
"WWWW                  WWW",
"WWWW  WWW     WW   CWWWWW",
"WW   WWW    WWWWWW    WWW",
"WW          WWWWWWW   WWW",
"WW  BWW             WWWWW",
"WWC  WWW    WWWWWW    WWW",
"WWW  W     WWWWW     WWWW",
"WWWW         WWWW      WW",
"WWWW    WW  WWWC    WWWW",
"WWC   WWWW     WW W  WWWW",
"WW         WWWWW    P  WW",
"WW   WW  WWWWWWWW  WWW WW",
"WWW        WWWWWWW  wwwwW",
"WWWC          WWW  WWWWWW",
"WWWW WW     WWWWW    WWWW",
"WWWWWW   B WWW C    WWWWW",
"WWWWWWC              WWWW",
"WWWWWWWWWWWWWWWWWWWWWWWWW",
]
levels.append(level_1)
  
pick_number = 0
game_over = False
walls = []
boss = []
coin = []
boss_turtles = []

def draw_PEC():
    level=levels[0]
    for i in range(len(level)):
        row=level[i]
        for j in range(len(row)):
            m=-288+24*j
            n=288-24*i
            if row[j]=='W':
                t.shape('wall.gif')
                t.penup()
                t.goto(m,n)
                t.stamp()
                walls.append((m,n))

def add_PEC():
    level=levels[0]
    for i in range(len(level)):
        row=level[i]
        for j in range(len(row)):
            m=-288+24*j
            n=288-24*i
            if row[j]=='P':
                t.shape('person.gif')
                t.penup()
                t.goto(m,n)
                t.st()

def add_boss():
    level=levels[0]
    for i in range(len(level)):
        row=level[i]
        for j in range(len(row)):
            m=-288+24*j
            n=288-24*i
            if row[j]=='B':
                b = t.Turtle()
                b.shape('boss.gif')
                b.penup()
                b.goto(m, n)
                b.st()
                boss.append((m, n))
                boss_turtles.append(b)

def add_coins():
    level=levels[0]
    for i in range(len(level)):
        row=level[i]
        for j in range(len(row)):
            m=-288+24*j
            n=288-24*i
            if row[j]=='C':
                t.ht()
                t.shape('coin.gif')
                t.penup()
                t.goto(m,n)
                t.stamp()
                coin.append((m,n))

def move_bosses():
    global game_over
    if game_over:
        return
    directions = [(24, 0), (-24, 0), (0, 24), (0, -24)]
    px, py = round(t.xcor()), round(t.ycor())
    for b in boss_turtles:
        bx, by = round(b.xcor()), round(b.ycor())
        old_pos = (bx, by)
        if old_pos in boss:
            boss.remove(old_pos)
        # 70% chance to chase the player, 30% random
        if random.random() < 0.7:
            def dist(d, bx=bx, by=by, px=px, py=py):
                return (bx + d[0] - px) ** 2 + (by + d[1] - py) ** 2
            sorted_dirs = sorted(directions, key=dist)
        else:
            sorted_dirs = directions[:]
            random.shuffle(sorted_dirs)
        moved = False
        for dx, dy in sorted_dirs:
            nx, ny = bx + dx, by + dy
            if (nx, ny) not in walls and (nx, ny) not in boss:
                b.goto(nx, ny)
                boss.append((nx, ny))
                moved = True
                break
        if not moved:
            boss.append(old_pos)
        if (round(b.xcor()), round(b.ycor())) == (px, py):
            game_over = True
            lost_level()
            return
    t.ontimer(move_bosses, 300)

def to_the_east():
    global pick_number, game_over
    if game_over:
        return
    p=t.xcor()+24
    q=t.ycor()
    if (p,q) not in walls:
        t.goto(p,q)
    else:
        print('hit wall')
    if (p,q) in coin:
        print('get coin')
        pick_number+=1
        print(pick_number)
        t.shape('red flag.gif')
        t.penup()
        t.goto(p,q)
        t.stamp()
        t.shape('person.gif')
        coin.remove((p,q))
    if (p,q) in boss:
        print('lost the game')
        game_over = True
        lost_level()
    if pick_number==10:
        print("you win!")
        game_over = True
        finish_level()

def to_the_west():
    global pick_number, game_over
    if game_over:
        return
    p=t.xcor()-24
    q=t.ycor()
    if (p,q) not in walls:
        t.goto(p,q)
    else:
        print('hit wall')
    if (p,q) in coin:
        print('get coin')
        pick_number+=1
        print(pick_number)
        t.shape('red flag.gif')
        t.penup()
        t.goto(p,q)
        t.stamp()
        t.shape('person.gif')
        coin.remove((p,q))
    if (p,q) in boss:
        print('lost the game')
        game_over = True
        lost_level()
    if pick_number==10:
        print("you win!")
        game_over = True
        finish_level()

def to_the_north():
    global pick_number, game_over
    if game_over:
        return
    p=t.xcor()
    q=t.ycor()+24
    if (p,q) not in walls:
        t.goto(p,q)
    else:
        print('hit wall')
    if (p,q) in coin:
        print('get coin')
        pick_number+=1
        print(pick_number)
        t.shape('red flag.gif')
        t.penup()
        t.goto(p,q)
        t.stamp()
        t.shape('person.gif')
        coin.remove((p,q))
    if (p,q) in boss:
        print('lost the game')
        game_over = True
        lost_level()
    if pick_number==10:
        print("you win!")
        game_over = True
        finish_level()

def to_the_south():
    global pick_number, game_over
    if game_over:
        return
    p=t.xcor()
    q=t.ycor()-24
    if (p,q) not in walls:
        t.goto(p,q)
    else:
        print('hit wall')
    if (p,q) in coin:
        print('get coin')
        pick_number+=1
        print(pick_number)
        t.shape('red flag.gif')
        t.penup()
        t.goto(p,q)
        t.stamp()
        t.shape('person.gif')
        coin.remove((p,q))
    if (p,q) in boss:
        print('lost the game')
        game_over = True
        lost_level()
    if pick_number==10:
        print("you win!")
        game_over = True
        finish_level()

def finish_level():
    print("Congratulations! You've finished the mission！！！")
    t.shape('level1.gif')
    t.penup()
    t.goto(0,0)
    t.stamp()

def lost_level():
    print("So sad!QAQ You've not finished the mission！！！")
    t.shape('lose.gif')
    t.penup()
    t.goto(0,0)
    t.stamp()

draw_PEC()
add_coins()
add_boss()
add_PEC()

t.listen()
t.onkey(to_the_east, 'Right')
t.onkey(to_the_west, 'Left')
t.onkey(to_the_north, 'Up')
t.onkey(to_the_south, 'Down')

t.ontimer(move_bosses, 500)

try:
    while True:
        t.update()
except t.Terminator:
    pass
