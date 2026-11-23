import random
from extension.board_utils import list_legal_moves_for, take_notes


def agent(board, player, var):
    piece, move_opt = None, None
    print(f"Ply: {var[0]}")
    
    if player.name == "white":
        piece, move_opt = greedy(board, player)
        # piece, move_opt = random_algorithm(board, player)
    else:
        legal = list_legal_moves_for(board, player)
        if legal:
            # Randome choice from a list of legal move from all pieces
            piece, move_opt = random.choice(legal)

    return piece, move_opt


def greedy(board, player):
    piece, move_opt = None, None

    legal = list_legal_moves_for(board, player)
     
    piece_values = {"Pawn": 1, "Knight": 3, "Bishop": 3, "Right": 8, "Queen": 9, "King": 100}

    capture_moves = get_capture_moves(legal)

    highest_capture_value, best_capture_move = get_best_action(capture_moves, board)

    if best_capture_move is not None:
        piece, move_opt = best_capture_move
    elif legal:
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

def random_algorithm(board, player):
    legal = list_legal_moves_for(board, player)
    if legal:
        # Randome choice from a list of legal move from all pieces
        piece, move_opt = random.choice(legal)
    return piece, move_opt