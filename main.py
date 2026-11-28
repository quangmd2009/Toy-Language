import parser
from tokens import TokenType, Token
from tokenizer import tokenize, tokens

code = """
print "==============================";
print "       DINKY GRADEBOOK";
print "==============================";

student = "Alex";
course = "Computer Science";

print "Student:";
print student;

print "Course:";
print course;

grade1 = 92;
grade2 = 85;
grade3 = 96;

total = grade1 + grade2 + grade3;
average = total / 3;

print "------------------------------";
print "GRADE REPORT";
print "------------------------------";

print "First grade:";
print grade1;

print "Second grade:";
print grade2;

print "Third grade:";
print grade3;

print "Total:";
print total;

print "Average:";
print average;

passing = True;

if average < 70 {
    passing = False;
}

print "------------------------------";

if passing {
    print "Student passed!";
}
else {
    print "Student failed.";
}

function classify(grade) {
    if grade >= 90 {
        print "Excellent!";
    }
    else {
        if grade >= 80 {
            print "Very good!";
        }
        else {
            if grade >= 70 {
                print "Satisfactory.";
            }
            else {
                print "Needs improvement.";
            }
        }
    }
}

print "------------------------------";
print "GRADE CLASSIFICATION";

classify(grade1);
classify(grade2);
classify(grade3);

function bonus(grade) {
    result = grade + 5;
    print "Adjusted grade:";
    print result;
}

print "------------------------------";
print "BONUS POINTS";

bonus(grade1);
bonus(grade2);
bonus(grade3);

print "------------------------------";
print "CLASS STATISTICS";

i = 1;
class_total = 0;

while i < 6 {
    class_total = class_total + i * 10;
    print "Processing record:";
    print i;
    i = i + 1;
}

print "Class total:";
print class_total;

print "------------------------------";
print "FINAL REPORT";

if passing {
    print student + " successfully completed " + course;
}
else {
    print student + " did not pass " + course;
}

print "==============================";
print "       END OF REPORT";
print "==============================";
""".strip()


variable_table = {}
function_table = {}

def execute(node):
    global variable_table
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