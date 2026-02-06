class Monster:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        print(f"monster {self.name} telah di summon!")

    def is_alive(self):
     return self.hp > 0

    def serangan_biasa(self, enemy):
        dmg = 85
        print(f" {self.name} menggunakan skill 1: NAFAS HITAM")
        print(f" dengan damage {dmg*2} DMG")
        enemy.take_damage(dmg)

    def critical(self, enemy):
        dmg = 111
        print(f" {self.name} menggunakan skill 1: NAFAS HITAM")
        print(f" dengan damage {dmg} DMG")
        enemy.take_damage(dmg)

        

    def take_damage(self, damage):
        self.hp -= damage
        print(f" {self.name} terkena {damage} damage\n")
        if self.hp <= 0:
            print(f" {self.name} tereliminasi dari arena")

    


    def __str__(self):
        status = "HIDUP"
        if self.hp <= 0:
            status = "MATI" 

        elif self.hp <= 50:
            print("== 😈 Raja Iblis memasuki RAGE MODE! ==\n")

        return f"[{self.name}] | HP: {self.hp} | {status}"
    