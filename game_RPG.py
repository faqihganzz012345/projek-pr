

class Hero:
    def __init__(self, name, hp, job):
        self.name = name
        self.hp = hp 
        self.job = job
        print(f" [{job}] Hero {self.name} telah di summon!..")

    def heal_potion(self):
        print(f" {self.name} meminum potion..")
        heal_amount = 25
        self.hp += heal_amount
        print(f" HP {self.name} bertambah +{heal_amount} ")

    def take_damage(self, damage):
        self.hp -= damage
        print(f" {self.name} terkena {damage} damage")
        if self.hp <= 0:
            self.hp = 0
            print(f" {self.name} tereliminasi dari arena..")

    def attack(self, damage, enemy):
        print(f" {self.name} menyerang {enemy.name}..")
        enemy.take_damage(damage)

    def __str__(self):
        status = "HIDUP" if self.hp > 0 else "MATI"
        return f"[{self.job}] {self.name} | HP: {self.hp} | {status}"
    
    def ultimate(self, target=None):
        print(f" {self.name} bengong")

class Monster:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        print(f"monster {self.name} telah di summon!")

    def is_alive(self):
        return self.hp > 0

    def serangan_biasa(self, enemy):

        dmg = 85
        total_dmg = dmg * 2
        print(f" {self.name} menggunakan skill 1: NAFAS HITAM")
        print(f" dengan damage {total_dmg} DMG")
        enemy.take_damage(total_dmg)

    def critical(self, enemy):
        dmg = 111
        print(f" {self.name} menggunakan skill 1: NAFAS HITAM (CRITICAL)")
        print(f" dengan damage {dmg} DMG")
        enemy.take_damage(dmg)

    def take_damage(self, damage):
        self.hp -= damage
        print(f" {self.name} terkena {damage} damage")
        if self.hp <= 0:
            self.hp = 0
        elif self.hp <= 50:
            print("== 😈 Raja Iblis memasuki RAGE MODE! ==\n")

            print(f" {self.name} tereliminasi dari arena")

    def __str__(self):

        status = "HIDUP" if self.hp < 0 else "MATI"
        return f"[Monster] {self.name} | HP: {self.hp} | {status}"



class Warrior(Hero):
    def __init__(self, name, hp):
        super().__init__(name, hp, job="Warrior") 

    def ultimate(self, enemy):
        dmg = 95
        print(f" {self.name} menggunakan skill 1: taring")
        print(f" dengan damage {dmg}dmg")
        enemy.take_damage(dmg)

class Mage(Hero):
    def __init__(self, name, hp):
        super().__init__(name, hp, job="Mage")

    def ultimate(self, enemy):
        dmg = 125
        print(f" {self.name} menggunakan skill 1: pilar biru")
        print(f" dengan damage {dmg} DMG")
        enemy.take_damage(dmg)

class Healer(Hero):
    def __init__(self, name, hp):
        super().__init__(name, hp, job="Healer")

    def ultimate(self, target):
        heal_amount = 60
        target.hp += heal_amount
        print(f" Healer {self.name} menyembuhkan {target.name} +{heal_amount} HP!")

    def critical(self, enemy):
        dmg = 25
        print(f" {self.name} menggunakan skill 1: HANTAMAN METEOR")
        print(f" dengan damage {dmg*2} DMG")
        enemy.take_damage(dmg)
        enemy.take_damage(dmg)

class Goblin(Monster):
    def __init__(self, name, hp):
        super().__init__(name, hp)
        # Nama kelas dirapikan saat print status
        
    def ultimate(self, enemy):
        dmg = 25
        print(f" {self.name} menggunakan skill 1: taring")
        print(f" dengan damage {dmg}dmg")
        enemy.take_damage(dmg)

    def __str__(self):
        status = "HIDUP" if self.hp > 0 else "MATI"
        return f"[Goblin] {self.name} | HP: {self.hp} | {status}"



if __name__ == "__main__":
    print("== SUMMON HERO ==")
    alpha = Warrior("Alpha", 150)
    xevana = Mage("Xevana", 100)
    ravaela = Healer("Ravaela", 100)

    print("== SUMMON MONSTER ==")
    nagashadow = Monster("nagashadow", 500)
    jurik = Goblin("Jurik", 50)

    print("\n== RAID DIMULAI! ==")
    alpha.ultimate(nagashadow)
    nagashadow.serangan_biasa(alpha)
    xevana.ultimate(nagashadow)
    jurik.ultimate(xevana)
    ravaela.critical(jurik)
    alpha.ultimate(nagashadow)
    alpha.ultimate(nagashadow)
    ravaela.critical(nagashadow)
    ravaela.ultimate(alpha)
    nagashadow.critical(xevana)
    alpha.ultimate(nagashadow)

    print("\n== CEK STATUS ==")
    print(alpha)
    print(xevana)
    print(ravaela)
    print(nagashadow)
    print(jurik)