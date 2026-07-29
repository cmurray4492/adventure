# game.py file

def welcome():
    print("\n")
    print("                                                     DUNGEON CRAWLER")
    print("""
    The village of Honeywood has been terrorized by strange, deadly creatures for months now. Unable to endure any
    longer, the villagers pooled their wealth and hired the most skilled adventurer they could find: you. After
    listening to their tale of woe, you agree to enter the labyrinth where most of the creatures seem to originate,
    and destroy the foul beasts. Armed with a longsword and a bundle of torches, you descend into the labyrinth,
    ready to do battle.... """)
    print("\n")


def play_game():
    # get player input
    input("Press enter to continue...")
    explore_labyrinth()


def explore_labyrinth():
    while True:
        player_input = input("->")
        print(player_input)

        # do something with the user input


# print("You enter the labyrinth and find yourself in a dark, damp corridor. The air is thick with the smell of mold and decay.")
# print("You can hear the distant sounds of creatures moving in the shadows. You must be careful as you navigate through the labyrinth.")
