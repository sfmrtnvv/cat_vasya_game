from unit import Character, Monster, Unit

hero = Character(10, 8, 12, 6, 7, 9)
orc = Monster(14, 6, 10, 4, 3, 5)

print(f"Hero HP: {hero.max_health}, DMG: {hero.damage}, DEF: {hero.defense}")
print(f"Orc HP: {orc.max_health}, DMG: {orc.damage}, DEF: {orc.defense}")

# Проверка абстракции
try:
    Unit(1,1,1,1,1,1)
except TypeError as e:
    print("OK: Unit нельзя создать напрямую")