from hero import Hero

class Mage(Hero):
    def __init__(self, name, hp):
        super().__init__(name, hp, job="Mage")

    def ultimate(self, enemy):
        dmg = 125
        print(f" {self.name} menggunakan skill 1: pilar biru")
        print(f" dengan damage {dmg} DMG")
        enemy.take_damage(dmg)

    def take_damage(self, damage):
        self.hp -= damage
        print(f" {self.name} terkena {damage} damage\n")
        if self.hp <= 0:
            print(f" {self.name} tereliminasi dari arena")