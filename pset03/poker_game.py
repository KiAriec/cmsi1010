from cards import deal, poker_classification


def main():
    response = input("Enter number of players (2-10): ").strip()

    if not response.isdigit():
        print("Please enter a valid number.")
        return

    player_count = int(response)
    if player_count < 2 or player_count > 10:
        print("Number of players must be between 2 and 10.")
        return

    hands = deal(player_count, 5)
    for hand in hands:
        hand_description = " ".join(str(card) for card in hand)
        classification = poker_classification(hand)
        print(f"{hand_description} is a {classification}")


if __name__ == "__main__":
    main()