import parser
from tokenizer import tokenize, tokens
from evaluator import evaluate, global_environment

code = """


x = 10;
y = 20;
z = x + y;

print z;

x = x * 3;
print x;

a = True;
b = False;

print a;
print b;

print x > y;
print x == 30;
print y < x;

if x == 30 {
    print "X is thirty";
} else {
    print "X is not thirty";
}

if y > x {
    print "Y is greater";
} else {
    print "Y is smaller";
}

counter = 0;

while counter < 5 {
    print counter;
    counter = counter + 1;
}

numbers = [10, 20, 30, 40, 50];

print numbers[0];
print numbers[1];
print numbers[2];
print numbers[3];
print numbers[4];

numbers[0] = 100;
numbers[2] = 300;
numbers[4] = 500;

print numbers[0];
print numbers[2];
print numbers[4];

mixed = [42, "hello", True, 3];

print mixed[0];
print mixed[1];
print mixed[2];
print mixed[3];

function add(a, b) {
    return a + b;
}

function multiply(a, b) {
    return a * b;
}

function calculate(a, b, c) {
    return a + b * c;
}

print add(10, 20);
print multiply(5, 6);
print calculate(2, 3, 4);

first = 15;
second = 25;

result = add(first, second);

print result;

function maximum(a, b) {
    if a > b {
        return a;
    } else {
        return b;
    }
}

print maximum(100, 50);
print maximum(10, 90);

print True and True;
print True and False;
print True or False;
print not False;

values = [2, 4, 6, 8, 10];

i = 0;
sum = 0;

while i < 5 {
    sum = sum + values[i];
    i = i + 1;
}

print sum;

function double(n) {
    return n * 2;
}

function quadruple(n) {
    return double(double(n));
}

print quadruple(5);

score = 85;

if score >= 90 {
    print "A";
} else {
    if score >= 80 {
        print "B";
    } else {
        if score >= 70 {
            print "C";
        } else {
            print "F";
        }
    }
}

print "ALL TESTS COMPLETED";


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