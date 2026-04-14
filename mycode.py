#!/usr/bin/env python3
from typing import Literal, Union
from image_assets import (
    get_empty_pixmap,
    get_paper_pixmap,
    get_rock_pixmap,
    get_scissor_pixmap,
)
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import *
from enum import Enum


class Move(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3


class Result(Enum):
    WIN = 1
    LOSE = 2 
    DRAW = 3


def who_won(human_choice: Union[Move, None], computer_choice: Union[Move, None]) -> Union[Result, None]:
    """
    This function determines the winner of a game of Rock, Paper, Scissors.
    The game rules are:
    - Move.ROCK beats Move.SCISSORS
    - Move.SCISSORS beats Move.PAPER
    - Move.PAPER beats Move.ROCK
    If the human and computer make the same choice, the game is a draw.

    Args:
    human_choice (Move or None): The choice of the human player (Move.ROCK, Move.PAPER, Move.SCISSORS, None)
    computer_choice (Move or None): The choice of the computer (Move.ROCK, Move.PAPER, Move.SCISSORS, None)

    Returns:
    Result: The result of the game (Result.WIN, Result.LOSE, Result.DRAW) or None if either choice is None
    None: If the input is invalid
    """
    # TODO: Fill in the who_won() function body
    if human_choice == Move.ROCK and computer_choice == Move.ROCK:
        return Result.DRAW
    
    if human_choice == Move.PAPER and computer_choice == Move.PAPER:
        return Result.DRAW
    
    if human_choice == Move.SCISSORS and computer_choice == Move.SCISSORS:
        return Result.DRAW
    
    if human_choice == Move.ROCK and computer_choice == Move.PAPER:
        return Result.LOSE
    
    if human_choice == Move.ROCK and computer_choice == Move.SCISSORS:
        return Result.WIN
    
    if human_choice == Move.SCISSORS and computer_choice == Move.PAPER:
        return Result.WIN
    
    if human_choice == Move.SCISSORS and computer_choice == Move.ROCK:
        return Result.LOSE
    
    if human_choice == Move.PAPER and computer_choice == Move.SCISSORS:
        return Result.LOSE
    
    if human_choice == Move.PAPER and computer_choice == Move.ROCK:
        return Result.WIN
    
    return None 


def get_pixmap_and_background_color(choice: Union[Move | None]) -> tuple[QPixmap, str]:
    """
    This function returns the pixmap (pixel map or an image) and background color for the label based on the Move the user makes.

    The format should be:
        Move.Rock -> (rock_pixmap, "lightgreen")
        Move.Paper -> (paper_pixmap, "red")
        Move.Scissors -> (scissors_pixmap, "yellow")
        None -> (empty_pixmap, "white")
        Invalid -> (empty_pixmap, "white")

    Args:
    choice (Move or None): The choice of the human player (Move.ROCK, Move.PAPER, Move.SCISSORS, None)

    You can use the following functions to get the pixmaps:
    - get_empty_pixmap(): Returns a QPixmap object with a white background
    - get_rock_pixmap(): Returns a QPixmap object with a green background
    - get_paper_pixmap(): Returns a QPixmap object with a red background
    - get_scissor_pixmap(): Returns a QPixmap object with a yellow background

    Returns:
    (QPixmap, str): A tuple containing the pixmap and the background color
    """
    # TODO: Fill in get_pixmap_and_background_color() function body
    if choice == Move.ROCK:
        return get_rock_pixmap(), "lightgreen"
    
    if choice == Move.PAPER:
        return get_paper_pixmap(), "red"
    
    if choice == Move.SCISSORS:
        return get_scissor_pixmap(), "yellow"
    
    return get_empty_pixmap(), "white"

def get_winner_string(result: Union[Result | None]) -> str:
    """
    This function determines the winner of a game of Rock, Paper, Scissors.
    Return the text for the result_label to the appropriate string:
        Result.WIN -> "User Wins"
        Result.LOSE -> "Computer Wins"
        Result.DRAW -> "Draw Match"
        None -> ""
        Invalid -> ""
    """
    # TODO: Fill in determine_winner function body
    if result == Result.WIN:
        return "User Wins"
    
    if result == Result.LOSE:
        return "Computer Wins"
    
    if result == Result.DRAW:
        return "Draw Match"
    
    return ""
    
    


# The global variables for wins, losses, draws that you must update
wins, losses, draws = 0, 0, 0


def record_winner(result: Union[Result | None]):
    """
    This function records the winner of a game of Rock, Paper, Scissors.

    The function should increment the global variables defined above this function based on the result of the game.
    The function should not return anything.

    Args:
    result (Result or None): The result of the game (Result.WIN, Result.LOSE, Result.DRAW) or None if the game is invalid

    Examples:
        Result.WIN -> Increment the wins global variable
        Result.LOSE -> Increment the losses global variable
        Result.DRAW -> Increment the draws global variable
        None -> Do nothing
        Invalid -> Do nothing
    """
    # TODO: Fill in record_winner function body
    global wins, losses, draws

    if result == Result.WIN:
        wins = wins + 1

    if result == Result.LOSE:
        losses = losses + 1

    if result == Result.DRAW:
        draws = draws + 1

def get_stats() -> str:
    """
    This function returns the current statistics of the game.

    It should be in the following format:
    "Wins: 0, Losses: 0, Draws: 0"

    Returns:
    str: A string containing the current statistics of the game

    Hint: Use the global variables defined above this function. You can create a string with a variable using f-string (f"string {variable}")
    """
    # TODO: Fill in get_stats function body
    return f"Wins: {wins}, Losses: {losses}, Draws: {draws}"


def clear_stats():
    """
    This function clears the statistics of the game. It should set the global variables to 0.

    Hint: Remember to use the global keyword to modify the global variables defined above this function. Otherwise it will just create local variables.
    """
    # TODO: Fill in clear_stats function body
    global wins, losses, draws 
    wins, losses, draws = 0, 0, 0
    return 


#
# DO NOT MODIFY ANYTHING BELOW THIS LINE
# --------------------------------------
#

import sys
import random
from PyQt6.QtWidgets import QMainWindow, QLabel, QPushButton, QGraphicsColorizeEffect, QVBoxLayout, QHBoxLayout, QWidget
from PyQt6 import QtCore, QtGui
from PyQt6.QtGui import *
from PyQt6.QtCore import *

class Rock_Paper_Scissors(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Rock Paper Scissors")
        self.setGeometry(100, 100, 350, 450)

        # Set up initial values
        self.counter = -1
        self.computer_choice = None
        self.human_choice = None

        clear_stats()
        self.initUi()

    def initUi(self):
        # Create main layout
        self.main_layout = QVBoxLayout()
        self.main_widget = QWidget()
        self.main_widget.setLayout(self.main_layout)
        self.setCentralWidget(self.main_widget)
        self.main_layout.setSpacing(10)

        # Create header label
        self.header_label = QLabel("Rock Paper Scissor")
        font = QFont("Times", 15)
        font.setBold(True)
        font.setItalic(True)
        font.setUnderline(True)
        self.header_label.setFont(font)
        self.header_label.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        color = QGraphicsColorizeEffect()
        color.setColor(Qt.GlobalColor.darkCyan)
        self.header_label.setGraphicsEffect(color)
        self.header_label.setFixedHeight(50)
        self.main_layout.addWidget(self.header_label)

        move_layout = QHBoxLayout()
        move_layout.setContentsMargins(20, 0, 20, 0)
        # Create your choice label
        self.human_label = QLabel("You")
        self.human_label.setStyleSheet("border : 2px solid black; background : white; color : black;")
        self.human_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.human_label.setScaledContents(True)
        self.human_label.setFixedSize(70,70)
        move_layout.addWidget(self.human_label)

        # Create vs label
        vs_label = QLabel("vs")
        font.setUnderline(False)
        font.setItalic(False)
        vs_label.setFont(font)
        vs_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        move_layout.addWidget(vs_label)

        # Create computer choice label
        self.comp_label = QLabel("Computer")
        self.comp_label.setStyleSheet("border : 2px solid black; background : white; color : black;")
        self.comp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.comp_label.setScaledContents(True)
        self.comp_label.setFixedSize(70,70)
        move_layout.addWidget(self.comp_label)

        self.main_layout.addLayout(move_layout)

        # Create result label
        self.result_label = QLabel()
        self.result_label.setFont(QFont("Times", 14))
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_label.setStyleSheet("border : 2px solid black; background : white; color : black;")
        self.result_label.setFixedHeight(50)
        self.main_layout.addWidget(self.result_label)

        # Create push buttons for rock, paper, and scissor
        button_layout = QHBoxLayout()
        self.rock_button = QPushButton("Rock")
        self.rock_button.setFixedHeight(50)
        self.rock_button.clicked.connect(self.rock_clicked)
        button_layout.addWidget(self.rock_button)
        self.paper_button = QPushButton("Paper")
        self.paper_button.setFixedHeight(50)
        self.paper_button.clicked.connect(self.paper_clicked)
        button_layout.addWidget(self.paper_button)
        self.scissor_button = QPushButton("Scissors")
        self.scissor_button.setFixedHeight(50)
        self.scissor_button.clicked.connect(self.scissor_clicked)
        button_layout.addWidget(self.scissor_button)
        self.main_layout.addLayout(button_layout)

        # Create push button to reset the game
        self.game_reset_button = QPushButton("Reset")
        color = QGraphicsColorizeEffect()
        color.setColor(Qt.GlobalColor.red)
        self.game_reset_button.setGraphicsEffect(color)
        self.game_reset_button.clicked.connect(self.reset_clicked)
        self.game_reset_button.setFixedHeight(50)
        self.game_reset_button.setContentsMargins(40, 0, 40, 0)
        self.main_layout.addWidget(self.game_reset_button)

        # Create stats label
        self.stats_label = QLabel()
        self.stats_label.setFont(QFont("Times", 14))
        self.stats_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.stats_label.setStyleSheet("background : white; color : black;")
        self.stats_label.setFixedHeight(50)
        self.main_layout.addWidget(self.stats_label)

        # Create exit button
        exit_button_layout = QHBoxLayout()
        exit_button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.exit_button = QPushButton("Exit")
        self.exit_button.setFont(QFont("Times", 14, QFont.Weight.Bold))
        color = QGraphicsColorizeEffect()
        color.setColor(Qt.GlobalColor.blue)
        self.exit_button.setGraphicsEffect(color)
        self.exit_button.clicked.connect(self.close)
        self.exit_button.setFixedHeight(50)
        exit_button_layout.addWidget(self.exit_button)
        self.main_layout.addLayout(exit_button_layout)

        # Set initial state
        self.reset_clicked()

        # Create a timer object
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.show_time)
        self.timer.start(1000)

    def show_time(self):
        # If counter value is less than 0, just return
        if self.counter < 0:
            return

        self.comp_label.setText(str(self.counter))

        if self.counter == 0:
            self.computer_choice = Move(random.randint(1, 3))
            self.update_label(self.comp_label, self.computer_choice)

            # Check who won the match
            result_string = self.update_result_label()

        # Decrement the counter value
        self.counter -= 1

    def update_human_choice(self, choice):
        self.human_choice = choice

        self.update_label(self.human_label, self.human_choice)

        self.counter = 3

        # Disable the push buttons
        self.rock_button.setDisabled(True)
        self.paper_button.setDisabled(True)
        self.scissor_button.setDisabled(True)

    def update_label(self, label, choice):
        pix_style = get_pixmap_and_background_color(choice)
        if pix_style is None:
            return
        else:
            pixmap, background_color = pix_style

        style_string = f"border : 2px solid black; background : {background_color}; color : black;"

        label.setPixmap(pixmap)
        label.setStyleSheet(style_string)

    def update_result_label(self):
        result = who_won(self.human_choice, self.computer_choice)
        result_string = get_winner_string(result)
        record_winner(result)
        self.result_label.setText(result_string)
        self.stats_label.setText(get_stats())

    def rock_clicked(self):
        self.update_human_choice(Move.ROCK)

    def paper_clicked(self):
        self.update_human_choice(Move.PAPER)

    def scissor_clicked(self):
        self.update_human_choice(Move.SCISSORS)

    def reset_clicked(self):
        self.result_label.setText("")
        self.counter = -1

        # Enable the push buttons
        self.rock_button.setEnabled(True)
        self.paper_button.setEnabled(True)
        self.scissor_button.setEnabled(True)

        # Remove images from the human and computer label
        self.human_label.clear()
        self.human_label.setStyleSheet("border : 2px solid black; background : white; color : black;")
        self.human_label.setText("You")

        self.comp_label.clear()
        self.comp_label.setStyleSheet("border : 2px solid black; background : white; color : black;")
        self.comp_label.setText("Computer")

        self.stats_label.setText(get_stats())


def main():
    app = QApplication(sys.argv)
    window = Rock_Paper_Scissors()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
