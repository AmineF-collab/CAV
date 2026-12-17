
#
#   Example function to be implemented for
#       Single important function is next_best
#           color: a single character str indicating the color represented by this bot ('w' for white)
#           board: a 2d matrix containing strings as a descriptors of the board '' means empty location "XC" means a piece represented by X of the color C is present there
#           budget: time budget allowed for this turn, the function must return a pair (xs,ys) --> (xd,yd) to indicate a piece at xs, ys moving to xd, yd
#

#   Be careful with modules to import from the root (don't forget the Bots.)
from Bots.ChessBotList import register_chess_bot

#   Simply move the pawns forward and tries to capture as soon as possible
def chess_bot(player_sequence, board, time_budget, **kwargs):
    pawn_moove = []
    color = player_sequence[1]
    for x in range(board.shape[0]-1):
        for y in range(board.shape[1]):
            if board[x,y] != "p"+color:
                continue
            if y > 0 and board[x+1,y-1] != '' and board[x+1,y-1][-1] != color:
                pawn_moove.append(x+1,y-1,get_value[board[x+1,y-1][0]])
            if y < board.shape[1] - 1 and board[x+1,y+1] != '' and board[x+1,y+1][-1] != color:
                pawn_moove.append(x+1,y,get_value[board[x+1,y][0]])
            if board[x+1,y] == '':
                pawn_moove.append(x+1,y,0)

    return (0,0), (0,0)

def knight_dance(player_sequence, board, time_budget, **kwargs):
    color = player_sequence[1]
    moove = []
    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            if board[x,y] != "n"+color:
                continue
            if x+2 <= 7 and y+1 <= 7 and board[x+2,y+1][-1] != color:
                moove.append(x+2,y+1,get_value[board[x+2,y+1][0]])
            if x+2 <= 7 and y-1 >= 0 and board[x+2,y-1][-1] != color:
                moove.append(x+2,y-1,get_value[board[x+2,y-1][0]])
            if x-2 >= 0 and y+1 <= 7 and board[x-2,y+1][-1] != color:
                moove.append(x-2,y+1,get_value[board[x-2,y+1][0]])
            if x-2 >= 0 and y-1 >= 0 and board[x-2,y-1][-1] != color:
                moove.append(x-2,y-1,get_value[board[x-2,y-1][0]])
            if x+1 <= 7 and y-2 >= 0 and board[x+1,y-2][-1] != color:
                moove.append(x+1,y-2,get_value[board[x+1,y-2][0]])
            if x-1 >= 0 and y-2 >= 0 and board[x-1,y-2][-1] != color:
                moove.append(x-1,y-2,get_value[board[x-1,y-2][0]])
            if x+1 <= 7 and y+2 <= 7  and board[x+1,y+2][-1] != color:
                moove.append(x+1,y+2,get_value[board[x+1,y+2][0]])
            if x-1 >= 0 and y+2 <= 7 and board[x-1,y+2][-1] != color:
                moove.append(x-1,y+2,get_value[board[x-1,y+2][0]])
            #Bonjour
            if x+2 <= 7 and y+1 <= 7 and board[x+2,y+1] == '':
                moove.append(x+2,y+1)
            if x+2 <= 7 and y-1 >= 0 and board[x+2,y-1] == '':
                moove.append(x+2,y-1)
            if x-2 >= 0 and y-1 >= 0 and board[x-2,y-1] == '':
                moove.append(x-2,y+1)
            if x-2 >= 0 and y-1 >= 0 and board[x-2,y-1] == '':
                moove.append(x-2,y-1)
            if x-1 >= 0 and y-2 >= 0 and board[x-1,y-2] == '':
                moove.append(x-1,y-2)
            if x-1 >= 0 and y-2 >= 0 and board[x-1,y-2] == '':
                moove.append(x-1,y-2)
            if x+1 <= 7 and y+2 <= 7 and board[x+1,y+2] == '':
                moove.append(x+1,y+2)
            if x-1 >= 0 and y+2 <= 7 and board[x-1,y+2] == '':
                moove.append(x-1,y+2)
            
    return (0,0), (0,0)

