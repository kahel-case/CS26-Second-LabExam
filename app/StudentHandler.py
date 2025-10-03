"""
Author: Ortega, Sam Vincent Joey D.
Description: Basic class list manager system which utilizes PyQt6 GUI elements.
Date: October 3, 2025
"""

from Student import Student
from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem

class StudentHandler:
    list = []
    def __init__(self, table: QTableWidget):
        self._table = table
        try:
            with open("app/student_file.txt", "r") as f:
                temp = f.readlines()
                for i in temp:
                    j = i.split(",")
                    s = Student(j[0], j[1], j[2].replace("\n", ""))
                    self.list.append(s)
                f.close()
            self.updateTable()
        except FileNotFoundError:
            pass
    
    def addStudent(self, student: Student, table: QTableWidget):
        self.list.append(student)
        
        with open("app/student_file.txt", "a") as f:
            f.write(f"{student.getID()},")
            f.write(f"{student.getName()},")
            f.write(f"{student.getCourse()},\n")
            f.close()
        self.updateTable()
        
    def updateTable(self):
        self._table.setRowCount(len(self.list))
        
        for i, element in enumerate(self.list):
            self._table.setItem(i, 0, QTableWidgetItem(element.getID()))
            self._table.setItem(i, 1, QTableWidgetItem(element.getName()))
            self._table.setItem(i, 2, QTableWidgetItem(element.getCourse()))
    
    