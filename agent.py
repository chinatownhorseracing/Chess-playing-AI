import random
from extension.board_utils import copy_piece_move, list_legal_moves_for, take_notes
from chessmaker.chess.results import checkmate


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
        piece, move_opt = minimax_depth_two(board, player)
        # piece, move_opt = minimax_depth_one(board, player)
        # piece, move_opt = greedy(board, player)
        # piece, move_opt = random_algorithm(board, player)
    else:
        piece, move_opt = recursive_minimax_algorithm(board, player, 2)
        # piece, move_opt = minimax_depth_two(board, player)
        # piece, move_opt = minimax_depth_one(board, player)
        # piece, move_opt = greedy(board, player)
        # piece, move_opt = random_algorithm(board, player)
        

    return piece, move_opt


def greedy(board, player):
    piece, move_opt = None, None

    legal = list_legal_moves_for(board, player)

    # Get checkmate move
    for piece, piece_movement_option in legal:
        temp_board = board.clone()
        temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
        temp_piece.move(temp_move)
        # Check if move is checkmate
        if checkmate(temp_board):
             piece, move_opt = piece, piece_movement_option
             return piece, move_opt

    # Get move with highest capture value
    capture_moves = get_capture_moves(legal)
    highest_capture_value, best_capture_move = get_best_action(capture_moves, board)

    if best_capture_move is not None:
        piece, move_opt = best_capture_move
    elif legal:
            piece, move_opt = random.choice(legal)

    return piece, move_opt

def minimax_depth_one(board, player):
    piece, move_opt = None, None

    best_score = float("-inf")
    best_move = None

    legal = list_legal_moves_for(board, player)

    for piece, piece_movement_option in legal:
        temp_board = board.clone()
        temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
        temp_piece.move(temp_move)

        if checkmate(temp_board):
            best_move = (piece, piece_movement_option)
            break

        current_score = evaluate_board(temp_board, player)

        if current_score > best_score:
            best_score = current_score
            best_move = (piece, piece_movement_option)

    if best_move is not None:
        piece, move_opt = best_move

    return piece, move_opt

def minimax_depth_two(board, player):
    piece, move_opt = None, None

    best_score = float("-inf")
    best_move = None

    legal = list_legal_moves_for(board, player)

    for piece, piece_movement_option in legal:
        temp_board = board.clone()
        temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
        temp_piece.move(temp_move)

        if checkmate(temp_board):
            best_move = (piece, piece_movement_option)
            break

        opponent = temp_board.current_player
        opponent_legal_moves = list_legal_moves_for(temp_board, opponent)


        lowest_score = float("inf")

        for opponent_piece, opponent_movement_option in opponent_legal_moves:
            opponent_temp_board = temp_board.clone()
            opponent_temp_board, opponent_temp_piece, opponent_temp_move = copy_piece_move(opponent_temp_board, opponent_piece, opponent_movement_option)
            opponent_temp_piece.move(opponent_temp_move)

            if checkmate(opponent_temp_board):
                lowest_score = float("-inf")
                break

            current_score = evaluate_board(opponent_temp_board, player)
            if current_score < lowest_score:
                lowest_score = current_score

        if lowest_score > best_score:
            best_score = lowest_score
            best_move = (piece, piece_movement_option)

    if best_move is not None:
        piece, move_opt = best_move
    elif legal:
        piece, move_opt = random.choice(legal)
    return piece, move_opt

