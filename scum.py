# Project to simulate a game of the card game "Scum" by Ben Clark
import random


current_player = 0 # Game logic startup
game_going = True
current_play_amount = 0
current_play_number = 0
current_winner = 0
has_passed = [True, True, True, True, True, True, True, True]
number_of_players = 0

# Load in deck of cards in inputted list
def create_starting_deck(cdeck):
    list.clear(cdeck)
    for i in range(multiple_decks):
        for suit in range(4):
            for card_creation_num in range(13):
                cdeck.append(int(card_creation_num))
    cdeck.append("Trump")
    cdeck.append("Trump")
    print("Starting deck has loaded")
    print(cdeck)

def shuffle_deck(sdeck):
    random.shuffle(sdeck)

def deal(deck, play_deck, num_of_players):
    for i in range(0, len(deck), num_of_players):
        for ii in range(num_of_players):
            if len(deck) >= i + num_of_players:
                play_deck[ii].append(deck[i + ii])

    # OLD CODE FOR DEALING (only supports 2-4)

    # if num_of_players == 2:
    #     for i in range(0, len(deck), 2):
    #         if len(deck) >= i + 1:
    #             play_deck[0].append(deck[i])
    #         if len(deck) >= i + 2:
    #             play_deck[1].append(deck[i + 1])
    # elif num_of_players == 3:
    #     for i in range(0, len(deck), 3):
    #         if len(deck) >= i + 1:
    #             play_deck[0].append(deck[i])
    #         if len(deck) >= i + 2:
    #             play_deck[1].append(deck[i + 1])
    #         if len(deck) >= i + 3:
    #             play_deck[2].append(deck[i + 2])
    # elif num_of_players == 4:
    #     # for i in range(0, len(deck), 4):
    #     #     if len(deck) >= i+1:
    #     #         play_deck[0].append(deck[i])
    #     #     if len(deck) >= i+2:
    #     #         play_deck[1].append(deck[i+1])
    #     #     if len(deck) >= i+3:
    #     #         play_deck[2].append(deck[i+2])
    #     #     if len(deck) >= i+4:
    #     #         play_deck[3].append(deck[i+3])

    # else:
    #     print("Invalid number of players! Please restart the Program")
    #     return




    # temporarily remove trumps from deck for sorting
    for i in range(num_of_players):
        temp_trump_count = 0
        while play_deck[i].count("Trump") > 0:
            temp_trump_count = temp_trump_count + 1
            play_deck[i].remove("Trump")
        play_deck[i].sort()
        for iii in range(temp_trump_count):
            play_deck[i].append("Trump")

    # print out hands (temp)
    for i in range(num_of_players):
        print(play_deck[i])

    print("")

def unpass(players):
    for i in range(players):
        has_passed[i] = False

def turn_logic():
    global current_player, current_play_number, current_play_amount, current_winner, game_going
    print(f"It is currently Player{current_player+1}'s turn.")
    # check if it's the first play this hand
    if current_play_amount == 0:
        print(f"You're playing first this hand!")
        print(f'Your hand is currently {game_deck[current_player]} ({len(game_deck[current_player])})')

        # ask what they would like to play
        temp_play = input(f"What value of card(s) would you like to play? (Don't add the 's') ")

        # check if the card they played is trump
        if str(temp_play) == "Trump" and game_deck[current_player].count("Trump") > 0:
            end_trick(current_player)
            game_deck[current_player].remove("Trump")
            print(f"This hand has been Trumped! Congrats on the win :)")
            print("")
            return

        if game_deck[current_player].count(int(temp_play)) >= 2:
            temp_play_amount = int(input(f"How many of those card(s) would you like to play? "))
        else:
            temp_play_amount = 1


        # check if they have those card(s)
        if game_deck[current_player].count(int(temp_play)) >= temp_play_amount:
            current_play_number = temp_play
            current_play_amount = temp_play_amount
            current_winner = current_player
            for i in range(current_play_amount):
                game_deck[current_player].remove(int(temp_play))
            print(f'You have successfully played {current_play_amount} {temp_play}s.')
            print("")
            check_for_game_end(current_player)
            current_player = (current_player + 1) % number_of_players
            return

        else:
            print(f'That is not a valid play! Please try again.')
            print("")
            return

    if has_passed[current_player]:
        print('Player has passed, moving on!')
        print('')
        current_player = (current_player + 1) % number_of_players
    else:
        # print(f"It is now Player{current_player+1}'s turn.")
        print(f'Your hand is currently {game_deck[current_player]} ({len(game_deck[current_player])})')
        print(f'The current highest play is {current_play_amount} {current_play_number}s. (Player{current_winner+1})')
        temp_play = input(f"What card(s) would you like to play? (Don't add the 's') (Type 'Pass' to not play) ")
        # check if player has those card(s) and
        # check if the play is legal
        if temp_play == "instawin":
            game_going = False
            return
        if temp_play == "Pass" or temp_play == "pass":
            print(f"You have Passed!")
            print("")
            has_passed[current_player] = True
            if has_passed.count(False) == 0:
                end_trick(current_player)
                print(f"You've won this trick! Congrats!")
                print("")
            else:
                current_player = (current_player + 1) % number_of_players
        else:
            # check if the card they played is trump
            if str(temp_play) == "Trump" and game_deck[current_player].count("Trump") > 0:
                end_trick(current_player)
                game_deck[current_player].remove("Trump")
                current_winner = current_player
                print(f"This hand has been Trumped! Congrats on the win :)")
                print("")
                return
            else:
                # if player has >= amount of the value played
                if game_deck[current_player].count(int(temp_play)) >= current_play_amount and int(temp_play) > int(current_play_number):
                    print(f'You have successfully played {current_play_amount} {temp_play}s.')
                    print("")
                    for i in range(current_play_amount):
                        game_deck[current_player].remove(int(temp_play))
                    current_play_number = temp_play
                    current_winner = current_player
                    current_player = (current_player + 1) % number_of_players
                else:
                    print(f'That is not a valid play! Please try again.')
                    print("")
                    return
    check_for_game_end(current_player)

def check_for_game_end(player):
    global game_going
    if len(game_deck[player]) != 0:
        return
    game_going = False
    print(f"Empty hand detected! Ending game!")


def end_trick(winner):
    global current_player, current_play_number, current_play_amount
    unpass(number_of_players)
    current_player = winner
    current_play_number = 0
    current_play_amount = 0


# Actual program lmao ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Actual program lmao ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Actual program lmao ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Actual program lmao ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Actual program lmao ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Game sequence

starting_deck = []
game_deck = [[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[]]
multiple_decks = int(input("How many decks would you like to play with? (1 or 2 recommended) "))
create_starting_deck(starting_deck)
shuffle_deck(starting_deck)
print(starting_deck)

# noinspection PyRedeclaration
number_of_players = int(input("How many people are playing today? (2-8) "))
deal(starting_deck, game_deck, number_of_players)
unpass(number_of_players)
while game_going:
    turn_logic()

# end of game sequence
print(f"")
print("°º¤ø,¸¸,ø¤º°`°º¤ø,¸,ø¤°º¤ø,¸¸,ø¤º°`°º¤ø,¸")
print(f"Player {current_player + 1} has won the game! Congrats!")
print(f"Restart the program to play again :)")
print("°º¤ø,¸¸,ø¤º°`°º¤ø,¸,ø¤°º¤ø,¸¸,ø¤º°`°º¤ø,¸")




