# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define v = Character('Ви', color="d9d218")
define j = Character('Джеки', color="403834")

define pe = Character('Пепе', color="73cf72")
define k = Character('Кирк', color="e0ab3f")
define pa = Character('Падре', color="3fbbe0")
define sold = Character('Солдат "Шестой улицы"', color="d6132a")
define r = Character('Рик',color="32b88f")
define st = Character('Стинтс',color="0f23d6")
define kar = Character('Каору',color="ae0fd6")

define mech = Character('Механик',color="baed93")
define sh = Character('Шериф',color="d49f1c")
define mac = Character('МакКой',color="592f11")
define pog = Character('Пограничник',color="b82540")
define pog1 = Character('Пограничник 1',color="b82540")
define pog2 = Character('Пограничник 2',color="b82540")
define ag = Character('Агент',color="e8c09b")

define jan = Character('Дженкинс',color="396acc")
define fr = Character('Фрэнк',color="39cc59")
define ab = Character('Абернати',color="3f3175")
define kar = Character('Картер',color="c78438")
define ii = Character('ИИ',color="fff3e5")
define ins = Character('Инструктор',color="fff700")
define zhit = Character('Житель',color="1c09e8")
define shel = Character('"Шельма"',color="e80975")
define age = Character('Агент "Арасаки"',color="d62732")

#Для вариантов ответов
define q = {1: True, 2: True, 3: True, 4: True}
define rick = False
define jank = False
define zhitel1 = False
define zhitel2 = True

# Положения для персонажей
init:
    $ left2 = Position(xalign=0.2, yalign=1.2)
    $ left1 = Position(xalign=0.4, yalign=1.2)
    $ right2 = Position(xalign=0.8, yalign=1.3)
    $ top2 = Position(xalign=0.4, yalign=1.2)
    $ toptoright = Position(xalign=0.4)

# Игра начинается здесь:
label start:
    $ result = renpy.imagemap("gui/passive.png","gui/active.png", [(290, 125, 725, 930, "way1"),
    (750, 125, 1160, 925, "way2"),(1200, 125, 1610, 925, "way3")], focus = "imagemap")
    
    if result == "way1":
        jump nomad
    elif result == "way2":
        jump child
    elif result == "way3":
        jump corporate

    return
