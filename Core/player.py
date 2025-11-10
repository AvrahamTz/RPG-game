import random
import game

class Player:
    
  
    def __init__(self,name,power,speed,armor_rating,proffesion,HP=50):
        proffesion = ["helaer",'warrior']
        self.name = name
        self.proffesion = random.choice(proffesion)
        self.speed = random.randint(5,10)
        self.power = random.randint(5,10)
        if self.proffesion is "warrior":
            self.power += 2
        self.armor_rating = random.randint(5,15)
       
        self.HP = HP
        if self.proffesion is "warrior":
            self.HP += 10

            

    def speak(self):
        return f"{self.name} go go"

    def attack(self, attacker,defender):
                attacker.power += game.Game.roll_dice(6)
                defender.HP -= attacker.power
                if defender.HP <= 0:
                    print("monster is dead")
                    return False
                else:
                    return True 
                     

        
 




