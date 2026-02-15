import math

# Check winner
def winner(board, player):
    win_positions = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in win_positions:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

# Check draw
def draw(board):
    return all(space in ["X","O"] for space in board)

# Minimax algorithm
def minimax(board, is_ai):
    if winner(board, "O"):
        return 1
    if winner(board, "X"):
        return -1
    if draw(board):
        return 0

    if is_ai:
        best_score = -math.inf
        for i in range(9):
            if board[i] not in ["X","O"]:
                temp = board[i]
                board[i] = "O"
                score = minimax(board, False)
                board[i] = temp
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] not in ["X","O"]:
                temp = board[i]
                board[i] = "X"
                score = minimax(board, True)
                board[i] = temp
                best_score = min(best_score, score)
        return best_score

# AI best move
def ai_move(board):
    best_score = -math.inf
    move = 0
    for i in range(9):
        if board[i] not in ["X","O"]:
            temp = board[i]
            board[i] = "O"
            score = minimax(board, False)
            board[i] = temp
            if score > best_score:
                best_score = score
                move = i
    return move

# Display board
def show(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

# Main Game
def play():
    board = ["1","2","3","4","5","6","7","8","9"]
    
    print("You = X | AI = O (Unbeatable)")
    show(board)

    while True:
        # Player move
        try:
            move = int(input("Choose position (1-9): ")) - 1
        except:
            print("Invalid input.")
            continue

        if move < 0 or move > 8 or board[move] in ["X","O"]:
            print("Invalid move.")
            continue

        board[move] = "X"
        show(board)

        if winner(board, "X"):
            print("🎉 You win! (Very rare 😄)")
            break
        if draw(board):
            print("It's a draw!")
            break

        # AI move
        ai = ai_move(board)
        board[ai] = "O"
        print("AI chooses position", ai+1)
        show(board)

        if winner(board, "O"):
            print("🤖 AI wins!")
            break
        if draw(board):
            print("It's a draw!")
            break

play()
