from Interpreter.tokens import TokenType

class unary_operator_node:
    def __init__(self,op, operand):
        self.op = op
        self.operand = operand

class operator_node:
    def __init__(self,op, l, r):
        self.op = op
        self.l = l
        self.r = r

class array_node:
    def __init__(self, array):
        self.array = array

class array_assignment_node:
    def __init__(self, name, index, value):
        self.name = name
        self.index = index
        self.value = value

class array_access_node:
    def __init__(self, name, index):
        self.name = name
        self.index = index

class number_node:
    def __init__(self, value):
        self.value = value

class cast_node:
    def __init__(self, expr, cast_type):
        self.expr = expr
        self.cast_type = cast_type

class print_node:
    def __init__(self, expr):
        self.expr = expr

class println_node:
    def __init__(self, expr):
        self.expr = expr

class identifier_node:
    def __init__(self, name):
        self.name = name

class assignment_node:
    def __init__(self, op, identifier, expr):
        self.op = op
        self.identifier = identifier
        self.expr = expr

class string_node:
    def __init__(self, value):
        self.value = value

class boolean_node:
    def __init__(self, value):
        self.value = value

class if_node:
    def __init__(self, condition, body, else_body):
        self.condition = condition
        self.body = body
        self.else_body = else_body

class while_node:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class function_node:
    def __init__(self, name, parameters, body):
        self.name = name
        self.parameters = parameters
        self.body = body

class function_call_node:
    def __init__(self, name,arguments):
        self.name = name
        self.arguments = arguments

class return_node:
    def __init__(self, expr):
        self.expr = expr

class input_node:
    pass

class continue_node:
    pass

class break_node:
    pass

def parse_program(tokens):
    cursor = 0
    statements = []
    while cursor < len(tokens):
        statement = parse_statements(cursor, tokens)
        statements.append(statement[0])
        cursor = statement[1] + 1
    return statements

def parse_expressions(i, tokens):
    return parse_or(i, tokens)

def parse_comparison(i, tokens):
    left = parse_addition(i, tokens)
    i = left[1]
    left_node = left[0]

    if i < len(tokens) and tokens[i].type in (TokenType.EQUALS_EQUALS, TokenType.NOT_EQUALS, TokenType.LT, TokenType.GT, TokenType.LTE, TokenType.GTE):
        op = tokens[i].type
        i += 1

        if i < len(tokens) and tokens[i].type == TokenType.SEMICOLON:
            raise Exception("Expected expression after comparison operator")

        right = parse_addition(i, tokens)
        i = right[1]
        right_node = right[0]
        
        if i < len(tokens) and tokens[i].type in (TokenType.EQUALS_EQUALS, TokenType.NOT_EQUALS, TokenType.LT, TokenType.GT, TokenType.LTE, TokenType.GTE):
            raise Exception("Chained comparisons are not supported")
        
        left_node = operator_node(op, left_node, right_node)

    return (left_node, i)

def parse_addition(i, tokens):
    left = parse_multiplication(i, tokens)
    i = left[1]
    left_node = left[0]

    while i < len(tokens) and tokens[i].type in (TokenType.PLUS, TokenType.MINUS):
        op = tokens[i].type
        i += 1
        right = parse_multiplication(i, tokens)
        i = right[1]
        right_node = right[0]
        left_node = operator_node(op, left_node, right_node)

    return (left_node, i)

def parse_multiplication(i, tokens):
    left = parse_unary(i, tokens)
    i = left[1]
    left_node = left[0]

    while i < len(tokens) and tokens[i].type in (TokenType.MULT, TokenType.DIV, TokenType.MOD):
        op = tokens[i].type
        i += 1
        right = parse_unary(i, tokens)
        i = right[1]
        right_node = right[0]
        left_node = operator_node(op, left_node, right_node)

    return (left_node, i)

