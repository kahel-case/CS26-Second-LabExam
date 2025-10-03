"""
Author: Ortega, Sam Vincent Joey D.
Description: Basic class list manager system which utilizes PyQt6 GUI elements.
Date: October 3, 2025
"""

from PyQt6.QtWidgets import QMessageBox

def ID_input_error() -> None:
    msg_box = QMessageBox()
    msg_box.setText("Please enter a valid student ID number.")
    msg_box.setWindowTitle("INVALID ID")
    msg_box.setIcon(QMessageBox.Icon.Critical)
    msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
    msg_box.exec()
    
def field_empty_input_error() -> None:
    msg_box = QMessageBox()
    msg_box.setText("Please enter an input in the given field/s.")
    msg_box.setWindowTitle("EMPTY")
    msg_box.setIcon(QMessageBox.Icon.Critical)
    msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
    msg_box.exec()
    
def success_notice() -> None:
    msg_box = QMessageBox()
    msg_box.setText("Student added!")
    msg_box.setWindowTitle("Success")
    msg_box.setIcon(QMessageBox.Icon.Information)
    msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
    msg_box.exec()