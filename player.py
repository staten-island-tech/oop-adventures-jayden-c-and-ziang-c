class Clover:
    def __init__(self, HP, ATK, DEF, SPE, EXP, Insane, Money):
       self.HP = HP
       self.ATK = ATK
       self.DEF = DEF
       self.SPE = SPE
       self.EXP = EXP
       self.Insane = Insane
       self.Money = Money
    def dmg(self, dmg, HP,Insane):
        HP -= dmg
        if HP <= 0:
            Insane += 1
            HP=0
        print(f'{HP}') 
clover=Clover(100,5,5,5,0,-20,500)
clover.dmg(100,10,-20)

     

    
    


            

    
