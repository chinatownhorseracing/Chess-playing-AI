import random
from extension.board_utils import list_legal_moves_for, take_notes


def agent(board, player, var):
    """"
    This is an example of your designed Agent

    Parameters
    ----------
    board: the current chess board
    player: your assigned player role (white or black)
    var:  [ply, THINKING_TIME_BUDGET] a list cotaining the ply ID and the thinking_time_budget (secs)

    Returns
    -------
    piece: your selected chess piece
    move_opt: your selected move of your selected chess piece
    
    Hints:
    -----
    - List of players on the current board game: list(board.players) - default list: [Player (white), Player (black)]
    - board.players[0].name = "white" and board.players[1].name = "black"
    - Name of the player assigned to the Agent (either "white" or "black"): player.name
    - list of pieces of the current player: list(board.get_player_pieces(player))
    - List of pieces and corresponding moves for each pieces of the player: piece, move_opt = list_legal_moves_for(board, player)
    - From var: ply ID = var[0], timeout = var[1]
    - Use the timeout variable together with time.perf_counter()
    to ensure the agent returns its best move before the time limit expires.
    """
    piece, move_opt = None, None
    print(f"Ply: {var[0]}")
    
    if player.name == "white":
        legal = list_legal_moves_for(board, player)

        piece_values = {"Pawn": 1, "Knight": 3, "Bishop": 3, "Right": 8, "Queen": 9, "King": 100}

        capture_moves = get_capture_moves(legal)

        # highest_capture_value = 0
        # best_capture_move = None
        # for piece, piece_movement_option in capture_moves:
        #     piece_movement_option_captures = piece_movement_option.captures
        #     for capture_position in piece_movement_option_captures:
        #         piece_at_capture_position = None
        #         current_board_pieces = board.get_pieces()
        #         for board_piece in current_board_pieces:
        #             board_position = board_piece.position
        #             if board_position == capture_position:
        #                 piece_at_capture_position = board_piece
        #         if piece_at_capture_position is not None:
        #             captured_piece_name = piece_at_capture_position.name
        #             captured_piece_value = piece_values[captured_piece_name]
        #             if captured_piece_value > highest_capture_value:
        #                 highest_capture_value = captured_piece_value
        #                 best_capture_move = (piece, piece_movement_option)

        highest_capture_value, best_capture_move = get_best_action(capture_moves, board)

        if best_capture_move is not None:
            piece, move_opt = best_capture_move
        else:
            piece, move_opt = random.choice(legal)


        # print(f"Legal moves: {legal[0]}")
        if legal:
            # Randome choice from a list of legal move from all pieces
            piece, move_opt = random.choice(legal)
    else:
        legal = list_legal_moves_for(board, player)
        if legal:
            # Randome choice from a list of legal move from all pieces
            piece, move_opt = random.choice(legal)

    return piece, move_opt




def get_capture_moves(legal_moves):
    capture_moves = []
    for piece, piece_movement_option in legal_moves:
                piece_movement_option_captures = piece_movement_option.captures
                if piece_movement_option_captures != set():
                    capture_moves.append((piece, piece_movement_option))
    return capture_moves

def get_best_action(capture_moves, board):
    piece_values = {"Pawn": 1, "Knight": 3, "Bishop": 3, "Right": 8, "Queen": 9, "King": 100}

    highest_capture_value = 0
    best_capture_move = None
    for piece, piece_movement_option in capture_moves:
        piece_movement_option_captures = piece_movement_option.captures
        for capture_position in piece_movement_option_captures:
            piece_at_capture_position = None
            current_board_pieces = board.get_pieces()
            for board_piece in current_board_pieces:
                board_position = board_piece.position
                if board_position == capture_position:
                    piece_at_capture_position = board_piece
            if piece_at_capture_position is not None:
                captured_piece_name = piece_at_capture_position.name
                captured_piece_value = piece_values[captured_piece_name]
                if captured_piece_value > highest_capture_value:
                    highest_capture_value = captured_piece_value
                    best_capture_move = (piece, piece_movement_option)
    return highest_capture_value, best_capture_move