from warrior import Warrior
from mage import Mage
from healer import Healer
from monster import Monster
from goblin import Goblin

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
ravaela.ultimate(xevana)
nagashadow.critical(xevana)
alpha.ultimate(nagashadow)


print("\n== CEK STATUS ==")
print(alpha)
print(xevana)
print(ravaela)
print(nagashadow)
print(jurik)