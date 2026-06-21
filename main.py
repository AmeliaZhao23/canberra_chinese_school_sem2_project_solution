from player import get_max_hp, show_status
from battle import battle
from shop import shop


# =========================
# Game Settings
# =========================

MAX_FLOOR = 10


# =========================
# Player Starting Stats0
# =========================

player_level = 1
player_exp = 0
player_hp = get_max_hp(player_level)

gold = 0
weapon_bonus = 0
armor_bonus = 0

floor = 1


# =========================
# Game Start
# =========================

print("Welcome to Mine Adventure!")
print("Survive", MAX_FLOOR, "floors to win.")


# =========================
# Main Game Loop
# =========================

while player_hp > 0 and floor <= MAX_FLOOR:
    print("\n=========================")
    print("Floor", floor)
    print("=========================")

    show_status(
        player_level,
        player_exp,
        player_hp,
        gold,
        weapon_bonus,
        armor_bonus,
        floor
    )

    player_level, player_exp, player_hp, gold = battle(
        player_level,
        player_exp,
        player_hp,
        gold,
        weapon_bonus,
        armor_bonus,
        floor
    )

    if player_hp <= 0:
        print("\nYou died in the mine...")
        break

    if floor < MAX_FLOOR:
        player_hp, gold, weapon_bonus, armor_bonus = shop(
            player_hp,
            gold,
            weapon_bonus,
            armor_bonus,
            player_level
        )

    floor = floor + 1


# =========================
# Game End
# =========================

if player_hp > 0:
    print("\nCongratulations! You cleared the mine!")
else:
    print("\nGame Over.")