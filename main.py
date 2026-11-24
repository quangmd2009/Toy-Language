from enum import Enum,auto

class TokenType:
    # Operations
    PLUS = auto()

    # Datatypes
    NUMBER = auto()

class Token:
    def __init__(self,type, value):
        self.type = type
        self.value = value

code = "123+ 2"

tokens = []

def tokenize():
    program = list(code)
    temp = ""
    type = None

    for i, c in enumerate(program):
        if type == None:
            temp = ""

            if c.isdigit():
                type = TokenType.NUMBER
            if c == "+":
                type = TokenType.PLUS

        if type == TokenType.NUMBER:
            temp += c
            if i == len(program) - 1 or program[i + 1].isdigit() == False:
                tokens.append(Token(type,int(temp)))
                type = None

        elif type == TokenType.PLUS:
            tokens.append(Token(type,None))
            type = None


tokenize()

for t in tokens:
    if t.type == TokenType.NUMBER:
        print(t.value)
    elif t.type == TokenType.PLUS:
        print("+")

