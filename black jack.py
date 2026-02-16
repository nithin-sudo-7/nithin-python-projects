import random

def deal_card():
    cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]
    return random.choice(cards)

def calculate_score(hand):
    if sum(hand) == 21 and len(hand) == 2:
        return 0  # Blackjack
    if 11 in hand and sum(hand) > 21:
        hand[hand.index(11)] = 1
    return sum(hand)

def blackjack():
    print("Welcome to Blackjack!")

    player_hand = [deal_card(), deal_card()]
    dealer_hand = [deal_card(), deal_card()]

    game_over = False

    while not game_over:
        print(f"Your hand: {player_hand}, current score: {calculate_score(player_hand)}")
        print(f"Dealer's first card: {dealer_hand[0]}")

        if calculate_score(player_hand) == 0 or calculate_score(dealer_hand) == 0 or calculate_score(player_hand) > 21:
            game_over = True
        else:
            should_continue = input("Type 'h' to hit, 's' to stand: ").lower()
            if should_continue == 'h':
                player_hand.append(deal_card())
            else:
                game_over = True

    while calculate_score(dealer_hand) != 0 and calculate_score(dealer_hand) < 17:
        dealer_hand.append(deal_card())

    print(f"Your final hand: {player_hand}, final score: {calculate_score(player_hand)}")
    print(f"Dealer's final hand: {dealer_hand}, final score: {calculate_score(dealer_hand)}")

    if calculate_score(player_hand) > 21:
        print("You went over. Dealer wins!")
    elif calculate_score(dealer_hand) > 21 or calculate_score(player_hand) > calculate_score(dealer_hand):
        print("You win!")
    elif calculate_score(player_hand) < calculate_score(dealer_hand):
        print("Dealer wins!")
    else:
        print("It's a draw!")

if __name__ == "__main__":
    blackjack()