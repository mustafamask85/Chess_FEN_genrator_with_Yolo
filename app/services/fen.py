def board_to_fen(board):

    fen_rows = []

    for row in board:

        fen_row = ""
        empty = 0

        for piece in row:

            if piece == ".":
                empty += 1

            else:

                if empty:
                    fen_row += str(empty)
                    empty = 0

                fen_row += piece

        if empty:
            fen_row += str(empty)

        fen_rows.append(fen_row)

    return "/".join(fen_rows)