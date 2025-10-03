"""
Author: Ortega, Sam Vincent Joey D.
Description: Basic class list manager system which utilizes PyQt6 GUI elements.
Date: October 3, 2025
"""

from PyQt6.QtWidgets import (
    QWidget,
    QApplication,
    QMainWindow,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QSpacerItem,
    QSizePolicy,
    QTableWidget
)

from PyQt6 import QtCore, QtGui

from Student import Student
from Checker import isInt, isEmpty
from Dialog import ID_input_error, field_empty_input_error, success_notice
from StudentHandler import StudentHandler

class UI_mainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setLayout(QHBoxLayout())
        centralWidget = QWidget()
        
        page = QHBoxLayout()
        
        # ==========
        # INPUT AREA
        # ==========
        self.studentIDLabel = QLabel("Student ID: ")
        self.studentIDLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignBottom)
        self.studentIDLabel.setFixedHeight(18)
        
        self.studentNameLabel = QLabel("Student Name: ")
        self.studentNameLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignBottom)
        self.studentNameLabel.setFixedHeight(18)
        
        self.studentCourseLabel = QLabel("Student Course: ")
        self.studentCourseLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignBottom)
        self.studentCourseLabel.setFixedHeight(18)
        
        self.studentIDLineEdit = QLineEdit()
        self.studentNameLineEdit = QLineEdit()
        self.studentCourseLineEdit = QLineEdit()
        
        btnArea = QHBoxLayout()
        btnSave = QPushButton("Save")
        btnSave.clicked.connect(self.btnSaveClicked)
        
        btnClear = QPushButton("Clear")
        btnClear.clicked.connect(self.btnClearClicked)
        
        btnArea.addWidget(btnSave)
        btnArea.addWidget(btnClear)
        
        vertical_spacer = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        
        inputArea = QVBoxLayout()
        inputArea.addWidget(self.studentIDLabel)
        inputArea.addWidget(self.studentIDLineEdit)
        
        inputArea.addWidget(self.studentNameLabel)
        inputArea.addWidget(self.studentNameLineEdit)
        
        inputArea.addWidget(self.studentCourseLabel)
        inputArea.addWidget(self.studentCourseLineEdit)
        
        inputArea.addLayout(btnArea, 3)
        inputArea.addSpacerItem(vertical_spacer)
        
        # ==========
        #   TABLE
        # ==========
        self.studentListTable = QTableWidget(self)
        self.studentListTable.setColumnCount(3)
        self.studentListTable.horizontalHeader().setStretchLastSection(True)
        self.studentListTable.setHorizontalHeaderLabels(['Student ID', 'Student Name', 'Student Course'])
        self.manager = StudentHandler(self.studentListTable)
        # ==========
        #   TABLE
        # ==========
        
        tableArea = QVBoxLayout()
        tableArea.addWidget(self.studentListTable)
        
        page.addLayout(inputArea, 1)
        page.addLayout(tableArea, 2)
        centralWidget.setLayout(page)
        
        self.setCentralWidget(centralWidget)
        self.resize(500, 400)
        
    def btnSaveClicked(self):
        id = self.studentIDLineEdit
        name = self.studentNameLineEdit
        course = self.studentCourseLineEdit
        
        # =========================
        #  VALIDATING FIELD INPUTS
        # =========================
        if not isInt(id.text()):
            id.setText("")
            ID_input_error()
            return
        
        elif isEmpty(self.studentIDLineEdit.text()):
            self.studentIDLineEdit.setText("")
            field_empty_input_error()
            return
        
        elif isEmpty(name.text()):
            name.setText("")
            field_empty_input_error()
            return
        
        elif isEmpty(course.text()):
            course.setText("")
            field_empty_input_error()
            return
        #==============================
        
        s = Student(id.text(), name.text(), course.text())
        self.manager.addStudent(s, self.studentListTable)
        self.clearFields()
        success_notice()
        
    def btnClearClicked(self):
        self.clearFields()
        
    def clearFields(self):
        self.studentIDLineEdit.setText("")
        self.studentNameLineEdit.setText("")
        self.studentCourseLineEdit.setText("")

if __name__ == '__main__':
    app = QApplication([])
    window = UI_mainWindow()
    window.resize(600, 400)
    window.show()
    app.exec()