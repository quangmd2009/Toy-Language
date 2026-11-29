import parser
from tokenizer import tokenize, tokens
from evaluator import evaluate, global_environment

code = """
print "=== DINKY INPUT TEST ===";

print "Test 1: Enter your name:";
name = input;
print "Hello, " + name;

print "Test 2: Enter a number:";
number = input;
print "You entered: " + number;

print "Test 3: Enter something:";
x = input;
print "First: " + x;

print "Enter something else:";
y = input;
print "Second: " + y;

print "Test 4: Input inside an expression:";
print "Your response: " + input;

print "=== ALL INPUT TESTS COMPLETED ===";
""".strip()




tokenize(code)

print("Code:\n" + code + "\n")

root = parser.parse_program(tokens)

#print("Tokens:")

#for token in tokens:
#    print(f"{token.type}({token.value})")

print("Output:")

for statement in root:
    evaluate(statement,global_environment)