# Игра "крестики-нолики"
# Выполнил: Ганыев Байэл


# игровое поле
board = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# размер клеток
board_size = 3

''' Выводим игровое поле '''
def board_display():
    print('_' * 4 * board_size)
    for i in range(board_size):
        # Добавляю вертикальные линии доски
        print((' ' * 3 + '|') * 3)
        # Добавляю цифры доски
        print('', board[i*3], '|', board[1 + i*3], '|', board[2 + i*3], '|')
        # Добавляю горизонтальные линии доски
        print(('_' * 3 + '|') * 3)


''' Выполняем ход '''
def game_step(index, char):
    if index > 9 or index < 1 or board[index-1] in ('X', 'O'):
        return False
    board[index - 1] = char
    return True

''' Проверяем победу '''
def check_win():
    win = False
    win_combinations = (
        (0,1,2), (3,4,5), (6,7,8),  # горизонтальные линии
        (0,3,6), (1,4,7), (2,5,8),  # вертикальные линии
        (0,4,8), (2,4,6),           # диагональные линии
    )

    for pos in win_combinations:
        if board[pos[0]] == board[pos[1]] and board[pos[1]] == board[pos[2]]:
            win = board[pos[0]]
    return win

def start_game():
    # текущий игрок
    current_player = 'X'
    # номер шага
    step = 1
    board_display()
    while step < 10 and check_win() == False:
        index = input("Ходит игрок " + current_player + ". Введите номер поля (0 - выход): ")

        if index == 'O':
            break

        if game_step(int(index), current_player):
            print("Удачный ход")

            if current_player == 'X':
                current_player = 'O'
            else:
                current_player = 'X'

            board_display()
            # Увеличиваем номер хода
            step += 1
        else:
            print("Неверный номер, повторите!")

    # Объявляем ничью
    if step == 10:

        print("Ничья! Игра окончена.")
    else:
    # Объявляем победителя
        print(f'Выиграл {check_win()}. Игра завершена.')

print("Добро пожаловать! \n" "Крестики-нолики!")
start_game()





















































