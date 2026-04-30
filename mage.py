class Mage(Character):
    def __init__(self, name, health=80, level=1, mana=100):
        super().__init__(name, health, level)
        self.mana = mana

    def cast_spell(self, target):
        if self.mana >= 20:
            self.mana -= 20
            magic_damage = self._damage * 3
            print(f"{self.name} колдует! Урон: {magic_damage}. Мана: {self.mana}")
            target.take_damage(magic_damage)
        else:
            print(f"Маны нет! {self.name} атакует посохом.")
            self.attack(target) 

    def get_info(self):
        return f"{super().get_info()}, Мана: {self.mana}"