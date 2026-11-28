import parser
from tokens import TokenType, Token
from tokenizer import tokenize, tokens

code = """

print "=== DINKY TEST ===";

x = 10;
y = 5;

print "Arithmetic:";
print x + y;
print x - y;
print x * y;
print x / y;

print "Comparisons:";
print x == y;
print x != y;
print x > y;
print x < y;
print x >= y;
print x <= y;

print "Unary:";
print -x;
print not True;
print not False;
print not -5;
print not not True;

print "Logic:";
print True and True;
print True and False;
print False or True;
print False or False;
print True or False and False;

print "Conditionals:";

if x > y and True {
    print "Correct";
} else {
    print "Incorrect";
}

print "Loops:";

counter = 0;

while counter < 5 {
    print counter;
    counter = counter + 1;
}

print "Functions:";

function add(a, b) {
    print a + b;
}

add(15, 25);
add(x, y);

print "=== COMPLETE ===";
""".strip()


variable_table = {}
function_table = {}

def execute(node):
    global variable_table
    temp = node

    if isinstance(temp, parser.unary_operator_node):
        if temp.op == TokenType.NOT:
            return not execute(temp.operand)
        return -1 * execute(temp.operand)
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
        elif temp.op == TokenType.EQUALS_EQUALS:
            return execute(temp.l) == execute(temp.r)
        elif temp.op == TokenType.NOT_EQUALS:
            return execute(temp.l) != execute(temp.r)
        elif temp.op == TokenType.AND:
            return execute(temp.l) and execute(temp.r)
        elif temp.op == TokenType.OR:
            return execute(temp.l) or execute(temp.r)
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
        function_table[temp.name] = (temp,temp.parameters)
    elif isinstance(temp, parser.function_call_node):
        if temp.name in function_table:
            if len(temp.arguments) == len(function_table[temp.name][1]):
                function = function_table[temp.name][0]

                argument_variables = [execute(arg) for arg in temp.arguments]
                caller_variables = variable_table
                variable_table = caller_variables.copy()

                try:
                    for parameter, value in zip(function.parameters, argument_variables):
                        variable_table[parameter.name] = value
                        
                    for node in function.body:
                        execute(node)
                finally:
                    variable_table = caller_variables
            else:
                raise Exception(f"Argument parameter mismatch")
        else:
            raise Exception(f"Undefined function: {temp.name}")
    elif isinstance(temp, parser.print_node):
        expr = execute(temp.expr)
        print(expr)


tokenize(code)

#print("Code:\n" + code + "\n")

root = parser.parse_program(tokens)

#print("Tokens:")

#for token in tokens:
#    print(f"{token.type}({token.value})")

#parser.print_tree(root)

print("Output:")

for statement in root:
    execute(statement)