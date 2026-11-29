import parser
from tokenizer import tokenize, tokens
from evaluator import evaluate, global_environment

code = """
print 1; # Prints one
print 2;

# First comment
# Second comment
# Third comment

print 3;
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