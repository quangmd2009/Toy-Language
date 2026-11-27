from tokens import TokenType, Token

class operator_node:
    def __init__(self,op, l, r):
        self.op = op
        self.l = l
        self.r = r

class number_node:
    def __init__(self, value):
        self.value = value

class print_node:
    def __init__(self, expr):
        self.expr = expr

class identifier_node:
    def __init__(self, name):
        self.name = name

class assignment_node:
    def __init__(self, identifier, expr):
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

def parse_program(tokens):
    cursor = 0
    statements = []
    while cursor < len(tokens):
        statement = parse_statements(cursor, tokens)
        statements.append(statement[0])
        cursor = statement[1] + 1
    return statements

def parse_expressions(i, tokens):
    return parse_comparison(i, tokens)

def parse_comparison(i, tokens):
    left = parse_addition(i, tokens)
    i = left[1]
    left_node = left[0]

    if i < len(tokens) and tokens[i].type in (TokenType.LT, TokenType.GT, TokenType.LTE, TokenType.GTE):
        op = tokens[i].type
        i += 1

        if i < len(tokens) and tokens[i].type == TokenType.SEMICOLON:
            raise Exception("Expected expression after comparison operator")

        right = parse_addition(i, tokens)
        i = right[1]
        right_node = right[0]
        
        if i < len(tokens) and tokens[i].type in (TokenType.LT, TokenType.GT, TokenType.LTE, TokenType.GTE):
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
    left = parse_primary(i, tokens)
    i = left[1]
    left_node = left[0]

    while i < len(tokens) and tokens[i].type in (TokenType.MULT, TokenType.DIV):
        op = tokens[i].type
        i += 1
        right = parse_primary(i, tokens)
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
    elif t.type == TokenType.LPAREN:
        inner = parse_comparison(i + 1, tokens)
        i = inner[1]
        if tokens[i].type != TokenType.RPAREN:
            raise Exception("Expected closing parenthesis")
        return (inner[0], i + 1)
    elif t.type == TokenType.IDENTIFIER:
        return (identifier_node(t.value), i + 1)
    elif t.type == TokenType.STRING:
        return (string_node(t.value), i + 1)
    elif t.type == TokenType.TRUE:
        return (boolean_node(True), i + 1)
    elif t.type == TokenType.FALSE:
        return (boolean_node(False), i + 1)
    else:
        raise Exception("Expected expression or opening parenthesis")

def parse_if(i, tokens):
    if i >= len(tokens):
        raise Exception("Expected statement and found end of input")

    t = tokens[i]

    if t.type == TokenType.IF:
        cursor = i + 1
        condition, cursor = parse_comparison(cursor, tokens)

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
        condition, cursor = parse_comparison(cursor, tokens)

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
                if cursor < len(tokens) and tokens[cursor].type == TokenType.SEMICOLON:
                    pass
                else:
                    raise Exception("Unexpected tokens at the end")
            else:
                while cursor < len(tokens) and tokens[cursor].type in (TokenType.LPAREN, TokenType.IDENTIFIER, TokenType.NUMBER, TokenType.TRUE, TokenType.FALSE, TokenType.STRING):
                    argument = parse_expressions(cursor,tokens)
                    arguments.append(argument[0])
                    cursor = argument[1]
                    if cursor < len(tokens) and tokens[cursor].type == TokenType.COMMA:
                        cursor += 1
                    elif cursor < len(tokens) and tokens[cursor].type == TokenType.RPAREN:
                        cursor += 1
                        if cursor < len(tokens) and tokens[cursor].type == TokenType.SEMICOLON:
                            pass
                        else:
                            raise Exception("Unexpected tokens at the end")
                    else:
                        raise Exception("Expected comma after variable or closing parenthesis")

        else:
            raise Exception("Expected opening parenthesis before argument list")
                
    else:
        raise Exception("Expected function call")

    return (function_call_node(t.value,arguments), cursor)


def parse_statements(i, tokens):
    t = tokens[i]

    if t.type == TokenType.PRINT:
        expr = parse_expressions(i + 1, tokens)
        return (print_node(expr[0]), expr[1])
    elif t.type == TokenType.IF:
        return parse_if(i, tokens)
    elif t.type == TokenType.WHILE:
        return parse_while(i, tokens)
    elif t.type == TokenType.FUNCTION:
        return parse_function(i, tokens)
    elif t.type == TokenType.IDENTIFIER:
        if i + 1 < len(tokens) and tokens[i + 1].type == TokenType.ASSIGN:
            expr = parse_expressions(i + 2, tokens)
            return (assignment_node(identifier_node(t.value), expr[0]), expr[1])
        elif i + 1 < len(tokens) and tokens[i + 1].type == TokenType.LPAREN:
            function = parse_function_call(i, tokens)
            return function
        else:
            raise Exception("Expected assignment operator after identifier")
    else:
        raise Exception("Unexpected statement")



def print_tree(node, prefix="", is_last=True, is_root=True):
    if isinstance(node, number_node):
        label = str(node.value)
        children = []

    elif isinstance(node, string_node):
        label = repr(node.value)
        children = []

    elif isinstance(node, boolean_node):
        label = str(node.value)
        children = []

    elif isinstance(node, identifier_node):
        label = f"IDENTIFIER {node.name}"
        children = []

    elif isinstance(node, operator_node):
        op = node.op.type if isinstance(node.op, Token) else node.op
        label = op.name if hasattr(op, "name") else str(op)
        children = [("left", node.l), ("right", node.r)]

    elif isinstance(node, print_node):
        label = "PRINT"
        children = [("expression", node.expr)]

    elif isinstance(node, assignment_node):
        label = "ASSIGN"
        children = [("variable", node.identifier), ("value", node.expr)]

    elif isinstance(node, if_node):
        label = "IF"
        children = [("condition", node.condition)]
        children += [(f"body[{i}]", stmt) for i, stmt in enumerate(node.body)]
        children += [(f"else[{i}]", stmt) for i, stmt in enumerate(node.else_body)]

    elif isinstance(node, while_node):
        label = "WHILE"
        children = [("condition", node.condition)]
        children += [(f"body[{i}]", stmt) for i, stmt in enumerate(node.body)]

    elif isinstance(node, function_node):
        label = f"FUNCTION {node.name}"
        children = [(f"parameter[{i}]", p) for i, p in enumerate(node.parameters)]
        children += [(f"body[{i}]", stmt) for i, stmt in enumerate(node.body)]

    elif isinstance(node, function_call_node):
        label = f"CALL {node.name}"
        children = [(f"argument[{i}]", arg) for i, arg in enumerate(node.arguments)]

    else:
        label = str(node)
        children = []

    if is_root:
        print(label)
    else:
        branch = "└── " if is_last else "├── "
        print(prefix + branch + label)

    child_prefix = prefix if is_root else prefix + (
        "    " if is_last else "│   "
    )

    for i, (child_label, child_node) in enumerate(children):
        is_last_child = i == len(children) - 1

        if is_root:
            branch = "└── " if is_last_child else "├── "
            print(child_prefix + branch + child_label)
        else:
            branch = "└── " if is_last_child else "├── "
            print(child_prefix + branch + child_label)

        next_prefix = child_prefix + ("    " if is_last_child else "│   ")
        print_tree(child_node, next_prefix, True, True)