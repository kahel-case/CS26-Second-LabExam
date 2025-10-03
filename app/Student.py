"""
Author: Ortega, Sam Vincent Joey D.
Description: Basic class list manager system which utilizes PyQt6 GUI elements.
Date: October 3, 2025
"""

class Student:
    def __init__(self, id: int, name: str, course: str):
        self._id = id
        self._name = name
        self._course = course
        
    def getID(self):
        return self._id
    
    def getName(self):
        return self._name
    
    def getCourse(self):
        return self._course