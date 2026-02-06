class Hero:

    def __init__(self, name, hp, job):
        self.name = name
        self.hp = hp 
        self.job = job
        print (f" [{job}] Hero {self.name} telah di summon!..")

    def heal(self):
        print(f" {self.name} meminum opition..")
        heal_amount = 25
        self.hp += heal_amount
        print (f" HP {self.name} bertambah +{heal_amount} ")

    def heal(mage):
        print(f"🧪 {mage.eudora} meminum potion...")
        heal_amount = 50
        mage.hp += heal_amount
        print(f"💚 HP {mage.eudora} bertambah +{heal_amount}")


    def take_damage(self, damage):
        print(f" {self.name}")
        self.hp <= damage
        print(f" {self.name} terkena {damage} damage")
        if self.hp == 0 :
            print(f" {self.name} tereliminasi dari arena..")

    def attack(self, damage, enemy):
        print(f" {self.name} menyerang {enemy.name}..")
        enemy.take_damage(damage)

    def __str__(self):
        status = "HIDUP"
        if self.hp == 0:
            status = "MATI"

        return f"[{self.job}] {self.name} | HP: {self. hp} | {status}"
    
    def ultimate(self):
        print(f" {self.name} bengong")
