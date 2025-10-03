"""
Author: Ortega, Sam Vincent Joey D.
Description: Basic class list manager system which utilizes PyQt6 GUI elements.
Date: October 3, 2025
"""

def isInt(input) -> bool:
    try:
        int(input)
        return True
    except ValueError:
        return False
    
def isEmpty(input: str) -> bool:
    if input.strip() == "":
        return True
    else:
        return False