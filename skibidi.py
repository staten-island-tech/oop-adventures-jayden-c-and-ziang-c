lore = input("you wanna hear the lore?... yes? no? ").strip().lower()
if lore == "yes":
    print ("This is your character. His name is clover. On a fateful day clover decided to outside and touch grass. He hasn't touched grass since the heian era. As Clover touches grass he suddenly remembers how he has no food or milk. Thus clover began his quest to the local Shop rite. As clover was walking a person popped out of the bush next to him. Even with clover's attempts to not fight this guy, this guy kept pushing. Eventually Clover had to fight back and with a strike he knocks off the person's hood, revealing their character. In this adventuer you have a certain chance to encounter different enemies on your quest to find milk and food. Your chances are pretty good for someone named clover. You have a 40% chance to fight yukuna, 30% chance to fight mekuna,15% chance to fight heian sukuna, 14% chance to fight freiza. There are still 3 characters left to share the 1 percent. In the case that you encounter any of those 3 consider your run over. The 3 are jeff, the earth, 0.5 percent to spawn. Stewart, the heavens, 0.4 percent to spawn. Bob, the void, 0.1 percent chance to spawn")
class enemies:
    def __init__(self,name, HP, ATK, DEF, SPE, chance_to_spawn):
        self.name = name
        self.HP = HP
        self.ATK = ATK
        self.DEF = DEF
        self.SPE = SPE
        self.chance_to_spawn = chance_to_spawn
    def __str__(self):
        return f"{self.name} | HP: {self.HP}, ATK: {self.ATK}, DEF: {self.DEF}, SPE: {self.SPE}"
yukuna = enemies("Yukuna", 167, 5, 5, 5, 0.4)
mekuna = enemies("Mekuna", 267, 10, 10, 10, 0.3)
heian_sukuna = enemies("Heian Sukuna", 567, 20, 20, 20, 0.15)
frieza = enemies("Frieza", 467, 25, 20, 25, 0.14)
jeff = enemies("Jeff", 10000, 10000, 10000, 10000, 0.005)
stewart = enemies("Stewart", 15000, 7500, 12000, 10000, 0.004)
bob = enemies("Bob", 1200000, 1200000, 1200000, 1200000, 0.001)
enemies_list = [yukuna, mekuna, heian_sukuna, frieza, jeff, stewart, bob]
for enemy in enemies_list:
    print(enemy)
    #save the gambling for gambling parts later
import random
def gambling_enemy(enemies_list): #gambles for enemies in your enemy list
    roll = random.random()  # random decimal between 0.0 and 1.0, give your enemies the right chances
    cumulative = 0 #never remove or die, bascially without it your chances will be messed up
    for enemy in enemies_list: #loops to see your enemies chances to spawn, can replace with gambling
        cumulative += enemy.chance_to_spawn #it ass up all your enemy total chances so its 100/100, can replace with gambling
        if roll < cumulative: #this checks if the number landed on an enemy's segment so then they spawn
            return enemy #tell us, function stops here because it says return and not print
    return None  # if your total doesn't add up to 1 it finna crash justin case prepared for anything
encountered = gambling_enemy(enemies_list)
print("You are gonna have to fight...", encountered)