def rook(player_sequence, board, time_budget, **kwargs):
    color = player_sequence[1]
    moove_knight = []
    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            if board[x,y] != "r"+color:
                continue
            for i in range(board[0]-x):
                if x+i <= 7 and board[x+i,y] == '': 
                    moove_knight.append((x+i,y))
                if x+i <= 7 and board[x+i,y][-1] != color:
                    moove_knight.append((x+i,y,get_value[board[x+i,y][0]]))
                    break
            for i in range(board[0]-x-1):
                if x-i <= 7 and board[x-i,y] == '': 
                    moove_knight.append((x-i,y))
                if x-i <= 7 and board[x-i,y][-1] != color:
                    moove_knight.append((x-i,y,get_value[board[x-i,y][0]]))
                    break
            for j in range(board[1]-y):
                if y+j <= 7 and board[x,y+j] == '' :
                    moove_knight.append((x,y+j))
                if y+j <= 7 and board[x,y+j] != color:
                    moove_knight.append((x,y+j,get_value[board[x,y+j][0]]))
                    break
            for j in range(board[1]-y-1):
                if y-j <= 7 and board[x,y-j] == '' :
                    moove_knight.append((x,y-j))
                if y-j <= 7 and board[x,y-j] != color:
                    moove_knight.append((x,y-j,get_value[board[x,y-j][0]]))
                    break
                    
def queen(player_sequence, board, time_budget, **kwargs):
    color = player_sequence[1]
    moove_queen = []
    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            if board[x,y] != "q"+color:
                continue
        for i in range(board.shape[0]-y):
                    if x+i <= 7 and y+i <= 7 and board[x+i,y+i] == '':
                        moove_queen.append((x+i,y+i,0))
                    if x+i <= 7 and y+i <= 7 and board[x+i,y][-1] != color:
                        moove_queen.append((x+i,y+i,get_value[board[x+i,y+i][0]]))
                        break
        for i in range(board.shape[0]-y):
                    if x-i <= 7 and y+i <= 7 and board[x-i,y+i] == '':
                        moove_queen.append((x-i,y+i,0))
                    if x-i <= 7 and y+i <= 7 and board[x-i,y][-1] != color:
                        moove_queen.append((x-i,y+i,get_value[board[x-i,y+i][0]]))
                        break
        for i in range(board.shape[0]-y-1):
                if x+i <= 7 and y-i <= 7 and board[x+i,y-i] == '':
                    moove_queen.append((x+i,y-i,0))
                if x+i <= 7 and y-i <= 7 and board[x+i,y-i][-1] != color:
                    moove_queen.append((x+i,y-i,get_value[board[x+i,y-i][0]]))
                    break
        for i in range(board.shape[0]-y-1):
                if x-i <= 7 and y-i <= 7 and board[x-i,y-i] == '':
                    moove_queen.append((x-i,y-i,0))
                if x-i <= 7 and y-i <= 7 and board[x-i,y][-1] != color:
                    moove_queen.append((x-i,y-i,get_value[board[x-i,y-i][0]]))
                    break
        for i in range(board[0]-x):
                if x+i <= 7 and board[x+i,y] == '': 
                    moove_queen.append((x+i,y,0))
                if x+i <= 7 and board[x+i,y][-1] != color:
                    moove_queen.append((x+i,y,get_value[board[x+i,y][0]]))
                    break
        for i in range(board[0]-x-1):
                if x-i <= 7 and board[x-i,y] == '': 
                    moove_queen.append((x-i,y,0))
                if x-i <= 7 and board[x-i,y][-1] != color:
                    moove_queen.append((x-i,y,get_value[board[x-i,y][0]]))
                    break
        for j in range(board[1]-y):
                if y+j <= 7 and board[x,y+j] == '' :
                    moove_queen.append((x,y+j,0))
                if y+j <= 7 and board[x,y+j] != color:
                    moove_queen.append((x,y+j,get_value[board[x,y+j][0]]))
                    break
        for j in range(board[1]-y-1):
                if y-j <= 7 and board[x,y-j] == '' :
                    moove_queen.append((x,y-j,0))
                if y-j <= 7 and board[x,y-j] != color:
                    moove_queen.append((x,y-j,get_value[board[x,y-j][0]]))
                    break
