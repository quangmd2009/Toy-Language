import parser
from tokens import TokenType, Token
from tokenizer import tokenize, tokens

code = """
print "Start";

function myFunction() {
    print "My function";
}

i = 0;
while i < 5
{
    print i;
    myFunction();
    i = i + 1;
}

print "End";
""".strip()


variable_table = {}
function_table = {}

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
    elif isinstance(temp, parser.while_node):
        while execute(temp.condition):
            for node in temp.body:
                execute(node)
    elif isinstance(temp, parser.function_node):
        function_table[temp.name] = temp
    elif isinstance(temp, parser.function_call_node):
        if temp.name in function_table:
            for node in function_table[temp.name].body:
                execute(node)
        else:
            raise Exception(f"Undefined function: {temp.name}")
    elif isinstance(temp, parser.print_node):
        expr = execute(temp.expr)
        print(expr)


tokenize(code)

print("Code:\n" + code + "\n")

root = parser.parse_program(tokens)

#print("Tokens:")

#for token in tokens:
#    print(f"{token.type}({token.value})")

print("Output:")

for statement in root:
    execute(statement)