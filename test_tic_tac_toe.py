import pytest
from tic_tac_toe import TicTacToe

# PRUEBA 1: Inicialización - Similar a "siCadenaVaciaRetornarCero"
def test_inicializar_tablero_vacio():
    juego = TicTacToe()
    
    # ASSERT: Verificar que el tablero está vacío
    assert juego.board == [" ", " ", " ", " ", " ", " ", " ", " ", " "], \
        "❌ ERROR: Se esperaba tablero vacío pero se encontraron valores"
    
    # ASSERT: Verificar jugador inicial
    assert juego.current_player == "X", \
        "❌ ERROR: Se esperaba jugador 'X' pero fue '{}'".format(juego.current_player)
    
    # ASSERT: Verificar sin ganador
    assert juego.winner is None, \
        "❌ ERROR: Se esperaba winner=None pero fue {}".format(juego.winner)
    
    # ASSERT: Verificar juego no terminado
    assert not juego.game_over, \
        "❌ ERROR: Se esperaba game_over=False pero fue True"

# PRUEBA 2: Movimiento válido
def test_hacer_movimiento_valido():
    juego = TicTacToe()
    
    # Act: Hacer movimiento
    juego.make_move(0)
    
    # ASSERT: Verificar que se marcó la casilla
    assert juego.board[0] == "X", \
        "❌ ERROR: Se esperaba 'X' en posición 0 pero fue '{}'".format(juego.board[0])
    
    # ASSERT: Verificar cambio de jugador
    assert juego.current_player == "O", \
        "❌ ERROR: Se esperaba jugador 'O' pero fue '{}'".format(juego.current_player)

# PRUEBA 3: Movimiento en casilla ocupada (como tu ejemplo de Expected/but was)
def test_movimiento_casilla_ocupada():
    juego = TicTacToe()
    juego.make_move(0)  # X juega en 0
    
    # ASSERT: Verificar que lanza excepción
    with pytest.raises(Exception) as exc_info:
        juego.make_move(0)  # Intentar jugar en misma casilla
    
    # ASSERT: Verificar mensaje de error
    assert "Casilla ocupada" in str(exc_info.value), \
        "❌ ERROR: Se esperaba 'Casilla ocupada' pero fue '{}'".format(exc_info.value)

# PRUEBA 4: Victoria horizontal (3 en raya)
def test_victoria_horizontal():
    juego = TicTacToe()
    
    # X gana en primera fila
    juego.make_move(0)  # X
    juego.make_move(3)  # O
    juego.make_move(1)  # X
    juego.make_move(4)  # O
    juego.make_move(2)  # X
    
    # ASSERT: Verificar que X es el ganador
    assert juego.winner == "X", \
        "❌ ERROR: Se esperaba winner='X' pero fue '{}'".format(juego.winner)
    
    # ASSERT: Verificar juego terminado
    assert juego.game_over, \
        "❌ ERROR: Se esperaba game_over=True pero fue False"

# PRUEBA 5: Empate
def test_empate():
    juego = TicTacToe()
    
    # Tablero lleno sin ganador
    movimientos = [0, 1, 2, 4, 3, 5, 7, 6, 8]
    for pos in movimientos:
        if not juego.game_over:
            juego.make_move(pos)
    
    # ASSERT: Verificar juego terminado
    assert juego.game_over, \
        "❌ ERROR: Se esperaba game_over=True pero fue False"
    
    # ASSERT: Verificar sin ganador
    assert juego.winner is None, \
        "❌ ERROR: Se esperaba winner=None pero fue '{}'".format(juego.winner)
    
    # ASSERT: Verificar tablero lleno
    assert " " not in juego.board, \
        "❌ ERROR: Se esperaba tablero lleno pero hay espacios vacíos"

# PRUEBA 6: No se puede jugar después de ganador
def test_no_jugar_despues_ganador():
    juego = TicTacToe()
    
    # Provocar victoria de X
    juego.make_move(0)  # X
    juego.make_move(3)  # O
    juego.make_move(1)  # X
    juego.make_move(4)  # O
    juego.make_move(2)  # X
    
    # ASSERT: Verificar juego terminado
    assert juego.game_over, "ERROR: El juego debería estar terminado"
    
    # Intentar jugar después de terminado
    with pytest.raises(Exception) as exc_info:
        juego.make_move(5)
    
    # ASSERT: Verificar mensaje de error específico
    assert "El juego ya terminó" in str(exc_info.value), \
        "❌ ERROR: Se esperaba 'El juego ya terminó' pero fue '{}'".format(exc_info.value)