import chess
import chess.svg
from PyQt5.QtCore import Qt
from PyQt5.QtSvg import QSvgWidget
from PyQt5.QtWidgets import QApplication
import math

class ChessWidget(QSvgWidget):
    def __init__(self, b, parent=None):
        super().__init__(parent)

        self.setFixedSize(400, 400)
        self.setStyleSheet("border-radius: 0px;")

        self.board = b
        self.legal_moves_player = []
        self.make_player_moves = True
        self.legal_moves_origin = ""

        svg_data = chess.svg.board(self.board, size=400).encode("UTF-8")

        self.load(svg_data)

    def set_player_moves(self,v):
        self.make_player_moves = v

    def update_board(self):

        if len(self.legal_moves_player) == 0:
            svg_data = chess.svg.board(self.board, size=400).encode("UTF-8")
        else:
            svg_data = chess.svg.board(
                self.board,
                fill=dict.fromkeys(self.legal_moves_player, "#807977"),
                size=400).encode("UTF-8")

        self.load(svg_data)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            x = event.x()-15
            y = event.y()-15

            if x < 0:
                x = 0

            if y < 0:
                y = 0

            square_clicked = getSquareOnPos(x, y)

            if chess.parse_square(square_clicked) in self.legal_moves_player:
                board.push_uci(self.legal_moves_origin+square_clicked)
                self.legal_moves_player.clear()
                self.update_board()
                return

            self.legal_moves_player.clear()

            for move in board.generate_legal_moves():
                start_square = str(move)[:2]
                end_square = str(move)[2:]

                if start_square == square_clicked:
                    self.legal_moves_player.append(chess.parse_square(end_square))

            self.legal_moves_origin = square_clicked
            self.update_board()

        super().mousePressEvent(event)

def getSquareOnPos(x,y):
    file = 8-math.floor(y/45)

    rankPos = math.floor(x/45)

    if rankPos < 0:
        rankPos = 0

    if rankPos > 7:
        rankPos = 7

    if file <= 0:
        file = 1

    rank = chess.FILE_NAMES[rankPos]

    return rank+str(file)

app = QApplication([])
board = chess.Board()

widget = ChessWidget(board)
widget.show()

app.exec()