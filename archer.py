class Archer(Character):
    def __init__(self, name, health=80, level=1, arrows=10):
        super().__init__(name, health, level)
        self.arrows = arrows

    def shoot(self, target):
        if self.arrows > 0:
            self.arrows -= 1
            damage = self._damage + (self.level * 2)
            print(f"{self.name} пустил стрелу в {target.name}! Урон: {damage}. Осталось стрел: {self.arrows}")
            target.take_damage(damage)
        else:
            print(f"У {self.name} закончились стрелы!")

    def get_info(self):
        return f"{super().get_info()}, Стрелы: {self.arrows}"