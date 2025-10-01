import tkinter as tk #Импортируем библиотеку tkinter и даём ей короткое имя tk, чтобы не писать tkinter. везде.
import math #Импортируем модуль math, нужен для math.inf (положительная/отрицательная бесконечность).

PLAYER, BOT = "X", "O"
board = [[""]*3 for _ in range(3)] #Создаём игровую доску — список из 3 списков по 3 элемента. Пустая клетка = пустая строка "".
#Используется генератор списка, поэтому каждая строка — отдельный список.
buttons = [] #Список, куда позже положим объекты tk.Button, чтобы иметь к ним доступ и менять текст кнопок из кода.
game_over = False #Булева переменная, флаг, указывающий, закончилась ли игра (чтобы блокировать дальнейшие клики).

def check_winner(b): #Определение функции, которая проверяет победителя на доске b (параметр — доска, чтобы её можно было вызывать для копий в рекурсии).
    lines = [[(0,0),(0,1),(0,2)],[(1,0),(1,1),(1,2)],[(2,0),(2,1),(2,2)],
             [(0,0),(1,0),(2,0)],[(0,1),(1,1),(2,1)],[(0,2),(1,2),(2,2)],
             [(0,0),(1,1),(2,2)],[(0,2),(1,1),(2,0)]] #Список всех 8 выигрышных линий (3 строки, 3 столбца, 2 диагонали). 
    for line in lines:
        vals=[b[r][c] for r,c in line]
        if vals[0]!="" and vals.count(vals[0])==3: return vals[0]
    return None

def is_full(b):
    return all("" not in row for row in b) #Короткая функция: возвращает True, если на доске нет пустых клеток.
                 #all("" not in row for row in b) — для каждой строки проверяет, что в ней нет пустой строки.

def score(b,depth): #см в файле
    w=check_winner(b)
    if w==BOT: return 100-depth
    if w==PLAYER: return depth-100
    return 0

import math

def minimax(board, is_bot, alpha, beta, depth):
    # 1. Проверка: если кто-то выиграл или доска заполнена, оцениваем позицию
    if check_winner(board) or is_full(board):
        return score(board, depth), None

    # 2. Начальные значения "лучшей оценки"
    # Если ход бота → он хочет максимум, поэтому стартуем с -бесконечности
    # Если ход игрока → он хочет минимум, поэтому стартуем с +бесконечности
    if is_bot:
        best_value = -math.inf
    else:
        best_value = math.inf
    best_move = None  # пока хода нет

    # 3. Перебираем все клетки 3x3
    for row in range(3):
        for col in range(3):
            if board[row][col] == "":  # клетка пустая
                # 4. Сделать пробный ход
                board[row][col] = BOT if is_bot else PLAYER

                # 5. Рекурсивно вызвать minimax для соперника
                value, _ = minimax(board, not is_bot, alpha, beta, depth + 1)

                # 6. Откатить ход (очистить клетку обратно)
                board[row][col] = ""

                # 7. Обновляем лучший результат
                if is_bot:  # бот старается МАКСИМИЗИРОВАТЬ оценку
                    if value > best_value:
                        best_value = value
                        best_move = (row, col)
                    alpha = max(alpha, value)  # обновляем альфу
                else:       # игрок старается МИНИМИЗИРОВАТЬ оценку
                    if value < best_value:
                        best_value = value
                        best_move = (row, col)
                    beta = min(beta, value)    # обновляем бету

                # 8. Альфа-бета отсечение
                if beta <= alpha:
                    return best_value, best_move

    # 9. Возвращаем лучшую найденную оценку и ход
    return best_value, best_move


def click(r,c):
    global game_over
    if game_over or board[r][c]!="": return
    board[r][c]=PLAYER; buttons[r][c].config(text=PLAYER)
    if end(): return
    _,(rr,cc)=minimax(board,True,-math.inf,math.inf,0)
    board[rr][cc]=BOT; buttons[rr][cc].config(text=BOT)
    end()

def end():
    global game_over
    w=check_winner(board)
    if w or is_full(board):
        game_over=True
        root.title("Ничья!" if not w else ("Вы выиграли!" if w==PLAYER else "Бот выиграл!"))
        return True
    return False

def reset():
    global board,game_over
    board=[[""]*3 for _ in range(3)]; game_over=False
    for r in range(3):
        for c in range(3): buttons[r][c].config(text="")

root=tk.Tk(); root.title("Крестики-нолики")
tk.Button(root,text="Новая игра",command=reset).grid(row=0,column=0,columnspan=3)
for r in range(3):
    row=[]
    for c in range(3):
        b=tk.Button(root,text="",width=4,height=2,font=("Arial",24),
                    command=lambda r=r,c=c:click(r,c))
        b.grid(row=r+1,column=c); row.append(b)
    buttons.append(row)
root.mainloop()

