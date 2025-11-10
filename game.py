from Core.player import Player
from Core.orc import Orc
from Core.goblin import Goblin

import random
class Game:
    def __init__(self):
        pass
    
    def start():
        do_play = Game.show_menu()
        while(do_play=="1"):
            player = Game.create_player()
            monster = Game.choose_random_monster()
            print(player)
            print(monster)
            Game.battle(player,monster)

    
    def show_menu():
        return input("1 or 0")
    
    def create_player():
        player = "Avraham" 
        return player

    def choose_random_monster():
        monster_list = random.randint(1,2)
        if monster_list == 1:
            monster = Orc("enter orc name")
        else:
            monster = Goblin("enter goblin name")
        return monster

    def roll_dice(sides):
        return random.randint(0,sides) 
    
    def battle(player,monster):
        player.speed += Game.roll_dice(6)
        monster.speed += Game.roll_dice(6)
        if player.speed >= monster.speed:
            player.speed += Game.roll_dice(20)
            if player.speed > monster.armor_rating and monster.attack == False:
                player.attack(player,monster)
            elif player.attack == True:
                monster.attack (monster,player)
            else:
                monster.attack(monster,player)

 
            
        



         
        
