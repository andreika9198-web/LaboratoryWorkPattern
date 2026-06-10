from Pizza.Change_Pizza import ChangePizza
from Pizza.adapters import PastaToChangePizzaAdapter
pizza_changer = ChangePizza('Грибная')
print(pizza_changer.set_new_cost_price('Грибная', 200))
print(pizza_changer.set_new_sale_price('Грибная', 300))
print(pizza_changer.set_ingredients('Грибная', "чесночный соус", "колбаса", "шампиньоны", "сыр моцарелла", "базилик"))
print(pizza_changer.add_to_menu('Грибная'))
removed_data, new_menu = ChangePizza.remove_from_menu('Грибная')
print(removed_data)
print(new_menu)
print(ChangePizza.remove_from_menu('Грибная'))

# pizza_changer = ChangePizza('Лесная')
# print(pizza_changer.set_new_cost_price('Лесная', 400))
# print(pizza_changer.set_new_sale_price('Лесная', 600))
# print(pizza_changer.set_ingredients('Лесная', "луковый соус", "шишки", "грибы", "ягоды", "базилик"))
# print(pizza_changer.add_to_menu('Лесная'))

print("\n=== Паста ===")
pasta_changer = PastaToChangePizzaAdapter('Карбонара')  # Вместо ChangePasta
print(pasta_changer.set_new_cost_price('Карбонара', 200))
print(pasta_changer.set_new_sale_price('Карбонара', 300))
print(pasta_changer.set_ingredients('Карбонара', "спагетти", "бекон", "яичный желток", "пармезан", "сливочный соус"))
print(pasta_changer.add_to_menu('Карбонара'))
removed_data, new_menu = PastaToChangePizzaAdapter.remove_from_menu('Карбонара')
print(removed_data)
print(new_menu)
print(PastaToChangePizzaAdapter.remove_from_menu('Карбонара'))