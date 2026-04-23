import pytest
from tic_tac_toe import TicTacToe

def test_inicializar_tablero_vacio():
    juego = TicTacToe()
    assert juego.board == [" ", " ", " ", " ", " ", " ", " ", " ", " "]
    assert juego.current_player == "X"
    assert juego.winner is None
    assert not juego.game_over

def test_hacer_movimiento_valido():
    juego = TicTacToe()
    juego.make_move(0)
    assert juego.board[0] == "X"
    assert juego.current_player == "O"

def test_movimiento_casilla_ocupada():
    juego = TicTacToe()
    juego.make_move(0)
    with pytest.raises(Exception, match="Casilla ocupada"):
        juego.make_move(0)

def test_victoria_horizontal():
    juego = TicTacToe()
    # X gana en primera fila
    juego.make_move(0)  # X
    juego.make_move(3)  # O
    juego.make_move(1)  # X
    juego.make_move(4)  # O
    juego.make_move(2)  # X
    assert juego.winner == "X"
    assert juego.game_over

def test_empate():
    juego = TicTacToe()
    movimientos = [0,1,2,4,3,5,7,6,8]
    for pos in movimientos:
        if not juego.game_over:
            juego.make_move(pos)
    assert juego.game_over
    assert juego.winner is None