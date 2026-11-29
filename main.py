import parser
from tokenizer import tokenize, tokens
from evaluator import evaluate, global_environment

code = """
numbers = [10, 20, 30, 40, 50];

i = 0;

while (i < 5) {
    print numbers[i];
    i = i + 1;
}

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