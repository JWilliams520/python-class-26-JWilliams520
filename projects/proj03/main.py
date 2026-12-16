# Jaylynn Williams
# CS 31 - Intro to Computer Science: Python

import random


# Generate a character with a random type and six random statistics.
def create_character(name):
    types = ["Galaxy Queen", "Martian Princess", "Star Warrior", "Cosmic Guardian"]
    type_number = random.randint(1, 4)

    if type_number == 1:
        character_type = types[0]
    elif type_number == 2:
        character_type = types[1]
    elif type_number == 3:
        character_type = types[2]
    else:
        character_type = types[3]

    strength = random.randint(5, 15)
    intelligence = random.randint(5, 15)
    wisdom = random.randint(5, 15)
    charisma = random.randint(5, 15)
    speed = random.randint(5, 15)
    hit_points = random.randint(65, 100)

    # Store character details in a list.
    character = [name, character_type, strength, intelligence,
                 wisdom, charisma, speed, hit_points]

    return character


# Display the character's name, type, and all six statistics.
def show_character(character):

    print("=" * 48)
    print("           YOUR GALACTIC CHARACTER")
    print("=" * 48)

    print("Name:", character[0])
    print("Character Type:", character[1])
    print("Strength:", character[2])
    print("Intelligence:", character[3])
    print("Wisdom:", character[4])
    print("Charisma:", character[5])
    print("Speed:", character[6])
    print("Hit Points:", character[7])

    print("=" * 48)


# Battle two characters until one has no hit points remaining.
def battle(player):

    enemies = [
        "Queen Nebula",
        "Princess Chaos",
        "Lady Stardust",
        "Empress Nova"
    ]

    enemy_name = random.choice(enemies)
    enemy = create_character(enemy_name)

    # Each battle starts with the characters' original health.
    player_hp = player[7]
    enemy_hp = enemy[7]
    round_number = 1

    print("\nHold on, babes! A challenger just pulled up!")
    print("Your opponent is", enemy[0], "the", enemy[1])
    print("Opponent HP:", enemy_hp)

    while player_hp > 0 and enemy_hp > 0:

        print("\n" + "-" * 48)
        print("BATTLE ROUND", round_number)
        print("-" * 48)

        # The player attacks first.
        player_damage = random.randint(5, 12) + player[2]
        enemy_hp = enemy_hp - player_damage

        if enemy_hp < 0:
            enemy_hp = 0

        print(player[0], "deals", player_damage, "damage!")

        if enemy_hp > 0:

            # The opponent fights back.
            enemy_damage = random.randint(5, 12) + enemy[2]
            player_hp = player_hp - enemy_damage

            if player_hp < 0:
                player_hp = 0

            print(enemy[0], "deals", enemy_damage, "damage!")

        # Random healing can happen while both characters are standing.
        if player_hp > 0 and enemy_hp > 0:

            healing_chance = random.randint(1, 4)

            if healing_chance == 1:

                healing = random.randint(5, 12)
                player_hp = player_hp + healing

                if player_hp > player[7]:
                    player_hp = player[7]

                print("Girl, you found a healing potion! +", healing, "HP")

            elif healing_chance == 2:

                healing = random.randint(5, 12)
                enemy_hp = enemy_hp + healing

                if enemy_hp > enemy[7]:
                    enemy_hp = enemy[7]

                print("The opponent used a healing potion! +", healing, "HP")

            else:

                print("No healing this round. Keep going!")

        print(player[0], "HP:", player_hp)
        print(enemy[0], "HP:", enemy_hp)

        round_number = round_number + 1

    print("\n" + "*" * 48)

    if player_hp > 0:

        print("PURRR!", player[0], "WINS THE BATTLE!")
        print("The galaxy has a new icon!")

    else:

        print(enemy[0], "wins this time!")
        print("A comeback is always possible, Babes!")

    print("*" * 48)


# Main program: let the player create characters and battle again.
def main():

    print("=" * 48)
    print("      JAYLYNN'S MARS  RPG")
    print("=" * 48)

    print("Welcome, bestie! Ready to rule the galaxy?")

    start = input(
        "Would you like to create a character? (y/n): "
    ).lower()

    while start == "y" or start == "yes":

        name = input(
            "What is your character's name, queen? "
        ).strip()

        if name == "":

            name = "Princess Star"
            print("No name? That's okay! Your name is Princess Star.")

        player = create_character(name)

        print("\nOkayyy,", name + "!", "Your galactic era starts NOW!")

        show_character(player)

        again = input(
            "Want to battle a challenger? (y/n): "
        ).lower()

        while again == "y" or again == "yes":

            battle(player)

            again = input(
                "Battle again with this character? (y/n): "
            ).lower()

        start = input(
            "Would you like to generate another character? (y/n): "
        ).lower()

    print("\nThanks for playing Jaylynn's Mars Queens RPG!")
    


# Start the game.
main()
