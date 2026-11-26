import parser
from tokens import TokenType, Token

code = """
print 1 + 2;
print 1 < 2;
print 2 < 1;
print 2 <= 2;
print 3 > 2;
print 3 >= 4;
print 1 + 2 < 2 * 2;
x = 5; print x >= 5;
""".strip()
# True, False

tokens = []

variable_table = {}

def tokenize():
    program = list(code)
    temp = ""
    type = None

    i = 0
    while i < len(program):
        c = program[i]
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
            if c == "=":
                type = TokenType.ASSIGN
            if c == "<":
                if i < len(program) - 1 and program[i + 1] == "=":
                    type = TokenType.LTE
                    i += 1
                else:
                    type = TokenType.LT
            if c == ">":
                if i < len(program) - 1 and program[i + 1] == "=":
                    type = TokenType.GTE
                    i += 1
                else:
                    type = TokenType.GT
            if c.isalpha():
                temp += c
                if i == len(program) - 1 or program[i + 1].isalpha() == False:
                    if temp == "print":
                        type = TokenType.PRINT
                    else:
                        type = TokenType.IDENTIFIER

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

        elif type == TokenType.IDENTIFIER:
            temp += c
            if i == len(program) - 1 or program[i + 1].isalpha() == False:
                tokens.append(Token(type,temp))
                type = None
                temp = ""

        elif type == TokenType.ASSIGN:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.LT:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.GT:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.LTE:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.GTE:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        i += 1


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
        elif temp.op == TokenType.LT:
            return execute(temp.l) < execute(temp.r)
        elif temp.op == TokenType.GT:
            return execute(temp.l) > execute(temp.r)
        elif temp.op == TokenType.LTE:
            return execute(temp.l) <= execute(temp.r)
        elif temp.op == TokenType.GTE:
            return execute(temp.l) >= execute(temp.r)
    elif isinstance(temp, parser.number_node):
        return temp.value
    elif isinstance(temp, parser.assignment_node):
        value = execute(temp.expr)
        variable_table[temp.identifier.name] = value
    elif isinstance(temp, parser.identifier_node):
        if temp.name in variable_table:
            return variable_table[temp.name]
        else:
            raise Exception(f"Undefined variable: {temp.name}")
    elif isinstance(temp, parser.print_node):
        expr = execute(temp.expr)
        print(expr)


tokenize()

print("Code:\n" + code + "\n")

root = parser.parse_program(tokens)

print("Output:")

for statement in root:
    execute(statement)