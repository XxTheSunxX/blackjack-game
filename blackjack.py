import sys
import random

logo = r"""
                                 _____
                          _____  |K    |
                  _____  |Q    | | /\  |          _     _            _    _            _
           _____ |J    | | /\  | | \/  | _____   | |   | |          | |  (_)          | |
          |10   || /\  | | \/  | |     ||A ^  |  | |__ | | __ _  ___| | ___  __ _  ___| | __
          |  /\ || \/  | |     | |_____|| / \ |  | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
          |  \/ ||     | |_____|        | \ / |  | |_) | | (_| | (__|   <| | (_| | (__|   <
          |     ||_____|                |  .  |  |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_|
          |_____|                       |____V|                         _/ |
                                                                       |__/
"""


def blackjack():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    dealers_hand = []
    players_hand = []

    # user and dealer get 1 card
    dealers_hand.append(random.choice(cards))
    players_hand.append(random.choice(cards))

    print(f"Dealer's hand: {dealers_hand}\n")
    print(f"Player's hand: {players_hand}\n")

    # players turn
    draw = True
    while draw:
        user_hand_total = sum(players_hand)
        draw_card = input("Would you like to draw a card: (y/n) ").lower()
        
        if draw_card == "y":
            players_hand.append(random.choice(cards))
            user_hand_total = sum(players_hand)
            
            if user_hand_total > 21:
                print(f"Hand is {user_hand_total} ({user_hand_total}). You bust!")
                return
            else:
                print(f"Hand is {players_hand} {user_hand_total}.")
                
        elif draw_card == 'n':
            draw = False
        else:
            print("Please choose either (y)es or (n)o: ")
    
    # dealers turn
    dealer_draw = True
    while dealer_draw:
        dealers_hand_total = sum(dealers_hand)

        if dealers_hand_total < 17:
            dealers_hand.append(random.choice(cards))
            print(f"Dealers hand {dealers_hand} Dealers hand total {dealers_hand_total}")
        elif dealers_hand_total <= 21:
            dealer_draw = False
        else:
            # print("Dealer Busts! You win!")
            return

    # compare and display winner of the game
    user_hand_total = sum(players_hand)
    dealers_hand_total = sum(dealers_hand)

    print(f"Your hand: {players_hand} ({user_hand_total})")
    print(f"Dealers hand: {dealers_hand} ({dealers_hand_total})")

    if user_hand_total > dealers_hand_total:
        print("You win!")
    elif user_hand_total < dealers_hand_total:
        print("You lose!")
    else:
        print("Draw! You and the dealer tied!")

    # ask if the user wants to play again
    # main()


def main():
    print(logo)
    print("Welcomne to Black Jack. Written by XxTheSunxX.")

    while True:
        play_game = input("Would you like to play Black Jack: (y/n) ").lower()
        if play_game == "y":
            blackjack()
        elif play_game == "n":
            print("Exiting game...")
            sys.exit() 
        else:
            print("Choose either (y)es or (n)o.") 

if __name__ == "__main__":
    main()