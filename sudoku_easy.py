"ΑΒΓΔΕϜΖΗΘιΑΒΓΔΕϜΖΗΘκΑΒΓΔΕϜΖΗΘλΑΒΓΔΕϜΖΗΘμΑΒΓΔΕϜΖΗΘνΑΒΓΔΕϜΖΗΘξΑΒΓΔΕϜΖΗΘοΑΒΓΔΕϜΖΗΘπΑΒΓΔΕϜΖΗΘϙΑΒΓΔΕϜΖΗΘρΑΒΓΔΕϜΖΗΘ"
"Right border at ϙΓ."

board1 = [[0,6,0,3,0,0,4,1,0],
          [1,8,5,0,2,0,7,0,3],
          [0,0,0,5,0,0,9,2,8],
          [0,9,6,8,0,2,0,5,7],
          [2,1,0,0,4,0,3,0,0],
          [0,5,0,0,0,6,0,8,4],
          [5,0,0,0,0,4,6,0,0],
          [0,0,0,6,1,3,5,4,0],
          [0,0,9,0,0,7,0,0,0]]

board2 = [[1,0,0,2,6,4,9,0,0],
          [0,0,4,0,8,0,0,1,3],
          [9,0,8,0,0,7,0,0,2],
          [0,0,0,0,0,1,8,0,0],
          [7,0,0,8,0,3,0,0,1],
          [0,0,3,4,0,0,0,0,0],
          [3,0,0,9,0,0,5,0,7],
          [6,4,0,0,2,0,3,0,0],
          [0,0,9,7,3,8,0,0,4]]

"""Piazzas would be numbered from 0 to 8. Divide the piazza number by 3, the result would be
the triple_row number; the remainder would be the triple_column number. Rows in a piazza
are triple_row * 3, triple_row * 3 + 1, & triple_row * 3 + 2. Columns in a piazza are
triple_column * 3, triple_column * 3 + 1, triple_column * 3 + 2."""

debug_1 = False

def sudoku_step(board):
    counts = count_digits(board)
    if are_counts_filled(counts):
        print("The board has been filled!\n")
        return 123456789
    else:
        for i in range(0, 9):
            if is_row_almost_filled(board, i):
                return what_digit_does_row_miss(board, i)
            elif is_column_almost_filled(board, i):
                return what_digit_does_column_miss(board, i)
            elif is_piazza_almost_filled(board, i):
                return what_digit_does_piazza_miss(board, i)
        DEBUG(debug_1, "L33. Got here!")
        for search_digit in range(1, 10):
            DEBUG(debug_1, f"L35. search_digit = {search_digit}")
            if counts[search_digit] < 9:
                DEBUG(debug_1, f"L37. Search for {search_digit}.")
                for k in range(0, 9):
                    "Note: k is piazza number."
                    DEBUG(debug_1, f"k = {k}")
                    if not is_piazza_filled(board, k):
                        DEBUG(debug_1, f"Piazza {k} is not filled.")
                        piazza = get_piazza(board, k)
                        DEBUG(debug_1, f"L44. {k}th piazza = {piazza}")
                        triple_row_num = int(k / 3)
                        triple_column_num = k - triple_row_num * 3
                        flat_piazza = flatten_piazza(piazza)
                        triplet_row = [triple_row_num * 3, triple_row_num * 3 + 1, \
                                       triple_row_num * 3 + 2]
                        triplet_column = [triple_column_num * 3, \
                                          triple_column_num * 3 + 1, \
                                          triple_column_num * 3 + 2]
                        if not (search_digit in flat_piazza):
                            DEBUG(debug_1, f"L54. {search_digit} is not in \
{k}th piazza.")
                            for i in triplet_row:
                                DEBUG(debug_1, f"L56. i = {i}")
                                row = board[i]
                                DEBUG(debug_1, f"L58. row = {row}")
                                piazza_row_num = i - triple_row_num * 3
                                DEBUG(debug_1, f"L60. piazza_row_num = \
{piazza_row_num}")
                                if search_digit in row:
                                    DEBUG(debug_1, f"L63. {search_digit} is \
in row {i}.")
                                    piazza = block_piazza_row(piazza, \
                                                              piazza_row_num)
                                    DEBUG(debug_1, f"L67. piazza = {piazza}")
                            for j in triplet_column:
                                DEBUG(debug_1, f"L69. j = {j}")
                                column = get_column(board, j)
                                DEBUG(debug_1, f"L71. column = {column}")
                                piazza_column_num = j - triple_column_num * 3
                                DEBUG(debug_1, f"L73. piazza_column_num = \
{piazza_column_num}")
                                if search_digit in column:
                                    DEBUG(debug_1, f"L77. {search_digit} is \
in column {j}.")
                                    piazza = block_piazza_column(piazza, \
                                                        piazza_column_num)
                            if is_piazza_almost_filled_2(piazza):
                                DEBUG(debug_1, f"Piazza {k} is almost filled.")
                                ii_jj = where_is_piazza_zero(piazza)
                                DEBUG(debug_1, f"ii_jj = {ii_jj}")
                                row_num = triple_row_num * 3 + ii_jj[0]
                                column_num = triple_column_num * 3 + ii_jj[1]
                                return (row_num, column_num, search_digit)
                        else:
                            DEBUG(debug_1, f"L73. {search_digit} is already \
in {k}th piazza.")
        print("I could not find a move.")
        return -1
              
def count_digits(board):
    counts = [0,0,0,0,0,0,0,0,0,0]
    for i in range(0, 9):
        for j in range(0, 9):
            if (board[i][j] != 0):
                counts[board[i][j]] += 1
    return counts

