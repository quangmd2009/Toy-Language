from enum import Enum,auto

class TokenType(Enum):
    # Operations
    PLUS = auto()
    MINUS = auto()
    MULT = auto()
    DIV = auto()

    #Grouping
    LPAREN = auto()
    RPAREN = auto()
    SEMICOLON = auto()

    # Commands
    PRINT = auto()

    # Datatypes
    NUMBER = auto()

class Token:
    def __init__(self,type, value):
        self.type = type
        self.value = value