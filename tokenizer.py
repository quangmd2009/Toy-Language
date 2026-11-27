from tokens import TokenType, Token

tokens = []

def tokenize(code):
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
            if c == ",":
                type = TokenType.COMMA
            if c == "=":
                type = TokenType.ASSIGN
            if c == "{":
                type = TokenType.LBRACE
            if c == "}":
                type = TokenType.RBRACE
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
            if c == '"':
                type = TokenType.STRING
                i += 1
                while i < len(program) and program[i] != '"':
                    temp += program[i]
                    i += 1
                if i >= len(program):
                    raise Exception("Unterminated string literal")
                
                tokens.append(Token(type,temp))
                type = None
                temp = ""
            if c.isalpha():
                temp += c
                if i == len(program) - 1 or program[i + 1].isalpha() == False:
                    if temp == "True":
                        type = TokenType.TRUE
                    elif temp == "False":
                        type = TokenType.FALSE
                    elif temp == "print":
                        type = TokenType.PRINT
                    elif temp == "if":
                        type = TokenType.IF
                    elif temp == "else":
                        type = TokenType.ELSE
                    elif temp == "while":
                        type = TokenType.WHILE
                    elif temp == "function":
                        type = TokenType.FUNCTION
                    else:
                        type = TokenType.IDENTIFIER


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

        elif type == TokenType.TRUE:
            tokens.append(Token(type,True))
            type = None
            temp = ""

        elif type == TokenType.FALSE:
            tokens.append(Token(type,False))
            type = None
            temp = ""

        elif type == TokenType.IF:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.ELSE:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.WHILE:
            tokens.append(Token(type,None))
            type = None
            temp = ""
        
        elif type == TokenType.LBRACE:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.RBRACE:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        elif type == TokenType.COMMA:
                    tokens.append(Token(type,None))
                    type = None
                    temp = ""

        elif type == TokenType.FUNCTION:
            tokens.append(Token(type,None))
            type = None
            temp = ""

        i += 1