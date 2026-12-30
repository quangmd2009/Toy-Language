from Interpreter.tokens import TokenType
import Interpreter.parser as parser
import Interpreter.runtime as runtime
import Interpreter.builtins as builtins

current_runtime = None

def set_runtime(rt: runtime.RunTimeIO):
    global current_runtime
    current_runtime = rt

def dinky_print(value=None, rt: runtime.RunTimeIO=None):
    if rt is not None:
        rt.write(str(value))
    else:
        print(value, end="")

def dinky_input(prompt="", rt: runtime.RunTimeIO=None):
    if rt is not None:
        return rt.read(prompt)
    else:
        return input(prompt)


class Environment:
    def __init__(self,parent=None):
        self.variables = {}
        self.parent = parent

    def define(self, name, value):
        self.variables[name] = value

    def get(self,name):
        if name in self.variables:
            return self.variables[name]

        if self.parent is not None:
            return self.parent.get(name)

        raise Exception(f"Undefined variable: {name}")

    def assign(self, name, value):
        if name in self.variables:
            self.variables[name] = value
            return

        if self.parent is not None:
            self.parent.assign(name, value)
            return

        raise Exception(f"Undefined variable: {name}")

    def exists(self, name):
        if name in self.variables:
            return True

        if self.parent is not None:
            return self.parent.exists(name)

        return False

class ReturnSignal(Exception):
    def __init__(self,value):
        self.value = value

class ContinueSignal(Exception):
    pass

class BreakSignal(Exception):
    pass

class InputRequest:
    pass

function_table = {}
global_environment = Environment()

def evaluate_program(root, environment):
    for statement in root:
        yield from evaluate(statement, environment)

def evaluate(node,environment):
    result = None

    

    if isinstance(node, parser.unary_operator_node):
        result = yield from evaluate_unary(node, environment)

    elif isinstance(node, parser.operator_node):
        result = yield from evaluate_binary(node, environment)

    elif isinstance(node, parser.if_node):
        result = yield from evaluate_if(node, environment)

    elif isinstance(node, parser.while_node):
        result = yield from evaluate_while(node, environment)

    elif isinstance(node, parser.function_node):
        function_table[node.name] = (node,node.parameters,environment)

    elif isinstance(node, parser.function_call_node):
        result = yield from call_function(node, environment)

    elif isinstance(node, parser.array_node):
        result = []
        for element in node.array:
            result.append((yield from evaluate(element, environment)))

        return result

    elif isinstance(node, parser.number_node):
        return node.value
    
    elif isinstance(node, parser.string_node):
        return node.value
    
    elif isinstance(node, parser.assignment_node):
        value = yield from evaluate(node.expr,environment)

        if environment.exists(node.identifier.name):
            if isinstance(node.op, TokenType):
                current = environment.get(node.identifier.name)
                
                if node.op == TokenType.PLUS_ASSIGN:
                    value = current + value
                elif node.op == TokenType.MINUS_ASSIGN:
                    value = current - value
                elif node.op == TokenType.MULT_ASSIGN:
                    value = current * value
                elif node.op == TokenType.DIV_ASSIGN:
                    value = current / value
                elif node.op == TokenType.MOD_ASSIGN:
                    value = current % value
                elif node.op == TokenType.ASSIGN:
                    pass

                environment.assign(node.identifier.name, value)
        else:
            environment.define(node.identifier.name, value)
        
        return value

    elif isinstance(node, parser.array_assignment_node):
        arr = yield from evaluate(node.name, environment)
        index = yield from evaluate(node.index, environment)
        value = yield from evaluate(node.value,environment)

        if environment.exists(node.name.name):
            if isinstance(node.op, TokenType):
                if node.op == TokenType.PLUS_ASSIGN:
                    value = arr[index] + value
                elif node.op == TokenType.MINUS_ASSIGN:
                    value = arr[index] - value
                elif node.op == TokenType.MULT_ASSIGN:
                    value = arr[index] * value
                elif node.op == TokenType.DIV_ASSIGN:
                    value = arr[index] / value
                elif node.op == TokenType.MOD_ASSIGN:
                    value = arr[index] % value
                elif node.op == TokenType.ASSIGN:
                    pass

                arr[index] = value
    
        return value

    elif isinstance(node, parser.array_access_node):
        arr = yield from evaluate(node.name, environment)
        index = yield from evaluate(node.index, environment)
    
        return arr[index]
    
    elif isinstance(node, parser.identifier_node):
        return environment.get(node.name)
    
    elif isinstance(node, parser.boolean_node):
        return node.value
    
    elif isinstance(node, parser.print_node):
        expr = yield from evaluate(node.expr,environment)
        dinky_print(str(expr), current_runtime)

    elif isinstance(node, parser.println_node):
        expr = yield from evaluate(node.expr,environment)
        dinky_print(str(expr) + "\n", current_runtime)

    elif isinstance(node, parser.input_node):
        value = yield InputRequest()
        return value

    elif isinstance(node, parser.return_node):
        value = None

        if node.expr is not None:
            value = yield from evaluate(node.expr, environment)

        raise ReturnSignal(value)

    elif isinstance(node, parser.continue_node):
        raise ContinueSignal()
    
    elif isinstance(node, parser.break_node):
        raise BreakSignal()

    else:
        raise Exception(f"Unsupported AST node: {type(node).__name__}")

    return result

