import pytest
from tic_tac_toe import TicTacToe

@pytest.fixture
def game():
    """Fixture que proporciona un juego nuevo para cada prueba"""
    return TicTacToe()

def test_initial_board_is_empty(game):
    assert all(cell == " " for cell in game.board)
    assert game.current_player == "X"
    assert game.winner is None
    assert not game.game_over

def test_valid_move_changes_board_and_switches_player(game):
    game.make_move(4)  # Centro
    assert game.board[4] == "X"
    assert game.current_player == "O"

@pytest.mark.parametrize("position", [0, 1, 2, 3, 4, 5, 6, 7, 8])
def test_all_positions_are_valid_initially(game, position):
    game.make_move(position)
    assert game.board[position] == "X"

def test_cannot_move_to_occupied_cell(game):
    game.make_move(0)
    with pytest.raises(Exception, match="Casilla ocupada"):
        game.make_move(0)

def test_cannot_move_after_game_over(game):
    # Forzar victoria de X
    game.make_move(0)  # X
    game.make_move(3)  # O
    game.make_move(1)  # X
    game.make_move(4)  # O
    game.make_move(2)  # X
    
    assert game.game_over
    with pytest.raises(Exception, match="El juego ya terminó"):
        game.make_move(5)

def test_horizontal_win_top_row(game):
    game.make_move(0)  # X
    game.make_move(3)  # O
    game.make_move(1)  # X
    game.make_move(4)  # O
    game.make_move(2)  # X
    assert game.winner == "X"

def test_horizontal_win_middle_row(game):
    game.make_move(3)  # X
    game.make_move(0)  # O
    game.make_move(4)  # X
    game.make_move(1)  # O
    game.make_move(5)  # X
    assert game.winner == "X"

def test_vertical_win_left_column(game):
    game.make_move(0)  # X
    game.make_move(1)  # O
    game.make_move(3)  # X
    game.make_move(2)  # O
    game.make_move(6)  # X
    assert game.winner == "X"

def test_diagonal_win_main(game):
    game.make_move(0)  # X
    game.make_move(1)  # O
    game.make_move(4)  # X
    game.make_move(2)  # O
    game.make_move(8)  # X
    assert game.winner == "X"

def test_draw_game(game):
    moves = [0,1,2,4,3,5,7,6,8]
    for pos in moves:
        if not game.game_over:
            game.make_move(pos)
    assert game.game_over
    assert game.winner is None
    assert all(cell != " " for cell in game.board)

def test_reset_game(game):
    game.make_move(0)
    game.make_move(1)
    game.reset()
    assert all(cell == " " for cell in game.board)
    assert game.current_player == "X"
    assert not game.game_over
    assert game.winner is None

def test_invalid_position_raises_error(game):
    with pytest.raises(ValueError, match="Posición inválida"):
        game.make_move(-1)
    with pytest.raises(ValueError, match="Posición inválida"):
        game.make_move(9)