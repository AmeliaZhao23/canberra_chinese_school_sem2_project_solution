import random
from player import get_attack, add_exp
from monster import create_monster


def battle(level, exp, hp, gold, weapon_bonus, armor_bonus, floor):
    monster_name, monster_hp, monster_attack, monster_exp, monster_gold = create_monster(floor)

    print("A", monster_name, "appears!")
    print(monster_name, "HP:", monster_hp)

    while hp > 0 and monster_hp > 0:
        player_attack = get_attack(level, weapon_bonus)
        damage = random.randint(player_attack - 3, player_attack + 3)
        monster_hp = monster_hp - damage

        print("You attack for", damage, "damage.")
        print(monster_name, "HP left:", monster_hp)

        if monster_hp <= 0:
            print("You win!")
            break

        enemy_damage = random.randint(monster_attack - 2, monster_attack + 2)
        enemy_damage = enemy_damage - armor_bonus

        if enemy_damage < 0:
            enemy_damage = 0

        hp = hp - enemy_damage

        print(monster_name, "attacks for", enemy_damage, "damage.")
        print("Your HP left:", hp)
    if hp > 0:
        gold += monster_gold
        level, exp = add_exp(level, exp, monster_exp)
    return level, exp, hp, gold