def evaluate_unary(node,environment):
    if isinstance(node, parser.unary_operator_node):
        if node.op == TokenType.NOT:
            result = (yield from evaluate(node.operand,environment))
            return not result
        elif node.op == TokenType.MINUS:
            result = (yield from evaluate(node.operand,environment))
            return -result

def evaluate_binary(node,environment):
    if isinstance(node, parser.operator_node):
        left = yield from evaluate(node.l, environment)

        if node.op == TokenType.AND:
            if not left:
                return False
        elif node.op == TokenType.OR:
            if left:
                return True

        right = yield from evaluate(node.r, environment)

        if node.op == TokenType.PLUS:
            return left + right
        elif node.op == TokenType.MINUS:
            return left - right
        elif node.op == TokenType.MULT:
            return left * right
        elif node.op == TokenType.DIV:
            return left / right
        elif node.op == TokenType.MOD:
            return left % right
        elif node.op == TokenType.LT:
            return left < right
        elif node.op == TokenType.GT:
            return left > right
        elif node.op == TokenType.LTE:
            return left <= right
        elif node.op == TokenType.GTE:
            return left >= right
        elif node.op == TokenType.EQUALS_EQUALS:
            return left == right
        elif node.op == TokenType.NOT_EQUALS:
            return left != right
        elif node.op == TokenType.AND:
            return left and right
        elif node.op == TokenType.OR:
            return left or right

def evaluate_if(node, environment):
    local_environment = Environment(environment)

    if (yield from evaluate(node.condition,environment)):
        for statement in node.body:
            yield from evaluate(statement,local_environment)
    else:
        if node.else_body:
            for statement in node.else_body:
                yield from evaluate(statement,local_environment)


def evaluate_while(node, environment):
    local_environment = Environment(environment)

    while (yield from evaluate(node.condition,local_environment)):
        try:
            for statement in node.body:
                yield from evaluate(statement,local_environment)
        except ContinueSignal:
            continue
        except BreakSignal:
            break

def evaluate_function(function,environment):
    try:
        for statement in function.body:
            yield from evaluate(statement,environment)
    except ReturnSignal as signal:
        return signal.value

    return None

def call_function(node,environment):
    if node.name in builtins.BUILTINS:
        arguments = []

        for arg in node.arguments:
            value = yield from evaluate(arg,environment)
            arguments.append(value)

        return builtins.BUILTINS[node.name](arguments)
    
    if node.name not in function_table:
        raise Exception(f"Undefined function: {node.name}")

    function, parameters, defining_environment = function_table[node.name]

    if len(node.arguments) != len(parameters):
        raise Exception(f"Argument parameter mismatch")

    argument_values = []

    for arg in node.arguments:
        value = yield from evaluate(arg, environment)
        argument_values.append(value)

    local_environment = Environment(defining_environment)

    for parameter, value in zip(parameters,argument_values):
        local_environment.define(parameter.name, value)

    return (yield from evaluate_function(function,local_environment))