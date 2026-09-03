import sys
import random
import requests
import time
from functools import partial

from worker import Worker

from PyQt6.QtGui import QFontDatabase
from PyQt6.QtGui import QFont
from PyQt6.QtCore import (
    Qt,
    QThread,
)
from PyQt6.QtWidgets import (
    QApplication,
    QGridLayout,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

WINDOW_SIZE = 300
DISPLAY_HEIGHT = 47
BUTTON_SIZE = 55

class PyCalcWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyCalc")
        self.setFixedSize(WINDOW_SIZE, WINDOW_SIZE)
        self.generalLayout = QVBoxLayout()
        centralWidget = QWidget(self)
        centralWidget.setLayout(self.generalLayout)
        self.setCentralWidget(centralWidget)
        all_fonts = QFontDatabase.families()
        self.font = random.choice(all_fonts)
        self._createDisplay()
        self._createButtons()

    def _createDisplay(self):
        self.display = QLineEdit()
        self.display.setFixedHeight(DISPLAY_HEIGHT)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setReadOnly(True)
        self.display.setFont(QFont(self.font, 15))
        self.generalLayout.addWidget(self.display)
    
    def _createButtons(self):
        self.buttonMap = {}
        buttonsLayout = QGridLayout()
        keyBoard = [
            ["1", "2", "3", "+", "-"],
            ["4", "5", "6", "*", "/"],
            ["7", "8", "9", "(", ")"],
            ["0", "00", ".", "=", "C"],
        ]

        for row, keys in enumerate(keyBoard):
            for col, key in enumerate(keys):
                self.buttonMap[key] = QPushButton(key)
                self.buttonMap[key].setFixedSize(BUTTON_SIZE, BUTTON_SIZE)
                self.buttonMap[key].setFont(QFont(self.font, 15))
                buttonsLayout.addWidget(self.buttonMap[key], row, col)
                self.buttonMap[key].clicked.connect(partial(self._onButtonClicked, key))

        self.generalLayout.addLayout(buttonsLayout)

    def _onButtonClicked(self, key):
        if key == "=":
            equation = self.display.text()
            self.display.setText(equation + "=Loading...")
            self._startSolver(equation)
        elif key == "C":
            self.display.setText("")
        else:
            self.display.setText(self.display.text() + key)
    
    def _startSolver(self, equation):
        self.worker = Worker(equation)
        self.thread = QThread()
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.solver)
        self.worker.finished.connect(partial(self._displayResult, equation))
        self.worker.finished.connect(self.thread.quit)
        self.thread.start()

    def _displayResult(self, equation, result):
        self.display.setText(equation + "=" + result)



def main():
    pycalcApp = QApplication([])
    pycalcWindow = PyCalcWindow()
    pycalcWindow.show()
    sys.exit(pycalcApp.exec())

if __name__ == "__main__":
    main()