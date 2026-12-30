# Dinky Language Reference

## 1. Introduction

Dinky is a dynamically typed, interpreted programming language written in Python. It supports fundamental programming constructs such as variables, conditional statements, loops, functions, recursion, and 1D arrays.

## 2. Syntax and Comments
Dinky requires a semicolon after each statement.
```dinky
print "Hello World"; # semicolon is required
```

Code blocks in Dinky are enclosed in braces.
```dinky
if x == 2
{ #CODE BLOCK
    # code goes here
}
```

## 3. Data Types
Dinky supports four data types: int, float, string and char.

## 4. Variables and Assignment
Dinky supports variables, defined by their name, followed by an equals sign for assignment or initialization.
```dinky
myvar = 1; # defines myvar, initializing it to 1
```

Variables can be referenced and reassigned.
```
print myvar; # calls myvar and prints it

myvar = 2; # assigns 2 to myvar
```

## 5. Operators
Dinky supports the following operators.

### 5.1 Arithmetic Operators
| Operator | Description | Example |
|:----------:|:-------------|:---------|
| `+`      | Addition       | `x + y`  |
| `-`      | Subtraction    | `x - y`  |
| `*`      | Multiplication | `x * y`  |
| `/`      | Division       | `x / y`  |
| `%`      | Modulo         | `x % y`  |

### 5.2 Comparison Operators
| Operator  | Description   | Example  |
|:---------:|:--------------|:---------|
| `==`      | Equal to      | `x == y` |
| `!=`      | Not equal to  | `x != y` |
| `>`       | Greater than  | `x > y`  |
| `<`       | Less than     | `x < y`  |
| `>=`      | Greater than or equal to | `x >= y` |
| `<=`      | Less than or equal to    | `x <= y` |

### 5.3 Logical Operators
| Operator | Description | Example   |
|:--------:|:------------|:----------|
| `and`    | Logical AND | `x and y` |
| `or`     | Logical OR  | `x or y`  |
| `not`    | Logical NOT | `not x`   |

### 5.4 Operator Precedence

| Precedence | Operators | Description |
|:---:|:---|:---|
| P | `()` | Parentheses |
| U | `-`, `not` | Unary operators |
| M | `*`, `/`, `%` | Multiplication, division, modulo |
| B | `+`, `-` | Addition, subtraction |
| R | `<`, `>`, `<=`, `>=` | Relational operators |
| E | `==`, `!=` | Equality operators |
| L | `and`, `or` | Logical operators |
| A | `=`, `+=`, `-=`, `*=`, `/=`, `%=` | Assignment operators |

Operators are evaluated according to the precedence levels listed above, from highest to lowest.
(Also pretty sure something is wrong with assigning to arrays using +=, etc... ill fix it someday)

## 6. Control Flow

### 6.1 If Statements
If statements in Dinky are defined using the if keyword, followed by a boolean condition, and a block of code, enclosed in braces.
```dinky
if condition # condition goes here
{
    # your code goes here
}
```

Dinky also supports else statements, which must follow an if block.
```dinky
if condition # condition goes here
{
    # your code goes here
}
else
{
    # your code goes here
}
```

### 6.2 While Statements
While loops in Dinky are defined using the while keyword, followed by a boolean condition, and a block of code, enclosed in braces.
```dinky
while condition # condition goes here
{
    # your code goes here
}
```

## 7. Functions

### 7.1 Defining and Calling a Function
Functions in Dinky are defined using the function keyword.
```dinky
function my_function()
{
    # your code goes here
}
```

A function can be called by writing its name followed by the parentheses.
```dinky
my_function();
```

### 7.2 Parameters
Parameters can be defined in the function signature and used anywhere within the function.
```dinky
function my_function(param1)
{
    print param1; # prints the parameter param1
}
```

When calling the function, you can pass arguments to functions.
```dinky
function my_function2(param)
{
    print param; # prints the parameter param
}

my_function2("Hello");
```

### 7.3 Return Statements
Functions can return values. Functions can also be used in expressions.
```dinky
function my_function3(param)
{
    return param; # returns the parameter param
}

print my_function3("Hello"); # prints my_function3's return value
```

## 8. Arrays

### 8.1 Declaration
In Dinky, you can define a zero-indexed, dynamically sized array by setting a variable equal to brackets.
```dinky
array = [];
```

You can initialize an array's contents like so.
```dinky
array = [1,2,3]; # defines array with values 1, 2, 3
```

### 8.2 Assignment and Modification
```dinky
array[x] = y; # assigns element at index x to value y
```

Additionally, you can use builtin functions: add() and pop().

### add
- add(arr, element, index)

Adds a value to an array; index is optional.
```dinky
add(array,4); # adds 4 to the end of array
add(array,4,0); # adds 0 to index 0 of array
```

It returns None.

### pop
- pop(arr, index)

Deletes an element from an array; index is optional.
```dinky
pop(array); # deletes the last element of an array
pop(array,x); # deletes element x of an array
```

It returns the element that was deleted.

### 8.3 Length of an Array
- len(arr)

Returns the length of an array as an integer
```dinky
len(array); # returns the length of array
```

## 9. Type Casting
Dinky can cast values into four types: int, float, string, and characters.

### 9.1 Int
Dinky uses the castint function to cast a value to an integer.
```dinky
castint(x);
```

### 9.2 Float
Dinky uses the castfloat function to cast a value to a floating-point number.
```dinky
castfloat(x);
```

### 9.3 String
Dinky uses the caststr function to cast a value to a string.
```dinky
caststr(x);
```

### 9.4 Char
Dinky uses the castchar function to cast a value to a char.
```dinky
castchar(x); #
```

### 9.5 Ord
Dinky uses the ord function to cast a char to an int.
```dinky
ord(x); #
```

Type casting returns the converted value without modifying the original variable.


## 10. Input and Output

### 10.1 Input
Dinky uses the input keyword to retrieve input from the user.
```dinky
print input; # prints what the user inputs
```
the input keyword reads the user input and returns the entered value as a string. In this example, the returned value is passed directly to print.

### 10.2 Output
Dinky has two commands for output: print and println.

### print
Displays a value without automatically appending a newline.
```dinky
print x;
```

### println
Displays a value and appends a newline, moving subsequent output to the next line.
```dinky
println x;
```

## Note - I am yet to implement throwing exceptions, Dinky specific exceptions, try-catch, or exception messages in the console output
Idk, just dont forget semicolons, skill issue