import json
import time
import os

from Pizza.pizza_product import PizzaProduct
from Pizza.pizza_creator import PizzaCreator
from Pizza.pasta_product import MenuPasta, OwnPasta


class PastaToPizzaProductAdapter(PizzaProduct):
    """
    Адаптер позволяет пасте работать везде, где нужен PizzaProduct
    """

    def __init__(self, pasta_object):
        """Сохраняет объект пасты"""
        self.pasta = pasta_object

    def make_pizza(self, order):
        """Вызывает метод cook_pasta() у пасты вместо make_pizza()"""
        return self.pasta.cook_pasta(order)

    def add_additional_ingredient(self):
        """Вызывает метод add_sauce() у пасты вместо add_additional_ingredient()"""
        return self.pasta.add_sauce()

    def bake_pizza(self, order):
        """Вызывает метод boil_pasta() у пасты вместо bake_pizza()"""
        result = self.pasta.boil_pasta(order)
        if isinstance(result, tuple):
            return result[0]
        return result

class PastaToPizzaCreatorAdapter(PizzaCreator):
    """
    Адаптер позволяет пасте работать везде, где нужен PizzaCreator.
    Добавляет метод save_order_to_json для сохранения заказов пасты
    """

    def __init__(self, pasta_object):
        """Сохраняет объект пасты и создает адаптер продукта"""
        self.pasta = pasta_object
        self.product_adapter = PastaToPizzaProductAdapter(pasta_object)

    def make_pizza(self, order):
        """Вызывает метод make_pizza() у product_adapter (который вызывает cook_pasta())"""
        return self.product_adapter.make_pizza(order)

    def add_additional_ingredient(self):
        """Вызывает метод add_additional_ingredient() у product_adapter (который вызывает add_sauce())"""
        return self.product_adapter.add_additional_ingredient()

    def bake_pizza(self, order):
        """Вызывает метод bake_pizza() у product_adapter (который вызывает boil_pasta())"""
        return self.product_adapter.bake_pizza(order)

    def save_order_to_json(self, order):
        """Сохраняет заказ пасты в ту же папку, что и пицца"""
        if hasattr(self.pasta, 'menu') and order in self.pasta.menu:
            pasta_data = {order: self.pasta.menu[order].copy()}
            if hasattr(self.pasta, 'extra_ingredients') and self.pasta.extra_ingredients:
                pasta_data[order][2].extend(self.pasta.extra_ingredients)
        else:
            pasta_data = self.pasta.boil_pasta(order)[1]

        with open(f"Pizza/orders/{round(time.time(), 2)}_{order}.json", 'w', encoding='utf-8') as fp:
            json.dump(pasta_data, fp, ensure_ascii=False, indent=2)
        return "Заказ сохранен в файл orders.json"

class PastaToChangePizzaAdapter:
    """
    Адаптер позволяет работать с меню пасты через интерфейс ChangePizza
    """

    def __init__(self, position):
        """Проверяет наличие позиции в меню пасты и создает ее копию"""
        if position in MenuPasta.menu:
            self.position = {position: MenuPasta.menu[position]}
        else:
            self.position = {position: [0, 0, []]}

    def set_new_cost_price(self, position, price):
        """Устанавливает новую себестоимость для позиции"""
        self.position[position][0] = price
        return self.position

    def set_new_sale_price(self, position, price):
        """Устанавливает новую цену продажи (не ниже себестоимости)"""
        if price < self.position[position][0]:
            return "Невозможно установить цену ниже себестоимости"
        else:
            self.position[position][1] = price
            return self.position

    def set_ingredients(self, position, *args):
        """Устанавливает новый список ингредиентов"""
        self.position[position][2] = list(args)
        return self.position

    def add_to_menu(self, position):
        """Добавляет позицию в меню пасты"""
        MenuPasta.menu[position] = self.position[position]
        return MenuPasta.menu

    @staticmethod
    def remove_from_menu(position):
        """Удаляет позицию из меню пасты"""
        if position in MenuPasta.menu:
            removed_position = MenuPasta.menu.pop(position)
            return removed_position, MenuPasta.menu
        else:
            return "Позиции нет в меню"