import random


class Board:
    def __init__(self, filename="board_empty.txt"):
        self._board = []
        with open(filename) as f:
            for line in f:
                self._board += [[int(s) for s in line.split()]]

    def __getitem__(self, index):
        return self._board[index]

    def __setitem__(self, index, value):
        self._board[index] = value

    def __len__(self):
        return 9

    def __eq__(self, other):
        if not isinstance(other, Board):
            return False
        for y in range(9):
            for x in range(9):
                if self._board[y][x] != other._board[y][x]:
                    return False
        return True

    def __iter__(self):
        self._index = 0
        return self

    def __next__(self):
        if self._index < len(self):
            value = self._board[self._index]
            self._index += 1
            return value
        else:
            raise StopIteration

    def __str__(self):
        return self.str_rep()

    def __repr__(self):
        return self.str_rep(indices=True)

    def copy(self):
        board_cpy = Board()
        for y in range(len(self)):
            new_line = []
            for item in self[y]:
                new_line += [item]
            board_cpy[y] = new_line
        return board_cpy

    def is_valid(self):
        def contains_duplicates(lst):
            # print(lst)
            for i in range(1, 10):
                # print(i)
                if lst.count(i) > 1:
                    return True
            return False

        # horizontals
        for line in self:
            if contains_duplicates(line):
                return False

        # verticals
        for x in range(9):
            lst = []
            for y in range(9):
                lst += [self[y][x]]
            if contains_duplicates(lst):
                return False

        # blocks
        for x in range(0, 9, 3):
            for y in range(0, 9, 3):
                lst = []
                for x_shft in range(3):
                    for y_shft in range(3):
                        lst += [self[y + y_shft][x + x_shft]]
                if contains_duplicates(lst):
                    return False
        return True

    def count_nonzero_fields(self):
        cnt = 0
        for line in self:
            for item in line:
                if item != 0:
                    cnt += 1
        return cnt

    def solve(self, solutions=[], depth=0, rand=False, max_solutions=-1) -> int:
        """
        returns the amount of distinct solutions for a given board and fills copies of them to the solutions-array

        *depth* keeps track of the recursion depth

        rand determines wether the numbers are tried in random or sequential order

        if *max_solutions!=-1* it returns at most max_solutions solutions
        """

        if not self.is_valid():
            return 0

        if depth >= 81:
            solutions += [self.copy()]
            return 1

        y = depth // 9
        x = depth % 9

        if self[y][x] != 0:
            return self.solve(solutions, depth=depth + 1, max_solutions=max_solutions)

        insert_nums = list(range(1, 10))
        if rand:
            random.shuffle(insert_nums)
        cnt = 0
        for i in insert_nums:
            self[y][x] = i
            if max_solutions == -1:
                cnt += self.solve(
                    solutions, depth=depth + 1, max_solutions=max_solutions
                )
            else:
                cnt += self.solve(
                    solutions=solutions,
                    depth=depth + 1,
                    max_solutions=max_solutions - cnt,
                )
                if cnt >= max_solutions:
                    break
        self[y][x] = 0
        return cnt

    def str_rep(self, indices=False, colors=False):
        def grid_line():
            s = ("  " if indices else "") + "+"
            for i in range(3):
                s += "-" * 7 + "+"
            return s + "\n"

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

        def indices_line():
            s = " "
            for i in range(9):
                if i % 3 == 0:
                    s += "  "
                s += " " + str(i + 1)
            return s + "\n"

        ret = ""
        if indices:
            ret += indices_line()
        for y in range(9):
            if y % 3 == 0:
                ret += grid_line()
            # l = board[y]
            ret += str(y + 1) + " " if indices else ""
            for x in range(9):
                if x % 3 == 0:
                    ret += "| "
                ret += get_color(self[y][x]) if colors else ""
                ret += str(self[y][x]) if self[y][x] != 0 else " "
                ret += get_color(-1) if colors else ""
                ret += " "
            ret += "|"
            ret += "\n"
        ret += grid_line()
        return ret


def generate_board_with_solution(min_hints=30):
    print("generating...")
    solution = []
    Board().solve(solutions=solution, rand=True, max_solutions=1)
    print("done!\neliminating fields...")
    # raise ValueError
    solution = solution[0]
    board = solution.copy()
    # print(solution)
    lst = []
    for i in range(9):
        for j in range(9):
            lst += [[i, j]]
    random.shuffle(lst)

    for i in range(81):
        nzf = board.count_nonzero_fields()
        print(nzf)
        if nzf <= min_hints:
            break
        x, y = lst[i]
        mem = board[y][x]
        board[y][x] = 0
        if board.solve(max_solutions=2) != 1:
            board[y][x] = mem

    print("done!")
    return [board, solution]


def play():
    board, solution = generate_board_with_solution()

    while not (board == solution):
        print("")
        print(board.str_rep(indices=True, colors=True))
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
    print(board.str_rep(indices=True, colors=True))
    print("congrats")


if __name__ == "__main__":
    play()
