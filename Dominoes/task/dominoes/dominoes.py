import itertools
import random
from collections import Counter
from itertools import chain


def check_max(piec, high_double):
    win = False
    if piec[0] == piec[1] and piec[0] > high_double[0]:
        high_double = piec
        win = True
    return high_double, win

def distribute_dominoes(all_dominoes):
    computer_dominoes = []
    player_dominoes = []
    high_double = [-1, -1]
    first_player = None

    for num in range(7):
        piece = all_dominoes.pop(random.choice(range(len(all_dominoes))))
        computer_dominoes.append(piece)
        high_double, won = check_max(piece, high_double)

        if won:
            first_player = 'player'

        player_piece = all_dominoes.pop(random.choice(range(len(all_dominoes))))
        player_dominoes.append(player_piece)
        high_double, won = check_max(player_piece, high_double)

        if won:
            first_player = 'computer'
    return all_dominoes,computer_dominoes, player_dominoes, first_player, high_double

def winner_found(played_pieces, p_pieces, c_pieces):
    flat_played = [x for p_d in played_pieces for x in p_d]
    if not c_pieces:
        print("Status: The game is over. The computer won!")
        return True
    if not p_pieces:
        print("Status: The game is over. You won!")
        return True
    if flat_played[0] == flat_played[-1] and flat_played.count(flat_played[0]) == 8:
        print("Status: The game is over. It's a draw!")
        return True
    return False
def  wise_move(played_pieces, c_pieces, stock_dominoes):
    occurrences = Counter([x for xs in chain(c_pieces,stock_dominoes) for x in xs])
    occurrences = dict(occurrences)

    scores = []
    for el in c_pieces:
        scores.append([el,(occurrences[el[0]] + occurrences[el[1]])])

    scores = sorted(scores, key= lambda x: x[1], reverse=True)
    options = list(map(lambda x: x[0], scores))
    option_n = len(c_pieces)

    for option in options:
        if played_pieces[0][0] in option:
            wise_l_piece = option
            if wise_l_piece[1] != played_pieces[0][0]:
                wise_l_piece.reverse()
            played_pieces.insert(0, wise_l_piece)
            c_pieces.remove(option)
            break
        if played_pieces[-1][1] in option:
            wise_r_piece  = option
            if wise_r_piece[0] != played_pieces[-1][1]:
                wise_r_piece.reverse()
            played_pieces.append(wise_r_piece)
            c_pieces.remove(option)
            break

    if option_n == len(c_pieces) and stock_dominoes:
        c_pieces.append(stock_dominoes.pop(0))
    return played_pieces, c_pieces, stock_dominoes



def computers_move(played_pieces,c_pieces, stock_dominoes):
    print("Status: Computer is about to make a move. Press Enter to continue...")
    input()
    return wise_move(played_pieces, c_pieces, stock_dominoes)

def player_move(played_pieces, p_pieces, stock_dominoes):
    print("Status: It's your turn to make a move. Enter your command.")
    while True:
        try:
            move = int(input())
            abs_move = abs(move)
            if abs_move > len(player_pieces):
                raise ValueError

        except ValueError:
            print("Invalid input. Please try again..")
            continue

        if abs_move == 0:
            if stock_dominoes:
                p_pieces.append(stock_dominoes.pop())
            break
        elif abs_move == move:
            if played_pieces[-1][1] not in p_pieces[abs_move-1]:
                print("Illegal move. Please try again.")
                continue
            to_play = p_pieces.pop(abs_move - 1)
            if to_play[0] != played_pieces[-1][1]:
                to_play.reverse()
            played_pieces.append(to_play)
            break
        else:
            if played_pieces[0][0] not in p_pieces[abs_move-1]:
                print("Illegal move. Please try again.")
                continue
            to_play = p_pieces.pop(abs_move - 1)
            if to_play[1] != played_pieces[0][0]:
                to_play.reverse()
            played_pieces.insert(0, to_play)
            break
    return played_pieces, p_pieces, stock_dominoes



domino_set = itertools.combinations_with_replacement(range(7), 2)
all_pieces = list(map(lambda x: list(x), domino_set))

while True:
    stock_pieces, computer_pieces, player_pieces, status, highest_double = distribute_dominoes(all_pieces)
    if highest_double[0] != -1:
        if status == 'player':
            computer_pieces.remove(highest_double)
        else:
            player_pieces.remove(highest_double)
        break

next_player = status
highest_double = [highest_double]
while True:
    print("=" * 70)
    print('Stock pieces: ', len(stock_pieces))
    print('Computer pieces: ', len(computer_pieces), "\n")

    if len(highest_double) > 6:
        print(*highest_double[:3],"...",*highest_double[-3:], '\n', sep='')
    else:
        print(*highest_double, '\n')

    print('Your pieces:')
    for i, p in enumerate(player_pieces, 1):
        print(f"{i}:{p}")
    print()
    if winner_found(highest_double, player_pieces, computer_pieces):
        break

    if next_player == 'computer':
        highest_double, computer_pieces, stock_pieces = computers_move(highest_double, computer_pieces, stock_pieces)
        next_player = 'player'
    else:
        highest_double, player_pieces, stock_pieces = player_move(highest_double, player_pieces, stock_pieces)
        next_player = 'computer'


