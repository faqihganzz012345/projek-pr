from hero import Hero

class Healer(Hero):
    def __init__(self, name, hp):
        super().__init__(name, hp, job="Healer")

    def ultimate(self, target):
        heal_amount = 60
        target.hp += heal_amount
        print(f"Healer {self.name} menyembuhkan {target.name} +{heal_amount} HP!")

    def critical(self, enemy):
        dmg = 25
        print(f" {self.name} menggunakan skill 1: HANTAMAN METEOR")
        print(f" dengan damage {dmg*2} DMG")
        enemy.take_damage(dmg)
        enemy.take_damage(dmg)

    def take_damage(self, damage):
        self.hp -= damage
        print(f" {self.name} terkena {damage} damage\n")
        if self.hp <= 0:
            print(f" {self.name} tereliminasi dari arena")