def parse_primary(i, tokens):
    if i < len(tokens):
        t = tokens[i]
    elif i >= len(tokens):
        raise Exception("Expected expression and found end of input")

    if t.type == TokenType.NUMBER:
        return (number_node(t.value), i + 1)

    elif t.type == TokenType.INPUT:
        return (input_node(), i + 1)
    
    elif t.type == TokenType.LBRACK:
        cursor = i + 1

        arr = []
        while cursor < len(tokens) and tokens[cursor].type != TokenType.RBRACK:
            element, cursor = parse_expressions(cursor, tokens)
            arr.append(element)

            if cursor >= len(tokens):
                raise Exception("Expected closing bracket")

            if tokens[cursor].type == TokenType.COMMA:
                cursor += 1
                
                if cursor < len(tokens) and tokens[cursor].type == TokenType.RBRACK:
                    break

            elif tokens[cursor].type != TokenType.RBRACK:
                raise Exception("Expected closing bracket or comma")
            
        if cursor >= len(tokens):
            raise Exception("Expected closing bracket")
        

        return (array_node(arr), cursor + 1)

    elif t.type == TokenType.LPAREN:
        inner = parse_expressions(i + 1, tokens)
        i = inner[1]
        if tokens[i].type != TokenType.RPAREN:
            raise Exception("Expected closing parenthesis")
        return (inner[0], i + 1)
    elif t.type == TokenType.IDENTIFIER:
        if i + 1 < len(tokens):
            if tokens[i + 1].type == TokenType.LPAREN:
                return parse_function_call(i, tokens)

            elif tokens[i + 1].type == TokenType.LBRACK:
                return parse_array_assignment(i, tokens)
        
        return (identifier_node(t.value), i + 1)
    elif t.type == TokenType.CASTNUMBER:
        expr, cursor = parse_expressions(i + 1, tokens)
        return (cast_node(expr, "number"), cursor)
    elif t.type == TokenType.CASTINTEGER:
            expr, cursor = parse_expressions(i + 1, tokens)
            return (cast_node(expr, "integer"), cursor)
    elif t.type == TokenType.CASTFLOAT:
            expr, cursor = parse_expressions(i + 1, tokens)
            return (cast_node(expr, "float"), cursor)
    elif t.type == TokenType.CASTSTRING:
        expr, cursor = parse_expressions(i + 1, tokens)
        return (cast_node(expr, "string"), cursor)
    elif t.type == TokenType.CASTCHAR:
        expr, cursor = parse_expressions(i + 1, tokens)
        return (cast_node(expr, "char"), cursor)
    elif t.type == TokenType.STRING:
        return (string_node(t.value), i + 1)
    elif t.type == TokenType.TRUE:
        return (boolean_node(True), i + 1)
    elif t.type == TokenType.FALSE:
        return (boolean_node(False), i + 1)
    else:
        raise Exception("Expected expression or opening parenthesis")

def parse_unary(i, tokens):
    if i >= len(tokens):
        raise Exception("Expected statement and found end of input")
    
    t = tokens[i]

    if t.type == TokenType.MINUS:
        result = parse_unary(i + 1, tokens)
        return (unary_operator_node(t.type, result[0]), result[1])
    elif t.type == TokenType.NOT:
        result = parse_unary(i + 1, tokens)
        return (unary_operator_node(t.type, result[0]), result[1])
    
    return parse_primary(i, tokens)

def parse_and(i, tokens):
    left = parse_comparison(i, tokens)
    i = left[1]
    left_node = left[0]

    while i < len(tokens) and tokens[i].type == TokenType.AND:
        op = tokens[i].type
        i += 1

        right = parse_comparison(i, tokens)
        i = right[1]
        right_node = right[0]
        
        left_node = operator_node(op, left_node, right_node)

    return (left_node,i)


def parse_or(i, tokens):
    left = parse_and(i, tokens)
    i = left[1]
    left_node = left[0]

    while i < len(tokens) and tokens[i].type == TokenType.OR:
        op = tokens[i].type
        i += 1

        right = parse_and(i, tokens)
        i = right[1]
        right_node = right[0]
        
        left_node = operator_node(op, left_node, right_node)

    return (left_node, i)


