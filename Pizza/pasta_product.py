from abc import ABC, abstractmethod
#  КЛАСС ДЛЯ ПАСТЫ
class PastaProduct(ABC):
    """Абстрактный класс для пасты (свои методы)"""

    @abstractmethod
    def cook_pasta(self, order):
        pass

    @abstractmethod
    def add_sauce(self):
        pass

    @abstractmethod
    def boil_pasta(self, order):
        pass


class MenuPasta(PastaProduct):
    """Готовая паста из меню (3 вида)"""

    menu = {
        "Карбонара": [180, 250, ["спагетти", "бекон", "яичный желток", "пармезан", "сливочный соус"]],
        "Болоньезе": [170, 240, ["спагетти", "мясной соус", "лук", "морковь", "сельдерей", "томатный соус"]],
        "Песто": [160, 230, ["пенне", "соус песто", "базилик", "кедровые орехи", "пармезан"]],
    }
    extra_ingredients = []

    def cook_pasta(self, order):
        """Готовит пасту: формирует состав с учетом дополнительных ингредиентов"""
        if order in self.menu.keys() and self.extra_ingredients:
            return f"Готовим пасту {order} с составом:\n{', '.join(self.menu[order][2])}\nДополнительно: {', '.join(self.extra_ingredients)}"
        elif order in self.menu.keys():
            return f"Готовим пасту {order} со стандартным составом:\n{', '.join(self.menu[order][2])}\n"

    def add_sauce(self):
        """Добавляет дополнительные соусы/ингредиенты к пасте"""
        sauce = input("Выберите дополнительный соус,ингредиент или нажмите стоп: ")
        while sauce not in ['stop', 'end', 'стоп', 'конец', 'нет']:
            self.extra_ingredients.append(sauce)
            sauce = input("Выберите дополнительный соус,ингредиент или нажмите стоп: ")

    def boil_pasta(self, order):
        """Варит пасту с учетом дополнительных ингредиентов"""
        if not self.extra_ingredients:
            return f"Варим пасту {order} со стандартным составом:\n{', '.join(self.menu[order][2])}\n"
        else:
            return f"Варим пасту {order} с дополнительными ингредиентами:\n{', '.join(self.extra_ingredients)}\n"


class OwnPasta(PastaProduct):
    """Своя паста (сборка)"""

    ingredients = []

    def cook_pasta(self, order):
        """Формирует свою пасту: пользователь выбирает ингредиенты"""
        ingredient = input("Выберите желаемый ингредиент или нажмите стоп: ")
        while ingredient not in ['stop', 'end', 'стоп', 'конец', 'нет']:
            self.ingredients.append(ingredient)
            ingredient = input("Выберите желаемый ингредиент или нажмите стоп: ")
        print()
        return f"Формируем пасту {order} с желаемыми ингредиентами:\n{', '.join(self.ingredients)}"

    def add_sauce(self):
        """Для своей пасты не используется (заглушка)"""
        pass

    def boil_pasta(self, order):
        """Варит свою пасту и возвращает данные для сохранения"""
        own_pasta = {order: [150, 200, self.ingredients]}
        return f"Варим пасту {order} с желаемыми ингредиентами:\n{', '.join(self.ingredients)}\n", own_pasta

