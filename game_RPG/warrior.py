from hero import Hero
class Warrior(Hero):
    def __init__(self, name, hp):
        super().__init__(name, hp, job="Warriaor") 

    def ultimate(self, enemy):
        dmg = 95
        print(f" {self.name} menggunakan skill 1: taring")
        print(f" dengan damage {dmg}dmg")
        enemy.take_damage(dmg)

    def take_damage(self, damage):
        self.hp -= damage
        print(f" {self.name} terkena {damage} damage\n")
        if self.hp <= 0:
            print(f" {self.name} tereliminasi dari arena")