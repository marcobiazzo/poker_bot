import pyspiel


def main():
    game = pyspiel.load_game("kuhn_poker")
    state = game.new_initial_state()
    print(f"Game: {game}")
    print(f"Initial state:\n{state}")


if __name__ == "__main__":
    main()
