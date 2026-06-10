from Pizza.pizza_creator import PizzaCreator, CreateMenuPizza, CreateOwnPizza
from Pizza.adapters import PastaToPizzaCreatorAdapter
from Pizza.pasta_product import MenuPasta, OwnPasta


def client_code(creator: PizzaCreator, order: str):
    """Универсальная функция для пиццы и пасты (через адаптер)"""
    creator.add_additional_ingredient()
    print(creator.make_pizza(order))
    print(creator.bake_pizza(order))
    print(creator.save_order_to_json(order))


if __name__ == "__main__":
    menu_pizza = ["Гавайская", "Грибная", "Сырный цыпленок", "Пепперони", "Тунец - тысяча островов"]
    menu_pasta = ["Карбонара", "Болоньезе", "Песто"]

    user_order = input("Введите ваш заказ: ")

    # Проверяем, есть ли заказ в меню пиццы
    if user_order in menu_pizza:
        # Пицца из меню
        client_code(CreateMenuPizza(), user_order)

    # Проверяем, есть ли заказ в меню пасты
    elif user_order in menu_pasta:
        # Паста из меню (через адаптер)
        pasta = MenuPasta()
        adapter = PastaToPizzaCreatorAdapter(pasta)
        client_code(adapter, user_order)

    else:
        # Свой заказ (пицца или паста на выбор)
        choice = input("Свою пиццу или свою пасту? (пицца/паста): ")

        if choice == "пицца":
            client_code(CreateOwnPizza(), user_order)
        else:
            # Своя паста (через адаптер)
            pasta = OwnPasta()
            adapter = PastaToPizzaCreatorAdapter(pasta)
            client_code(adapter, user_order)