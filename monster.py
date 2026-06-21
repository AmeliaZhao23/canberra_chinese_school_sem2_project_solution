import random

def create_monster(floor):
    if floor == 5 or floor == 10:
        monster_name = "Boss"
        monster_hp = 80 + floor * 10
        monster_attack = 15 + floor * 2
        monster_exp = 80
        monster_gold = 50
    else:
        monster_names = ["Slime", "Bat", "Goblin"]
        monster_name = random.choice(monster_names)
        monster_hp = 30 + floor * 5
        monster_attack = 8 + floor
        monster_exp = 30 + floor * random.randint(1, 5)
        monster_gold = 15 + floor * random.randint(2, 4)

    return monster_name, monster_hp, monster_attack, monster_exp, monster_gold