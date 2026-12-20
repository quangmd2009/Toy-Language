import Interpreter.parser as parser
from Interpreter.tokenizer import tokenize, tokens
from Interpreter.evaluator import evaluate, global_environment

code = """
print "Hi!";

x = input;
print x;

print input;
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