import parser
from tokens import TokenType, Token
from tokenizer import tokenize, tokens
from evaluator import evaluate, global_environment

code = """
x = 100;

function F(x) {
    x = x + 1;
    return x;
}

print F(5);
print x;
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