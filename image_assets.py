from PyQt6.QtWidgets import *
from PyQt6 import QtCore, QtGui
from PyQt6.QtGui import *
from PyQt6.QtCore import *

emulate_qt = False

rock_pixmap = None
paper_pixmap = None
scissor_pixmap = None
empty_pixmap = None

def get_rock_pixmap():
    global rock_pixmap
    if rock_pixmap is None:
        if emulate_qt:
            rock_pixmap = "rock"
        else:
            rock_pixmap = QPixmap("assets/rock.png")
    return rock_pixmap

def get_paper_pixmap():
    global paper_pixmap
    if paper_pixmap is None:
        if emulate_qt:
            paper_pixmap = "paper"
        else:
            paper_pixmap = QPixmap("assets/paper.png")
    return paper_pixmap

def get_scissor_pixmap():
    global scissor_pixmap
    if scissor_pixmap is None:
        if emulate_qt:
            scissor_pixmap = "scissor"
        else:
            scissor_pixmap = QPixmap("assets/scissor.png")
    return scissor_pixmap

def get_empty_pixmap():
    global empty_pixmap
    if empty_pixmap is None:
        if emulate_qt:
            empty_pixmap = "empty"
        else:
            empty_pixmap = QPixmap("assets/empty.png")
    return empty_pixmap