def parse_if(i, tokens):
    if i >= len(tokens):
        raise Exception("Expected statement and found end of input")

    t = tokens[i]

    if t.type == TokenType.IF:
        cursor = i + 1
        condition, cursor = parse_expressions(cursor, tokens)

        if cursor >= len(tokens) or tokens[cursor].type != TokenType.LBRACE:
            raise Exception("Expected opening brace after if condition")

        cursor += 1
        body = []
        while cursor < len(tokens) and tokens[cursor].type != TokenType.RBRACE:
            statement = parse_statements(cursor, tokens)
            body.append(statement[0])
            cursor = statement[1] + 1

        if cursor >= len(tokens):
            raise Exception("Expected closing brace after if body")

        end_of_if = cursor

        cursor += 1

        if cursor < len(tokens) and tokens[cursor].type == TokenType.ELSE:
            else_body = []
            cursor += 1
            
            if cursor >= len(tokens) or tokens[cursor].type != TokenType.LBRACE:
                raise Exception("Expected opening brace after else")
            
            cursor += 1
            
            while cursor < len(tokens) and tokens[cursor].type != TokenType.RBRACE:
                statement = parse_statements(cursor, tokens)
                else_body.append(statement[0])
                cursor = statement[1] + 1
            
            if cursor >= len(tokens):
                raise Exception("Expected closing brace after else body")

            return (if_node(condition, body, else_body), cursor)

        return (if_node(condition, body, None), end_of_if)

def parse_while(i, tokens):
    if i >= len(tokens):
        raise Exception("Expected statement and found end of input")

    t = tokens[i]

    if t.type == TokenType.WHILE:
        cursor = i + 1
        condition, cursor = parse_expressions(cursor, tokens)

        if cursor >= len(tokens) or tokens[cursor].type != TokenType.LBRACE:
            raise Exception("Expected opening brace after while condition")

        cursor += 1
        body = []
        while cursor < len(tokens) and tokens[cursor].type != TokenType.RBRACE:
            statement = parse_statements(cursor, tokens)
            body.append(statement[0])
            cursor = statement[1] + 1

        if cursor >= len(tokens):
            raise Exception("Expected closing brace after while body")

        return (while_node(condition, body), cursor)

def parse_function(i, tokens):
    if i >= len(tokens):
        raise Exception("Expected statement and found end of input")

    t = tokens[i]
    parameters = []
    name = None

    if t.type == TokenType.FUNCTION:
        cursor = i + 1
        if cursor < len(tokens) and tokens[cursor].type == TokenType.IDENTIFIER:
            name = tokens[cursor].value
            cursor += 1
            if cursor < len(tokens) and tokens[cursor].type == TokenType.LPAREN:
                cursor+=1
                # Add parameter list handling here
                if cursor < len(tokens) and tokens[cursor].type == TokenType.RPAREN:
                    cursor+=1
                else:
                    while cursor < len(tokens) and tokens[cursor].type == TokenType.IDENTIFIER:
                        parameters.append(identifier_node(tokens[cursor].value))
                        cursor += 1
                        if cursor < len(tokens) and tokens[cursor].type == TokenType.COMMA:
                            cursor+=1
                            if cursor < len(tokens) and tokens[cursor].type != TokenType.IDENTIFIER:
                                raise Exception("Expected parameter after comma")
                        elif cursor < len(tokens) and tokens[cursor].type == TokenType.RPAREN:
                            cursor+=1
                        else:
                            raise Exception("Expected closing parenthesis after parameter list")
            else:
                raise Exception("Expected opening parenthesis after function declaration")

        else:
            raise Exception("Expected identifier after function keyword")

        if cursor >= len(tokens) or tokens[cursor].type != TokenType.LBRACE:
            raise Exception("Expected opening brace after function declaration")

        cursor += 1
        body = []
        while cursor < len(tokens) and tokens[cursor].type != TokenType.RBRACE:
            statement = parse_statements(cursor, tokens)
            body.append(statement[0])
            cursor = statement[1] + 1

        if cursor >= len(tokens):
            raise Exception("Expected closing brace after function body")

        return (function_node(name,parameters,body), cursor)

