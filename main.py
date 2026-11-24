from enum import Enum,auto

class TokenType:
    # Operations
    PLUS = auto()
    MINUS = auto()
    MULT = auto()
    DIV = auto()

    # Commands
    PRINT = auto()

    # Datatypes
    NUMBER = auto()

class Token:
    def __init__(self,type, value):
        self.type = type
        self.value = value

code = "1*2+3-4/5"

tokens = []

def tokenize():
    program = list(code)
    temp = ""
    type = None

    for i, c in enumerate(program):
        if type == None:
            if c.isdigit():
                type = TokenType.NUMBER
            if c == "+":
                type = TokenType.PLUS
            if c == "-":
                type = TokenType.MINUS
            if c == "*":
                type = TokenType.MULT
            if c == "/":
                type = TokenType.DIV
            if c.isalpha():
                temp += c
                if i == len(program) - 1 or program[i + 1].isalpha() == False:
                    if temp == "print":
                        type = TokenType.PRINT
                    else:
                        raise Exception("Unknown command: " + temp)
                    temp = ""

        if type == TokenType.NUMBER:
            temp += c
            if i == len(program) - 1 or program[i + 1].isdigit() == False:
                tokens.append(Token(type,int(temp)))
                type = None
                temp = ""

        elif type == TokenType.PLUS:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.PRINT:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.MINUS:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.MULT:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.DIV:
            tokens.append(Token(type,None))
            type = None
            temp = ""

def execute():
    print(code)
    temp = None
    status = None
    for t in tokens:
        if t.type == TokenType.NUMBER:
            if temp == None:
                temp = t.value
            elif status == "add":
                temp += t.value
                status = None
            elif status == "minus":
                temp -= t.value
                status = None
            elif status == "mult":
                temp *= t.value
                status = None
            elif status == "div":
                temp /= t.value
                status = None
        if t.type == TokenType.PLUS:
            status = "add"
        if t.type == TokenType.MINUS:
            status = "minus"
        if t.type == TokenType.MULT:
            status = "mult"
        if t.type == TokenType.DIV:
            status = "div"

    print(temp)


tokenize()

execute()

