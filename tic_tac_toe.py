class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.current_player = "X"
        self.winner = None
        self.game_over = False
    
    def make_move(self, position):
        """Realiza un movimiento en la posición (0-8)"""
        # Validaciones
        if self.game_over:
            raise Exception("El juego ya terminó")
        
        if position < 0 or position > 8:
            raise ValueError("Posición inválida")
        
        if self.board[position] != " ":
            raise Exception("Casilla ocupada")
        
        # Hacer movimiento
        self.board[position] = self.current_player
        
        # Verificar ganador
        if self._check_winner():
            self.winner = self.current_player
            self.game_over = True
        # Verificar empate
        elif self._is_draw():
            self.game_over = True
        # Cambiar jugador
        else:
            self._switch_player()
    
    def _check_winner(self):
        """Verifica si hay ganador"""
        lines = [
            [0,1,2], [3,4,5], [6,7,8],  # horizontales
            [0,3,6], [1,4,7], [2,5,8],  # verticales
            [0,4,8], [2,4,6]             # diagonales
        ]
        
        for line in lines:
            if self.board[line[0]] == self.board[line[1]] == self.board[line[2]] != " ":
                return True
        return False
    
    def _is_draw(self):
        """Verifica si es empate"""
        return " " not in self.board
    
    def _switch_player(self):
        """Cambia de jugador"""
        self.current_player = "O" if self.current_player == "X" else "X"
    
    def reset(self):
        """Reinicia el juego"""
        self.board = [" " for _ in range(9)]
        self.current_player = "X"
        self.winner = None
        self.game_over = False