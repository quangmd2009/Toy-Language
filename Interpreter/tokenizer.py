from Interpreter.tokens import TokenType, Token

tokens = []


def tokenize(code):
    tokens.clear()
    
    program = list(code)
    temp = ""

    i = 0

    keywords = {
        "True": (TokenType.TRUE, True),
        "False": (TokenType.FALSE, False),
        "print": (TokenType.PRINT, None),
        "println": (TokenType.PRINTLN, None),
        "if": (TokenType.IF, None),
        "else": (TokenType.ELSE, None),
        "while": (TokenType.WHILE, None),
        "function": (TokenType.FUNCTION, None),
        "not": (TokenType.NOT, None),
        "and": (TokenType.AND, None),
        "or": (TokenType.OR, None),
        "return": (TokenType.RETURN, None),
        "break": (TokenType.BREAK, None),
        "continue": (TokenType.CONTINUE, None),
        "input": (TokenType.INPUT, None),
        "castnum": (TokenType.CASTNUMBER, None),
        "castint": (TokenType.CASTINTEGER, None),
        "castfloat": (TokenType.CASTFLOAT, None),
        "caststr": (TokenType.CASTSTRING, None),
        "castchar": (TokenType.CASTCHAR, None),
    }

    operators_1 = {
        "+": TokenType.PLUS,
        "-": TokenType.MINUS,
        "*": TokenType.MULT,
        "/": TokenType.DIV,
        "%": TokenType.MOD,
        "(": TokenType.LPAREN,
        ")": TokenType.RPAREN,
        "{": TokenType.LBRACE,
        "}": TokenType.RBRACE,
        "[": TokenType.LBRACK,
        "]": TokenType.RBRACK,
        ";": TokenType.SEMICOLON,
        ",": TokenType.COMMA,
        "=": TokenType.ASSIGN,
        "<": TokenType.LT,
        ">": TokenType.GT
    }

    operators_2 = {
        "<=": TokenType.LTE,
        ">=": TokenType.GTE,
        "==": TokenType.EQUALS_EQUALS,
        "!=": TokenType.NOT_EQUALS,
        "+=": TokenType.PLUS_ASSIGN,
        "-=": TokenType.MINUS_ASSIGN,
        "*=": TokenType.MULT_ASSIGN,
        "/=": TokenType.DIV_ASSIGN,
        "%=": TokenType.MOD_ASSIGN
    }

    while i < len(program):
        c = program[i]

        # Whitespace
        if c.isspace():
            i += 1
            continue

        # Comments
        elif c == "#":
            while i < len(program) and program[i] != "\n":
                i += 1
            continue
        
        # Numbers
        elif c.isdigit():
            temp = c
            i += 1

            while i < len(program) and program[i].isdigit():
                temp += program[i]
                i += 1

            if i < len(program) and program[i] == ".":
                temp += "."
                i += 1

                if i >= len(program) or not program[i].isdigit():
                    raise Exception("Invalid number")

                while i < len(program) and program[i].isdigit():
                    temp += program[i]
                    i += 1

                tokens.append(Token(TokenType.NUMBER,float(temp)))
            else:
                tokens.append(Token(TokenType.NUMBER,int(temp)))
            continue

        # Keywords and Identifiers
        elif c.isalpha() or c == "_":
            temp = c
            i += 1

            while i < len(program) and (program[i].isalnum() or program[i] == "_"):
                temp += program[i]
                i += 1

            if temp in keywords:
                token_type, value = keywords[temp]
                tokens.append(Token(token_type,value))
            else:
                tokens.append(Token(TokenType.IDENTIFIER,temp))
            continue

        # Strings
        elif c == '"':
            i += 1
            temp = ""

            while i < len(program) and program[i] != '"':
                temp += program[i]
                i += 1

            if i >= len(program):
                raise Exception("Unterminated String Literal")

            tokens.append(Token(TokenType.STRING,temp))
            i += 1
            continue


        # Two character operators
        if i + 1 < len(program):
            pair = c + program[i + 1]

            if pair in operators_2:
                tokens.append(Token(operators_2[pair],None))
                i += 2
                continue

        # One character operators
        if c in operators_1:
            tokens.append(Token(operators_1[c],None))
            i += 1
            continue

        raise Exception("Unexpected character: " + c)

    return tokens
                


