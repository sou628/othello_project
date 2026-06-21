DIRECTION = [[-1,-1],[-1,0],[-1,1],[0,1],[0,-1],[1,-1],[1,0],[1,-1]]


def init_board():
    board = [["." for _ in range(8)] for _ in range(8)]
    board[3][3] = "W"
    board[3][4] = "B"
    board[4][3] = "B"
    board[4][4] = "W"
    return board

def display_board(board):
    print(" " + " ".join(str(i) for i in range(8)))
    for idx,row in enumerate(board):
        print(str(idx) + " " + " ".join(row))
    print()


def get_player_move(board,player):
    while True:
        stones = has_valid_value_stone(board,player)
        print("置ける場所：", end="")
        for x,y in stones:
            print((x,y), end="")
        print()
        try:
            row, col = map(int,input("行と列をスペースで区切って入力：").split())
            if 0 <= row < 8 and 0 <= col < 8:
                return row,col
            else:
                print("0~7の範囲で入力")
        except ValueError:
            print("正しい形式で入力")

def is_valid_move(board,player,row,col):
    if board[row][col] != ".":
        return False
    opponent = "W" if player == "B" else "B"

    for dx,dy in DIRECTION:
        x = row + dx
        y = col + dy

        has_opponent_between = False

        while 0 <= x < 8 and 0 <= y < 8:
            if board[x][y] == opponent:
                has_opponent_between = True
            elif board[x][y] == player:
                if has_opponent_between:
                    return True
                else:
                    break
            else:
                break
            x += dx
            y += dy
    return False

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

def switch_player(player):
    return "W" if player == "B" else "B"

def has_valid_value(board,player):
    for row in range(8):
        for col in range(8):
            if is_valid_move(board,player,row,col):
                return True
            
    return False

def has_valid_value_stone(board,player):
    stones = []
    for row in range(8):
        for col in range(8):
            if is_valid_move(board,player,row,col):
                stones.append((row,col))
            
    return stones

def count_stone(board):
    black = sum(row.count("B") for row in board)
    white = sum(row.count("W") for row in board)
    return black,white

    
def play_game():
    board = init_board()
    current_player = "B"
    print(f"現在のプレイヤー:{current_player}")

    while True:
        display_board(board)
        if has_valid_value(board,current_player):
            while True:
                row,col = get_player_move(board,current_player)
                if is_valid_move(board,current_player,row,col):
                    make_move(board,current_player,row,col)
                    break
                else:
                    print("そこには置けません、別の場所を指定")
        else:
            print(f"{current_player}は置ける場所がありません,pass")
            if not has_valid_value(board,switch_player(current_player)):
                print("ゲーム終了")
                break
        
        current_player = switch_player(current_player)
    
    display_board(board)
    black,white = count_stone(board)
    print(f"black:{black},white:{white}")

    if black > white:
        print("勝者：黒")
    elif black < white:
        print("勝者：白")
    else:
        print("引き分け")

if __name__ == "__main__":
    play_game()


<div class="my-box"><a href='{% url "reverse" forloop.parentloop.counter0 forloop.conter0 %}'>{{ cell }}</a></div>