def king(player_sequence, board, time_budget, **kwargs):
    color = player_sequence[1]
    king_moove = []
    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            if board[x,y] != "k"+color:
                continue
            if x-1 >= 7 and y-1 >= 7 and board[x-1,y-1] == '':
                king_moove.append(x-1,y-1,0)
            if x-1 >= 7 and y >= 7 and board[x-1,y] == '':
                king_moove.append(x-1,y,0)
            if x-1 >= 0 and y+1 >= 0 and board[x-1,y+1] == '':
                king_moove.append(x-1,y+1,0)
            if x >= 0 and y-1 >= 0 and board[x,y-1] == '':
                king_moove.append(x,y-1,0)
            if x >= 0 and y+1 >= 0 and board[x,y+1] == '':
                king_moove.append(x,y+1,0)
            if x+1 >= 0 and y-1 >= 0 and board[x+1,y-1] == '':
                king_moove.append(x+1,y-1,0)
            if x+1 >= 0 and y >= 0 and board[x+1,y] == '':
                king_moove.append(x+1,y,0)
            if x+1 >= 0 and y+1 >= 0 and board[x+1,y+1] == '':
                king_moove.append(x+1,y+1,0)
            if x-1 >= 7 and y-1 >= 7 and board[x-1,y-1] != color:
                king_moove.append(x-1,y-1,get_value[board[x-1,y-1][0]])
            if x-1 >= 7 and y >= 7 and board[x-1,y] != color:
                king_moove.append(x-1,y,get_value[board[x-1,y][0]])
            if x-1 >= 0 and y+1 >= 0 and board[x-1,y+1] != color:
                king_moove.append(x-1,y+1,get_value[board[x-1,y+1][0]])
            if x >= 0 and y-1 >= 0 and board[x,y-1] != color:
                king_moove.append(x,y-1,get_value[board[x,y-1][0]])
            if x >= 0 and y+1 >= 0 and board[x,y+1] != color:
                king_moove.append(x,y+1,get_value[board[x,y+1][0]])
            if x+1 >= 0 and y-1 >= 0 and board[x+1,y-1] != color:
                king_moove.append(x+1,y-1,get_value[board[x+1,y-1][0]])
            if x+1 >= 0 and y >= 0 and board[x+1,y] != color:
                king_moove.append(x+1,y,get_value[board[x+1,y][0]])
            if x+1 >= 0 and y+1 >= 0 and board[x+1,y+1] != color:
                king_moove.append(x+1,y+1,get_value[board[x+1,y+1][0]])
            
def bishop(player_sequence, board, time_budget, **kwargs):
    color = player_sequence[1]
    moove_bishop = []
    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            if board[x,y] != "b"+color:
                continue
            for i in range(board.shape[0]-y):
                    if x+i <= 7 and y+i <= 7 and board[x+i,y+i] == '':
                        moove_bishop.append((x+i,y+i,0))
                    if x+i <= 7 and y+i <= 7 and board[x+i,y][-1] != color:
                        moove_bishop.append((x+i,y+i,get_value[board[x+i,y][0]]))
                        break
            for i in range(board.shape[0]-y):
                    if x-i <= 7 and y+i <= 7 and board[x-i,y+i] == '':
                        moove_bishop.append((x+i,y+i,0))
                    if x-i <= 7 and y+i <= 7 and board[x-i,y+1][-1] != color:
                        moove_bishop.append((x+i,y+i,get_value[board[x-i,y+i][0]]))
                        break
            for i in range(board.shape[0]-y-1):
                if x+i <= 7 and y-i <= 7 and board[x+i,y-i] == '':
                    moove_bishop.append((x+i,y-i,0))
                if x+i <= 7 and y-i <= 7 and board[x+i,y-i][-1] != color:
                    moove_bishop.append((x+i,y-i,get_value[board[x+i,y-i][0]]))
                    break
            for i in range(board.shape[0]-y-1):
                if x-i <= 7 and y-i <= 7 and board[x-i,y-i] == '':
                    moove_bishop.append((x-i,y-i,0))
                if x-i <= 7 and y-i <= 7 and board[x-i,y][-1] != color:
                    moove_bishop.append((x-i,y-i,get_value[board[x-i,y-i][0]]))
                    break
def get_value(piece_type):
    value = 0
    if piece_type == "r":
        value = 5
    if piece_type == "k":
        value = 10000000000000
    if piece_type == "q":
        value = 10
    if piece_type == "p":
        value = 1
    if piece_type == "b":
        value = 3
    if piece_type == "k":
        value = 3
    return value    

#   Example how to register the function
register_chess_bot("KMover", knight_dance)
register_chess_bot("PawnMover", chess_bot)
