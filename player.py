class Clover:
    def __init__(self, HP, ATK, DEF, SPE, EXP, Insane, Money, lvl):
       self.HP = HP
       self.ATK = ATK
       self.DEF = DEF
       self.SPE = SPE
       self.EXP = EXP
       self.Insane = Insane
       self.Money = Money
       self.lvl = lvl
    def dmg(self, dmg, HP, Insane):
        HP -= dmg
        if HP <= 0:
            Insane += 1
        print(f'Health: {HP}') 
        print(f'Insane: {Insane}') 
    def Level(self, EXP, lvl, lvlup):
        if EXP >= lvlup:
            EXP -= lvlup
            lvl += 1
            print(f'level up: {lvl} all stats increased')
            lvlup += 67
    def fight(self, ATK, SPE, Insane):


clover=Clover(100,5,5,5,0,-20,500, 1)
clover.dmg(10,100,-20)
clover.Level(51, 1, 50)

     

    
    


            

    