def minimax_recursive(board, player, depth, maximizingPlayer):
    # Checkmate detection
    if checkmate(board):
        if maximizingPlayer:
            return float("-inf")
        else:
            return float("inf")

    # Depth == 0 evaluation
    if depth == 0:
        return evaluate_board(board, player)

    # Generate legal moves
    current_player = board.current_player
    legal = list_legal_moves_for(board, current_player)

    # Stalemate detection
    if len(legal) == 0:
        if maximizingPlayer:
            return float("-inf")
        else:
            return float("inf")

    # Two-king draw detection
    pieces = list(board.get_pieces())
    if len(pieces) == 2:
        if pieces[0].name == "King" and pieces[1].name == "King":
            return 0

    # Maximizing or minimizing recursion
    if maximizingPlayer:
        maxEval = float("-inf")
        for piece, piece_movement_option in legal:
            temp_board = board.clone()
            temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
            temp_piece.move(temp_move)

            current_score = minimax_recursive(temp_board, player, depth - 1, False)

            maxEval = max(maxEval, current_score)
            if maxEval == float("inf"):
                break
        return maxEval

    else:
        minEval = float("inf")
        for piece, piece_movement_option in legal:
            temp_board = board.clone()
            temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
            temp_piece.move(temp_move)

            current_score = minimax_recursive(temp_board, player, depth - 1, True)

            minEval = min(minEval, current_score)
            if minEval == float("-inf"):
                break

        return minEval

def recursive_minimax_algorithm(board, player, depth):
    best_score = float("-inf")
    best_move = None

    legal = list_legal_moves_for(board, player)

    for piece, piece_movement_option in legal:
        temp_board = board.clone()
        temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
        temp_piece.move(temp_move)

        current_score = minimax_recursive(temp_board, player, depth - 1, False)
        if current_score > best_score:
            best_score = current_score
            best_move = (piece, piece_movement_option)

            if best_score == float("inf"):
                break

    if best_move is not None:
        piece, move_opt = best_move
    elif legal:
        piece, move_opt = random.choice(legal)
    else:
        piece, move_opt = None, None

    return piece, move_opt

# def minimax(board, player, depth):
#     if checkmate(board):
#         if board.current_player == player:
#             return float("-inf")
#         else:
#             return float("inf")

#     current_player = board.current_player
#     legal = list_legal_moves_for(board, current_player)

#     if len(legal) == 0:
#         if current_player == player:
#             return float("-inf")
#         else:
#             return float("inf")

#     pieces = list(board.get_pieces())
#     if len(pieces) == 2:
#         if pieces[0].name == "King" and pieces[1].name == "King":
#             return 0

#     if depth == 0:
#         return evaluate_board(board, player)

#     if current_player == player:
#         best_score = float("-inf")
#     else:
#         best_score = float("inf")

#     for piece, piece_movement_option in legal:
#         temp_board = board.clone()
#         temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
#         temp_piece.move(temp_move)

#         current_score = minimax(temp_board, player, depth - 1)

#         if current_player == player:
#             best_score = max(best_score, current_score)
#         else:
#             best_score = min(best_score, current_score)

#     return best_score

# def minimax_agent(board, player, depth):
#     piece, move_opt = None, None

#     best_score = float("-inf")
#     best_move = None

#     legal = list_legal_moves_for(board, player)

#     for piece, piece_movement_option in legal:
#         temp_board = board.clone()
#         temp_board, temp_piece, temp_move = copy_piece_move(temp_board, piece, piece_movement_option)
#         temp_piece.move(temp_move)

#         current_score = minimax(temp_board, player, depth - 1)

#         if current_score > best_score:
#             best_score = current_score
#             best_move = (piece, piece_movement_option)

#     if best_move is not None:
#         piece, move_opt = best_move
#     elif legal:
#         piece, move_opt = random.choice(legal)

#     return piece, move_opt



def evaluate_board(board, player):
    piece_values = {"Pawn": 1, "Knight": 3, "Bishop": 3, "Right": 8, "Queen": 9, "King": 0}
     
    player_total = 0
    opponent_total = 0

    for piece in board.get_pieces():
        piece_name = piece.name
        piece_value = piece_values[piece_name]
        if piece.player == player:
            player_total += piece_value
        else:
            opponent_total += piece_value

    overall_score = player_total - opponent_total
    return overall_score

def get_capture_moves(legal_moves):
    capture_moves = []
    for piece, piece_movement_option in legal_moves:
                piece_movement_option_captures = piece_movement_option.captures
                if piece_movement_option_captures != set():
                    capture_moves.append((piece, piece_movement_option))
    return capture_moves

def get_best_action(capture_moves, board):
    piece_values = {"Pawn": 1, "Knight": 3, "Bishop": 3, "Right": 8, "Queen": 9, "King": 0}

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