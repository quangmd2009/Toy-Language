import parser
from tokens import TokenType, Token
from tokenizer import tokenize, tokens
from evaluator import evaluate, global_environment

code = """
x = 100;

x = 0;

while x < 10 {
    x = x + 1;

    if x == 3 {
        continue;
    }

    print x;
}

y = 0;

while y < 10 {
    y = y + 1;

    if (y == 5) {
        break;
    }

    print y;
}

print "Finished!";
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