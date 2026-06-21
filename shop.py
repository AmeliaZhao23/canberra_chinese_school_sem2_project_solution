import random
from player import get_max_hp




shop_items = {
    "small potion": {"type": "potion", "price": 20, "effect": 30, "level": 1},
    "iron sword": {"type": "weapon", "price": 50, "effect": 5, "level": 1},
    "iron armor": {"type": "armor", "price": 50, "effect": 3, "level": 1},

    "big potion": {"type": "potion", "price": 40, "effect": 60, "level": 3},
    "steel sword": {"type": "weapon", "price": 100, "effect": 12, "level": 3},
    "steel armor": {"type": "armor", "price": 100, "effect": 8, "level": 3},

    "super potion": {"type": "potion", "price": 80, "effect": 120, "level": 5},
    "magic sword": {"type": "weapon", "price": 200, "effect": 25, "level": 5},
    "magic armor": {"type": "armor", "price": 200, "effect": 18, "level": 5},
}


def get_available_items(level):
    available_items = []

    for item_name in shop_items:
        item = shop_items[item_name]

        if level >= item["level"]:
            available_items.append(item_name)

    return available_items


def create_shop_list(level):
    available_items = get_available_items(level)

    if len(available_items) <= 3:
        return available_items

    return random.sample(available_items, 3)


def show_shop(shop_list):
    print("\n===== Shop =====")

    for i in range(len(shop_list)):
        item_name = shop_list[i]
        item = shop_items[item_name]

        print(i + 1, ".", item_name)
        print("   Price:", item["price"])
        print("   Type:", item["type"])
        print("   Effect:", item["effect"])

    print("0. Leave shop")


def buy_item(item_name, hp, gold, weapon_bonus, armor_bonus, level):
    item = shop_items[item_name]

    if gold < item["price"]:
        print("Not enough gold.")
        return hp, gold, weapon_bonus, armor_bonus

    gold = gold - item["price"]

    if item["type"] == "potion":
        hp = hp + item["effect"]

        max_hp = get_max_hp(level)
        if hp > max_hp:
            hp = max_hp

        print("You used", item_name, "and healed", item["effect"], "HP.")

    elif item["type"] == "weapon":
        weapon_bonus = weapon_bonus + item["effect"]
        print("You bought", item_name, ". Attack +", item["effect"])

    elif item["type"] == "armor":
        armor_bonus = armor_bonus + item["effect"]
        print("You bought", item_name, ". Armor +", item["effect"])

    return hp, gold, weapon_bonus, armor_bonus


def shop(hp, gold, weapon_bonus, armor_bonus, level):
    shop_list = create_shop_list(level)

    while True:
        show_shop(shop_list)
        print("Gold:", gold)

        choice = input("What do you want to buy? ")

        if choice == "0":
            print("You left the shop.")
            break

        if choice == "1" or choice == "2" or choice == "3":
            index = int(choice) - 1

            if index < len(shop_list):
                item_name = shop_list[index]
                hp, gold, weapon_bonus, armor_bonus = buy_item(
                    item_name,
                    hp,
                    gold,
                    weapon_bonus,
                    armor_bonus,
                    level
                )

                shop_list.remove(item_name)
            else:
                print("Invalid choice.")
        else:
            print("Invalid choice.")

        if len(shop_list) == 0:
            print("Shop is empty.")
            break

    return hp, gold, weapon_bonus, armor_bonus