import random
import game
class Orc:

    def __init__(self,name,type,speed,power,armor_rating,weapon,HP=50):
        self.name = name
        self.type = 'orc'
        self.speed = random.randint(0,5)
        self.power = random.randint(10,15)
        self.armor_rating = random.randint(2,8)
        self.weapon = random.choice(weapon)
    def speak(self):
        return f"the {self.type} {self.name} is gonna kill you!!"
    def attack(self,attacker,defender):
        attacker.power += game.roll_dice(6)
        match attacker.weapon:
            case "knife":
                 attacker.power * 0.5
            case "sword":
                attacker.power * 1
            case "axe":
                attacker.power * 1.5
                defender.hp -= attacker.power
                if defender.hp <= 0:
                    return "you are dead"
                else:
                    return False


       



    