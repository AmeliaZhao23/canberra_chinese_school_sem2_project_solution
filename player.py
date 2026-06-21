def get_max_hp(level):
    return 80 + level * 20


def get_attack(level, weapon_bonus):
    return 10 + level * 5 + weapon_bonus


def show_status(level, exp, hp, gold, weapon_bonus, armor_bonus, floor):
    print("\n===== Player Status =====")
    print("Floor:", floor)
    print("Level:", level)
    print("EXP:", exp, "/ 100")
    print("HP:", hp, "/", get_max_hp(level))
    print("Gold:", gold)
    print("Attack:", get_attack(level, weapon_bonus))
    print("Armor:", armor_bonus)
    print("=========================")


def add_exp(level, exp, gained_exp):
    print("You gained", gained_exp, "EXP!")
    exp = exp + gained_exp

    while exp >= 100:
        level = level + 1
        exp = exp - 100
        print("Level up! You are now level", level)

    return level, exp