def parse_function_call(i, tokens):
    if i >= len(tokens):
        raise Exception("Expected statement and found end of input")
    
    t = tokens[i]
    arguments = []
    cursor = i + 1
    if t.type == TokenType.IDENTIFIER:
        if cursor < len(tokens) and tokens[cursor].type == TokenType.LPAREN:
            cursor += 1
            if cursor < len(tokens) and tokens[cursor].type == TokenType.RPAREN:
                cursor += 1
                
            else:
                while cursor < len(tokens) and tokens[cursor].type in (TokenType.INPUT, TokenType.MINUS,TokenType.NOT, TokenType.LPAREN, TokenType.IDENTIFIER, TokenType.NUMBER, TokenType.TRUE, TokenType.FALSE, TokenType.STRING):
                    argument = parse_expressions(cursor,tokens)
                    arguments.append(argument[0])
                    cursor = argument[1]
                    if cursor < len(tokens) and tokens[cursor].type == TokenType.COMMA:
                        cursor += 1
                    elif cursor < len(tokens) and tokens[cursor].type == TokenType.RPAREN:
                        cursor += 1
                        
                    else:
                        raise Exception("Expected comma after variable or closing parenthesis")

        else:
            raise Exception("Expected opening parenthesis before argument list")
                
    else:
        raise Exception("Expected function call")

    return (function_call_node(t.value,arguments), cursor)

def parse_array_assignment(i, tokens):
    t = tokens[i]

    cursor = i + 2

    arr_i, cursor = parse_expressions(cursor,tokens)

    if cursor >= len(tokens) or tokens[cursor].type != TokenType.RBRACK:
        raise Exception("Expected closing bracket")
    
    cursor += 1

    if cursor < len(tokens) and tokens[cursor].type == TokenType.ASSIGN:
        cursor += 1
        value, cursor = parse_expressions(cursor, tokens)

        return (array_assignment_node(identifier_node(t.value), arr_i, value), cursor)
    
    return (array_access_node(identifier_node(t.value), arr_i), cursor)


def parse_statements(i, tokens):
    t = tokens[i]

    if t.type == TokenType.PRINT:
        expr, cursor = parse_expressions(i + 1, tokens)
        return (print_node(expr), cursor)
    if t.type == TokenType.PRINTLN:
        expr, cursor = parse_expressions(i + 1, tokens)
        return (println_node(expr), cursor)
    elif t.type == TokenType.RETURN:
        if i + 1 < len(tokens) and tokens[i + 1].type == TokenType.SEMICOLON:
            return (return_node(None), i + 1)
        expr = parse_expressions(i + 1, tokens)
        return (return_node(expr[0]), expr[1])
    elif t.type == TokenType.CONTINUE:
        return (continue_node(), i + 1)
    elif t.type == TokenType.BREAK:
        return (break_node(), i + 1)
    elif t.type == TokenType.IF:
        return parse_if(i, tokens)
    elif t.type == TokenType.WHILE:
        return parse_while(i, tokens)
    elif t.type == TokenType.FUNCTION:
        return parse_function(i, tokens)
    elif t.type == TokenType.IDENTIFIER:
        if i + 1 < len(tokens) and tokens[i + 1].type in (TokenType.ASSIGN, TokenType.PLUS_ASSIGN, TokenType.MINUS_ASSIGN, TokenType.MULT_ASSIGN, TokenType.DIV_ASSIGN, TokenType.MOD_ASSIGN):
            expr = parse_expressions(i + 2, tokens)
            return (assignment_node(tokens[i + 1].type, identifier_node(t.value), expr[0]), expr[1])
        elif i + 1 < len(tokens) and tokens[i + 1].type == TokenType.LPAREN:
            function = parse_function_call(i, tokens)
            return function
        elif i + 1 < len(tokens) and tokens[i + 1].type == TokenType.LBRACK:
            return parse_array_assignment(i,tokens)
        else:
            raise Exception("Expected assignment operator after identifier")
    else:
        raise Exception(f"Unexpected statement: {t.type} ({t.value}) at token index {i}")

    
    