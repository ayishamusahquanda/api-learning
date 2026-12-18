import time
from functools import wraps

# Without @wraps, the decorator function takes on the name wrapper. @wraps(func) keeps
# its real name, which matters for error messages and for tools like FastAPI that
# read function names.

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f} seconds.")
        return result
    return wrapper

# A decorator wraps a function to add behavior before or after it, without changing
# the function's code. @log_call prints the name and inputs. @timer measures how long it takes.
# @wraps keeps the original function"s name.

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args{args}, kwargs{kwargs}")
        result = func(*args, **kwargs)
        return result
    return wrapper

@log_call
def add(a, b):
    return a + b

print(add(2, 3))

# @timer records the clock before and after the function runs, subtracts the two
# and prints how long it took.
@timer
def slow_add(a, b):
    time.sleep(1)
    return a + b

print(slow_add(2, 3))





