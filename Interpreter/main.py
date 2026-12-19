import Interpreter.parser as parser
from Interpreter.tokenizer import tokenize, tokens
from Interpreter.evaluator import evaluate, global_environment

code = """
# Dinky Type Conversion Test
# Tests castnum, castint, castfloat, caststring

print "=== Dinky Type Conversion Test ===";

# 1. Integer conversion
print "--- Integer Conversion ---";
x = castint 5.9;
print x;
print x + 10;

# 2. Float conversion
print "--- Float Conversion ---";
y = castfloat 5;
print y;
print y + 0.5;

# 3. Automatic numeric conversion
print "--- Automatic Number Conversion ---";
a = castnum "42";
b = castnum "3.14";
c = castnum "-7";

print a;
print b;
print c;

# 4. String conversion
print "--- String Conversion ---";
z = caststring 123;
print z;
print z + " is a string";

# 5. Input conversion
print "--- User Input ---";
print "Enter an integer: ";
user_input = input;
user_number = castint user_input;
print user_number + 100;

# 6. Arithmetic after conversion
print "--- Mixed Conversion Test ---";
first = castfloat "2.5";
second = castint "3";

result = first * second;
print result;

print "=== Tests Complete ===";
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