import parser
from tokens import TokenType, Token
from tokenizer import tokenize, tokens

code = """
print "Start";

if 1 < 2 {
    print "True if branch";
}

if 2 < 1 {
    print "Wrong: this should not print";
} else {
    print "False condition took the else branch";
}

if True {
    print "True literal worked";
}

if False {
    print "Wrong: this should not print";
} else {
    print "False literal took the else branch";
}

if 1 < 2 {
    print "Outer if ran";

    if 3 < 2 {
        print "Wrong: inner if should not run";
    } else {
        print "Nested else ran";
    }
} else {
    print "Wrong: outer else should not run";
}

print "End";
""".strip()


variable_table = {}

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
    elif isinstance(temp, parser.string_node):
        return temp.value
    elif isinstance(temp, parser.assignment_node):
        value = execute(temp.expr)
        variable_table[temp.identifier.name] = value
    elif isinstance(temp, parser.identifier_node):
        if temp.name in variable_table:
            return variable_table[temp.name]
        else:
            raise Exception(f"Undefined variable: {temp.name}")
    elif isinstance(temp, parser.boolean_node):
        return temp.value
    elif isinstance(temp, parser.if_node):
        if execute(temp.condition):
            for node in temp.body:
                execute(node)
        else:
            if temp.else_body:
                for node in temp.else_body:
                    execute(node)
    elif isinstance(temp, parser.print_node):
        expr = execute(temp.expr)
        print(expr)


tokenize(code)

print("Code:\n" + code + "\n")

root = parser.parse_program(tokens)

print("Output:")

#print("Tokens:")

#for token in tokens:
#    print(f"{token.type}({token.value})")

for statement in root:
    execute(statement)