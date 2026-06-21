from django.shortcuts import render,redirect


DIRECTION = [[-1,-1],[-1,0],[-1,1],[0,1],[0,-1],[1,-1],[1,0],[1,-1]]

def initialize_board():
    board = [["." for _ in range(8)] for _ in range(8)]
    board[3][3] = board[4][4] = "B"
    board[3][4] = board[4][3] = "W"
    return board

def make_move(board,player,row,col):
    board[row][col] = player
    opponent = "W" if player == "B" else "B"

    for dx,dy in DIRECTION:
        x = row + dx
        y = col + dy
        stones = []

        while 0 <= x < 8 and 0 <= y < 8:
            if board[x][y] == opponent:
                stones.append((x,y))
            elif board[x][y] == player:
                for fx,fy in stones:
                    board[fx][fy] = player
                break
            else:
                break
            
            x += dx
            y += dy
    return board

def is_valid_move(board,player,row,col):
    if board[row][col] == "B" or board[row][col] == "W":
        return False
    opponent = "W" if player == "B" else "B"

    for dx,dy in DIRECTION:
        x = row + dx
        y = col + dy

        has_oppnent_value = False

        while 0 <= x < 8 and 0 <= y < 8:
            if board[x][y] == opponent:
                has_oppnent_value = True
            elif board[x][y] == player:
                if has_oppnent_value:
                    return True
                else:
                    break
            else:
                break
            x += dx
            y += dy
    return False

def get_valid_moves(board,player):  

    for row_index in range(8):
        for col_index in range(8):
            if is_valid_move(board,player,row_index,col_index):
                board[row_index][col_index] = "N"
            else:
                if board[row_index][col_index] == "N":
                    board[row_index][col_index] = "." 
    return board

def has_valid_moves(board,player):
    for row in range(8):
        for col in range(8):
            if is_valid_move(board,player,row,col):
                return True
            
    return False


def switch_player(player):
    return "W" if player == "B" else "B"

def stone_count(board):
    stone_black = 0
    stone_white = 0

    for row in range(8):
        for col in range(8):
            if board[row][col] == "B":
                stone_black += 1
            elif board[row][col] == "W":
                stone_white += 1
    
    return stone_black, stone_white

def index(request):
    if 'board' not in request.session:
        request.session['board'] = initialize_board()
        request.session['player'] = "B"
    board = request.session['board']
    player = request.session['player']

    if has_valid_moves(board,player):
        request.session['board'] = get_valid_moves(board,player)
        return render(request,'othello/index.html', {'board':board, 'player':player})
    else:
        if not has_valid_moves(board,switch_player(player)):
            message = "ゲーム終了"
            stone_black, stone_white = stone_count(board)
            return render(request,'othello/result.html',{'board':board, 'message':message, 'stone_black':stone_black, 'stone_white':stone_white} )
        else:
            message = "置ける場所がありません"
            return render(request,'othello/switch.html', {'board':board, 'player':switch_player(player),'message':message})
    

def reverse(request,row,col):
    board = request.session['board']
    player = request.session['player']

    row = int(row)
    col = int(col)

    board = make_move(board,player,row,col)

    request.session['board'] = board
    request.session['player'] = switch_player(player)


    return redirect('index')
    
def reset(request):
    request.session['board'] = initialize_board()
    request.session['player'] = "B"

    return redirect('index')