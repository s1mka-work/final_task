board = [['-' for j in range(3)]for i in range(3)]
game_winner = False
winner = None
turn = 0

def show_board():
    for row in board:
        for el in row:
            print(el, end=' ')
        print()

def check_row():
    global game_winner, winner
    if not game_winner:
        for row in board:
            if row.count('X') == 3:
                game_winner = True
                winner = 'X'
            elif row.count('O') == 3:
                game_winner = True
                winner = 'O'
    return winner

def check_col():
    global game_winner, winner
    if not game_winner:
        for col in range(3):
            if all(board[i][col] == 'X' for i in range(3)):
                game_winner = True
                winner = 'X'
            elif all(board[i][col] == 'O' for i in range(3)):
                game_winner = True
                winner = 'O'

    return winner

def check_diagonal():
    global game_winner, winner
    if not game_winner:
        diagonal1 = board[0][0] + board[1][1] + board[2][2]
        diagonal2 = board[0][2] + board[1][1] + board[2][0]
        if any([diagonal1 == 'XXX',
                diagonal2 == 'XXX'
                ]):
            game_winner = True
            winner = 'X'
        elif any([diagonal1 == 'OOO',
                diagonal2 == 'OOO'
                ]):
            game_winner = True
            winner = 'O'
    return winner

def check_winner(win):
        if win == 'X':
            show_board()
            print('Победитель X')
            exit()
        elif win == 'O':
            show_board()
            print('Победитель O')
            exit()


while not game_winner:
    show_board()

    mark = 'X' if turn % 2 == 0 else 'O'
    print(f'Ход {mark}')

    turn_row = input(f'В какую строку поставить {mark}? ')
    if turn_row.isdigit():
        turn_row = int(turn_row) - 1
    else:
        print('Ошибка! Введите число 1-3')
        continue

    turn_col = input(f'В какой столбик поставить {mark}? ')
    if turn_col.isdigit():
        turn_col = int(turn_col) - 1
    else:
        print('Ошибка! Введите число 1-3')
        continue

    if any([turn_row > 2,
            turn_col > 2,
            ]):
        print('Ошибка! Введите число 1-3')
        continue

    if board[turn_row][turn_col] == '-':
        board[turn_row][turn_col] = mark
    else:
        print('Ошибка! Эта клетка занята!')
        continue

    check_winner(check_row())
    check_winner(check_col())
    check_winner(check_diagonal())

    turn += 1
    if turn == 9:
        show_board()
        print('Ничья!')
        exit()