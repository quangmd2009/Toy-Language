import parser
from tokens import TokenType, Token

code = """
print 1 + 2;
print 3 * 4;
"""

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
            if c == "(":
                type = TokenType.LPAREN
            if c == ")":
                type = TokenType.RPAREN
            if c == ";":
                type = TokenType.SEMICOLON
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

        elif type == TokenType.LPAREN:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.RPAREN:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.SEMICOLON:
            tokens.append(Token(type,None))
            type = None
            temp = ""


def execute(node):
    temp = node

    if isinstance(temp, parser.operator_node):
        if temp.op == TokenType.PLUS:
            return execute(temp.l) + execute(temp.r)
        elif temp.op == TokenType.MINUS:
            return execute(temp.l) - execute(temp.r)
        elif temp.op == TokenType.MULT:
            return execute(temp.l) * execute(temp.r)
        elif temp.op == TokenType.DIV:
            return execute(temp.l) / execute(temp.r)
    elif isinstance(temp, parser.number_node):
        return temp.value
    elif isinstance(temp, parser.print_node):
        expr = execute(temp.expr)
        print(expr)


tokenize()

print("Code:\n" + code + "\n")

root = parser.parse_program(tokens)

print("Output:")

for statement in root:
    execute(statement)