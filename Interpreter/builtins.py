import math

# len(arr)
def builtin_len(args):
    if len(args) != 1:
        raise Exception("len() expected exactly 1 argument")

    value = args[0]

    if not isinstance(value, (str, list)):
        raise Exception("len() expects a string or array")

    return len(value)

# add(arr, element)
# add(arr, element, index)
def builtin_add(args):
    if not (len(args) == 2 or len(args) == 3):
        raise Exception("add() expected 2 or 3 arguments")

    array = args[0]
    element = args[1]
    
    if not isinstance(array, list):
        raise Exception("add() expects an array")

    if len(args) == 3:
        index = args[2]

        if type(index) != int:
                raise Exception("add() expects an int")

        array.insert(index,element)
    else:
        array.append(element)

# pop(arr)
# pop(arr, index)
def builtin_pop(args):
    if not (len(args) == 1 or len(args) == 2):
        raise Exception("pop() expected 1 or 2 arguments")

    array = args[0]
    
    if not isinstance(array, list):
        raise Exception("pop() expects an array")

    if len(args) == 2:
        index = args[1]
    
        if type(index) != int:
            raise Exception("pop() expects an int")
        
        if index >= len(array) or index < -len(array):
            raise Exception("Attempted to pop an index out of bounds")
        
        return array.pop(index)
    else:
        if len(array) == 0:
            raise Exception("Attempted to pop an empty array")
        
        return array.pop()

def builtin_int(args):
    if not (len(args) == 1):
        raise Exception("castint() expected 1 argument")
    val = args[0]
    return int(val)

def builtin_float(args):
    if not (len(args) == 1):
        raise Exception("castfloat() expected 1 argument")
    val = args[0]
    return float(val)

def builtin_str(args):
    if not (len(args) == 1):
        raise Exception("caststr() expected 1 argument")
    val = args[0]
    return str(val)

def builtin_char(args):
    if not (len(args) == 1):
        raise Exception("castchar() expected 1 argument")
    val = args[0]
    return chr(val)


def builtin_num(args):
    if not (len(args) == 1):
        raise Exception("castnum() expected 1 argument")
    val = args[0]
    if int(val) != float(val):
        return float(val)
    else:
        return int(val)

def builtin_ord(args):
    if not (len(args) == 1):
        raise Exception("ord() expected 1 argument")
    val = args[0]
    return ord(val)

BUILTINS = {
    "len": builtin_len,
    "add": builtin_add,
    "pop": builtin_pop,
    "ord": builtin_ord,
    "castint": builtin_int,
    "castfloat": builtin_float,
    "caststr": builtin_str,
    "castchar": builtin_char,
    "castnum": builtin_num,
}