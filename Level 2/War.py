import random
import time

ranks = ['2', '3', '4', '5', '6', '7', '8', '9', 'X', 'J', 'Q', 'K', 'A']  # '10' written as 'X'
suits = ['C', 'D', 'H', 'S']  # 'C' = Clubs, 'D' = Diamonds, 'H' = Hearts, 'S' = Spades

# Building the deck of cards
deck = []

for suit_idx in range(len(suits)):
    for rank_idx in range(len(ranks)):
        deck.append(suits[suit_idx] + ranks[rank_idx])

print('Unshuffled Deck:')
for card_id in range(len(deck)):
    print(deck[card_id], end=' ')
print()

random.shuffle(deck)

print('Shuffled Deck:')
for card_id in range(len(deck)):
    print(deck[card_id], end=' ')

# 50/50 toss to decide who plays first
toss_card = random.choice(deck)
print()
if toss_card[0] == 'C' or toss_card[0] == 'D':
    starter = 'player'
    print('You won the toss, you will play first.')
else:
    starter = 'computer'
    print('Computer won the toss, it will play first')

# Split evenly the deck between player and computer
user_hand = deck[0:26:1]
ai_hand = deck[26:52:1]
pot = []

round_done = False
match_over = False
turns_taken = 0

while not match_over:
    round_done = False

    if len(user_hand) < 1 or len(ai_hand) < 1:
        round_done = True
        match_over = True

    while not round_done:
        user_card = user_hand.pop(0)
        ai_card = ai_hand.pop(0)
        print()
        print('Player Card is:', user_card)
        print('Computer Card is:', ai_card)

        pot.append(user_card)
        pot.append(ai_card)

        if ranks.index(user_card[1]) > ranks.index(ai_card[1]):
            print('Player Wins! ')
            input()
            user_hand.extend(pot)
            pot.clear()
            round_done = True
            turns_taken += 1
        elif ranks.index(user_card[1]) < ranks.index(ai_card[1]):
            print('Computer Wins!\n')
            input()
            ai_hand.extend(pot)
            pot.clear()
            round_done = True
            turns_taken += 1
        else:
            # Tie triggers a war round
            print("War begin!s")
            input()
            # Ensure both sides have enough cards left for the war round:
            if len(user_hand) < 4 or len(ai_hand) < 4:
                round_done = True
                # match_over = True
            else:
                #Place three face-down/extra cards from each hand into the pot
                pot.extend(user_hand[0:3])
                pot.extend(ai_hand[0:3])

                # Take those cards out of each player's hand
                del user_hand[0:3]
                del ai_hand[0:3]

        if turns_taken == 100:
            match_over = True

        print(
            "Player Cards:",
            len(user_hand),
            "Computer Cards:",
            len(ai_hand),
            "Table Cards:",
            len(pot),
        )

print()
print()

# Decide the overall winner at the end
if len(user_hand) > len(ai_hand):
    print('PLAYER is the winner')
elif len(user_hand) < len(ai_hand):
    print('COMPUTER is the winner')
else:
    print('GAME drawn!')