# Toy-Language
<p align="center">
  <img src="Assets/dinky.ico" width="150">
</p>

<h1 align="center">Dinky</h1>

<p align="center">
  A dynamically typed, interpreted programming language written in Python.
</p>

Dinky is an interpreted programming language written in Python.

## Features

- Variables and dynamic typing
- Arithmetic and logical expressions
- Conditional statements
- While loops
- Functions
- 1D arrays
- Type casting
- Custom runtime I/O
- Recursive function calls

## Getting Started

### Requirements
- Python 3.x

### Running a program
Dinky comes bundled with a basic code editor that allows you to write and execute Dinky programs.
To launch the (crappy) code editor bundled with this language, run:
```shell
python run.py
```
(launches the editor)

### Examples

The examples/ directory contains several programs written in Dinky, demonstrating its capabilities.

- Tic-Tac-Toe
- Brainfuck Interpreter
- Insertion Sort

### Documentation

For a complete overview of Dinky's syntax, operators, built-in functions, and language features, see the language reference in docs/ (Documentation is currently under development.)

### Project Structure

```text
Toy-Language/
├── Frontend/
│   ├── __init__.py
│   └── gui.py
│
├── Interpreter/
│   ├── __init__.py
│   ├── builtins.py
│   ├── evaluator.py
│   ├── main.py <- Useless, it does not deserve to be called main
│   ├── parser.py
│   ├── runtime.py
│   ├── tokenizer.py
│   └── tokens.py
│
├── Examples/
│   ├── TicTacToe.dinky
│   ├── BrainFuckInterpreter.dinky
│   └── InsertionSort.dinky
│
├── Docs/ <- Currently under Development
│   └── LANGUAGE.md
│
├── LICENSE
├── README.md
└── CHANGELOG.md
```

