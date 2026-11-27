import time
import random
from extension.board_utils import copy_piece_move, list_legal_moves_for, take_notes
from chessmaker.chess.results import checkmate


def agent(board, player, var):
    print(f"Ply: {var[0]}")

    if player.name == "white":
        return improved_minimax(board, player, var)
        # return minimax_depth_two(board, player)
        # return minimax_depth_one(board, player)
        # return greedy(board, player)
        # return random_algorithm(board, player)
        # return recursive_minimax_algorithm(board, player, 3)
        # return improved_minimax(board, player, var)
    else:
        return improved_minimax(board, player, var)
        # return recursive_minimax_algorithm(board, player, 3)
        # return minimax_depth_two(board, player)
        # return minimax_depth_one(board, player)
        # return greedy(board, player)
        # return random_algorithm(board, player)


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
        return random.choice(legal)
    return None, None

PIECE_VALUES = {"Pawn": 1, "Knight": 3, "Bishop": 3,
                "Right": 8, "Queen": 9, "King": 0}


def order_moves(board, legal):
    pieces = {piece.position: piece for piece in board.get_pieces()}

    def move_score(action):
        piece, move = action
        score = 0
        for position in move.captures:
            captured = pieces.get(position)
            if captured is not None:
                score += 10 * PIECE_VALUES[captured.name] - PIECE_VALUES[piece.name]
        if piece.name == "Pawn":
            if piece.player.name == "white" and move.position.y == 0:
                score += 80
            elif piece.player.name == "black" and move.position.y == 4:
                score += 80
        return score

    return sorted(legal, key=move_score, reverse=True)


def evaluate_position(board, player):
    score = 0
    for piece in board.get_pieces():
        value = PIECE_VALUES[piece.name]
        x, y = piece.position.x, piece.position.y
        if piece.name != "King":
            value += 0.1 * (4 - abs(x - 2) - abs(y - 2))
        if piece.name == "Pawn":
            value += 0.2 * (4 - y if piece.player.name == "white" else y)
        score += value if piece.player == player else -value
    return score


def minimax_recursive(board, player, depth, maximizingPlayer, alpha, beta,
                      deadline=float("inf"), evaluator=evaluate_board):
    if time.perf_counter() >= deadline:
        raise TimeoutError

    legal = list_legal_moves_for(board, board.current_player)
    if not legal:
        return -10000 - depth if maximizingPlayer else 10000 + depth

    pieces = list(board.get_pieces())
    if len(pieces) == 2 and all(p.name == "King" for p in pieces):
        return 0

    if depth == 0:
        return evaluator(board, player)

    legal = order_moves(board, legal)
    if maximizingPlayer:
        maxEval = float("-inf")
        for piece, move in legal:
            temp_board, temp_piece, temp_move = copy_piece_move(board.clone(), piece, move)
            temp_piece.move(temp_move)
            score = minimax_recursive(temp_board, player, depth - 1,
                                      False, alpha, beta, deadline, evaluator)
            maxEval = max(maxEval, score)
            alpha = max(alpha, maxEval)
            if alpha >= beta:
                break
        return maxEval
    else:
        minEval = float("inf")
        for piece, move in legal:
            temp_board, temp_piece, temp_move = copy_piece_move(board.clone(), piece, move)
            temp_piece.move(temp_move)
            score = minimax_recursive(temp_board, player, depth - 1,
                                      True, alpha, beta, deadline, evaluator)
            minEval = min(minEval, score)
            beta = min(beta, minEval)
            if alpha >= beta:
                break
        return minEval


def recursive_minimax_algorithm(board, player, depth, deadline=float("inf"),
                                evaluator=evaluate_board):
    legal = order_moves(board, list_legal_moves_for(board, player))
    if not legal:
        return None, None
    best_move = legal[0]
    best_score = float("-inf")
    alpha, beta = float("-inf"), float("inf")
    for piece, move in legal:
        if time.perf_counter() >= deadline:
            raise TimeoutError
        temp_board, temp_piece, temp_move = copy_piece_move(board.clone(), piece, move)
        temp_piece.move(temp_move)
        score = minimax_recursive(temp_board, player, depth - 1,
                                  False, alpha, beta, deadline, evaluator)
        if score > best_score:
            best_score = score
            best_move = (piece, move)
        alpha = max(alpha, best_score)
        if best_score == 10000 + depth - 1:
            break
    return best_move


def improved_minimax(board, player, var):
    deadline = time.perf_counter() + min(var[1] * 0.8, 5.0)
    legal = order_moves(board, list_legal_moves_for(board, player))
    if not legal:
        return None, None
    best_move = legal[0]
    depth = 1
    while True:
        try:
            best_move = recursive_minimax_algorithm(
                board, player, depth, deadline, evaluate_position
            )
            print(f"Completed depth: {depth}")
            depth += 1
        except TimeoutError:
            break
    return best_move