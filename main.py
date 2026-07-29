import game


def main():
    # print a welcome screen
    game.welcome()

    # play the game
    while True:
        game.play_game()


if __name__ == "__main__":
    main()