def are_counts_filled(counts):
    if (counts[1] == 9):
        if (counts[2] == 9):
            if (counts[3] == 9):
                if (counts[4] == 9):
                    if (counts[5] == 9):
                        if (counts[6] == 9):
                            if (counts[7] == 9):
                                if (counts[8] == 9):
                                    if (counts[9] == 9):
                                        return True
                                    else:
                                        return False
                                else:
                                    return False
                            else:
                                return False
                        else:
                            return False
                    else:
                        return False
                else:
                    return False
            else:
                return False
        else:
            return False
    else:
        return False

def is_piazza_filled(board, piazza_number):
    triple_row = int(piazza_number / 3)
    triple_column = piazza_number - triple_row * 3
    count = 0
    for row in range(triple_row * 3, triple_row * 3 + 3):
        for column in range(triple_column * 3, triple_column * 3 + 3):
            if (board[row][column] != 0):
                count += 1
    return (count == 9)

def is_piazza_almost_filled(board, piazza_number):
    triple_row = int(piazza_number / 3)
    triple_column = piazza_number - triple_row * 3
    count = 0
    for row in range(triple_row * 3, triple_row * 3 + 3):
        for column in range(triple_column * 3, triple_column * 3 + 3):
            if (board[row][column] != 0):
                count += 1
    return (count == 8)

def is_piazza_almost_filled_2(piazza):
    count = 0
    for ii in [0, 1, 2]:
        for jj in [0, 1, 2]:
            if (piazza[ii][jj] != 0):
                count += 1
    return (count == 8)

def where_is_piazza_zero(piazza):
    where_row = -1
    where_column = -1
    for ii in [0, 1, 2]:
        for jj in [0, 1, 2]:
            if (piazza[ii][jj] == 0):
                where_row = ii
                where_column = jj
    return (where_row, where_column)

def is_row_almost_filled(board, row_num):
    row = board[row_num]
    count = 0
    for cell in row:
        if (cell > 0):
            count += 1
    return (count == 8)

def is_column_almost_filled(board, column_num):
    count = 0
    for row_num in range(0, 9):
        row = board[row_num]
        if (row[column_num] > 0):
            count += 1
    return (count == 8)

def get_column(board, column_num):
    column = []
    DEBUG(debug_1, f"L166. column_num = {column_num}")
    DEBUG(debug_1, f"L167. board = {board}")
    for i in range(0, 9):
        column.append(board[i][column_num])
    return column

def DEBUG(flag, msg_ST):
    "{...}"
    if flag:
        print(msg_ST)

def get_piazza(board, piazza_num):
    triple_row = int(piazza_num / 3)
    triple_column = piazza_num - triple_row * 3
    piazza = []
    for i in range(triple_row * 3, triple_row * 3 + 3):
        piazza_row = []
        for j in range(triple_column * 3, triple_column * 3 + 3):
            piazza_row.append(board[i][j])
        piazza.append(piazza_row)
    return piazza

def get_piazza_column(piazza, piazza_column_num):
    piazza_column = []
    for ii in [0, 1, 2]:
        piazza_column.append(piazza[ii][piazza_column_num])
    return piazza_column

def what_digit_does_row_miss(board, row_num):
    digits = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    row = board[row_num]
    in_which_column = -1
    for j in range(0, 9):
        cell = row[j]
        if (cell == 0):
            in_which_column = j
        else:
            digits.remove(cell)
    digit = digits[0]
    return (row_num, in_which_column, digit)

def what_digit_does_column_miss(board, column_num):
    digits = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    column = get_column(board, column_num)
    in_which_row = -1
    for i in range(0, 9):
        cell = column[i]
        if (cell == 0):
            in_which_row = i
        else:
            digits.remove(cell)
    digit = digits[0]
    return (in_which_row, column_num, digit)

def what_digit_does_piazza_miss(board, piazza_num):
    digits = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    piazza = get_piazza(board, piazza_num)
    triple_row = int(piazza_num / 3)
    triple_column = piazza_num - triple_row * 3
    in_which_piazza_row = -1
    in_which_piazza_column = -1
    in_which_row = -1
    in_which_column = -1
    for ii in range(0, 3):
        for jj in range(0, 3):
            cell = piazza[ii][jj]
            if (cell == 0):
                in_which_piazza_row = ii
                in_which_piazza_column = jj
            else:
                digits.remove(cell)
    digit = digits[0]
    in_which_row = triple_row * 3 + in_which_piazza_row
    in_which_column = triple_column * 3 + in_which_piazza_column
    return (in_which_row, in_which_column, digit)

def flatten_piazza(piazza):
    flat = piazza[0]
    flat += piazza[1]
    flat += piazza[2]
    return flat

def block_piazza_row(piazza, piazza_row_num):
    for jj in [0, 1, 2]:
        if (piazza[piazza_row_num][jj] == 0):
            piazza[piazza_row_num][jj] = -1
    return piazza

def block_piazza_column(piazza, piazza_column_num):
    for ii in [0, 1, 2]:
        if (piazza[ii][piazza_column_num] == 0):
            piazza[ii][piazza_column_num] = -1
    return piazza

def show_board(board):
    for i in range(len(board)):
        print(board[i])

def make_move(board, triplet):
    i = triplet[0]
    j = triplet[1]
    cell = triplet[2]
    board[i][j] = cell
    return board

def sudoku_solve(board):
    continue_BL = True
    while continue_BL:
        step_triplet = sudoku_step(board)
        if (step_triplet == 123456789) or (step_triplet == -1):
            show_board(board)
            continue_BL = False
        else:
            i = step_triplet[0]
            j = step_triplet[1]
            value = step_triplet[2]
            if (value == 8):
                pad = "n"
            else:
                pad = ""
            print(f"Place a{pad} {value} in cell ({i+1}, {j+1}).")
            board = make_move(board, step_triplet)
    print("OK")            
