import random
logo = r"""
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |                
      `------'                           |__/           
"""
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
def shuffled_cards():
    card=random.choice(cards)
    return card
def calculate_score(someone_cards):
    """calculate score (computer score)"""
    if sum(someone_cards)==21 and len(someone_cards)==2:
        return 0
    if 11 in someone_cards and sum(someone_cards)>21:
        someone_cards[someone_cards.index(11)]=1
    return sum(someone_cards)
def compare(user_score,c_score):
    """compare user and computer score"""
    if user_score == c_score:
        return"Draw"
    elif c_score==0:
        return "lose , oppenent has blackjack"
    elif user_score==0:
        return "win with blackjack"
    elif user_score>21:
        return "you went over . You lose "
    elif c_score>21:
        return "oppenent went over . you win "
    elif user_score>c_score:
        return "you win"
    else:
        return "you lose"
def play_game():
    """play game"""
    print(logo)
    player_cards=[]
    dealer_cards=[]
    game_over = False
    dealer_score = 0
    player_score = 0
    for i in range(2):
        player_cards.append(shuffled_cards())
        dealer_cards.append(shuffled_cards())
    while not game_over:
        player_score = calculate_score(player_cards)
        dealer_score = calculate_score(dealer_cards)
        print(f"Your cards: {player_cards}, current score: {player_score}")
        print(f"Dealer's first card: {dealer_cards[0]}")

        if player_score == 0 or dealer_score == 0 or player_score > 21 :
            game_over = True
        else:
            ask_player=input("Type 'y' to get another card, type 'n' to pass: ")
            if ask_player == 'y':
                player_cards.append(shuffled_cards())
                player_score = calculate_score(player_cards)
            else:
                game_over=True

    while dealer_score!=0 and dealer_score<17:
            dealer_cards.append(shuffled_cards())
            dealer_score=calculate_score(dealer_cards)
    print(f" Your final hand: {player_cards}, final score:{player_score}")
    print(f"Dealer's final hand : {dealer_cards}, final score:{dealer_score}")
    print(compare(player_score,dealer_score))
while input("Do you want to play the game of blackjack? (y/n): ").lower()=='y':
    print("\n "*20)
    play_game()






