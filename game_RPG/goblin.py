class Goblin:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        print(f"goblin {self.name} telah di summon!")

    def ultimate(self, enemy):
        dmg = 25
        print(f" {self.name} menggunakan skill 1: taring")
        print(f" dengan damage {dmg}dmg")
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

        return f"[Goblin] {self.name} | HP: {self.hp} | {status}"