
"""new module"""

def multiplication(arg1, arg2):
    """return the product of the two arguments"""
    return arg1 * arg2



def funny_word(word):
    """takes one argument and prepends it to the string is a funny word'"""
    return f"{word} is a funny word"


def decider(arg_23):
    """checks whether the argument is a string or integer..."""
    if isinstance(arg_23, str):
        return funny_word(arg_23)
    if isinstance(arg_23, int):
        return multiplication(arg_23, arg_23)
    return None


def double_decider(arg_11, arg22):
    """2 argument. For each argument calling the decider function. Concatenates the returned values in a string."""
    value1 = decider(arg_11)
    value2 = decider(arg22)
    return f"{value1} and the square is {value2}"
