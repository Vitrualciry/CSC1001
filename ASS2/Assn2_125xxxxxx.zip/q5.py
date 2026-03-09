# Question 6: Eight Queens with Blocked Squares
# Please DO NOT modify the given function except the TODO part
# You may have your own functions if necessary


def eight_queens_blocked_squares():
    ''' 
    By calling this function, it will display one solution of the Eight Queens
    parameter: no
    reture: no
    '''
    # NOTE: you CANNOT just pre-define a solution and display it.
    # Please use algorithm to display a possible solution
    # ------- Your code start here -------
    blocked_pos = [(0, 0), (1, 3), (7, 5)]
    blocked = [[False] * 8 for _ in range(8)]
    for r, c in blocked_pos:
        blocked[r][c] = True
    cols = [False] * 8
    diag1 = [False] * 15
    diag2 = [False] * 15
    solution = [-1] * 8
    def print_board(sol):
        for r in range(8):
            row_str = "".join("|Q|" if j == sol[r] else "| |" for j in range(8))
            print(row_str)
        print()
    def dfs(row=0):
        if row == 8:
            print_board(solution)
            return
        for c in range(8):
            if blocked[row][c]:
                continue
            d1 = row - c + 7
            d2 = row + c
            if cols[c] or diag1[d1] or diag2[d2]:
                continue
            cols[c] = True
            diag1[d1] = True
            diag2[d2] = True
            solution[row] = c

            dfs(row + 1)
            cols[c] = False
            diag1[d1] = False
            diag2[d2] = False
            solution[row] = -1

    dfs()
    # ------- End of your code -----------


# Call the function to print the solution
if __name__ == '__main__':
    eight_queens_blocked_squares()