from enum import Enum,auto

class TokenType(Enum):
    # Operations
    PLUS = auto()
    MINUS = auto()
    MULT = auto()
    DIV = auto()
    MOD = auto()

    ASSIGN = auto()
    PLUS_ASSIGN = auto()
    MINUS_ASSIGN = auto()
    MULT_ASSIGN = auto()
    DIV_ASSIGN = auto()
    MOD_ASSIGN = auto()

    #Grouping
    LPAREN = auto()
    RPAREN = auto()

    LBRACE = auto()
    RBRACE = auto()

    LBRACK = auto()
    RBRACK = auto()

    COMMA = auto()
    SEMICOLON = auto()

    # Logic
    NOT = auto()
    AND = auto()
    OR = auto()
    LT = auto()
    GT = auto()
    LTE = auto()
    GTE = auto()
    EQUALS_EQUALS = auto()
    NOT_EQUALS = auto()

    IF = auto()
    ELSE = auto()
    ELIF = auto() # not implemented at this moment

    # Commands
    PRINT = auto()
    PRINTLN = auto()
    INPUT = auto()
    FUNCTION = auto()
    RETURN = auto()

    # Datatypes
    NUMBER = auto()
    STRING = auto()
    TRUE = auto()
    FALSE = auto()
    CASTNUMBER = auto()
    CASTINTEGER = auto()
    CASTFLOAT = auto()
    CASTSTRING = auto()
    CASTCHAR = auto()

    # Identifiers
    IDENTIFIER = auto()

    # Loops
    WHILE = auto()
    BREAK = auto()
    CONTINUE = auto()


class Token:
    def __init__(self,type, value):
        self.type = type
        self.value = value