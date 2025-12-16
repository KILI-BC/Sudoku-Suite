import random


def solve(board, solutions=[], depth=0, rand=False, max_solutions=-1) -> int:
    """
    returns the amount of distinct solutions for a given board and fills copies of them to the solutions-array

    *depth* keeps track of the recursion depth

    rand determines wether the numbers are tried in random or sequential order

    if *max_solutions!=-1* it returns at most max_solutions solutions
    """
    # print_board(board)
    if not is_valid(board):
        return 0

    if depth >= 81:
        # print_board(board)
        solutions += [copy_board(board)]
        return 1

    y = depth // 9
    x = depth % 9

    # print(f"x:{x},y:{y}")

    if board[y][x] != 0:
        return solve(board, solutions, depth=depth + 1, max_solutions=max_solutions)
    insert_nums = list(range(1, 10))
    if rand:
        random.shuffle(insert_nums)
    cnt = 0
    for i in insert_nums:
        board[y][x] = i
        cnt += solve(
            board, solutions, depth=depth + 1, max_solutions=max_solutions - cnt
        )
        if max_solutions != -1 and cnt >= max_solutions:
            break
    board[y][x] = 0
    return cnt


def is_valid(board):
    # horizontals
    for line in board:
        if contains_duplicates(line):
            return False

    # verticals
    for x in range(9):
        lst = []
        for y in range(9):
            lst += [board[y][x]]
        if contains_duplicates(lst):
            return False

    # blocks
    for x in range(0, 9, 3):
        for y in range(0, 9, 3):
            lst = []
            for x_shft in range(3):
                for y_shft in range(3):
                    lst += [board[y + y_shft][x + x_shft]]
            if contains_duplicates(lst):
                return False
    return True


def contains_duplicates(lst):
    # print(lst)
    for i in range(1, 10):
        # print(i)
        if lst.count(i) > 1:
            return True
    return False


def read_board(filepath="board_test.txt"):
    board = []
    with open(filepath) as f:
        for line in f:
            board += [[int(s) for s in line.split()]]
        return board


def copy_board(board):
    board_cpy = []
    for line in board:
        new_line = []
        for item in line:
            new_line += [item]
        board_cpy += [new_line]
    return board_cpy


def empty_board():
    return read_board("board_empty.txt")


def equals_board(b1, b2):
    for y in range(9):
        for x in range(9):
            if b1[y][x] != b2[y][x]:
                return False
    return True


def print_board(board, indices=False, colors=False):
    def print_grid_line():
        print(
            ("  " if indices else "")
            + "+"
            + "-" * 7
            + "+"
            + "-" * 7
            + "+"
            + "-" * 7
            + "+"
        )

    def get_color(i):
        s = ""
        match (i):
            case 1:
                s = "\033[91m"
            case 2:
                s = "\033[38;5;214m"
            case 3:
                s = "\033[93m"
            case 4:
                s = "\033[92m"
            case 5:
                s = "\033[96m"
            case 6:
                s = "\033[38;5;110m"
            case 7:
                s = "\033[94m"
            case 8:
                s = "\033[35m"
            case 9:
                s = "\033[38;5;206m"
            case _:
                s = "\033[00m"
        return s

    def print_indices_line():
        s = " "
        for i in range(9):
            if i % 3 == 0:
                s += "  "
            s += " " + str(i + 1)
        print(s)

    if indices:
        print_indices_line()
    for y in range(9):
        if y % 3 == 0:
            print_grid_line()
        # l = board[y]
        s = str(y + 1) + " " if indices else ""
        for x in range(9):
            if x % 3 == 0:
                s += "| "
            s += get_color(board[y][x]) if colors else ""
            s += str(board[y][x])
            s += get_color(-1) if colors else ""
            s += " "

        s += "|"
        print(s)
    print_grid_line()


def generate_board():
    print("generating...")
    solution = []
    solve(empty_board(), solution, rand=True, max_solutions=1)
    solution = solution[0]
    board = copy_board(solution)
    for i in range(90):
        x = random.randint(0, 8)
        y = random.randint(0, 8)
        # print(y, x)
        if board[y][x] == 0:
            continue
        mem = board[y][x]
        board[y][x] = 0
        if solve(board) != 1:
            board[y][x] = mem
    print("done!")
    return [board, solution]


def play():
    board, solution = generate_board()

    while not equals_board(board, solution):
        print("")
        print_board(board, indices=True, colors=True)
        while True:
            print("")
            guess = input("enter guess (y x number):")
            if guess == "hint":
                break
            guess = guess.split()
            if len(guess) != 3:
                print("Invalid format (enter exactly 3 args)")
                continue
            try:
                for i in range(len(guess)):
                    # print(">" + guess[i] + "<")
                    guess[i] = int(guess[i])
                    if guess[i] < 1 or guess[i] > 9:
                        print("enter integers 0<i<10 only")
                        raise ValueError
            except ValueError:
                print("Invalid format (enter integers 0<i<10 only)")
                continue
            if board[guess[0] - 1][guess[1] - 1] != 0:
                print(
                    f"value already known (board[{guess[0]}][{guess[1]}] = {board[guess[0]-1][guess[1]-1]})"
                )
                continue
            break
        if guess == "hint":
            while True:
                x = random.randint(0, 8)
                y = random.randint(0, 8)
                if board[y][x] == 0:
                    break
            print(f"board[{y+1}][{x+1}]={solution[y][x]}")
            board[y][x] = solution[y][x]
            continue
        if solution[guess[0] - 1][guess[1] - 1] != guess[2]:
            print("wrong guess")
            continue
        board[guess[0] - 1][guess[1] - 1] = guess[2]
    print("")
    print_board(board, indices=True, colors=True)
    print("congrats")
    # print_board(solution, colors=True)


play()
# solutions = []
# print_board(board)
