warrior = Character("абду", health=120, level=5)
mage = Mage("я тока маг", health=80, level=7, mana=120)
archer = Archer("я", health=90, level=6, arrows=15)

characters = [warrior, mage, archer]

print("--- Список героев на арене ---")
for character in characters:
    print(character.get_info())