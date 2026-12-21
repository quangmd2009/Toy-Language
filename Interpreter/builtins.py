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

BUILTINS = {
    "len": builtin_len,
    "add": builtin_add,
    "pop": builtin_pop,
}