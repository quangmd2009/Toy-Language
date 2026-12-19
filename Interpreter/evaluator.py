from Interpreter.tokens import TokenType
import Interpreter.parser as parser
import Interpreter.runtime as runtime

current_runtime = None

def set_runtime(rt: runtime.RunTimeIO):
    global current_runtime
    current_runtime = rt

def dinky_print(value=None, rt: runtime.RunTimeIO=None):
    if rt is not None:
        rt.write(str(value) + "\n")
    else:
        print(value)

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

function_table = {}
global_environment = Environment()

def evaluate(node,environment):
    result = None

    if isinstance(node, parser.cast_node):
        expr = evaluate(node.expr, environment)
        if node.cast_type == "number":
            if float(expr).is_integer():
                return int(expr)
            return float(expr)
        elif node.cast_type == "integer":
            return int(expr)
        elif node.cast_type == "float":
            return float(expr)
        elif node.cast_type == "string":
            return str(expr)
    

    elif isinstance(node, parser.unary_operator_node):
        result = evaluate_unary(node, environment)

    elif isinstance(node, parser.operator_node):
        result = evaluate_binary(node, environment)

    elif isinstance(node, parser.if_node):
        result = evaluate_if(node, environment)

    elif isinstance(node, parser.while_node):
        result = evaluate_while(node, environment)

    elif isinstance(node, parser.function_node):
        function_table[node.name] = (node,node.parameters,environment)

    elif isinstance(node, parser.function_call_node):
        result = call_function(node, environment)

    elif isinstance(node, parser.array_node):
        return [evaluate(element, environment) for element in node.array]

    elif isinstance(node, parser.number_node):
        return node.value
    
    elif isinstance(node, parser.string_node):
        return node.value
    
    elif isinstance(node, parser.assignment_node):
        value = evaluate(node.expr,environment)

        if environment.exists(node.identifier.name):
            environment.assign(node.identifier.name, value)
        else:
            environment.define(node.identifier.name, value)
        
        return value

    elif isinstance(node, parser.array_assignment_node):
        arr = evaluate(node.name, environment)
        index = evaluate(node.index, environment)
        value = evaluate(node.value,environment)

        arr[index] = value
    
        return value

    elif isinstance(node, parser.array_access_node):
        arr = evaluate(node.name, environment)
        index = evaluate(node.index, environment)
    
        return arr[index]
    
    elif isinstance(node, parser.identifier_node):
        return environment.get(node.name)
    
    elif isinstance(node, parser.boolean_node):
        return node.value
    
    elif isinstance(node, parser.print_node):
        expr = evaluate(node.expr,environment)
        dinky_print(expr, current_runtime)

    elif isinstance(node, parser.input_node):
        return input()

    elif isinstance(node, parser.return_node):
        value = None

        if node.expr is not None:
            value = evaluate(node.expr, environment)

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
            return not evaluate(node.operand,environment)
        elif node.op == TokenType.MINUS:
            return -1 * evaluate(node.operand,environment)

def evaluate_binary(node,environment):
    if isinstance(node, parser.operator_node):
        if node.op == TokenType.PLUS:
            return evaluate(node.l,environment) + evaluate(node.r,environment)
        elif node.op == TokenType.MINUS:
            return evaluate(node.l,environment) - evaluate(node.r,environment)
        elif node.op == TokenType.MULT:
            return evaluate(node.l,environment) * evaluate(node.r,environment)
        elif node.op == TokenType.DIV:
            return evaluate(node.l,environment) / evaluate(node.r,environment)
        elif node.op == TokenType.LT:
            return evaluate(node.l,environment) < evaluate(node.r,environment)
        elif node.op == TokenType.GT:
            return evaluate(node.l,environment) > evaluate(node.r,environment)
        elif node.op == TokenType.LTE:
            return evaluate(node.l,environment) <= evaluate(node.r,environment)
        elif node.op == TokenType.GTE:
            return evaluate(node.l,environment) >= evaluate(node.r,environment)
        elif node.op == TokenType.EQUALS_EQUALS:
            return evaluate(node.l,environment) == evaluate(node.r,environment)
        elif node.op == TokenType.NOT_EQUALS:
            return evaluate(node.l,environment) != evaluate(node.r,environment)
        elif node.op == TokenType.AND:
            return evaluate(node.l,environment) and evaluate(node.r,environment)
        elif node.op == TokenType.OR:
            return evaluate(node.l,environment) or evaluate(node.r,environment)

def evaluate_if(node, environment):
    local_environment = Environment(environment)

    if evaluate(node.condition,environment):
        for statement in node.body:
            evaluate(statement,local_environment)
    else:
        if node.else_body:
            for statement in node.else_body:
                evaluate(statement,local_environment)


def evaluate_while(node, environment):
    local_environment = Environment(environment)

    while evaluate(node.condition,local_environment):
        try:
            for statement in node.body:
                evaluate(statement,local_environment)
        except ContinueSignal:
            continue
        except BreakSignal:
            break

def evaluate_function(function,environment):
    try:
        for statement in function.body:
            evaluate(statement,environment)
    except ReturnSignal as signal:
        return signal.value

    return None

def call_function(node,environment):
    if node.name not in function_table:
        raise Exception(f"Undefined function: {node.name}")

    function, parameters, defining_environment = function_table[node.name]

    if len(node.arguments) != len(parameters):
        raise Exception(f"Argument parameter mismatch")

    argument_values = [evaluate(arg,environment) for arg in node.arguments]

    local_environment = Environment(defining_environment)

    for parameter, value in zip(parameters,argument_values):
        local_environment.define(parameter.name, value)

    return evaluate_function(function,local_environment)