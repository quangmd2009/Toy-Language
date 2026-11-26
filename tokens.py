from enum import Enum,auto

class TokenType(Enum):
    # Operations
    PLUS = auto()
    MINUS = auto()
    MULT = auto()
    DIV = auto()

    ASSIGN = auto()

    #Grouping
    LPAREN = auto()
    RPAREN = auto()
    SEMICOLON = auto()

    # Logic
    LT = auto()
    GT = auto()
    LTE = auto()
    GTE = auto()

    # Commands
    PRINT = auto()

    # Datatypes
    NUMBER = auto()

    # Identifiers
    IDENTIFIER = auto()


class Token:
    def __init__(self,type, value):
        self.type = type
        self.value = value