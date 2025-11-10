import random
import game
class Goblin:

    def __init__(self,name,type,speed,power,armor_rating,weapon,HP=20):
        weapon = ["knife","sword" "axe"]
        self.name = name
        self.type = 'goblin'
        self.speed = random.randint(5,10)
        self.power = random.randint(5,10)
        self.armor_rating = 1
        self.weapon = random.choice(weapon)
    
    def speak(self):
        return f"the {self.type} {self.name} is super mad!!"
    
    def attack(self,attacker,defender):
                attacker.power += game.roll_dice(6)
                if attacker.type == "goblin" or attacker.type == "orc":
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

        
        